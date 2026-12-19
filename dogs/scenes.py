"""Rooms (blurred like a phone's portrait mode) and props for Biscuit episodes."""
import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
import skia  # noqa: E402
from engine import P, lin, rad, mix, clamp  # noqa: E402

VW, VH = 1080, 1920


def _surf(fn, blur=0):
    s = skia.Surface(VW, VH)
    c = s.getCanvas()
    c.clear(skia.ColorWHITE)
    fn(c)
    img = s.makeImageSnapshot()
    if not blur:
        return img
    s2 = skia.Surface(VW, VH)
    c2 = s2.getCanvas()
    p = skia.Paint()
    p.setImageFilter(skia.ImageFilters.Blur(blur, blur, skia.TileMode.kClamp))
    c2.drawImage(img, 0, 0, skia.SamplingOptions(), p)
    return s2.makeImageSnapshot()


def floor(c, y0, top='#9a6a42', bot='#5e3a20'):
    c.drawRect(skia.Rect(0, y0, VW, VH), P(shader=lin(0, y0, 0, VH, [top, bot])))
    for k in range(-8, 16):   # planks in perspective
        x0 = VW / 2 + k * 60
        x1 = VW / 2 + k * 260
        c.drawLine(x0, y0, x1, VH, P('#3e2412', 0.35, stroke=3))
    for k in range(6):
        y = y0 + (VH - y0) * (k / 6) ** 1.6
        c.drawLine(0, y, VW, y, P('#3e2412', 0.12, stroke=2))
    c.drawRect(skia.Rect(0, y0, VW, y0 + 140), P(shader=lin(0, y0, 0, y0 + 140, [('#000000', 0.25), ('#000000', 0)])))


def tree(c, x, base, h, lights=1.0, seed=2, night=False):
    c.drawRect(skia.Rect(x - 26, base - 60, x + 26, base + 20), P('#4a2c16'))
    c.drawRect(skia.Rect(x - 70, base - 10, x + 70, base + 60), P('#7a1622'))   # tree skirt / pot
    for i in range(5):
        y1 = base - 40 - i * h / 5.6
        w = h * 0.46 * (1 - i / 6.2)
        p = skia.Path()
        p.moveTo(x, y1 - h / 3.2)
        p.lineTo(x + w, y1)
        p.quadTo(x, y1 + 40, x - w, y1)
        p.close()
        c.drawPath(p, P(shader=lin(x - w, 0, x + w, 0, ['#0f3d25', '#1f6b3c', '#0c2f1c'])))
    rnd = random.Random(seed)
    cols = ['#ffd36b', '#ff6b6b', '#7fd0ff', '#ffffff', '#ffb347']
    for _ in range(int(70 * lights)):
        yy = rnd.uniform(base - h * 1.05, base - 50)
        frac = (base - 40 - yy) / (h * 1.0)
        w = h * 0.44 * max(0.05, 1 - frac * 0.95)
        xx = x + rnd.uniform(-w, w) * 0.9
        cc = rnd.choice(cols)
        r = rnd.uniform(5, 9)
        c.drawCircle(xx, yy, r * (5 if night else 3.2), P(cc, 0.28 if night else 0.18, blur=r * 2))
        c.drawCircle(xx, yy, r, P(cc, 0.95))
    for _ in range(14):   # ornaments
        yy = rnd.uniform(base - h * 0.9, base - 80)
        frac = (base - 40 - yy) / h
        w = h * 0.42 * max(0.05, 1 - frac)
        xx = x + rnd.uniform(-w, w) * 0.8
        cc = rnd.choice(['#d4202f', '#e8b02a', '#c0c8d8'])
        c.drawCircle(xx, yy, 16, P(shader=rad(xx - 5, yy - 5, 20, ['#ffffff', cc, mix(cc, '#000000', 0.5)], [0, 0.35, 1])))
    # star
    sy = base - h * 1.12
    p = skia.Path()
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        r = 42 if k % 2 == 0 else 18
        (p.moveTo if k == 0 else p.lineTo)(x + math.cos(a) * r, sy + math.sin(a) * r)
    p.close()
    c.drawCircle(x, sy, 90, P('#ffe08a', 0.35, blur=40))
    c.drawPath(p, P('#ffd84a'))


