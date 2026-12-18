"""Thumbnails -> build/thumbnail.jpg (A) and build/thumbnail_b.jpg (B), both 1280x720.

A: Level 1 on the left, a bigger Level 10 on the right, the 1-3 stakes words along the bottom.
B: one full-frame Level 10 picture with the stakes words (made for Studio "Test & compare").

Usage: python engine/thumb.py EP
Uses script.json "thumb": {"left": ["scene_id", seconds], "right": ["scene_id", seconds], "word": "ASTRONAUT"}
(defaults: middle of the level 1 scene, middle of the last level scene, topic in capitals).
Needs build/timeline.json. Pick moments where the main character or prop is big and centred.

Layout rules (Dec 18, 2026, from Ten Levels Up's own numbers: 1.8% thumbnail click-through over 1.9K impressions,
Nov 19 to Dec 16, and the old bottom word was hidden under YouTube's duration badge, e.g. "FROM 50 CE[NTS]"):
- Keep every word out of the bottom-right corner (x > 1040 and y > 590), where YouTube draws the video length.
- The Level 10 side gets 60% of the width: the payoff is what makes people click.
- Words stay 1 to 3, big, white with a thick dark outline.
Test without an episode: THUMB_TEST="left.png,right.png,WORD,outdir" python3 engine/thumb.py -
"""
import os
import subprocess
import sys

import skia

TEST = os.environ.get('THUMB_TEST')
if TEST:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import engine as E  # noqa: E402
    _l, _r, word, BUILD = TEST.split(',')
    files = [_l, _r]
else:
    from common import ENGINE, episode, timeline
    EP, BUILD, S = episode(sys.argv[1])
    T = timeline(BUILD)
    import engine as E  # noqa: E402
    levels = [s for s in T['scenes'] if 1 <= s['level'] <= 10]
    spec = S.get('thumb', {})
    left = spec.get('left') or [levels[0]['id'], (levels[0]['end'] - levels[0]['start']) * 0.55]
    right = spec.get('right') or [levels[-1]['id'], (levels[-1]['end'] - levels[-1]['start']) * 0.55]
    word = spec.get('word') or S.get('topic', '').upper()
    files = []
    for sid, t in (left, right):
        out = subprocess.run([sys.executable, os.path.join(ENGINE, 'render.py'), EP, '--still', '%s:%s' % (sid, t),
                              '--clean'], check=True, capture_output=True, text=True).stdout.strip().splitlines()[-1]
        files.append(out)

TW, TH = 1280, 720
SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
SPLIT = TW * 0.40          # Level 1 gets the left 40%, Level 10 the right 60%
BADGE_X, BADGE_Y = 1040, 590   # keep words out of the bottom-right corner (duration badge)


def load(path):
    return skia.Image.MakeFromEncoded(skia.Data.MakeFromFileName(path))


def cover(c, img, dst, focus_x=0.5):
    """Draw img into dst rect, cropped to fill it (no stretching)."""
    iw, ih = img.width(), img.height()
    dw, dh = dst.width(), dst.height()
    sc = max(dw / iw, dh / ih)
    sw, sh = dw / sc, dh / sc
    sx = min(max(iw * focus_x - sw / 2, 0), iw - sw)
    sy = (ih - sh) / 2
    c.drawImageRect(img, skia.Rect(sx, sy, sx + sw, sy + sh), dst, SAMP)


def label(c, s, x, y, size, fg, bg):
    w = E.tw(s, size, 'anton')
    E.rrect(c, x - w / 2 - 22, y - size * 0.95, x + w / 2 + 22, y + size * 0.22, 14, E.P(bg, 0.92))
    E.text(c, s, x, y, size, 'anton', fg)


def stakes(c, word, cx, base, max_w, size=132):
    while E.tw(word, size, 'anton') > max_w and size > 60:
        size -= 6
    E.text(c, word, cx, base, size, 'anton', '#ffffff', stroke=14, stroke_col='#05070d')
    w = E.tw(word, size, 'anton')
    return cx - w / 2, base - size * 0.95, cx + w / 2, base


def shade(c):
    c.drawRect(skia.Rect(0, 0, TW, 200), E.P(shader=E.lin(0, 0, 0, 200, [('#000000', 0.7), ('#000000', 0.0)])))
    c.drawRect(skia.Rect(0, TH - 300, TW, TH), E.P(shader=E.lin(0, TH - 300, 0, TH, [('#000000', 0.0), ('#000000', 0.85)])))


def save(surf, name):
    out = os.path.join(BUILD, name)
    surf.makeImageSnapshot().save(out, skia.kJPEG, 90)
    print(out, '%.0f KB' % (os.path.getsize(out) / 1e3))
    return out


L, R = load(files[0]), load(files[1])
boxes = []

# ---- A: Level 1 | Level 10 ----
surf = skia.Surface(TW, TH)
c = surf.getCanvas()
c.clear(skia.ColorBLACK)
c.save()
p = skia.Path()
p.addPoly([(0, 0), (SPLIT + 40, 0), (SPLIT - 40, TH), (0, TH)], True)
c.clipPath(p, doAntiAlias=True)
cover(c, L, skia.Rect(0, 0, SPLIT + 40, TH))
c.restore()
c.save()
p = skia.Path()
p.addPoly([(SPLIT + 40, 0), (TW, 0), (TW, TH), (SPLIT - 40, TH)], True)
c.clipPath(p, doAntiAlias=True)
cover(c, R, skia.Rect(SPLIT - 40, 0, TW, TH))
c.restore()
shade(c)
bar = skia.Path()
bar.addPoly([(SPLIT + 32, 0), (SPLIT + 48, 0), (SPLIT - 32, TH), (SPLIT - 48, TH)], True)
c.drawPath(bar, E.P(E.YEL))
label(c, 'LEVEL 1', SPLIT / 2, 112, 76, '#ffffff', '#0b1020')
label(c, 'LEVEL 10', SPLIT + (TW - SPLIT) / 2, 112, 92, '#14254f', E.YEL)
# stakes words: low, but ending left of the badge corner (x < 1000)
boxes.append(('A', stakes(c, word, BADGE_X / 2, TH - 56, BADGE_X - 80)))
a_path = save(surf, 'thumbnail.jpg')

# ---- B: one full-frame Level 10 ----
surf = skia.Surface(TW, TH)
c = surf.getCanvas()
c.clear(skia.ColorBLACK)
cover(c, R, skia.Rect(0, 0, TW, TH))
shade(c)
label(c, 'LEVEL 10', 40 + E.tw('LEVEL 10', 92, 'anton') / 2 + 22, 122, 92, '#14254f', E.YEL)
boxes.append(('B', stakes(c, word, BADGE_X / 2, TH - 56, BADGE_X - 80)))
save(surf, 'thumbnail_b.jpg')

for name, (x0, y0, x1, y1) in boxes:
    if x1 > BADGE_X and y1 > BADGE_Y:
        sys.exit('thumbnail %s: words overlap the duration badge corner' % name)
