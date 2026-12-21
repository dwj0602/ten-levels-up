"""Automated Biscuit episode builder powered by Google Gemini (text + vision QA).

Follows dogs/RUNBOOK.md step-by-step so GitHub Actions can build, visually inspect, and publish
episodes automatically while keeping everything clean and maintainable for Claude long-term.

Usage:
  python3 dogs/build_episode.py --check-only
  python3 dogs/build_episode.py --dry-run [--force] [--slug new-years-eve] [--jobs 4]
  python3 dogs/build_episode.py [--force] [--slug ...] [--jobs 4]
"""
import argparse
import datetime as dt
import glob
import json
import os
import re
import subprocess
import sys


HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(REPO, 'engine'))

import bank  # noqa: E402
import gemini_client  # noqa: E402

VALID_SCENES = {
    'living', 'night', 'morning', 'kitchen', 'snow',
    'bedroom', 'front_door', 'car', 'park', 'vet', 'bath',
}
VALID_LOOKS = {'camera', 'up', 'side', 'nose', 'down'}
VALID_EARS = {'up', 'down'}
VALID_EMOTIONS = {
    'happy', 'excited', 'side_eye', 'puppy_eyes', 'confused',
    'proud', 'guilty', 'dramatic', 'sleepy', 'zoomies', 'heartwarming',
}
VALID_MOODS = {'playful', 'sneaky', 'cozy'}
VALID_PROPS = {
    'ornament', 'tinsel', 'stick', 'leaf', 'sock',
    'cookies', 'cookies_eaten', 'paper', 'wrapped',
    'bone', 'gift', 'duck',
    'shoe', 'phone', 'cheese', 'leash', 'tennis_ball', 'treat_bag',
    'vacuum', 'laptop', 'bubbles', 'squirrel', 'blanket',
    'delivery_box', 'heart_card', 'coffee_mug',
}
VALID_SFX = {
    'crash', 'crunch', 'squeak', 'pop', 'boing', 'gasp',
    'whoosh', 'ding', 'sniff', 'bark_yip', 'doorbell', 'sparkle',
}
DEFAULT_VOICES = {
    'biscuit': {'voice': 'am_puck', 'speed': 0.94, 'pitch': 1.30},
    'mom': {'voice': 'af_heart', 'speed': 0.98, 'pitch': 1.0},
}
TOXIC_WORDS = ('chocolate', 'grape', 'grapes', 'raisin', 'raisins', 'xylitol', 'onion', 'garlic')


def run(cmd, cwd=REPO):
    print('+', ' '.join(cmd), flush=True)
    subprocess.run(cmd, cwd=cwd, check=True)


def check_queue_status():
    """Exact same Step 0 guard as CLAUDE.md. Returns (status_code, message)."""
    ep_path = os.path.join(REPO, 'episodes.json')
    episodes = json.load(open(ep_path))
    latest = max(episodes, key=lambda x: x['episode'])
    pub = latest.get('publish_at') or ''
    if not pub:
        return 'WAITING', 'WAITING: Episode %d is private until Daniel approves it' % latest['episode']
    pub_dt = dt.datetime.fromisoformat(pub.replace('Z', '+00:00'))
    if pub_dt > dt.datetime.now(dt.timezone.utc):
        return 'QUEUED', 'QUEUED: Episode %d goes public %s' % (latest['episode'], latest.get('publish_at_local', pub))
    return 'BUILD', 'BUILD'


def existing_segment_names():
    """Collect prior episode segment names so Gemini never repeats a situation or punchline."""
    names = []
    for path in sorted(glob.glob(os.path.join(HERE, 'episodes', '*', 'script.json'))):
        try:
            data = json.load(open(path))
            ep = data.get('episode', '?')
            for seg in data.get('segments', []):
                names.append('ep%s: %s (%s)' % (ep, seg.get('name', ''), seg.get('short_title', '')))
        except Exception:  # noqa: BLE001
            pass
    return names


def replenish_stories_if_needed(stories_path):
    """Per dogs/RUNBOOK.md: if fewer than 4 todo stories remain, add 8 new ones."""
    stories = json.load(open(stories_path))
    todo = [s for s in stories if s.get('status') == 'todo']
    if len(todo) >= 4:
        return stories
    print('Only %d todo stories left; asking Gemini for 8 fresh Biscuit story ideas...' % len(todo), flush=True)
    existing_slugs = [s['slug'] for s in stories]
    prompt = (
        'Generate 8 new, family-friendly story ideas for the YouTube channel "Biscuit" '
        '(a 4-month-old golden retriever puppy drawn in code who talks to his mom behind the camera). '
        'No distress bait (never hurt, lost, sick, in danger), no brands or real people, no toxic dog foods. '
        'Do NOT reuse any of these slugs: %s.\n'
        'Return JSON: {"stories": [{"slug": "kebab-case", "status": "todo", "idea": "one sentence with 4-5 funny beats"}]}'
        % json.dumps(existing_slugs)
    )
    res = gemini_client.generate_json(prompt, temperature=0.8)
    added = 0
    for item in res.get('stories', []):
        slug = re.sub(r'[^a-z0-9-]+', '-', str(item.get('slug', '')).lower()).strip('-')
        idea = str(item.get('idea', '')).strip()
        if slug and idea and slug not in existing_slugs:
            stories.append({'slug': slug, 'status': 'todo', 'idea': idea})
            existing_slugs.append(slug)
            added += 1
    if added:
        json.dump(stories, open(stories_path, 'w'), indent=1, ensure_ascii=False)
        print('Added %d new stories to dogs/stories.json' % added, flush=True)
    return stories


