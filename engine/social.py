"""social.json: the cross-platform queue of Shorts/Reels for Instagram, Facebook, TikTok, and X.

Written by dogs/publish.py on the media branch (and preserved across force-pushes so future Shorts
from the previous episode are never lost before Make posts them).
Make scenario 7329040 polls social.json every 3 hours and posts each entry once its post_at has passed.
"""
import datetime as dt
import json
import os
import re
import time
import urllib.request

MAX_IG_HASHTAGS = 5
CAPTION_MAX = 2000
_HASHTAG = re.compile(r'#\w+')
_YT_PHRASES = re.compile(r'(full video on youtube|watch on youtube|link in bio|youtube\.com|youtu\.be)', re.I)

BISCUIT_IG_TAGS = ['#talkingdog', '#goldenretrieverpuppy', '#dogmom', '#funnydogs', '#biscuitsays']


def _clean_title(title):
    t = re.sub(r'\s*#shorts\b', '', str(title or ''), flags=re.I)
    t = re.sub(r'\s*\|.*$', '', t).strip()
    return t


def _niche_hashtags(extra=None, limit=MAX_IG_HASHTAGS):
    tags = []
    for h in list(BISCUIT_IG_TAGS) + list(extra or []):
        h = str(h).strip()
        if not h:
            continue
        if not h.startswith('#'):
            h = '#' + h
        low = h.lower()
        if low in ('#shorts', '#reels', '#viral', '#fyp', '#tenlevelsup'):
            continue
        if low not in [x.lower() for x in tags]:
            tags.append(h)
    return tags[:limit]


def instagram_caption(title, episode_title='', extra_hashtags=None):
    hook = _clean_title(title)
    if hook and not hook.endswith(('?', '!', '.')):
        hook += ' 🐾'
    body = 'Biscuit is a 4-month-old golden retriever puppy who takes everything Mom says 100% literally.'
    cta = 'Send this to a dog mom who would melt at this 💛 Would your dog do the same?'
    tags = ' '.join(_niche_hashtags(extra_hashtags, MAX_IG_HASHTAGS))
    cap = '\n\n'.join(p for p in (hook, body, cta, tags) if p)
    lines = [p for p in cap.split('\n\n') if not (_YT_PHRASES.search(p) and not p.startswith('#'))]
    cap = '\n\n'.join(lines)
    found = _HASHTAG.findall(cap)
    for h in found[MAX_IG_HASHTAGS:]:
        cap = cap.replace(h, '', 1)
    return cap.strip()[:CAPTION_MAX]


def facebook_caption(title, handle, extra_hashtags=None):
    hook = _clean_title(title)
    tags = ' '.join(_niche_hashtags(extra_hashtags, 3))
    return ('%s 🐶💛\n\nBiscuit and Mom strike again! Does your dog do this too? Tell us below!\n\nMore Biscuit: https://linktr.ee/biscuitsayspuppy\n\n%s'
            % (hook, tags)).strip()[:CAPTION_MAX]


def tiktok_caption(title, extra_hashtags=None):
    hook = _clean_title(title)
    tags = ' '.join(_niche_hashtags(extra_hashtags, 4))
    return ('%s 🐾 %s' % (hook, tags)).strip()[:220]


def x_caption(title, extra_hashtags=None):
    hook = _clean_title(title)
    tags = ' '.join(_niche_hashtags(extra_hashtags, 2))
    text = '%s 🐶 https://linktr.ee/biscuitsayspuppy %s' % (hook, tags)
    return text.strip()[:240]


def reel_metadata():
    return {
        'ai_generated_audio': True,
        'instagram_ai_label_required': True,
        'instagram_ai_label_note': 'Animated talking puppy with AI voice: enable "Add AI label" if prompted.',
        'reel_width': 1080,
        'reel_height': 1920,
        'reel_aspect_ratio': '9:16',
    }


def entry(episode, k, file, sh, handle, hashtags, episode_title='', raw=''):
    cover = file.replace('.mp4', '_cover.jpg')
    e = {
        'episode': episode,
        'k': k,
        'file': file,
        'mp4_url': (raw.rstrip('/') + '/' + file) if raw else file,
        'post_at': sh['publish_at'],
        'title': sh['title'].replace(' #shorts', '').strip(),
        'caption_instagram': instagram_caption(sh['title'], episode_title, hashtags),
        'caption_facebook': facebook_caption(sh['title'], handle, hashtags),
        'caption_tiktok': tiktok_caption(sh['title'], hashtags),
        'caption_x': x_caption(sh['title'], hashtags),
        'cover': cover,
        'cover_url': (raw.rstrip('/') + '/' + cover) if (raw and cover) else cover,
        'key': 'ep%d-short%d' % (episode, k),
    }
    e.update(reel_metadata())
    return e


def _upgrade_carried(e, handle):
    e = dict(e)
    if e.get('title'):
        e.setdefault('caption_instagram', instagram_caption(e['title']))
        e.setdefault('caption_facebook', facebook_caption(e['title'], handle))
        e.setdefault('caption_tiktok', tiktok_caption(e['title']))
        e.setdefault('caption_x', x_caption(e['title']))
    for k, v in reel_metadata().items():
        e.setdefault(k, v)
    return e


def build(info, shorts, raw, handle, hashtags, tmpdir):
    ep_title = info.get('title', '')
    out = [entry(info['episode'], k, sh['file'], sh, handle, hashtags, ep_title, raw=raw)
           for k, sh in enumerate(shorts, 1) if sh.get('publish_at')]
    try:
        prev = json.loads(urllib.request.urlopen(raw + '/social.json?nocache=%d' % time.time(), timeout=30).read())
    except Exception:  # noqa: BLE001
        prev = []
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=26)
    for e in prev:
        if e.get('episode') == info['episode']:
            continue
        post_at = e.get('post_at') or ''
        if not post_at:
            continue
        if dt.datetime.fromisoformat(post_at.replace('Z', '+00:00')) < cutoff:
            continue
        name = e['file'] if str(e.get('key', '')).startswith('extra-') else 'ep%d_short%d.mp4' % (e['episode'], e['k'])
        try:
            urllib.request.urlretrieve(raw + '/' + e['file'], os.path.join(tmpdir, name))
        except Exception as ex:  # noqa: BLE001
            print('could not carry over', e['file'], ex)
            continue
        cover = name.replace('.mp4', '_cover.jpg')
        if e.get('cover'):
            try:
                urllib.request.urlretrieve(raw + '/' + e['cover'], os.path.join(tmpdir, cover))
            except Exception:  # noqa: BLE001
                cover = ''
        else:
            cover = ''
        carried = dict(e, file=name, cover=cover, mp4_url=raw.rstrip('/') + '/' + name, cover_url=(raw.rstrip('/') + '/' + cover) if cover else '')
        out.append(_upgrade_carried(carried, handle))
    out.sort(key=lambda e: e['post_at'])
    return out
