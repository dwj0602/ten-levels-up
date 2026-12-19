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
}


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
            t += rnd.uniform(2.2, 4.6)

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
        tilt = ln.get('tilt', 0)
        if listen and 'tilt' not in ln:
            tilt = 9 if (self.lines.index(ln) % 2) else -9
        look = LOOKS[ln.get('look', 'camera')]
        ears = {'up': -12, 'down': 14}.get(ln.get('ears'), -4 if listen else 0)
        zoom = ln.get('zoom', 1.0 + (0.06 if listen else 0))
        hy = 0
        if ln.get('howl') and sp is ln and t - ln['start'] > ln['dur'] * 0.35:
            hy, tilt, look = -30, 0, (0, -1)
        return dict(tilt=tilt, lx=look[0], ly=look[1], ears=ears, zoom=zoom, hy=hy,
                    sleepy=ln.get('sleepy', 0), eye=1.14 if ln.get('wide') else 1.0), ln, sp

    def frame_state(self, f):
        t = f / FPS
        tg, ln, sp = self.targets(t)
        st = self.state
        for k, rate in (('tilt', 0.12), ('lx', 0.25), ('ly', 0.25), ('ears', 0.15), ('zoom', 0.06), ('hy', 0.15),
                        ('sleepy', 0.05), ('eye', 0.2)):
            st[k] = smooth(st[k], tg[k], rate)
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
        wag = (ln or {}).get('tail') == 'wag'
        tail = 20 * math.sin(2 * math.pi * 3.2 * t) if wag else 5 * math.sin(2 * math.pi * 0.6 * t)
        bounce = 0
        if ln and ln.get('bounce') and sp is ln:
            bounce = -abs(math.sin(2 * math.pi * 2.2 * t)) * 24
        talk_bob = 3 * math.sin(t * 9) * m
        micro = 2.2 * noise1(t * 0.7, self.idx)
        tilt = st['tilt'] + micro + (1.5 * math.sin(t * 5) if sp is not None and sp['who'] == 'biscuit' else 0)
        ear_lag = -0.5 * (tilt - st['tilt']) * 3
        return dict(t=t, tilt=tilt, hx=1.5 * noise1(t * 0.5, 9), hy=st['hy'] + bounce + talk_bob + 4 * sl,
                    ear_l=st['ears'] + ear_lag + 2 * math.sin(t * 1.7), ear_r=st['ears'] - ear_lag + 2 * math.sin(t * 1.9 + 1),
                    blink=blink, look=(st['lx'] + 0.08 * noise1(t * 1.3, 3), st['ly']), mouth=m, tail=tail,
                    breathe=0.5 + 0.5 * math.sin(t * 2 * math.pi / (2.6 if sl < 0.5 else 4.2)),
                    brow=1.0 if (ln and (ln.get('wide') or ln.get('ears') == 'up')) else 0,
                    eye_scale=st['eye'], zoom=st['zoom'], bounce=bounce, line=ln, speaking=sp)