def pick_story(stories, requested_slug=None):
    if requested_slug:
        for s in stories:
            if s['slug'] == requested_slug:
                return s
        raise SystemExit('Slug %r not found in dogs/stories.json' % requested_slug)
    for s in stories:
        if s.get('status') == 'todo':
            return s
    raise SystemExit('No todo stories left in dogs/stories.json')


def validate_generated_script(script, meta, episode_num, slug):
    """Validate script.json and meta.json against Biscuit Says 2026 retention & safety rules."""
    errors = []
    if not isinstance(script, dict):
        return ['script must be a JSON object']
    if not isinstance(meta, dict):
        return ['meta must be a JSON object']

    segs = script.get('segments')
    if not isinstance(segs, list) or not (6 <= len(segs) <= 10):
        errors.append('segments must be a list of 6..10 segments (target 6; got %s)' % (len(segs) if isinstance(segs, list) else type(segs).__name__))
        return errors

    love_count = 0
    for idx, seg in enumerate(segs, 1):
        sid = 's%02d' % idx
        seg['id'] = sid
        if seg.get('scene') not in VALID_SCENES:
            errors.append('%s: invalid scene %r (must be one of %s)' % (sid, seg.get('scene'), sorted(VALID_SCENES)))
        if 'music_mood' in seg and seg['music_mood'] not in VALID_MOODS:
            seg['music_mood'] = 'playful'
        st = str(seg.get('short_title', '')).strip()
        if not st or len(st) > 65:
            errors.append('%s: short_title must be 1..65 chars (got %d)' % (sid, len(st)))
        if not str(seg.get('name', '')).strip():
            errors.append('%s: missing segment name' % sid)
        lines = seg.get('lines')
        if not isinstance(lines, list) or not (10 <= len(lines) <= 16):
            errors.append('%s: must have 10..16 punchy lines for rich storytelling (got %s)' % (sid, len(lines) if isinstance(lines, list) else 0))
            continue

        dynamic_beats = 0
        emotions_used = set()
        for li, ln in enumerate(lines, 1):
            who = ln.get('who')
            if who not in ('biscuit', 'mom', 'sfx'):
                errors.append('%s line %d: invalid who %r' % (sid, li, who))
                continue
            if who == 'sfx':
                if ln.get('sfx') not in VALID_SFX:
                    ln['sfx'] = 'pop'
                dynamic_beats += 1
            else:
                txt = str(ln.get('text', '')).strip()
                if not txt:
                    errors.append('%s line %d: empty text' % (sid, li))
                low = txt.lower()
                if 'i love you, mom' in low or 'i love you mom' in low:
                    love_count += 1
                for bad in TOXIC_WORDS:
                    if re.search(r'\b' + re.escape(bad) + r'\b', low):
                        errors.append('%s line %d: mentions unsafe food %r' % (sid, li, bad))
            if 'look' in ln and ln['look'] not in VALID_LOOKS:
                ln['look'] = 'camera'
            if 'ears' in ln and ln['ears'] not in VALID_EARS:
                del ln['ears']
            if 'emotion' in ln:
                if ln['emotion'] in VALID_EMOTIONS:
                    emotions_used.add(ln['emotion'])
                    dynamic_beats += 1
                else:
                    del ln['emotion']
            if 'prop' in ln and ln['prop'] not in VALID_PROPS:
                del ln['prop']
            if 'zoom' in ln:
                try:
                    ln['zoom'] = max(1.0, min(1.35, float(ln['zoom'])))
                except (TypeError, ValueError):
                    del ln['zoom']
            if any(k in ln for k in ('zoom', 'tilt', 'bounce', 'prop', 'ears', 'tail', 'look')):
                dynamic_beats += 1

        if dynamic_beats < 5:
            errors.append('%s: needs at least 5 visual/emotion/audio beats to keep high retention' % sid)
        if len(emotions_used) < 2:
            errors.append('%s: use at least 2 distinct emotions on Biscuit lines (e.g. side_eye, puppy_eyes, excited, dramatic, proud)' % sid)

    if love_count > 1:
        errors.append('"I love you, Mom" appears %d times (max 1 per episode)' % love_count)

    title = str(meta.get('title', '')).strip()
    if not (10 <= len(title) <= 68) or '<' in title or '>' in title:
        errors.append('meta.title must be 10..68 chars with no < or > (got %r)' % title)
    desc = str(meta.get('description', '')).strip()
    if not (40 <= len(desc) <= 1200) or '<' in desc or '>' in desc:
        errors.append('meta.description must be 40..1200 chars with no < or >')

    script['episode'] = int(episode_num)
    script['slug'] = slug
    script['title'] = title
    script['voices'] = DEFAULT_VOICES
    if not script.get('series'):
        script['series'] = 'Biscuit Says'

    tw = meta.get('thumbnail_words')
    if not isinstance(tw, list) or len(tw) < 2 or not all(isinstance(x, str) and x.strip() for x in tw[:2]):
        meta['thumbnail_words'] = ['MOM,', 'EXPLAIN!']
    else:
        meta['thumbnail_words'] = [tw[0].strip().upper()[:14], tw[1].strip().upper()[:14]]

    if not meta.get('endcard_title'):
        meta['endcard_title'] = 'THANKS FOR WATCHING BISCUIT!'
    if not meta.get('tags') or not isinstance(meta['tags'], list):
        meta['tags'] = ['talking puppy', 'talking dog', 'golden retriever puppy', 'cute puppy', 'funny dog', 'dog mom', 'biscuit says']
    if not meta.get('hashtags') or not isinstance(meta['hashtags'], list):
        meta['hashtags'] = ['#talkingdog', '#goldenretrieverpuppy', '#dogmom', '#funnydogs', '#biscuitsays']
    if not meta.get('comment_prompt'):
        meta['comment_prompt'] = 'Does your dog do this to you too? Tell Biscuit in the comments!'

    return errors


