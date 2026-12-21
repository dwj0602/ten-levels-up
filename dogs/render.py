"""Render each segment of a Biscuit episode as a vertical video (1080x1920), which is also its Short.

Usage: python dogs/render.py dogs/episodes/epNN-slug [--still sNN:t ...] [--only s01,s02] [--jobs 4]
Needs build/timeline.json and build/seg_*.wav from dogs/audio.py.
"""
import argparse
import json
import math
import os
import random
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'engine'))
import skia  # noqa: E402
from engine import P, lin, rad, text, tw, clamp, noise1, eio, mix  # noqa: E402
import puppy as PUP  # noqa: E402
import scenes as SC  # noqa: E402

VW, VH = SC.VW, SC.VH
FPS = 30
ap = argparse.ArgumentParser()
ap.add_argument('ep')
ap.add_argument('--still', nargs='*')
ap.add_argument('--only')
ap.add_argument('--jobs', type=int, default=4)
A = ap.parse_args()
EP = os.path.abspath(A.ep)
BUILD = os.path.join(EP, 'build')
S = json.load(open(os.path.join(EP, 'script.json')))
META_PATH = os.path.join(EP, 'meta.json')
M = json.load(open(META_PATH)) if os.path.exists(META_PATH) else {}
TL = json.load(open(os.path.join(BUILD, 'timeline.json')))
SEGS = {s['id']: s for s in S['segments']}
TLS = {s['id']: s for s in TL['segments']}
ORDER = [s['id'] for s in S['segments']]

PUP_SCALE = 1.0
PUP_X, PUP_Y = 40, 600          # puppy canvas top-left in the frame
FACE = (540, 1030)              # zoom centre (Biscuit's face)
LOOKS = {'camera': (0, 0), 'up': (0.1, -1.0), 'side': (1.0, 0.25), 'nose': (0, 1.0), 'down': (0, 0.9)}

PROPS = {
    'ornament': ([SC.ornament], [], []),
    'tinsel': ([], [SC.tinsel_body], [SC.tinsel_head]),
    'stick': ([SC.stick], [], []), 'leaf': ([SC.leaf], [], []), 'sock': ([SC.sock], [], []),
    'cookies': ([lambda c, t: SC.cookies(c, t)], [], []),
    'cookies_eaten': ([lambda c, t: SC.cookies(c, t, True)], [], []),
    'paper': ([SC.paper_roll], [], []),
    'wrapped': ([SC.paper_roll], [SC.wrapped_body], [SC.bow_head]),
    'bone': ([SC.bone], [], []), 'gift': ([SC.gift], [], []), 'duck': ([SC.duck], [], []),
    'shoe': ([SC.shoe], [], []), 'phone': ([SC.phone], [], []), 'cheese': ([SC.cheese], [], []),
    'leash': ([SC.leash], [], []), 'tennis_ball': ([SC.tennis_ball], [], []),
    'treat_bag': ([SC.treat_bag], [], []), 'vacuum': ([SC.vacuum], [], []),
    'laptop': ([SC.laptop], [], []), 'bubbles': ([], [], [SC.bubbles]),
    'squirrel': ([SC.squirrel], [], []), 'blanket': ([], [SC.blanket], []),
    'delivery_box': ([SC.delivery_box], [], []), 'heart_card': ([SC.heart_card], [], []),
    'coffee_mug': ([SC.coffee_mug], [], []),
}

USE_SANTA = bool(M.get('santa_hat', 'christmas' in S.get('slug', '')))


def smooth(prev, tgt, k):
    return prev + (tgt - prev) * k