def window(c, x0, y0, x1, y1, sky=('#cfe6ff', '#eef6ff'), snow=False, night=False):
    c.drawRect(skia.Rect(x0 - 24, y0 - 24, x1 + 24, y1 + 24), P('#f4efe6'))
    c.drawRect(skia.Rect(x0, y0, x1, y1), P(shader=lin(0, y0, 0, y1, list(sky))))
    if night:
        rnd = random.Random(9)
        for _ in range(30):
            c.drawCircle(rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(1, 3), P('#ffffff', 0.7))
    if snow:
        c.drawRect(skia.Rect(x0, y1 - 80, x1, y1), P('#ffffff', 0.9))
    c.drawRect(skia.Rect((x0 + x1) / 2 - 8, y0, (x0 + x1) / 2 + 8, y1), P('#f4efe6'))
    c.drawRect(skia.Rect(x0, (y0 + y1) / 2 - 8, x1, (y0 + y1) / 2 + 8), P('#f4efe6'))


def sofa(c, x0, y0, x1, y1, colr='#5f7f8f'):
    c.drawRoundRect(skia.Rect(x0, y0, x1, y1), 50, 50, P(shader=lin(0, y0, 0, y1, [mix(colr, '#ffffff', 0.15), mix(colr, '#000000', 0.25)])))
    c.drawRoundRect(skia.Rect(x0 + 30, y0 + (y1 - y0) * 0.45, x1 - 30, y1), 40, 40, P(mix(colr, '#ffffff', 0.08)))
    c.drawRoundRect(skia.Rect(x0 + 80, y0 + 60, x0 + 260, y0 + 230), 40, 40, P('#c94b4b'))   # cushion


def living(c, mode='day'):
    wall = {'day': ('#efe0c8', '#d9c2a0'), 'night': ('#3a3550', '#26223a'), 'morning': ('#f6e6cc', '#e8cda6')}[mode]
    c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=lin(0, 0, 0, 1300, list(wall))))
    window(c, 660, 260, 1020, 860, sky=('#1c2448', '#2c3a6a') if mode == 'night' else ('#cfe6ff', '#f4fbff'),
           snow=(mode == 'morning'), night=(mode == 'night'))
    if mode != 'night':
        c.drawRect(skia.Rect(560, 200, 1080, 1400), P('#ffffff', 0.18, blur=60))   # window light
    sofa(c, 520, 860, 1180, 1280, '#56707e' if mode != 'night' else '#2e3a46')
    tree(c, 230, 1290, 900, night=(mode == 'night'))
    if mode == 'morning':
        rnd = random.Random(4)
        for k in range(5):   # presents under the tree
            x = 80 + k * 70 + rnd.uniform(-10, 10)
            w, h = rnd.uniform(80, 120), rnd.uniform(60, 100)
            cc = rnd.choice(['#d4202f', '#2f7bd4', '#2fa35a', '#e8b02a'])
            c.drawRect(skia.Rect(x, 1320 - h, x + w, 1320), P(cc))
            c.drawRect(skia.Rect(x + w / 2 - 6, 1320 - h, x + w / 2 + 6, 1320), P('#ffffff', 0.9))
    floor(c, 1280, *(('#6a4a36', '#3a2618') if mode == 'night' else ('#a87448', '#6a4226')))
    c.drawRect(skia.Rect(0, 1260, VW, 1290), P('#f4efe6' if mode != 'night' else '#4a4560'))   # baseboard
    if mode == 'night':
        c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=rad(230, 900, 900, [('#ffb04a', 0.25), ('#000000', 0.0)])))


def kitchen(c):
    c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=lin(0, 0, 0, 1300, ['#f2ece2', '#e0d6c6'])))
    for y in range(240, 640, 60):   # tile splash
        for x in range(0, VW, 90):
            c.drawRect(skia.Rect(x + 2, y + 2, x + 88, y + 58), P('#ffffff', 0.55))
    c.drawRect(skia.Rect(0, 40, VW, 240), P('#7d9b8e'))   # upper cabinets
    for x in range(0, VW, 270):
        c.drawRect(skia.Rect(x + 12, 52, x + 258, 228), P('#8fae9f'))
    c.drawRect(skia.Rect(0, 640, VW, 690), P('#d9d2c4'))   # counter top
    c.drawRect(skia.Rect(0, 690, VW, 1280), P('#7d9b8e'))
    for x in range(0, VW, 270):
        c.drawRect(skia.Rect(x + 14, 710, x + 256, 1250), P('#8fae9f'))
        c.drawRoundRect(skia.Rect(x + 120, 760, x + 150, 768), 4, 4, P('#d8c690'))
    window(c, 380, 280, 700, 600)
    c.drawCircle(220, 590, 40, P('#d4202f'))   # mug
    floor(c, 1280, '#c9b79c', '#9b8668')
    for x in range(0, VW, 120):   # floor tiles
        c.drawLine(x, 1280, x * 2.2 - 650, VH, P('#7a6a52', 0.35, stroke=3))