# ---------------- overlays ----------------
def caption(c, seg, t):
    sp = seg.speaking(t)
    if sp is None or sp['who'] == 'sfx':
        # keep the last line up briefly after it ends, so it can be read
        last = None
        for ln in seg.lines:
            if ln['who'] != 'sfx' and ln['start'] + ln['dur'] < t <= ln['start'] + ln['dur'] + 0.35:
                last = ln
        if last is None:
            return
        sp = last
    words = sp['text'].split()
    lens = [len(w) + 2 for w in words]
    tot = sum(lens)
    p = clamp((t - sp['start']) / max(0.1, sp['dur']))
    acc, cur = 0, len(words) - 1
    for i, L in enumerate(lens):
        acc += L
        if acc / tot >= p:
            cur = i
            break
    mom = sp['who'] == 'mom'
    size = 58 if mom else 84
    # chunks of up to 4 words, showing the chunk with the current word
    chunks, ch = [], []
    for i, w in enumerate(words):
        ch.append(i)
        if len(ch) == 4 or w.endswith(('.', '?', '!', ',')) and len(ch) >= 2:
            chunks.append(ch)
            ch = []
    if ch:
        chunks.append(ch)
    chunk = next(cc for cc in chunks if cur in cc)
    ws = [words[i].upper() for i in chunk]
    y = 1560
    if mom:
        label = 'MOM'
        line_s = ' '.join(ws)
        w = tw(line_s, size, 'black')
        c.drawRoundRect(skia.Rect(540 - w / 2 - 40, y - size - 70, 540 + w / 2 + 40, y + 28), 30, 30, P('#000000', 0.55))
        text(c, label, 540, y - size - 14, 34, 'black', '#ffb3c7')
        text(c, line_s, 540, y, size, 'black', '#ffffff')
        return
    gap = size * 0.28
    widths = [tw(w, size, 'black') for w in ws]
    total = sum(widths) + gap * (len(ws) - 1)
    if total > VW - 80:   # shrink long chunks
        k = (VW - 80) / total
        size *= k
        widths = [w * k for w in widths]
        gap *= k
        total = VW - 80
    x = 540 - total / 2
    pop = 1.0
    for j, (i, w) in enumerate(zip(chunk, ws)):
        active = i == cur
        colr = '#ffd21f' if active else '#ffffff'
        text(c, w, x, y, size, 'black', colr, align='left', stroke=14, stroke_col='#111111')
        x += widths[j] + gap


def title_card(c, seg, t):
    n = seg.idx + 1
    if t < 2.6:
        a = clamp(t / 0.15) * clamp((2.6 - t) / 0.3)
        y0 = 300 - 40 * (1 - eio(clamp(t / 0.35)))
        name = seg.s['name'].upper()
        size = 78
        while tw(name, size, 'black') > VW - 140 and size > 44:
            size -= 4
        w = max(tw(name, size, 'black'), tw(S['series'].upper(), 38, 'black')) + 80
        c.drawRoundRect(skia.Rect(540 - w / 2, y0 - 70, 540 + w / 2, y0 + size + 50), 34, 34, P('#000000', 0.55 * a))
        text(c, S['series'].upper(), 540, y0, 38, 'black', '#ffd21f', a=a)
        text(c, name, 540, y0 + size + 6, size, 'black', '#ffffff', a=a, stroke=6, stroke_col='#000000')
    else:
        a = clamp((t - 2.6) / 0.3)
        lab = 'PART %d OF %d' % (n, len(ORDER))
        w = tw(lab, 34, 'black') + 44
        c.drawRoundRect(skia.Rect(40, 130, 40 + w, 190), 30, 30, P('#000000', 0.45 * a))
        text(c, lab, 40 + w / 2, 172, 34, 'black', '#ffffff', a=a)


GRAIN = None