def generate_episode_files(ep_dir, episode_num, story, prior_segments):
    """Ask Gemini to write a hilarious, heartwarming 2026-grade Biscuit & Mom script.json and meta.json."""
    system = (
        'You are the showrunner and head comedy writer for "Biscuit Says", a viral animated talking-puppy channel. '
        'Biscuit is an adorable 4-month-old golden retriever puppy with a tiny cute voice who is 100% obsessed with his Mom '
        '(behind the camera). Biscuit applies fiercely logical, overly dramatic "Puppy Law" to normal human behavior '
        '(shoes = betrayal, cheese drawer = legal tax, phone = glowing attention thief, 10 minutes = 7 dog years). '
        'Mom is warm, affectionate, dryly amused, and plays the perfect straight-man in crisp 3-10 word replies. '
        'Every single segment must feel like a viral TikTok/Reels/Shorts comedy sketch with laugh-out-loud specificity, '
        'escalating twists, vivid dog-logic quotes viewers want to share with dog moms, and genuine heart. '
        'Never write flat, generic, or robotic lines. Return strictly valid JSON matching the requested schema.'
    )
    base_prompt = f"""Write Episode {episode_num} for slug "{story['slug']}".
Story idea: {story['idea']}

2026 VIRAL STORYTELLING & RETENTION RULES:
1. Exactly 6 rich, escalating segments (s01..s06) forming one cohesive hilarious story arc from opening problem to unforgettable heartwarming/funny finale.
2. Each segment is a killer standalone 38-54 second vertical Short / Reel / TikTok (10 to 15 lines):
   - LINE 1 (0-3 SECOND HOOK): Hit an INSTANT hilarious/adorable premise about Mom with ZERO throat-clearing or slow setup! (e.g., "Mom. Why are you putting on the betrayal shoes?", "Mom, I heard the cheese wrapper from three rooms away.")
   - ESCALATION & DOG-LOGIC TWISTS: Every 2-3 lines, escalate Biscuit's argument or reaction! Include a tiny obstacle, a clever Puppy Law twist, Mom's dryly amused pushback, and an escalating comedic or melt-your-heart payoff.
   - ENDING BEAT: Close each segment with a sharp quotable punchline or sweet Mom moment (and in s01-s05, a natural bridge/tease into the next part).
   - Keep spoken lines snappy and natural (4 to 14 words per line) so the pacing feels fast, musical, and addictive.
3. VISUAL & AUDIO DOPAMINE (every 1-2 lines):
   - Put an "emotion" on almost every Biscuit line, shifting across at least 3 emotions per segment!
   - Use matching "prop" on key lines, plus camera "zoom" (1.05..1.32) on dramatic/puppy_eyes punchlines, "tilt", "bounce": true, and 1-2 comic "sfx" lines per segment.
   - Vary "scene" across segments when the story moves rooms (e.g. kitchen -> living -> front_door -> bedroom).
4. HEART & SAFETY:
   - "I love you, Mom" at most ONCE in the entire episode (only at the emotional climax in s06 so it truly lands).
   - 100% family-friendly, joyful, NO distress bait (never hurt, lost, sick, in danger), NO real people/brands, NO toxic dog foods (no chocolate, grapes, raisins, onions, garlic).
   - Do NOT repeat situations/punchlines from previous episodes:
     {json.dumps(prior_segments[-30:])}
5. ONLY use these valid values:
   - scene: {sorted(VALID_SCENES)}
   - music_mood (per segment): {sorted(VALID_MOODS)}
   - emotion (on Biscuit lines): {sorted(VALID_EMOTIONS)}
   - look: {sorted(VALID_LOOKS)}
   - ears: {sorted(VALID_EARS)}
   - tail: "wag"
   - prop: {sorted(VALID_PROPS)} (optional, only when it genuinely fits the beat!)
   - sfx line: {{"who": "sfx", "sfx": one of {sorted(VALID_SFX)}, "dur": 0.6}}
   - optional keys: "tilt" (-18..18), "zoom" (1.0..1.35), "bounce": true, "sleepy": 0..1, "howl": true, "crumbs": true, "snowflake": true, "whisper": true
6. meta.json rules:
   - title: clickable, under 62 chars, e.g. "My Puppy Enforced the Cheese Tax on Mom (Full Story)".
   - short_title on each segment: viral first-person owner hook under 60 chars (e.g. "My Puppy Caught Me Putting On Leaving Shoes", "My Puppy Cited Puppy Law Over One Slice of Cheese").
   - thumbnail_words: 2 ultra-punchy uppercase lines (1-2 words each, max 11 chars per line, e.g. ["CHEESE", "TAX!!"] or ["BETRAYAL", "SHOES!"]).
   - endcard_title: short warm outro banner (e.g. "MORE BISCUIT & MOM SOON!").
   - santa_hat: boolean (true ONLY for Christmas episodes, false otherwise).

Return JSON with exact top-level keys "script" and "meta":
{{
  "script": {{
    "episode": {episode_num},
    "slug": "{story['slug']}",
    "series": "Biscuit Says",
    "title": "...",
    "segments": [
      {{
        "id": "s01",
        "name": "Short Part Name",
        "scene": "kitchen",
        "music_mood": "playful",
        "short_title": "My Puppy ...",
        "lines": [
          {{"who": "biscuit", "text": "...", "emotion": "dramatic", "zoom": 1.18, "prop": "cheese"}},
          {{"who": "mom", "text": "...", "look": "camera"}}
        ]
      }}
    ]
  }},
  "meta": {{
    "title": "...",
    "description": "2-3 warm, funny sentences summarizing Biscuit and Mom's episode.",
    "comment_prompt": "A fun question for dog owners in the comments.",
    "tags": ["talking puppy", "talking dog", "golden retriever puppy", "dog mom", "funny dog", "..."],
    "hashtags": ["#talkingdog", "#goldenretrieverpuppy", "#dogmom", "#funnydogs", "#biscuitsays"],
    "thumbnail_words": ["LINE ONE", "LINE TWO"],
    "endcard_title": "THANKS FOR WATCHING BISCUIT!",
    "endcard_chapter": "Outro",
    "santa_hat": false
  }}
}}"""

    feedback = ''
    for attempt in range(1, 4):
        prompt = base_prompt + ('\n\nFIX THESE VALIDATION ERRORS FROM PREVIOUS ATTEMPT:\n- ' + '\n- '.join(feedback) if feedback else '')
        print('Generating script.json & meta.json with Gemini (attempt %d/3)...' % attempt, flush=True)
        out = gemini_client.generate_json(prompt, system=system, temperature=0.82, max_output_tokens=16384)
        script = out.get('script')
        meta = out.get('meta')
        errs = validate_generated_script(script, meta, episode_num, story['slug'])
        if not errs:
            os.makedirs(ep_dir, exist_ok=True)
            json.dump(script, open(os.path.join(ep_dir, 'script.json'), 'w'), indent=1, ensure_ascii=False)
            json.dump(meta, open(os.path.join(ep_dir, 'meta.json'), 'w'), indent=1, ensure_ascii=False)
            print('Script & meta validated cleanly: "%s" (%d segments)' % (meta['title'], len(script['segments'])), flush=True)
            return script, meta
        print('Validation errors on attempt %d: %s' % (attempt, errs), flush=True)
        feedback = errs
    raise SystemExit('Failed to generate a valid script after 3 attempts: %s' % feedback)


