"""Hand a finished Biscuit episode to Make: force-push the full video, thumbnail, 10 Shorts and episode.json to the
`media` branch, then record the episode on `main`.

Usage: python dogs/publish.py dogs/episodes/epNN-slug [--publish-at 2026-12-22T20:00:00Z] [--dry-run] [--force]

Make ("Ten Levels Up - Weekly YouTube Upload", daily 10:07 AM New York) uploads the video and every Short as
private. With --publish-at, YouTube makes them public on that schedule (Shorts spread over the next two days).
Without it they stay private until someone makes them public in Studio.
"""
import argparse
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(REPO, 'engine'))
import schedule  # noqa: E402

REMOTE = 'https://github.com/dwj0602/ten-levels-up'
RAW = 'https://raw.githubusercontent.com/dwj0602/ten-levels-up/media'
NY = ZoneInfo('America/New_York')
UTC = dt.timezone.utc

ap = argparse.ArgumentParser()
ap.add_argument('ep')
ap.add_argument('--publish-at', default='')
ap.add_argument('--dry-run', action='store_true')
ap.add_argument('--force', action='store_true')
A = ap.parse_args()
EP = os.path.abspath(A.ep)
BUILD = os.path.join(EP, 'build')
S = json.load(open(os.path.join(EP, 'script.json')))
M = json.load(open(os.path.join(EP, 'meta.json')))
CH = json.load(open(os.path.join(BUILD, 'chapters.json')))
NOW = dt.datetime.now(NY)


def _safe_arg(a):
    if 'x-access-token:' in a:
        return REMOTE
    return a


def run(cmd):
    print('+', ' '.join(_safe_arg(c) for c in cmd), flush=True)
    return subprocess.run(cmd, check=True)


def fmt(sec):
    sec = int(sec)
    return '%d:%02d' % (sec // 60, sec % 60)


# checks
need = ['final.mp4', 'thumbnail.jpg'] + ['short_%s.mp4' % s['id'] for s in S['segments']]
miss = [f for f in need if not os.path.exists(os.path.join(BUILD, f))]
if miss:
    sys.exit('Not publishing, missing: %s' % ', '.join(miss))
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                            os.path.join(BUILD, 'final.mp4')], capture_output=True, text=True).stdout)
if A.publish_at == 'auto':   # next free 3 PM slot, every other day (shared cycle with What Happens When You Quit)
    LOG = [e for e in json.load(open(os.path.join(REPO, 'episodes.json'))) if e.get('publish_at')]
    publish_at = schedule.next_slot(NOW, LOG, S['episode'], '2026-12-14', [10, 7], 15)
else:
    publish_at = dt.datetime.fromisoformat(A.publish_at.replace('Z', '+00:00')) if A.publish_at else None
if publish_at and publish_at < NOW + dt.timedelta(hours=1):
    sys.exit('Not publishing: publish_at is less than an hour away.')

desc = M['description'].strip() + '\n\n' + M.get('comment_prompt', '') + '\n\nCHAPTERS\n' + \
    '\n'.join('%s %s' % (fmt(c['start']), c['name']) for c in CH)
desc += '\n\nMore Biscuit: https://linktr.ee/biscuitsayspuppy'
desc += '\n\n' + ' '.join(M.get('hashtags', []))
desc += '\n\nAnimated and voiced with computer-generated voices.'
desc = desc.replace('<', '').replace('>', '')[:4900]

# Shorts: loudness-normalised copies (-14 LUFS), titles that stand alone
work = tempfile.mkdtemp(prefix='biscuit-media-')
shorts = []
times = schedule.short_times(publish_at, len(S['segments']), NOW) if publish_at else [None] * len(S['segments'])
for k, (seg, when) in enumerate(zip(S['segments'], times), 1):
    f = 'short%d.mp4' % k
    run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(BUILD, 'short_%s.mp4' % seg['id']), '-c:v', 'copy',
         '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000',
         '-movflags', '+faststart', os.path.join(work, f)])
    title = '%s | %s Pt %d #shorts' % (seg['short_title'], S['series'], k)
    shorts.append({'file': f, 'segment': seg['id'], 'title': title[:100].replace('<', '').replace('>', ''),
                   'description': ('Part %d of %d of "%s": %s. A talking puppy and his mom. '
                                   'More Biscuit: https://linktr.ee/biscuitsayspuppy '
                                   'Animated and voiced with computer-generated voices. %s'
                                   % (k, len(S['segments']), S['series'], seg['name'], ' '.join(M.get('hashtags', [])[:3]))),
                   'tags': list(dict.fromkeys(['shorts', 'talking puppy', 'talking dog', 'golden retriever puppy'] + M.get('tags', [])[:6]))[:10],
                   'publish_at': when.astimezone(UTC).strftime('%Y-%m-%dT%H:%M:%SZ') if when else '',
                   'publish_at_local': when.strftime('%a %b %d %I:%M %p ET') if when else 'private'})