class Seg:
    def __init__(self, sid):
        self.s = SEGS[sid]
        self.t = TLS[sid]
        self.idx = ORDER.index(sid)
        self.lines = self.t['lines']
        self.mouth = self.t['mouth']
        self.scene = self.s['scene']
        self.state = dict(tilt=0, ears=0, zoom=1.0, lx=0, ly=0, hy=0, sleepy=0, eye=1.0)
        rnd = random.Random(self.idx)
        self.blinks = []
        t = rnd.uniform(0.8, 2.0)
        while t < self.t['dur'] + 2:
            self.blinks.append(t)
            t += rnd.uniform(2.2, 4.4)

    def line_at(self, t):
        cur = None
        for ln in self.lines:
            if ln['start'] - 0.1 <= t:
                cur = ln
        return cur

    def speaking(self, t):
        for ln in self.lines:
            if ln['start'] <= t <= ln['start'] + ln['dur']:
                return ln
        return None

    def targets(self, t):
        ln = self.line_at(t) or self.lines[0]
        sp = self.speaking(t)
        listen = ln['who'] == 'mom'
        emo = ln.get('emotion') or ('sleepy' if ln.get('sleepy', 0) > 0.5 else 'happy')
        tilt = ln.get('tilt', 0)
        if 'tilt' not in ln:
            if emo == 'confused':
                tilt = 15 if (self.lines.index(ln) % 2) else -15
            elif emo == 'puppy_eyes':
                tilt = -8
            elif listen:
                tilt = 9 if (self.lines.index(ln) % 2) else -9
        look = LOOKS.get(ln.get('look', 'camera'), (0, 0))
        ears_val = ln.get('ears')
        if ears_val:
            ears = {'up': -13, 'down': 15}.get(ears_val, 0)
        elif emo in ('puppy_eyes', 'guilty'):
            ears = 15
        elif emo in ('excited', 'dramatic', 'zoomies'):
            ears = -13
        else:
            ears = -4 if listen else 0
        default_zoom = 1.0 + (0.06 if listen else 0)
        if emo in ('dramatic', 'puppy_eyes', 'side_eye'):
            default_zoom = max(default_zoom, 1.14)
        zoom = ln.get('zoom', default_zoom)
        hy = 0
        if ln.get('howl') and sp is ln and t - ln['start'] > ln['dur'] * 0.35:
            hy, tilt, look = -30, 0, (0, -1)
        eye = 1.16 if (ln.get('wide') or emo in ('dramatic', 'puppy_eyes')) else 1.0
        sleepy = ln.get('sleepy', 0.85 if emo == 'sleepy' else 0)
        return dict(tilt=tilt, lx=look[0], ly=look[1], ears=ears, zoom=zoom, hy=hy,
                    sleepy=sleepy, eye=eye, emotion=emo), ln, sp

    def frame_state(self, f):
        t = f / FPS
        tg, ln, sp = self.targets(t)
        st = self.state
        for k, rate in (('tilt', 0.14), ('lx', 0.25), ('ly', 0.25), ('ears', 0.16), ('zoom', 0.08), ('hy', 0.16),
                        ('sleepy', 0.06), ('eye', 0.22)):
            st[k] = smooth(st[k], tg[k], rate)
        emo = tg['emotion']
        m = self.mouth[f] if f < len(self.mouth) else 0
        if sp is None or sp['who'] != 'biscuit':
            m = 0
        if sp is not None and sp.get('howl'):
            m = max(m, 0.75 if t - sp['start'] > sp['dur'] * 0.35 else m)
        blink = 0
        for b in self.blinks:
            if b <= t <= b + 0.16:
                blink = math.sin(math.pi * (t - b) / 0.16)
        sl = st['sleepy']
        blink = max(blink, clamp(sl * 0.75 + (0.25 if sl > 0.9 and t > ln['start'] + 0.6 else 0) * sl))
        wag = (ln or {}).get('tail') == 'wag' or emo in ('excited', 'zoomies', 'happy', 'proud', 'heartwarming')
        wag_hz = 4.6 if emo == 'zoomies' else (3.4 if wag else 0.7)
        wag_amp = 26 if emo == 'zoomies' else (20 if wag else 6)
        tail = wag_amp * math.sin(2 * math.pi * wag_hz * t)
        bounce = 0
        if ((ln and ln.get('bounce')) or emo in ('excited', 'zoomies')) and sp is ln:
            bounce = -abs(math.sin(2 * math.pi * (3.2 if emo == 'zoomies' else 2.2) * t)) * (30 if emo == 'zoomies' else 22)
        talk_bob = 3.2 * math.sin(t * 9.5) * m
        micro = 2.2 * noise1(t * 0.7, self.idx)
        tilt = st['tilt'] + micro + (1.8 * math.sin(t * 5.2) if sp is not None and sp['who'] == 'biscuit' else 0)
        ear_lag = -0.5 * (tilt - st['tilt']) * 3
        # Confused gets one ear perked up, one ear flopped!
        ear_l = st['ears'] + ear_lag + 2 * math.sin(t * 1.7) + (-14 if emo == 'confused' else 0)
        ear_r = st['ears'] - ear_lag + 2 * math.sin(t * 1.9 + 1) + (12 if emo == 'confused' else 0)
        return dict(t=t, tilt=tilt, hx=1.5 * noise1(t * 0.5, 9), hy=st['hy'] + bounce + talk_bob + 4 * sl,
                    ear_l=ear_l, ear_r=ear_r,
                    blink=blink, look=(st['lx'] + 0.08 * noise1(t * 1.3, 3), st['ly']), mouth=m, tail=tail,
                    breathe=0.5 + 0.5 * math.sin(t * 2 * math.pi / (2.6 if sl < 0.5 else 4.2)),
                    brow=1.0 if (ln and (ln.get('wide') or ln.get('ears') == 'up' or emo in ('excited', 'dramatic'))) else 0,
                    eye_scale=st['eye'], zoom=st['zoom'], bounce=bounce, line=ln, speaking=sp, emotion=emo)