def grain(c, f):
    global GRAIN
    if GRAIN is None:
        GRAIN = []
        rng = np.random.default_rng(1)
        for k in range(6):
            a = (rng.normal(128, 40, (VH // 2, VW // 2))).clip(0, 255).astype(np.uint8)
            rgba = np.dstack([a, a, a, np.full_like(a, 14)])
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
        BGS = SC.backgrounds()
        PUPPY = PUP.Puppy()


def draw_frame(c, seg, f):
    setup()
    stt = seg.frame_state(f)
    t = stt['t']
    ln = stt['line'] or {}
    prop = ln.get('prop')
    floor_fx, body_fx, head_fx = PROPS.get(prop, ([], [], []))
    head_fx = list(head_fx)
    if ln.get('crumbs'):
        head_fx.append(SC.crumbs)
    if ln.get('snowflake') and t > ln['start'] + 0.5:
        head_fx.append(SC.snowflake_nose)
    if seg.scene == 'morning':
        head_fx.insert(0, SC.santa_hat)
    stt['body_fx'] = (lambda cc: [fn(cc, t) for fn in body_fx]) if body_fx else None
    stt['head_fx'] = (lambda cc: [fn(cc, t) for fn in head_fx]) if head_fx else None
    # camera: zoom on the face + handheld drift (+ shake on a crash)
    shake = 0
    sp = stt['speaking']
    if sp is not None and sp['who'] == 'sfx' and sp.get('sfx') == 'crash':
        shake = 14 * math.exp(-(t - sp['start']) * 3)
    z = stt['zoom']
    hx = 5 * noise1(t * 0.35, 1) + shake * math.sin(t * 60)
    hy = 6 * noise1(t * 0.3, 2) + shake * math.cos(t * 53)
    rot = 0.35 * noise1(t * 0.25, 3)
    c.clear(skia.ColorBLACK)
    c.save()
    c.translate(FACE[0] + hx, FACE[1] + hy)
    c.rotate(rot)
    c.scale(z, z)
    c.translate(-FACE[0], -FACE[1])
    # background moves less than Biscuit (parallax), so the zoom feels like a real lens
    c.save()
    bz = 1 + (z - 1) * 0.35
    c.translate(FACE[0], FACE[1])
    c.scale(bz / z, bz / z)
    c.translate(-FACE[0], -FACE[1])
    c.translate(FACE[0], FACE[1])
    c.scale(1.1, 1.1)
    c.translate(-FACE[0], -FACE[1])
    c.drawImage(BGS[seg.scene], 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear))
    c.restore()
    if seg.scene == 'snow':
        c.save()
        p = skia.Paint()
        SC.snowfall(c, t, seed=1, n=70, near=False)
        c.restore()
    c.save()
    c.translate(PUP_X, PUP_Y)
    c.scale(PUP_SCALE, PUP_SCALE)
    PUPPY.draw(c, stt)
    for fn in floor_fx:
        fn(c, t)
    c.restore()
    if seg.scene == 'snow':
        SC.snowfall(c, t, seed=5, n=40, near=True)
    c.restore()
    # flash on crash
    if shake > 6:
        c.drawRect(skia.Rect(0, 0, VW, VH), P('#ffffff', 0.25 * (shake / 14)))
    # phone-camera look: warm grade, vignette, grain
    if seg.scene == 'night':
        c.drawRect(skia.Rect(0, 0, VW, VH), P('#1a1440', 0.18))
    c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=rad(VW / 2, VH * 0.52, VH * 0.75,
                                                    [('#000000', 0), ('#000000', 0), ('#000000', 0.42)], [0, 0.55, 1])))
    grain(c, f)
    title_card(c, seg, t)
    caption(c, seg, t)


def surface():
    arr = np.zeros((VH, VW, 4), np.uint8)
    s = skia.Surface(arr, colorType=skia.kRGBA_8888_ColorType)
    return arr, s, s.getCanvas()


def still(sid, t):
    import PIL.Image as I
    seg = Seg(sid)
    arr, s, c = surface()
    f = int(t * FPS)
    for k in range(0, f + 1):   # advance smoothing state
        seg.frame_state(k) if k < f else None
    draw_frame(c, seg, f)
    os.makedirs(os.path.join(BUILD, 'stills'), exist_ok=True)
    fn = os.path.join(BUILD, 'stills', '%s_%05.2f.jpg' % (sid, t))
    I.fromarray(arr[:, :, :3].copy()).save(fn, quality=88)
    return fn


def render(sid):
    seg = Seg(sid)
    arr, s, c = surface()
    n = seg.t['frames']
    out = os.path.join(BUILD, 'short_%s.mp4' % sid)
    tmp = out + '.tmp.mp4'
    wav = os.path.join(BUILD, 'seg_%s.wav' % sid)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '%dx%d' % (VW, VH),
           '-r', str(FPS), '-i', '-', '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast',
           '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart',
           '-threads', '1', tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0 = time.time()
    for f in range(n):
        draw_frame(c, seg, f)
        p.stdin.write(arr.tobytes())
    p.stdin.close()
    rc = p.wait()
    if rc == 0:
        os.replace(tmp, out)
    print('%s: %d frames in %.0fs rc=%d' % (sid, n, time.time() - t0, rc), flush=True)
    return rc


if __name__ == '__main__':
    if A.still:
        for spec in A.still:
            sid, tt = spec.split(':')
            print(still(sid, float(tt)))
        sys.exit(0)
    ids = A.only.split(',') if A.only else ORDER
    from multiprocessing import Pool
    with Pool(A.jobs) as pool:
        rcs = pool.map(render, ids)
    sys.exit(0 if all(r == 0 for r in rcs) else 1)