def ffprobe_duration(path):
    out = subprocess.run(
        ['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    return float(out)


def extract_frame(video_path, sec, out_path, scale='540:-2'):
    subprocess.run(
        ['ffmpeg', '-y', '-loglevel', 'error', '-ss', '%.2f' % sec, '-i', video_path,
         '-frames:v', '1', '-vf', 'scale=%s' % scale, out_path],
        check=True,
    )


def make_contact_sheet(image_paths, out_path, cols=4, thumb_w=360):
    """Tile images into a labeled contact sheet JPG for Gemini Vision QA."""
    # Imported here, not at the top, so Step 0 (--check-only) runs before setup.sh installs Pillow.
    from PIL import Image, ImageDraw

    imgs = []
    for p in image_paths:
        im = Image.open(p).convert('RGB')
        h = int(im.height * (thumb_w / im.width))
        imgs.append((os.path.basename(p), im.resize((thumb_w, h), Image.Resampling.LANCZOS)))
    if not imgs:
        return None
    cell_w = thumb_w + 16
    cell_h = max(im.height for _, im in imgs) + 34
    rows = (len(imgs) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * cell_w, rows * cell_h), (18, 20, 30))
    draw = ImageDraw.Draw(sheet)
    for idx, (label, im) in enumerate(imgs):
        r, c = divmod(idx, cols)
        x = c * cell_w + 8
        y = r * cell_h + 24
        draw.text((x, r * cell_h + 6), label[:36], fill=(255, 210, 31))
        sheet.paste(im, (x, y))
    sheet.save(out_path, quality=85)
    return out_path


# Downscaled inspection copies (1024px JPEG q75) land here; the workflow uploads them as an artifact.
QA_DIR = None


def run_vision_qa(label, prompt, image_paths):
    print('[QA] Inspecting %s (%d image(s)) with Gemini Vision...' % (label, len(image_paths)), flush=True)
    res = gemini_client.inspect_images_json(
        prompt + '\nReturn JSON: {"pass": true/false, "issues": ["..."], "summary": "one sentence"}',
        image_paths,
        temperature=0.1,
        save_dir=QA_DIR,
    )
    if isinstance(res, list):   # Gemini sometimes wraps the object in a list
        res = next((x for x in res if isinstance(x, dict)), {})
    if not isinstance(res, dict):
        res = {}
    passed = bool(res.get('pass'))
    issues = res.get('issues') or []
    print('[QA] %s -> %s | %s' % (label, 'PASS' if passed else 'FAIL', res.get('summary', '')), flush=True)
    if issues:
        for iss in issues:
            print('     - %s' % iss, flush=True)
    return {'label': label, 'pass': passed, 'issues': issues, 'summary': res.get('summary', ''), 'images': [os.path.basename(p) for p in image_paths]}


def technical_validate(ep_dir, script, meta):
    """Verify final.mp4, thumbnail.jpg, and all 10 Shorts meet YouTube & GitHub (<99 MB) limits."""
    build = os.path.join(ep_dir, 'build')
    fails = []

    def check(ok, msg):
        print(('OK   ' if ok else 'FAIL ') + msg, flush=True)
        if not ok:
            fails.append(msg)

    final = os.path.join(build, 'final.mp4')
    check(os.path.exists(final), 'build/final.mp4 exists')
    if os.path.exists(final):
        pr = json.loads(subprocess.run(
            ['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', final],
            capture_output=True, text=True, check=True,
        ).stdout)
        v = [s for s in pr['streams'] if s['codec_type'] == 'video']
        a = [s for s in pr['streams'] if s['codec_type'] == 'audio']
        dur = float(pr['format']['duration'])
        sz = os.path.getsize(final) / 1e6
        check(len(v) == 1 and v[0]['width'] == 1920 and v[0]['height'] == 1080, 'final.mp4 is 1920x1080')
        check(len(v) == 1 and v[0].get('r_frame_rate') in ('30/1', '30000/1000'), 'final.mp4 is 30 fps')
        check(len(a) == 1 and a[0]['codec_name'] == 'aac', 'final.mp4 has 1 AAC audio track')
        check(sz < 99.0, 'final.mp4 %.1f MB is under GitHub 99 MB limit' % sz)
        check(120 <= dur <= 900, 'final.mp4 duration %.1fs is between 2 and 15 min' % dur)

    thumb = os.path.join(build, 'thumbnail.jpg')
    check(os.path.exists(thumb), 'build/thumbnail.jpg exists')
    if os.path.exists(thumb):
        tp = json.loads(subprocess.run(
            ['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', thumb],
            capture_output=True, text=True, check=True,
        ).stdout)['streams'][0]
        tsz = os.path.getsize(thumb) / 1e6
        check(tp['width'] == 1280 and tp['height'] == 720 and tsz < 2.0, 'thumbnail.jpg 1280x720 under 2 MB (%.2f MB)' % tsz)

    for seg in script['segments']:
        sp_path = os.path.join(build, 'short_%s.mp4' % seg['id'])
        check(os.path.exists(sp_path), 'short_%s.mp4 exists' % seg['id'])
        if os.path.exists(sp_path):
            sp = json.loads(subprocess.run(
                ['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', sp_path],
                capture_output=True, text=True, check=True,
            ).stdout)
            sv = [x for x in sp['streams'] if x['codec_type'] == 'video']
            sd = float(sp['format']['duration'])
            ssz = os.path.getsize(sp_path) / 1e6
            check(bool(sv) and sv[0]['width'] == 1080 and sv[0]['height'] == 1920, 'short_%s.mp4 is 1080x1920' % seg['id'])
            check(10.0 <= sd <= 64.0, 'short_%s.mp4 duration %.1fs (10-64.0s)' % (seg['id'], sd))
            check(ssz < 99.0, 'short_%s.mp4 %.1f MB is under GitHub 99 MB limit' % (seg['id'], ssz))

    if fails:
        raise SystemExit('Technical validation failed (%d): %s' % (len(fails), '; '.join(fails)))


def publish_from_bank(dry_run=False, force=False):
    """Send the oldest banked episode to Make as soon as Make has uploaded the previous one; it takes the next free slot."""
    ok, why = bank.ready_to_post('https://raw.githubusercontent.com/dwj0602/ten-levels-up/media', [10, 7], 20)
    print(why, flush=True)
    if not ok and not dry_run and not force:
        print('Nothing posted this run; %d banked episode(s) wait for the next run.' % len(bank.load()), flush=True)
        return
    entry = bank.oldest()
    print('Publishing banked episode %d "%s" instead of building a new one.' % (entry['episode'], entry['title']), flush=True)
    ep_dir = bank.withdraw(entry)
    if dry_run:
        r = subprocess.run([sys.executable, 'dogs/publish.py', ep_dir, '--publish-at', 'auto'] + ['--dry-run'], cwd=REPO, capture_output=True, text=True)
        sys.stdout.write(r.stdout)
        sys.stderr.write(r.stderr)
        both = r.stdout + r.stderr
        if 'Dry run: nothing pushed.' not in both and 'Make has not checked since' not in both and 'on the media branch' not in both:
            raise SystemExit('Dry run of banked episode %d failed (rc=%d).' % (entry['episode'], r.returncode))
        print('DRY RUN COMPLETE: banked episode %d "%s" unpacked and passed publish checks (nothing pushed, still banked).'
              % (entry['episode'], entry['title']), flush=True)
        return
    run([sys.executable, 'dogs/publish.py', ep_dir, '--publish-at', 'auto'])
    stories_path = os.path.join(HERE, 'stories.json')
    stories = json.load(open(stories_path))
    for s in stories:
        if s['slug'] == entry['slug']:
            s['status'] = 'done'
            s['episode'] = entry['episode']
    json.dump(stories, open(stories_path, 'w'), indent=1, ensure_ascii=False)
    bank.remove(entry, extra_paths=['dogs/stories.json', 'episodes.json'])
    print('DONE: banked episode %d "%s" published (%d left in the bank).' % (entry['episode'], entry['title'], len(bank.load())), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check-only', action='store_true', help='Run Step 0 QUEUED/WAITING check and exit')
    ap.add_argument('--dry-run', action='store_true', help='Build + full visual QA + dry-run publish (no push)')
    ap.add_argument('--force', action='store_true', help='Bypass Step 0 QUEUED/WAITING check')
    ap.add_argument('--bank', action='store_true', help='Build + full QA, then store the episode in the video bank (engine/bank.py) instead of publishing')
    ap.add_argument('--slug', default='', help='Build a specific story slug from dogs/stories.json')
    ap.add_argument('--jobs', type=int, default=4, help='Parallel render workers for dogs/render.py')
    args = ap.parse_args()

    # Step 0: QUEUED / WAITING guard
    status, msg = check_queue_status()
    print(msg, flush=True)
    if args.check_only:
        sys.exit(0)
    if not args.bank and not args.slug and bank.load():
        # banked videos go out one per Make check (bank.ready_to_post), so the channel gets scheduled ahead
        publish_from_bank(dry_run=args.dry_run, force=args.force)
        return
    if status != 'BUILD' and not args.force and not args.bank:
        print('Nothing to do.', flush=True)
        sys.exit(0)

    # Step 1: Pick story & compute next episode number
    stories_path = os.path.join(HERE, 'stories.json')
    stories = replenish_stories_if_needed(stories_path)
    story = pick_story(stories, args.slug or None)
    episodes = json.load(open(os.path.join(REPO, 'episodes.json')))
    next_ep = bank.next_episode(episodes)   # counts banked episodes too
    ep_dir = os.path.join(HERE, 'episodes', 'ep%02d-%s' % (next_ep, story['slug']))
    build_dir = os.path.join(ep_dir, 'build')
    global QA_DIR
    QA_DIR = os.path.join(build_dir, 'qa')
    qa_dir = os.path.join(build_dir, 'qa')
    os.makedirs(qa_dir, exist_ok=True)
    print('Building Episode %d (%s) -> %s' % (next_ep, story['slug'], ep_dir), flush=True)

    # Step 2: Generate script.json & meta.json
    prior_segments = existing_segment_names()
    script, meta = generate_episode_files(ep_dir, next_ep, story, prior_segments)

    # Step 3: Audio + Pre-render stills
    run([sys.executable, 'dogs/audio.py', ep_dir])
    tl = json.load(open(os.path.join(build_dir, 'timeline.json')))
    tl_by_id = {s['id']: s['dur'] for s in tl['segments']}
    seg_ids = [s['id'] for s in script['segments']]
    pick_idxs = sorted(set([0, len(seg_ids) // 4, len(seg_ids) // 2, (3 * len(seg_ids)) // 4, len(seg_ids) - 1]))
    still_specs = ['%s:%.1f' % (seg_ids[i], min(max(2.0, tl_by_id[seg_ids[i]] * 0.35), max(1.0, tl_by_id[seg_ids[i]] - 1.0))) for i in pick_idxs]
    run([sys.executable, 'dogs/render.py', ep_dir, '--still'] + still_specs)

    qa_results = []

    # Visual QA Gate #1: Pre-render stills (5 frames)
    still_imgs = sorted(glob.glob(os.path.join(build_dir, 'stills', '*.jpg')))
    qa_results.append(run_vision_qa(
        'pre_render_stills',
        'Inspect these 5 pre-render stills of our code-drawn golden retriever puppy Biscuit. '
        'Check: (1) puppy is drawn cleanly and centered, (2) props are positioned properly, '
        '(3) captions are readable and not overlapping or cut off at frame edges, (4) room background looks clean. '
        'Only fail if there is a real visual defect (broken drawing, unreadable/overlapping text, cut-off subject, black/blank frame). '
        'Intentional cartoon expressions are NOT defects: happy/proud closed eyes drawn as two curved lines (^ ^), '
        'a mid-blink with closed curved eyelids, half-lidded side-eye, wide dramatic eyes, and small emotion doodles '
        '(sparkles, hearts, ?, !) near the head. Caption words have thick black outlines: spacing is fine as long as neighbouring words do not overlap; only fail if letters of two different words actually touch or merge.',
        still_imgs,
    ))

    # Gemini Vision sometimes fails clean stills (e.g. it called clearly separated caption words 'LEGAL' / 'TEAM'
    # touching when their outlines were ~26 px apart). Ask once more before throwing the build away; a real defect
    # fails both checks.
    if not qa_results[0]['pass']:
        print('[QA] pre_render_stills failed; asking Gemini Vision a second time to confirm...', flush=True)
        again = run_vision_qa(
            'pre_render_stills_confirm',
            'Inspect these 5 pre-render stills of our code-drawn golden retriever puppy Biscuit. '
            'Check: (1) puppy is drawn cleanly and centered, (2) props are positioned properly, '
            '(3) captions are readable and not overlapping or cut off at frame edges, (4) room background looks clean. '
            'Only fail if there is a real visual defect (broken drawing, unreadable/overlapping text, cut-off subject, black/blank frame). '
            'Intentional cartoon expressions are NOT defects: happy/proud closed eyes drawn as two curved lines (^ ^), '
            'a mid-blink with closed curved eyelids, half-lidded side-eye, wide dramatic eyes, and small emotion doodles '
            '(sparkles, hearts, ?, !) near the head. Caption words have thick black outlines: spacing is fine as long as neighbouring words do not overlap; only fail if letters of two different words actually touch or merge. '
            'Look closely at the pixels between neighbouring caption words before claiming they touch.',
            still_imgs,
        )
        if again['pass']:
            print('[QA] second check passed; keeping the first failure as a note only.', flush=True)
            qa_results[0] = dict(again, label='pre_render_stills', first_check_failed=qa_results[0])
        else:
            qa_results[0] = dict(qa_results[0], confirm_check=again)

    # Stop here if the pre-render stills failed: rendering the full episode takes ~10 minutes and cannot fix these stills.
    if not qa_results[0]['pass']:
        report = {
            'episode': next_ep,
            'slug': story['slug'],
            'title': meta['title'],
            'all_passed': False,
            'stopped_at': 'pre_render_stills',
            'checks': qa_results,
        }
        report_path = os.path.join(build_dir, 'qa_report.json')
        json.dump(report, open(report_path, 'w'), indent=2, ensure_ascii=False)
        print('Saved visual QA report to %s (all_passed=False)' % report_path, flush=True)
        raise SystemExit('Visual QA FAILED on: pre_render_stills. Stopping before the full render. '
                         'Refusing to publish anything broken.')

    # Step 4: Render all 10 Shorts + Full video + Thumbnail
    run([sys.executable, 'dogs/render.py', ep_dir, '--jobs', str(args.jobs)])
    run([sys.executable, 'dogs/longvideo.py', ep_dir])

    # Visual QA Gate #2A: Contact sheets for ALL Shorts (4 frames each)
    short_frames_a, short_frames_b = [], []
    half = (len(script['segments']) + 1) // 2
    for idx, seg in enumerate(script['segments'], 1):
        sid = seg['id']
        vp = os.path.join(build_dir, 'short_%s.mp4' % sid)
        dur = ffprobe_duration(vp)
        bucket = short_frames_a if idx <= half else short_frames_b
        for k, frac in enumerate((0.15, 0.40, 0.65, 0.88), 1):
            out_f = os.path.join(qa_dir, '%s_f%d.jpg' % (sid, k))
            extract_frame(vp, dur * frac, out_f, scale='420:-2')
            bucket.append(out_f)

    sheet1 = make_contact_sheet(short_frames_a, os.path.join(qa_dir, 'contact_shorts_a.jpg'), cols=4, thumb_w=320)
    sheet2 = make_contact_sheet(short_frames_b, os.path.join(qa_dir, 'contact_shorts_b.jpg'), cols=4, thumb_w=320)
    sheets = [s for s in (sheet1, sheet2) if s]
    qa_results.append(run_vision_qa(
        'all_shorts_contact_sheets',
        'Inspect these contact sheets covering all %d YouTube Shorts (4 frames each). '
        'Check every Short for: no black/corrupt frames, Biscuit clearly drawn, captions legible and not clipped, '
        'Intentional cartoon expressions (happy/proud closed curved eyes ^ ^, mid-blink closed eyelids, half-lidded side-eye, wide dramatic eyes, small emotion doodles) are NOT defects. '
        'props placed cleanly. Fail only on genuine rendering/caption defects.' % len(script['segments']),
        sheets,
    ))

    # Visual QA Gate #2B: 6-frame deep check of 3 Shorts
    deep_frames = []
    deep_ids = [seg_ids[0], seg_ids[len(seg_ids) // 2], seg_ids[-1]]
    for sid in deep_ids:
        vp = os.path.join(build_dir, 'short_%s.mp4' % sid)
        dur = ffprobe_duration(vp)
        for k, frac in enumerate((0.12, 0.28, 0.44, 0.60, 0.76, 0.90), 1):
            out_f = os.path.join(qa_dir, 'deep_%s_f%d.jpg' % (sid, k))
            extract_frame(vp, dur * frac, out_f, scale='480:-2')
            deep_frames.append(out_f)
    deep_sheet = make_contact_sheet(deep_frames, os.path.join(qa_dir, 'deep_3_shorts_6frames.jpg'), cols=6, thumb_w=280)
    qa_results.append(run_vision_qa(
        'deep_3_shorts_6frames',
        'Inspect this 6-frames-each deep check of 3 Shorts (s01, s04, s08). '
        'Intentional cartoon expressions (happy/proud closed curved eyes ^ ^, mid-blink closed eyelids, half-lidded side-eye, wide dramatic eyes, small emotion doodles) are NOT defects. '
        'Verify smooth progression, readable captions with no overlaps, puppy expressions/mouths intact, and no cut-off elements.',
        [deep_sheet],
    ))

    # Visual QA Gate #2C: Final 8 frames of final.mp4
    final_mp4 = os.path.join(build_dir, 'final.mp4')
    final_dur = ffprobe_duration(final_mp4)
    final_frames = []
    for i in range(8):
        t = final_dur * (i + 0.5) / 8.0
        out_f = os.path.join(qa_dir, 'final_f%d_%05.1f.jpg' % (i + 1, t))
        extract_frame(final_mp4, t, out_f, scale='640:-2')
        final_frames.append(out_f)
    final_sheet = make_contact_sheet(final_frames, os.path.join(qa_dir, 'final_8_frames.jpg'), cols=4, thumb_w=420)
    qa_results.append(run_vision_qa(
        'final_8_frames',
        'Inspect these 8 frames sampled across the full 1920x1080 episode (final.mp4), including the stream-style side panels '
        '(left run-of-show, center vertical puppy Short, right NOW/UP NEXT/SUBSCRIBE panel) and endcard. '
        'Check: no black/corrupt frames, panels legible and unclipped, center Short properly aligned.',
        [final_sheet],
    ))

    # Visual QA Gate #2D: Thumbnail check (with automatic bounded retry on thumbnail_words)
    thumb_path = os.path.join(build_dir, 'thumbnail.jpg')
    thumb_qa = None
    for thumb_try in range(1, 3):
        thumb_qa = run_vision_qa(
            'thumbnail_try_%d' % thumb_try,
            'Inspect this 1280x720 YouTube thumbnail for "%s". '
            'Check: (1) Biscuit the puppy is clearly visible and cute, (2) bold text on the left is crisp, spelled right, '
            'unclipped, and completely clear of the bottom-right corner where YouTube places the duration badge, '
            '(3) overall composition looks clean and clickable.' % meta['title'],
            [thumb_path],
        )
        if thumb_qa['pass'] or thumb_try == 2:
            break
        # Ask Gemini for shorter/cleaner thumbnail_words and re-render thumbnail
        fix = gemini_client.generate_json(
            'The YouTube thumbnail for "%s" had these QA issues: %s. '
            'Suggest 2 very short uppercase lines (1-2 words each, max 10 chars per line) for thumbnail_words as JSON: '
            '{"thumbnail_words": ["LINE1", "LINE2"]}' % (meta['title'], json.dumps(thumb_qa['issues'])),
            temperature=0.3,
        )
        if isinstance(fix.get('thumbnail_words'), list) and len(fix['thumbnail_words']) >= 2:
            meta['thumbnail_words'] = [str(fix['thumbnail_words'][0]).upper()[:12], str(fix['thumbnail_words'][1]).upper()[:12]]
            json.dump(meta, open(os.path.join(ep_dir, 'meta.json'), 'w'), indent=1, ensure_ascii=False)
            run([sys.executable, 'dogs/longvideo.py', ep_dir])
    qa_results.append(thumb_qa)

    # Save full QA report (always uploaded as an Actions artifact)
    report = {
        'episode': next_ep,
        'slug': story['slug'],
        'title': meta['title'],
        'all_passed': all(r['pass'] for r in qa_results),
        'checks': qa_results,
    }
    report_path = os.path.join(build_dir, 'qa_report.json')
    json.dump(report, open(report_path, 'w'), indent=2, ensure_ascii=False)
    print('Saved visual QA report to %s (all_passed=%s)' % (report_path, report['all_passed']), flush=True)

    if not report['all_passed']:
        failed_labels = [r['label'] for r in qa_results if not r['pass']]
        raise SystemExit('Visual QA FAILED on: %s. Refusing to publish anything broken.' % ', '.join(failed_labels))

    # Step 5: Technical validation
    technical_validate(ep_dir, script, meta)

    # Step 6 (bank mode): store the finished episode; a scheduled run publishes it in its normal slot
    if args.bank:
        for s in stories:
            if s['slug'] == story['slug']:
                s['status'] = 'banked'
                s['episode'] = next_ep
        json.dump(stories, open(stories_path, 'w'), indent=1, ensure_ascii=False)
        bank.deposit(ep_dir, next_ep, story['slug'], meta['title'], extra_paths=['dogs/stories.json'])
        return

    # Step 6: Publish (or dry-run)
    pub_cmd = [sys.executable, 'dogs/publish.py', ep_dir, '--publish-at', 'auto']
    if args.force:
        pub_cmd.append('--force')
    if args.dry_run:
        pub_cmd.append('--dry-run')
        # publish.py ends a dry run with sys.exit('Dry run: nothing pushed.'), which exits with code 1,
        # so check its message instead of the exit code.
        print('+', ' '.join(pub_cmd), flush=True)
        r = subprocess.run(pub_cmd, cwd=REPO, capture_output=True, text=True)
        sys.stdout.write(r.stdout)
        sys.stderr.write(r.stderr)
        if 'Dry run: nothing pushed.' not in (r.stdout + r.stderr):
            raise SystemExit('Dry-run publish failed (rc=%d).' % r.returncode)
        print('DRY RUN COMPLETE: Episode %d "%s" passed all visual & technical QA (nothing pushed).' % (next_ep, meta['title']), flush=True)
        return

    run(pub_cmd)
    # Mark story done in dogs/stories.json
    for s in stories:
        if s['slug'] == story['slug']:
            s['status'] = 'done'
            s['episode'] = next_ep
            break
    json.dump(stories, open(stories_path, 'w'), indent=1, ensure_ascii=False)
    print('DONE: Episode %d "%s" published to media branch and stories.json updated.' % (next_ep, meta['title']), flush=True)


if __name__ == '__main__':
    main()