# ---------------- overlays ----------------
def caption(c, seg, t):
    sp = seg.speaking(t)
    if sp is None or sp['who'] == 'sfx':
        last = None
        for ln in seg.lines:
            if ln['who'] != 'sfx' and ln['start'] + ln['dur'] < t <= ln['start'] + ln['dur'] + 0.30:
                last = ln
        if last is None:
            return
        sp = last
    words = sp['text'].split()
    if not words:
        return
    lens = [len(w) + 2 for w in words]
    tot = sum(lens)
    p = clamp((t - sp['start']) / max(0.1, sp['dur']))
    acc, cur = 0, len(words) - 1
    word_p = 0.0
    for i, L in enumerate(lens):
        prev_acc = acc
        acc += L
        if acc / tot >= p:
            cur = i
            word_p = clamp((p * tot - prev_acc) / max(1, L))
            break
    mom = sp['who'] == 'mom'
    size = 56 if mom else 86
    # chunks of up to 3-4 words, capping total chars so long words stay large and well-spaced
    chunks, ch = [], []
    for i, w in enumerate(words):
        if ch and (len(ch) >= 4 or (len(ch) >= 2 and sum(len(words[k]) for k in ch) + len(ch) + len(w) > 18)):
            chunks.append(ch)
            ch = []
        ch.append(i)
        if w.endswith(('.', '?', '!', ',')) and len(ch) >= 2:
            chunks.append(ch)
            ch = []
    if ch:
        chunks.append(ch)
    chunk = next(cc for cc in chunks if cur in cc)
    ws = [words[i].upper() for i in chunk]
    y = 1525
    if mom:
        label = 'MOM'
        line_s = ' '.join(ws)
        while tw(line_s, size, 'black') > VW - 160 and size > 36:
            size -= 3
        w = tw(line_s, size, 'black')
        c.drawRoundRect(skia.Rect(540 - w / 2 - 44, y - size - 68, 540 + w / 2 + 44, y + 28), 32, 32, P('#1a1018', 0.68))
        c.drawRoundRect(skia.Rect(540 - w / 2 - 44, y - size - 68, 540 + w / 2 + 44, y + 28), 32, 32, P('#ffb3c7', 0.55, stroke=3))
        text(c, label, 540, y - size - 16, 32, 'black', '#ffb3c7')
        text(c, line_s, 540, y, size, 'black', '#ffffff')
        return
    # reserve space for the active word's bouncy pop scale so neighbouring words & outlines can never touch
    pop = 0.12 * math.sin(math.pi * min(1.0, word_p * 2.2))
    scs = [1.0 + pop if i == cur else 1.0 for i in chunk]
    raw_widths = [tw(w, size, 'black') for w in ws]
    eff_widths = [rw * sc for rw, sc in zip(raw_widths, scs)]
    gap = size * 0.46
    total = sum(eff_widths) + gap * (len(ws) - 1)
    if total > VW - 96:
        k = (VW - 96) / total
        size *= k
        raw_widths = [rw * k for rw in raw_widths]
        eff_widths = [ew * k for ew in eff_widths]
        gap *= k
        total = VW - 96
    stroke_w = max(8.0, round(15.0 * (size / 86.0), 1))
    x = 540 - total / 2
    for j, (i, w) in enumerate(zip(chunk, ws)):
        active = i == cur
        colr = '#ffd21f' if active else '#ffffff'
        sc = scs[j]
        cx_w = x + eff_widths[j] / 2
        draw_x = cx_w - raw_widths[j] / 2
        c.save()
        c.translate(cx_w, y - size * 0.35)
        c.scale(sc, sc)
        c.translate(-cx_w, -(y - size * 0.35))
        text(c, w, draw_x, y, size, 'black', colr, align='left', stroke=stroke_w, stroke_col='#18100a')
        c.restore()
        x += eff_widths[j] + gap