def snowyard(c):
    c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=lin(0, 0, 0, 1200, ['#b9c7d6', '#e4ecf3'])))
    for k in range(5):   # bare trees far away
        x = 80 + k * 230
        c.drawLine(x, 1150, x, 500, P('#6b6f7a', 0.6, stroke=18))
        for j in range(4):
            y = 600 + j * 120
            c.drawLine(x, y, x + (60 if j % 2 else -60), y - 90, P('#6b6f7a', 0.5, stroke=8))
    c.drawRect(skia.Rect(0, 1000, VW, 1200), P('#8a6a4e'))   # fence
    for x in range(0, VW, 70):
        c.drawRect(skia.Rect(x, 960, x + 56, 1200), P('#9b7a5c'))
        c.drawRect(skia.Rect(x, 950, x + 56, 975), P('#ffffff', 0.95))
    c.drawRect(skia.Rect(0, 1180, VW, VH), P(shader=lin(0, 1180, 0, VH, ['#f4f8fc', '#dfe8f1'])))
    rnd = random.Random(3)
    for _ in range(40):
        x, y = rnd.uniform(0, VW), rnd.uniform(1200, VH)
        c.drawOval(skia.Rect(x - 120, y - 14, x + 120, y + 14), P('#c8d6e6', 0.35, blur=10))


BG_BLUR = 13


def backgrounds():
    return {
        'living': _surf(lambda c: living(c, 'day'), BG_BLUR),
        'night': _surf(lambda c: living(c, 'night'), BG_BLUR),
        'morning': _surf(lambda c: living(c, 'morning'), BG_BLUR),
        'kitchen': _surf(kitchen, BG_BLUR),
        'snow': _surf(snowyard, BG_BLUR),
    }


def snowfall(c, t, seed=1, n=90, near=True):
    rnd = random.Random(seed)
    for _ in range(n):
        x0, y0 = rnd.uniform(0, VW), rnd.uniform(0, VH)
        sp = rnd.uniform(50, 140) * (1.6 if near else 1)
        r = rnd.uniform(3, 9) * (1.5 if near else 0.7)
        y = (y0 + sp * t) % (VH + 40) - 20
        x = x0 + 30 * math.sin(t * 0.8 + x0)
        c.drawCircle(x, y, r, P('#ffffff', 0.85 if near else 0.55, blur=r * (0.6 if near else 0.3)))


# ---------------- props (puppy canvas coordinates; Biscuit's paws are near y 1190) ----------------
def _shadow(c, x, y, rx, ry=14):
    c.drawOval(skia.Rect(x - rx, y - ry, x + rx, y + ry), P('#1a0e06', 0.45, blur=8))


def ornament(c, t):
    x, y = 300, 1150
    _shadow(c, x, y + 52, 50)
    c.drawCircle(x, y, 52, P(shader=rad(x - 18, y - 20, 70, ['#ffffff', '#e2283a', '#7a0c16'], [0, 0.3, 1])))
    c.drawRect(skia.Rect(x - 14, y - 66, x + 14, y - 48), P(shader=lin(x - 14, 0, x + 14, 0, ['#c9a24a', '#fff2b0', '#a07a20'])))
    c.drawOval(skia.Rect(x - 30, y - 34, x - 8, y - 18), P('#ffffff', 0.8, blur=3))


def tinsel_body(c, t):
    rnd = random.Random(11)
    for k in range(3):
        p = skia.Path()
        y = 760 + k * 120
        p.moveTo(300, y)
        for i in range(1, 9):
            p.lineTo(300 + i * 52, y + 30 * math.sin(i * 1.3 + k) + 20 * k)
        c.drawPath(p, P('#c7ccd6', 0.9, stroke=10))
        for i in range(60):
            xx = 300 + rnd.uniform(0, 420)
            yy = y + rnd.uniform(-20, 40)
            c.drawLine(xx, yy, xx + rnd.uniform(-10, 10), yy + rnd.uniform(8, 22), P(rnd.choice(['#ffffff', '#aeb6c6', '#e8eef8']), 0.9, stroke=2.2))