info = {
    'episode': int(S['episode']), 'slug': S['slug'], 'title': M['title'][:100], 'description': desc,
    'tags': M.get('tags', [])[:30],
    'publish_at': publish_at.astimezone(UTC).strftime('%Y-%m-%dT%H:%M:%SZ') if publish_at else '',
    'publish_at_local': publish_at.astimezone(NY).strftime('%a %b %d %Y %I:%M %p ET') if publish_at else 'private (not scheduled)',
    'duration_s': round(dur, 1), 'created_at': dt.datetime.now(UTC).strftime('%Y-%m-%dT%H:%M:%SZ'),
    'shorts': shorts,
}
print(json.dumps({k: v for k, v in info.items() if k not in ('description', 'shorts')}, indent=1))
for sh in shorts:
    print('Short:', sh['publish_at_local'], '|', sh['title'])
print('--- description ---\n' + desc)
if A.dry_run:
    sys.exit('Dry run: nothing pushed.')

# never replace an episode Make has not picked up yet
try:
    live = json.loads(urllib.request.urlopen(urllib.request.Request(
        RAW + '/episode.json?nocache=%d' % time.time(), headers={'Cache-Control': 'no-cache'}), timeout=30).read())
except Exception as e:  # noqa: BLE001
    live = None
    print('media branch:', e)
if live and int(live.get('episode', -1)) != info['episode'] and live.get('created_at') and not A.force:
    seen = schedule.next_check(schedule.parse_utc(live['created_at']), [10, 7])
    if seen > NOW:
        sys.exit('Not publishing: episode %s on the media branch is not uploaded yet.' % live.get('episode'))

# GitHub refuses files >= 100 MB on the media branch
for check_path in [os.path.join(BUILD, 'final.mp4')] + [os.path.join(work, sh['file']) for sh in shorts]:
    sz_mb = os.path.getsize(check_path) / 1e6
    if sz_mb >= 99.0:
        sys.exit('Not publishing: %s is %.1f MB (over 99 MB GitHub media-branch limit).' % (os.path.basename(check_path), sz_mb))

json.dump(info, open(os.path.join(work, 'episode.json'), 'w'), indent=1, ensure_ascii=False)
shutil.copy(os.path.join(BUILD, 'final.mp4'), os.path.join(work, 'episode.mp4'))
shutil.copy(os.path.join(BUILD, 'thumbnail.jpg'), os.path.join(work, 'thumbnail.jpg'))
for sh in shorts:
    run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '1.0', '-i', os.path.join(work, sh['file']), '-frames:v', '1',
         '-q:v', '3', os.path.join(work, sh['file'].replace('.mp4', '_cover.jpg'))])
import social  # noqa: E402
queue = social.build(info, shorts, RAW, '@BiscuitSaysPuppy', M.get('hashtags', []), work)
json.dump(queue, open(os.path.join(work, 'social.json'), 'w'), indent=1, ensure_ascii=False)
print('social.json: %d Shorts queued for Instagram/Facebook/TikTok/X' % len(queue))
g = ['git', '-C', work]
run(g + ['init', '-q'])
run(g + ['checkout', '-q', '--orphan', 'media'])
run(g + ['-c', 'user.name=Claude', '-c', 'user.email=noreply@anthropic.com', 'add', '-A'])
run(g + ['-c', 'user.name=Claude', '-c', 'user.email=noreply@anthropic.com', 'commit', '-qm',
         'Episode %d: %s' % (info['episode'], info['title'])])
push_remote = REMOTE
gh_token = os.environ.get('GITHUB_TOKEN', '').strip()
if gh_token and REMOTE.startswith('https://'):
    # removesuffix, not rstrip: rstrip('.git') also ate the last letters of inside-out and ...-quit
    push_remote = 'https://x-access-token:%s@%s.git' % (gh_token, REMOTE[len('https://'):].removesuffix('.git'))
for attempt in range(3):
    if subprocess.run(g + ['push', '-f', push_remote, 'media:media']).returncode == 0:
        break
    time.sleep(20)
else:
    sys.exit('Push to media branch failed 3 times.')
ok = False
for i in range(30):
    try:
        live = json.loads(urllib.request.urlopen(urllib.request.Request(
            RAW + '/episode.json?nocache=%d' % time.time(), headers={'Cache-Control': 'no-cache'}), timeout=30).read())
        if live.get('created_at') == info['created_at']:
            h = urllib.request.urlopen(urllib.request.Request(RAW + '/episode.mp4', method='HEAD'), timeout=60)
            ok = int(h.headers.get('Content-Length', 0)) == os.path.getsize(os.path.join(BUILD, 'final.mp4'))
            if ok:
                break
    except Exception as e:  # noqa: BLE001
        print('waiting for raw link:', e)
    time.sleep(20)
print('Public link check:', 'OK' if ok else 'NOT CONFIRMED')

# record on main
epj = os.path.join(REPO, 'episodes.json')
log = [e for e in json.load(open(epj)) if e.get('episode') != info['episode']]
log.append({k: info[k] for k in ('episode', 'slug', 'title', 'publish_at', 'publish_at_local', 'duration_s', 'created_at')})
log.sort(key=lambda e: e['episode'])
json.dump(log, open(epj, 'w'), indent=1, ensure_ascii=False)
print('\nPUBLISHED: episode %d "%s" (%s), plus %d Shorts' % (info['episode'], info['title'], info['publish_at_local'], len(shorts)))