def title_card(c, seg, t):
    n = seg.idx + 1
    if t < 2.2:
        a = clamp(t / 0.14) * clamp((2.2 - t) / 0.28)
        y0 = 265 - 36 * (1 - eio(clamp(t / 0.32)))
        name = seg.s['name'].upper()
        size = 74
        while tw(name, size, 'black') > VW - 140 and size > 42:
            size -= 4
        w = max(tw(name, size, 'black'), tw(S['series'].upper(), 36, 'black')) + 84
        c.drawRoundRect(skia.Rect(540 - w / 2, y0 - 66, 540 + w / 2, y0 + size + 46), 34, 34, P('#1b120a', 0.68 * a))
        c.drawRoundRect(skia.Rect(540 - w / 2, y0 - 66, 540 + w / 2, y0 + size + 46), 34, 34, P('#ffd21f', 0.6 * a, stroke=4))
        text(c, S['series'].upper(), 540, y0, 36, 'black', '#ffd21f', a=a)
        text(c, name, 540, y0 + size + 6, size, 'black', '#ffffff', a=a, stroke=6, stroke_col='#140d07')
    else:
        a = clamp((t - 2.2) / 0.28)
        lab = 'PART %d OF %d' % (n, len(ORDER))
        w = tw(lab, 32, 'black') + 44
        c.drawRoundRect(skia.Rect(40, 125, 40 + w, 182), 28, 28, P('#1b120a', 0.52 * a))
        text(c, lab, 40 + w / 2, 165, 32, 'black', '#ffd21f', a=a)


GRAIN = None