def tinsel_head(c, t):
    rnd = random.Random(12)
    p = skia.Path()
    p.moveTo(300, 300)
    p.cubicTo(400, 220, 600, 240, 720, 330)
    c.drawPath(p, P('#c7ccd6', 0.95, stroke=12))
    for i in range(90):
        u = rnd.random()
        xx = 300 + 420 * u
        yy = 300 - 70 * math.sin(math.pi * u) + rnd.uniform(-10, 12)
        sw = 3 * math.sin(t * 3 + i)
        c.drawLine(xx, yy, xx + rnd.uniform(-6, 6) + sw, yy + rnd.uniform(14, 34), P(rnd.choice(['#ffffff', '#aeb6c6', '#f2f6ff']), 0.95, stroke=2.4))
    for i in range(25):
        xx, yy = 300 + rnd.uniform(0, 420), 300 - rnd.uniform(0, 60)
        c.drawCircle(xx, yy, 2.5, P('#ffffff', 0.9))


def stick(c, t):
    _shadow(c, 520, 1238, 230)
    p = skia.Path()
    p.moveTo(290, 1236)
    p.quadTo(520, 1210, 760, 1232)
    c.drawPath(p, P('#5a3a1c', stroke=26))
    c.drawPath(p, P('#8a6034', 0.8, stroke=10))
    c.drawLine(640, 1222, 700, 1180, P('#5a3a1c', stroke=12))
    c.drawLine(420, 1226, 380, 1196, P('#5a3a1c', stroke=10))


def leaf(c, t):
    x, y = 500, 1236
    _shadow(c, x, y + 6, 90)
    p = skia.Path()
    p.moveTo(x - 90, y)
    p.quadTo(x, y - 70, x + 90, y)
    p.quadTo(x, y + 50, x - 90, y)
    p.close()
    c.drawPath(p, P(shader=lin(x - 90, y, x + 90, y, ['#c4571d', '#e89a3a', '#b5431a'])))
    c.drawLine(x - 90, y, x + 85, y - 6, P('#8a3a12', stroke=3))
    for k in (-50, -15, 20, 55):
        c.drawLine(x + k, y - 3, x + k + 25, y - 30, P('#8a3a12', 0.7, stroke=2))
        c.drawLine(x + k, y - 3, x + k + 25, y + 22, P('#8a3a12', 0.7, stroke=2))


def sock(c, t):
    x, y = 500, 1232
    _shadow(c, x, y + 10, 150)
    p = skia.Path()
    p.moveTo(x - 150, y - 34)
    p.lineTo(x + 60, y - 34)
    p.quadTo(x + 150, y - 34, x + 150, y + 4)
    p.quadTo(x + 150, y + 34, x + 80, y + 34)
    p.lineTo(x - 150, y + 34)
    p.close()
    c.drawPath(p, P('#8d97a6'))
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    for k in range(-150, 150, 44):
        c.drawRect(skia.Rect(x + k, y - 40, x + k + 18, y + 40), P('#c63d4a', 0.9))
    c.drawRect(skia.Rect(x - 160, y - 40, x + 200, y - 22), P('#ffffff', 0.15))
    c.restore()
    c.drawRect(skia.Rect(x - 160, y - 34, x - 120, y + 34), P('#6a7482'))