def grain(c, f):
    global GRAIN
    if GRAIN is None:
        GRAIN = []
        rng = np.random.default_rng(1)
        for _ in range(6):
            a = (rng.normal(128, 36, (VH // 2, VW // 2))).clip(0, 255).astype(np.uint8)
            rgba = np.dstack([a, a, a, np.full_like(a, 12)])
            GRAIN.append(skia.Image.fromarray(np.ascontiguousarray(rgba), colorType=skia.kRGBA_8888_ColorType))
    c.save()
    c.scale(2, 2)
    p = skia.Paint()
    p.setBlendMode(skia.BlendMode.kOverlay)
    c.drawImage(GRAIN[f % len(GRAIN)], 0, 0, skia.SamplingOptions(), p)
    c.restore()


# ---------------- frame ----------------
BGS = None
PUPPY = None


def setup():
    global BGS, PUPPY
    if BGS is None:
        BGS = SC.backgrounds(christmas=USE_SANTA)
        PUPPY = PUP.Puppy()


def draw_frame(c, seg, f):
    setup()
    stt = seg.frame_state(f)
    t = stt['t']
    ln = stt['line'] or {}
    emo = stt.get('emotion') or 'happy'
    prop = ln.get('prop')
    floor_fx, body_fx, head_fx = PROPS.get(prop, ([], [], []))
    head_fx = list(head_fx)
    if ln.get('crumbs'):
        head_fx.append(SC.crumbs)
    if ln.get('snowflake') and t > ln['start'] + 0.5:
        head_fx.append(SC.snowflake_nose)
    if USE_SANTA and seg.scene == 'morning':
        head_fx.insert(0, SC.santa_hat)
    if emo in ('confused', 'dramatic', 'heartwarming', 'excited', 'proud', 'guilty', 'sleepy', 'zoomies'):
        head_fx.append(lambda cc, tt, _e=emo: SC.emotion_fx(cc, _e, tt))
    stt['body_fx'] = (lambda cc: [fn(cc, t) for fn in body_fx]) if body_fx else None
    stt['head_fx'] = (lambda cc: [fn(cc, t) for fn in head_fx]) if head_fx else None

    shake = 0
    sp = stt['speaking']
    if sp is not None and sp.get('who') == 'sfx' and sp.get('sfx') in ('crash', 'bark_yip', 'doorbell'):
        u = clamp((t - sp['start']) / 0.45)
        shake = 18 * (1 - u) * math.sin(u * 38)
    z = stt['zoom']
    dx = 6 * noise1(t * 0.4, 2) + shake
    dy = 5 * noise1(t * 0.35, 5)
    c.save()
    c.translate(FACE[0] + dx, FACE[1] + dy)
    c.scale(z, z)
    c.translate(-FACE[0], -FACE[1])
    bg_img = BGS.get(seg.scene) or BGS['living']
    c.drawImage(bg_img, 0, 0)
    if seg.scene == 'snow':
        SC.snowfall(c, t, seed=1, n=50, near=False)
    elif seg.scene in ('living', 'morning', 'kitchen', 'bedroom', 'park', 'front_door'):
        SC.sunlight_motes(c, t, seed=seg.idx + 3, n=16)
    c.save()
    c.translate(PUP_X, PUP_Y)
    c.scale(PUP_SCALE, PUP_SCALE)
    PUPPY.draw(c, stt)
    for fn in floor_fx:
        fn(c, t)
    c.restore()
    if seg.scene == 'snow':
        SC.snowfall(c, t, seed=2, n=36, near=True)
    c.restore()
    # subtle warm cinematic vignette
    c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=rad(VW / 2, VH * 0.48, VH * 0.72,
                                                     [('#000000', 0.0), ('#000000', 0.0), ('#140c06', 0.36)],
                                                     [0.0, 0.58, 1.0])))
    grain(c, f)
    title_card(c, seg, t)
    caption(c, seg, t)


def render_seg(sid):
    t0 = time.time()
    seg = Seg(sid)
    nf = seg.t['frames']
    arr = np.zeros((VH, VW, 4), np.uint8)
    surf = skia.Surface(arr, colorType=skia.kRGBA_8888_ColorType)
    c = surf.getCanvas()
    out = os.path.join(BUILD, 'short_%s.mp4' % sid)
    wav = os.path.join(BUILD, 'seg_%s.wav' % sid)
    cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '%dx%d' % (VW, VH),
           '-r', str(FPS), '-i', '-', '-i', wav, '-map', '0:v', '-map', '1:a',
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
           '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(nf):
        draw_frame(c, seg, f)
        p.stdin.write(arr.tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError('ffmpeg failed on %s' % sid)
    print('%s: %d frames in %.1fs -> %s' % (sid, nf, time.time() - t0, os.path.basename(out)), flush=True)


def render_stills(specs):
    out = os.path.join(BUILD, 'stills')
    os.makedirs(out, exist_ok=True)
    arr = np.zeros((VH, VW, 4), np.uint8)
    surf = skia.Surface(arr, colorType=skia.kRGBA_8888_ColorType)
    c = surf.getCanvas()
    for spec in specs:
        sid, ts = spec.split(':')
        seg = Seg(sid)
        f = int(float(ts) * FPS)
        for i in range(max(0, f - 25), f + 1):
            seg.frame_state(i)
        draw_frame(c, seg, f)
        import PIL.Image as I
        fn = os.path.join(out, '%s_%05.2f.jpg' % (sid, float(ts)))
        I.fromarray(arr[:, :, :3].copy()).save(fn, quality=88)
        print(fn, flush=True)


if __name__ == '__main__':
    if A.still:
        render_stills(A.still)
        sys.exit(0)
    ids = A.only.split(',') if A.only else ORDER
    from multiprocessing import Pool
    with Pool(A.jobs) as pool:
        pool.map(render_seg, ids)
    missing = [i for i in ids if not os.path.exists(os.path.join(BUILD, 'short_%s.mp4' % i))]
    sys.exit(1 if missing else 0)