def cookies(c, t, eaten=False):
    # a plate of sugar cookies on the floor, in front of Biscuit
    x, y = 300, 1222
    _shadow(c, x, y + 12, 130, 22)
    c.drawOval(skia.Rect(x - 125, y - 34, x + 125, y + 30), P('#ffffff'))
    c.drawOval(skia.Rect(x - 95, y - 24, x + 95, y + 18), P('#e9edf2'))
    pos = [(-50, -4), (0, -8), (50, -4), (-24, -18), (26, -18)]
    for i, (dx, dy) in enumerate(pos[:1] if eaten else pos):
        cx, cy = x + dx, y + dy
        c.drawOval(skia.Rect(cx - 32, cy - 15, cx + 32, cy + 12), P(shader=rad(cx - 6, cy - 6, 38, ['#f6d79a', '#d9a35a'])))
        if eaten:
            c.drawCircle(cx + 24, cy - 6, 15, P('#e9edf2'))   # bite
        for k in range(5):
            c.drawCircle(cx - 18 + k * 9, cy - 3 + (k % 2) * 5, 2.6, P(['#e2283a', '#2fa35a', '#ffffff'][k % 3]))
    if eaten:
        rnd = random.Random(2)
        for _ in range(30):
            c.drawCircle(x + rnd.uniform(-100, 100), y + rnd.uniform(-14, 14), rnd.uniform(1.5, 4), P('#d9a35a'))


def crumbs(c, t):
    rnd = random.Random(5)
    for _ in range(16):
        x, y, r = 500 + rnd.uniform(-75, 75), 615 + rnd.uniform(-12, 30), rnd.uniform(4, 8)
        c.drawCircle(x + 1, y + 2, r, P('#5a3216', 0.5, blur=1.5))
        c.drawCircle(x, y, r, P(rnd.choice(['#f6d79a', '#e2283a', '#2fa35a', '#fff4d6'])))


def paper_roll(c, t):
    x, y = 780, 1180
    _shadow(c, x, y + 46, 150)
    c.save()
    c.translate(x, y)
    c.rotate(-12)
    c.drawRoundRect(skia.Rect(-170, -40, 170, 40), 40, 40, P('#d4202f'))
    for k in range(-150, 170, 46):
        c.drawCircle(k, -10 + (k // 46 % 2) * 20, 7, P('#ffffff', 0.95))
    c.drawOval(skia.Rect(150, -40, 190, 40), P('#a8121f'))
    c.drawOval(skia.Rect(160, -14, 180, 14), P('#e8d9b8'))
    c.restore()


def wrapped_body(c, t):
    p = skia.Path()
    p.moveTo(330, 760)
    p.quadTo(500, 720, 670, 760)
    p.lineTo(760, 1210)
    p.lineTo(240, 1210)
    p.close()
    c.drawPath(p, P('#000000', 0.25, blur=12))
    c.drawPath(p, P(shader=lin(240, 0, 760, 0, ['#a8121f', '#e2283a', '#b0141f'])))
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    rnd = random.Random(8)
    for _ in range(60):
        x, y = rnd.uniform(240, 760), rnd.uniform(740, 1210)
        c.drawCircle(x, y, 8, P('#ffffff', 0.95))
    for k in range(5):   # crinkles
        c.drawLine(300 + k * 100, 780, 280 + k * 110, 1200, P('#6a0a12', 0.25, stroke=6, blur=3))
    c.restore()
    for (x0, y0, x1, y1) in ((380, 820, 460, 900), (560, 960, 640, 1030)):   # tape
        c.drawRect(skia.Rect(x0, y0, x1, y0 + 30), P('#ffffff', 0.45))
    c.drawPath(p, P('#6a0a12', 0.6, stroke=3))


def bow_head(c, t):
    x, y = 560, 250
    for s in (-1, 1):
        p = skia.Path()
        p.moveTo(x, y)
        p.quadTo(x + s * 80, y - 70, x + s * 90, y - 10)
        p.quadTo(x + s * 60, y + 30, x, y)
        p.close()
        c.drawPath(p, P(shader=lin(x, y - 60, x, y + 30, ['#ffe27a', '#d9a81e'])))
    c.drawCircle(x, y - 4, 20, P('#c89412'))


def bone(c, t):
    x, y = 500, 1228
    _shadow(c, x, y + 20, 140)
    c.save()
    c.translate(x, y)
    c.rotate(-6)
    c.drawRoundRect(skia.Rect(-110, -20, 110, 20), 20, 20, P('#3a8ee0'))
    for sx in (-1, 1):
        for sy in (-1, 1):
            c.drawCircle(sx * 115, sy * 20, 26, P('#3a8ee0'))
    c.drawRoundRect(skia.Rect(-100, -14, 100, -4), 6, 6, P('#ffffff', 0.35))
    c.restore()


def gift(c, t):
    x, y = 500, 1160
    _shadow(c, x, y + 80, 150)
    p = skia.Path()
    p.moveTo(x - 130, y + 70)
    p.quadTo(x - 150, y - 40, x - 60, y - 70)
    p.quadTo(x + 40, y - 95, x + 120, y - 40)
    p.quadTo(x + 160, y + 20, x + 130, y + 75)
    p.close()
    c.drawPath(p, P(shader=lin(x - 150, y - 90, x + 150, y + 80, ['#3fbf6a', '#1f7a3f'])))
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    for k in range(-150, 150, 40):
        c.drawLine(x + k, y - 100, x + k + 60, y + 100, P('#ffffff', 0.25, stroke=6))
    c.restore()
    for (x0, y0) in ((x - 70, y - 40), (x + 30, y + 10)):
        c.drawRect(skia.Rect(x0, y0, x0 + 70, y0 + 26), P('#ffffff', 0.5))
    bow_head(c.__class__ and c, t) if False else None
    for s in (-1, 1):
        q = skia.Path()
        q.moveTo(x, y - 80)
        q.quadTo(x + s * 60, y - 140, x + s * 70, y - 90)
        q.quadTo(x + s * 40, y - 60, x, y - 80)
        q.close()
        c.drawPath(q, P('#e2283a'))
    c.drawCircle(x, y - 82, 14, P('#a8121f'))


def duck(c, t):
    x, y = 500, 1170
    _shadow(c, x, y + 62, 120)
    c.drawOval(skia.Rect(x - 110, y - 40, x + 100, y + 64), P(shader=rad(x - 30, y - 10, 130, ['#fff3a0', '#f2c632', '#c89412'])))
    c.drawCircle(x + 60, y - 50, 58, P(shader=rad(x + 44, y - 66, 70, ['#fff3a0', '#f2c632', '#c89412'])))
    p = skia.Path()
    p.moveTo(x + 104, y - 56)
    p.quadTo(x + 150, y - 50, x + 112, y - 30)
    p.close()
    c.drawPath(p, P('#f08a24'))
    c.drawOval(skia.Rect(x + 96, y - 60, x + 148, y - 36), P('#f08a24'))
    c.drawCircle(x + 74, y - 62, 7, P('#1a1a1a'))
    c.drawCircle(x + 72, y - 64, 2, P('#ffffff'))
    rnd = random.Random(3)
    for _ in range(40):   # well-loved: worn spots
        c.drawCircle(x + rnd.uniform(-90, 80), y + rnd.uniform(-30, 50), rnd.uniform(3, 7), P('#c8a030', 0.25))
    c.drawLine(x - 40, y + 10, x + 10, y + 30, P('#a07818', 0.5, stroke=3))   # stitched seam


def snowflake_nose(c, t):
    x, y = 520, 508
    for k in range(6):
        a = k * math.pi / 3
        c.drawLine(x, y, x + math.cos(a) * 14, y + math.sin(a) * 14, P('#ffffff', 0.95, stroke=3))
    c.drawCircle(x, y, 4, P('#ffffff'))


def santa_hat(c, t):
    p = skia.Path()
    p.moveTo(330, 270)
    p.cubicTo(380, 120, 560, 80, 690, 150)
    p.quadTo(760, 200, 740, 290 + 8 * math.sin(t * 2))
    p.lineTo(670, 290)
    p.quadTo(560, 200, 680, 280)
    p.lineTo(690, 280)
    p.quadTo(520, 210, 330, 270)
    p.close()
    hat = skia.Path()
    hat.moveTo(340, 280)
    hat.cubicTo(380, 150, 560, 90, 680, 160)
    hat.quadTo(750, 210, 742, 300 + 8 * math.sin(t * 2))
    hat.quadTo(700, 230, 640, 230)
    hat.quadTo(520, 250, 660, 280)
    hat.close()
    c.drawPath(hat, P(shader=lin(340, 100, 700, 300, ['#f0404f', '#b5121f'])))
    c.drawRoundRect(skia.Rect(320, 250, 690, 310), 30, 30, P('#ffffff'))
    rnd = random.Random(4)
    for _ in range(90):
        x, y = rnd.uniform(325, 685), rnd.uniform(255, 305)
        c.drawCircle(x, y, rnd.uniform(3, 6), P(rnd.choice(['#f2f2f2', '#dcdcdc']), 0.9))
    c.drawCircle(744, 304 + 8 * math.sin(t * 2), 30, P('#ffffff'))
