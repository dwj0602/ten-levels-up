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


def potted_plant(c, x, base, night=False):
    # warm terracotta pot + lush monstera leaves
    c.drawRoundRect(skia.Rect(x - 68, base - 130, x + 68, base), 22, 22, P('#c46a45' if not night else '#6a3826'))
    c.drawRect(skia.Rect(x - 76, base - 148, x + 76, base - 118), P('#d97d54' if not night else '#7a422c'))
    leaf_col = '#3f7d4c' if not night else '#1e4228'
    leaf_hi = '#5da366' if not night else '#2d5c38'
    for ang, dx, dy, rx, ry in ((-35, -80, -250, 72, 46), (25, 75, -270, 76, 48),
                                (-12, -25, -360, 68, 44), (42, 95, -180, 60, 38), (-48, -98, -175, 58, 36)):
        c.drawLine(x, base - 135, x + dx, base + dy, P('#2c5934' if not night else '#16301d', stroke=10))
        c.save()
        c.translate(x + dx, base + dy)
        c.rotate(ang)
        c.drawOval(skia.Rect(-rx, -ry, rx, ry), P(leaf_col))
        c.drawOval(skia.Rect(-rx * 0.6, -ry * 0.6, rx * 0.5, ry * 0.3), P(leaf_hi, 0.5))
        c.restore()


def floor_lamp(c, x, base, night=False):
    c.drawRect(skia.Rect(x - 8, base - 640, x + 8, base), P('#4b3a2c'))
    c.drawOval(skia.Rect(x - 54, base - 18, x + 54, base + 12), P('#3a2c22'))
    shade = skia.Path()
    shade.moveTo(x - 62, base - 730)
    shade.lineTo(x + 62, base - 730)
    shade.lineTo(x + 98, base - 580)
    shade.lineTo(x - 98, base - 580)
    shade.close()
    c.drawPath(shade, P('#fff2d4' if night else '#f6ead2'))
    if night:
        c.drawCircle(x, base - 620, 260, P('#ffbe55', 0.28, blur=90))


def paw_art(c, x, y, night=False):
    c.drawRoundRect(skia.Rect(x - 110, y - 130, x + 110, y + 130), 14, 14, P('#6b482c' if not night else '#3a281c'))
    c.drawRect(skia.Rect(x - 94, y - 114, x + 94, y + 114), P('#fbf5ea' if not night else '#4a455a'))
    col = '#d98a4a' if not night else '#7a6450'
    c.drawOval(skia.Rect(x - 36, y - 6, x + 36, y + 48), P(col, 0.8))
    for dx, dy in ((-44, -26), (-16, -48), (16, -48), (44, -26)):
        c.drawCircle(x + dx, y + dy, 15, P(col, 0.8))


def living(c, mode='day', christmas=False):
    wall = {'day': ('#efe0c8', '#d9c2a0'), 'night': ('#3a3550', '#26223a'), 'morning': ('#f6e6cc', '#e8cda6')}[mode]
    c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=lin(0, 0, 0, 1300, list(wall))))
    window(c, 660, 260, 1020, 860, sky=('#1c2448', '#2c3a6a') if mode == 'night' else ('#cfe6ff', '#f4fbff'),
           snow=(mode == 'morning' and christmas), night=(mode == 'night'))
    if mode != 'night':
        c.drawRect(skia.Rect(560, 200, 1080, 1400), P('#ffffff', 0.18, blur=60))   # window light
    sofa(c, 520, 860, 1180, 1280, '#56707e' if mode != 'night' else '#2e3a46')
    if christmas:
        tree(c, 230, 1290, 900, night=(mode == 'night'))
        if mode == 'morning':
            rnd = random.Random(4)
            for k in range(5):   # presents under the tree
                x = 80 + k * 70 + rnd.uniform(-10, 10)
                w, h = rnd.uniform(80, 120), rnd.uniform(60, 100)
                cc = rnd.choice(['#d4202f', '#2f7bd4', '#2fa35a', '#e8b02a'])
                c.drawRect(skia.Rect(x, 1320 - h, x + w, 1320), P(cc))
                c.drawRect(skia.Rect(x + w / 2 - 6, 1320 - h, x + w / 2 + 6, 1320), P('#ffffff', 0.9))
    else:
        paw_art(c, 370, 520, night=(mode == 'night'))
        floor_lamp(c, 165, 1285, night=(mode == 'night'))
        potted_plant(c, 330, 1290, night=(mode == 'night'))
    floor(c, 1280, *(('#6a4a36', '#3a2618') if mode == 'night' else ('#a87448', '#6a4226')))
    c.drawRect(skia.Rect(0, 1260, VW, 1290), P('#f4efe6' if mode != 'night' else '#4a4560'))   # baseboard
    if mode == 'night':
        c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=rad(180, 720, 950, [('#ffb04a', 0.25), ('#000000', 0.0)])))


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


def bedroom(c):
    c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=lin(0, 0, 0, 1300, ['#f4e4dc', '#dfcabf'])))
    window(c, 690, 220, 1010, 760, sky=('#ffdcb8', '#fff5e6'))
    # fairy lights string across wall
    p = skia.Path()
    p.moveTo(40, 240)
    p.quadTo(360, 340, 680, 220)
    c.drawPath(p, P('#5a463a', 0.5, stroke=3))
    for i in range(9):
        u = i / 8
        lx = 40 + 640 * u
        ly = 240 + 100 * math.sin(math.pi * u)
        c.drawCircle(lx, ly, 16, P('#ffe082', 0.45, blur=10))
        c.drawCircle(lx, ly, 6, P('#fff8dc', 0.95))
    # headboard + cozy quilted bed
    c.drawRoundRect(skia.Rect(80, 680, 760, 1180), 42, 42, P('#8c6244'))
    c.drawRoundRect(skia.Rect(130, 760, 410, 950), 50, 50, P('#ffffff', 0.95))
    c.drawRoundRect(skia.Rect(430, 760, 710, 950), 50, 50, P('#fce6ea', 0.95))
    c.drawRoundRect(skia.Rect(60, 920, 820, 1340), 56, 56, P(shader=lin(0, 920, 0, 1340, ['#d97b8c', '#b35568'])))
    # nightstand + warm lamp
    c.drawRoundRect(skia.Rect(840, 930, 1040, 1280), 16, 16, P('#7a5338'))
    c.drawCircle(940, 840, 120, P('#ffd27a', 0.35, blur=50))
    c.drawRoundRect(skia.Rect(885, 790, 995, 895), 18, 18, P('#fff4dc'))
    floor(c, 1280, '#b5845a', '#7c5234')


def front_door(c):
    c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=lin(0, 0, 0, 1300, ['#f3eadc', '#ded0bc'])))
    # wooden front door with sunlit glass panes
    c.drawRect(skia.Rect(270, 180, 810, 1280), P('#f5f0e8'))
    c.drawRect(skia.Rect(296, 206, 784, 1280), P(shader=lin(296, 206, 784, 1280, ['#7a5036', '#563420'])))
    for gx in (350, 560):
        c.drawRect(skia.Rect(gx, 270, gx + 170, 620), P(shader=lin(0, 270, 0, 620, ['#d4ecff', '#f5fbff'])))
    c.drawCircle(730, 810, 20, P('#f0c850'))   # brass doorknob
    # coat rack + red leash hanging on left
    c.drawRect(skia.Rect(80, 480, 230, 520), P('#6a452b'))
    p = skia.Path()
    p.moveTo(155, 515)
    p.cubicTo(110, 660, 195, 760, 145, 880)
    c.drawPath(p, P('#d93848', stroke=14))
    # welcome mat + shoes by the door
    floor(c, 1280, '#a6764c', '#6e4729')
    c.drawRoundRect(skia.Rect(280, 1310, 800, 1460), 22, 22, P('#c9a26d'))
    c.drawRoundRect(skia.Rect(840, 1245, 960, 1305), 24, 24, P('#2c4a7a'))
    c.drawRoundRect(skia.Rect(910, 1265, 1030, 1325), 24, 24, P('#365a94'))


def car(c):
    # sunny sky & rolling trees outside wide car windows
    c.drawRect(skia.Rect(0, 0, VW, 960), P(shader=lin(0, 0, 0, 960, ['#7ec0f7', '#d8f0ff'])))
    for cx, cy, r in ((210, 230, 75), (275, 220, 62), (760, 180, 85), (840, 195, 65)):
        c.drawCircle(cx, cy, r, P('#ffffff', 0.88))
    c.drawRect(skia.Rect(0, 620, VW, 980), P(shader=lin(0, 620, 0, 980, ['#6ab05a', '#3f7c3c'])))
    for tx in (120, 340, 640, 920):
        c.drawCircle(tx, 580, 110, P('#4f9448'))
    # car interior frame + rear seats
    c.drawRect(skia.Rect(0, 0, VW, 130), P('#2f3542'))
    c.drawRect(skia.Rect(0, 0, 80, VH), P('#2f3542'))
    c.drawRect(skia.Rect(VW - 80, 0, VW, VH), P('#2f3542'))
    c.drawRect(skia.Rect(0, 890, VW, 970), P('#3c4352'))
    c.drawRoundRect(skia.Rect(40, 950, VW - 40, VH), 50, 50, P(shader=lin(0, 950, 0, VH, ['#5a6272', '#383e4a'])))
    # seatbelt diagonal strap
    c.drawLine(90, 920, 340, 1520, P('#20242c', stroke=34))


def park(c):
    c.drawRect(skia.Rect(0, 0, VW, 1080), P(shader=lin(0, 0, 0, 1080, ['#68b8f8', '#d7f1ff'])))
    # warm sun + clouds
    c.drawCircle(890, 210, 110, P('#fff2a6', 0.65, blur=40))
    c.drawCircle(890, 210, 62, P('#fff7c2'))
    for cx, cy, r in ((220, 260, 72), (290, 248, 60), (610, 320, 66), (675, 310, 52)):
        c.drawCircle(cx, cy, r, P('#ffffff', 0.9))
    # distant rolling hills + lush trees
    c.drawOval(skia.Rect(-200, 820, 840, 1400), P('#7bc462'))
    c.drawOval(skia.Rect(340, 850, 1340, 1440), P('#66b050'))
    for tx, ty, tr in ((160, 690, 155), (920, 710, 165)):
        c.drawRect(skia.Rect(tx - 28, ty, tx + 28, 1120), P('#734d30'))
        c.drawCircle(tx, ty, tr, P('#438c40'))
        c.drawCircle(tx - 45, ty - 30, tr * 0.65, P('#5ca854', 0.7))
    # park bench
    c.drawRect(skia.Rect(610, 950, 1010, 1030), P('#9e6c42'))
    c.drawRect(skia.Rect(610, 1050, 1010, 1100), P('#8c5d36'))
    # sunny grass foreground
    c.drawRect(skia.Rect(0, 1120, VW, VH), P(shader=lin(0, 1120, 0, VH, ['#6cb852', '#468a38'])))


def vet(c):
    c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=lin(0, 0, 0, 1280, ['#e4f4f1', '#cbe6e0'])))
    # friendly paw-print poster
    c.drawRoundRect(skia.Rect(110, 250, 420, 640), 20, 20, P('#ffffff'))
    c.drawRoundRect(skia.Rect(126, 266, 404, 624), 14, 14, P('#fff4dc'))
    paw_art(c, 265, 445)
    # exam counter + glass treat jar
    c.drawRect(skia.Rect(580, 740, VW, 800), P('#f7f4ee'))
    c.drawRect(skia.Rect(580, 800, VW, 1280), P('#88b8b0'))
    c.drawRoundRect(skia.Rect(720, 560, 880, 745), 28, 28, P('#ffffff', 0.75))
    c.drawRoundRect(skia.Rect(736, 620, 864, 735), 18, 18, P('#d99b52', 0.85))   # treats!
    c.drawRect(skia.Rect(745, 535, 855, 565), P('#d43f4f'))
    floor(c, 1280, '#d8e3e0', '#aebfba')


def bath(c):
    c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=lin(0, 0, 0, 1280, ['#dff2fb', '#bfe2f2'])))
    for y in range(120, 1180, 90):
        for x in range(0, VW, 110):
            c.drawRect(skia.Rect(x + 3, y + 3, x + 107, y + 87), P('#ffffff', 0.42))
    # cozy white tub rim + bubbles
    c.drawRoundRect(skia.Rect(40, 1080, VW - 40, 1340), 70, 70, P('#ffffff'))
    c.drawRoundRect(skia.Rect(60, 1120, VW - 60, 1310), 50, 50, P('#e5f4fc'))
    rnd = random.Random(22)
    for _ in range(28):
        bx, by, br = rnd.uniform(80, 1000), rnd.uniform(220, 1140), rnd.uniform(16, 48)
        c.drawCircle(bx, by, br, P('#ffffff', 0.35))
        c.drawCircle(bx, by, br, P('#ffffff', 0.7, stroke=2.5))
        c.drawCircle(bx - br * 0.3, by - br * 0.3, br * 0.22, P('#ffffff', 0.85))
    floor(c, 1280, '#c8dce6', '#9ab4c2')


def backgrounds(christmas=False):
    return {
        'living': _surf(lambda c: living(c, 'day', christmas=christmas), BG_BLUR),
        'night': _surf(lambda c: living(c, 'night', christmas=christmas), BG_BLUR),
        'morning': _surf(lambda c: living(c, 'morning', christmas=christmas), BG_BLUR),
        'kitchen': _surf(kitchen, BG_BLUR),
        'snow': _surf(snowyard, BG_BLUR),
        'bedroom': _surf(bedroom, BG_BLUR),
        'front_door': _surf(front_door, BG_BLUR),
        'car': _surf(car, BG_BLUR),
        'park': _surf(park, BG_BLUR),
        'vet': _surf(vet, BG_BLUR),
        'bath': _surf(bath, BG_BLUR),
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


# ---------------- upgraded Mom-and-Biscuit props ----------------
def shoe(c, t):
    x, y = 300, 1188
    _shadow(c, x + 20, y + 48, 125)
    p = skia.Path()
    p.moveTo(x - 90, y + 36)
    p.lineTo(x + 125, y + 36)
    p.quadTo(x + 145, y + 8, x + 90, y - 6)
    p.lineTo(x + 22, y - 56)
    p.lineTo(x - 70, y - 56)
    p.lineTo(x - 96, y + 18)
    p.close()
    c.drawPath(p, P('#2c528c'))
    c.drawRect(skia.Rect(x - 96, y + 24, x + 132, y + 46), P('#ffffff'))
    for k in range(3):
        c.drawLine(x - 4 + k * 22, y - 34 + k * 10, x + 24 + k * 22, y - 42 + k * 10, P('#ffffff', stroke=5))


def phone(c, t):
    x, y = 740, 1110
    _shadow(c, x, y + 86, 56)
    c.save()
    c.translate(x, y)
    c.rotate(-8 + 2 * math.sin(t * 3))
    c.drawRoundRect(skia.Rect(-48, -82, 48, 82), 18, 18, P('#1c1e26'))
    glow = 0.75 + 0.25 * math.sin(t * 5)
    c.drawRoundRect(skia.Rect(-40, -70, 40, 70), 12, 12, P(shader=lin(-40, -70, 40, 70, ['#66d2ff', '#a884ff'])))
    c.drawCircle(0, 0, 88, P('#7ad8ff', 0.24 * glow, blur=30))
    c.drawRoundRect(skia.Rect(-30, -52, 30, -28), 8, 8, P('#ffffff', 0.9))
    c.drawRoundRect(skia.Rect(-30, -16, 22, 6), 6, 6, P('#ffffff', 0.75))
    c.restore()


def cheese(c, t):
    x, y = 500, 1205
    _shadow(c, x, y + 36, 92)
    p = skia.Path()
    p.moveTo(x - 86, y + 24)
    p.lineTo(x + 86, y + 24)
    p.lineTo(x + 60, y - 44)
    p.lineTo(x - 62, y - 24)
    p.close()
    c.drawPath(p, P(shader=lin(x - 80, y - 40, x + 80, y + 24, ['#ffe359', '#f5a916'])))
    c.drawPath(p, P('#c97c08', stroke=3))
    for hx, hy, hr in ((-28, 2, 12), (24, -8, 14), (4, 14, 9)):
        c.drawCircle(x + hx, y + hy, hr, P('#e08f0c', 0.75))
    # sparkle on the sacred cheese
    sp = 0.6 + 0.4 * math.sin(t * 7)
    c.drawCircle(x + 48, y - 34, 10 * sp, P('#ffffff', 0.9 * sp, blur=2))


def leash(c, t):
    x, y = 720, 1200
    _shadow(c, x, y + 24, 110)
    p = skia.Path()
    p.moveTo(x - 95, y + 10)
    p.cubicTo(x - 40, y - 40, x + 40, y + 50, x + 95, y - 10)
    c.drawPath(p, P('#d92c3e', stroke=18))
    c.drawCircle(x + 102, y - 14, 16, P('#f0c230', stroke=5))


def tennis_ball(c, t):
    x, y = 300, 1190 - abs(math.sin(t * 4.5)) * 22
    _shadow(c, 300, 1236, 48)
    c.drawCircle(x, y, 48, P(shader=rad(x - 14, y - 16, 62, ['#e8ff5c', '#a8db18', '#689606'])))
    s = skia.Path()
    s.moveTo(x - 36, y - 24)
    s.quadTo(x, y, x - 36, y + 24)
    c.drawPath(s, P('#ffffff', 0.92, stroke=6))
    s2 = skia.Path()
    s2.moveTo(x + 36, y - 24)
    s2.quadTo(x, y, x + 36, y + 24)
    c.drawPath(s2, P('#ffffff', 0.92, stroke=6))


def treat_bag(c, t):
    x, y = 735, 1135
    _shadow(c, x, y + 98, 78)
    c.drawRoundRect(skia.Rect(x - 68, y - 82, x + 68, y + 94), 20, 20, P(shader=lin(x - 68, y, x + 68, y, ['#f5b83d', '#d9871c'])))
    c.drawRect(skia.Rect(x - 68, y - 54, x + 68, y - 34), P('#c92d3a'))
    c.drawCircle(x, y + 18, 22, P('#fff4d6', 0.9))
    for dx, dy in ((-22, -4), (-8, -18), (8, -18), (22, -4)):
        c.drawCircle(x + dx, y + dy, 9, P('#fff4d6', 0.9))


def vacuum(c, t):
    x, y = 210 + 4 * math.sin(t * 28), 1140
    _shadow(c, x, y + 92, 110)
    c.drawRoundRect(skia.Rect(x - 95, y - 10, x + 95, y + 72), 28, 28, P(shader=lin(x, y - 10, x, y + 72, ['#f03846', '#9e1320'])))
    c.drawRect(skia.Rect(x - 16, y - 230, x + 16, y), P('#b8c2d0'))
    c.drawCircle(x - 75, y + 66, 26, P('#222630'))
    c.drawCircle(x + 75, y + 66, 26, P('#222630'))


def laptop(c, t):
    x, y = 500, 1215
    _shadow(c, x, y + 26, 170)
    c.drawRoundRect(skia.Rect(x - 150, y - 10, x + 150, y + 24), 10, 10, P('#cfd6e0'))
    c.drawRoundRect(skia.Rect(x - 132, y - 140, x + 132, y - 6), 14, 14, P('#2c3240'))
    c.drawRect(skia.Rect(x - 120, y - 128, x + 120, y - 18), P('#5bb5f0'))
    c.drawCircle(x, y - 76, 26, P('#ffe0c2'))


def bubbles(c, t):
    rnd = random.Random(44)
    for i in range(14):
        bx = 160 + rnd.uniform(0, 680) + 18 * math.sin(t * 2 + i)
        by = 280 + ((rnd.uniform(0, 760) - t * 65) % 760)
        br = rnd.uniform(16, 40)
        c.drawCircle(bx, by, br, P('#d8f4ff', 0.25))
        c.drawCircle(bx, by, br, P('#ffffff', 0.85, stroke=2.5))
        c.drawCircle(bx - br * 0.3, by - br * 0.3, br * 0.22, P('#ffffff', 0.9))


def squirrel(c, t):
    x, y = 805, 1140 + 6 * math.sin(t * 6)
    _shadow(c, x, 1230, 62)
    # fluffy curled tail
    c.drawCircle(x + 42, y - 20, 48, P('#9e6b44'))
    c.drawCircle(x + 56, y - 54, 34, P('#b88256'))
    c.drawOval(skia.Rect(x - 34, y - 20, x + 30, y + 66), P('#8a5a36'))
    c.drawCircle(x - 12, y - 34, 32, P('#9e6b44'))
    c.drawCircle(x - 24, y - 40, 6, P('#111111'))
    c.drawCircle(x - 38, y - 26, 6, P('#22110a'))


def blanket(c, t):
    p = skia.Path()
    p.moveTo(270, 750)
    p.quadTo(500, 710, 730, 750)
    p.lineTo(790, 1210)
    p.quadTo(500, 1250, 210, 1210)
    p.close()
    c.drawPath(p, P(shader=lin(250, 740, 750, 1230, ['#e87a8c', '#c95066'])))
    for ky in range(820, 1180, 72):
        c.drawLine(255, ky, 745, ky, P('#ffffff', 0.28, stroke=12))


def delivery_box(c, t):
    x, y = 270, 1145
    _shadow(c, x, y + 88, 105)
    c.drawRoundRect(skia.Rect(x - 88, y - 62, x + 88, y + 82), 10, 10, P('#c99762'))
    c.drawRect(skia.Rect(x - 88, y - 14, x + 88, y + 6), P('#e8d2a8', 0.85))
    c.drawRect(skia.Rect(x - 14, y - 62, x + 14, y + 82), P('#e8d2a8', 0.85))


def heart_card(c, t):
    x, y = 500, 1185
    _shadow(c, x, y + 48, 86)
    c.save()
    c.translate(x, y)
    c.rotate(-6)
    c.drawRoundRect(skia.Rect(-78, -54, 78, 54), 12, 12, P('#fff6f8'))
    c.drawRoundRect(skia.Rect(-78, -54, 78, 54), 12, 12, P('#f06c86', stroke=4))
    c.drawCircle(-16, -6, 20, P('#e8385a'))
    c.drawCircle(16, -6, 20, P('#e8385a'))
    tri = skia.Path()
    tri.moveTo(-34, 2)
    tri.lineTo(34, 2)
    tri.lineTo(0, 38)
    tri.close()
    c.drawPath(tri, P('#e8385a'))
    c.restore()


def coffee_mug(c, t):
    x, y = 760, 1180
    _shadow(c, x, y + 52, 58)
    c.drawCircle(x + 48, y + 4, 22, P('#ffffff', stroke=10))
    c.drawRoundRect(skia.Rect(x - 42, y - 42, x + 42, y + 48), 14, 14, P('#fff8f0'))
    c.drawRect(skia.Rect(x - 42, y - 10, x + 42, y + 18), P('#f28b9a'))
    for dx in (-14, 0, 14):
        sy = y - 62 - ((t * 28 + abs(dx)) % 36)
        c.drawCircle(x + dx + 4 * math.sin(t * 4 + dx), sy, 7, P('#ffffff', 0.45, blur=4))


# ---------------- comic emotion overlays & warm atmosphere ----------------
def emotion_fx(c, emotion, t):
    """Draw expressive comic pop-ups around Biscuit's head in puppy canvas coordinates."""
    if emotion == 'confused':
        bob = 8 * math.sin(t * 5)
        c.drawCircle(760, 220 + bob, 44, P('#ffffff', 0.92))
        c.drawCircle(760, 220 + bob, 44, P('#3a2414', stroke=5))
        from engine import text
        text(c, '?', 760, 244 + bob, 64, 'black', '#e85d2a')
    elif emotion == 'dramatic':
        pop = 1.0 + 0.08 * math.sin(t * 14)
        c.save()
        c.translate(770, 220)
        c.scale(pop, pop)
        c.drawCircle(0, 0, 48, P('#ffd21f', 0.95))
        c.drawCircle(0, 0, 48, P('#1a120a', stroke=6))
        from engine import text
        text(c, '!', 0, 24, 68, 'black', '#d91e2a')
        c.restore()
    elif emotion == 'heartwarming':
        for i, (hx, base_y, sc) in enumerate(((240, 260, 0.9), (770, 230, 1.05), (710, 340, 0.72))):
            yy = base_y - ((t * 42 + i * 28) % 90)
            aa = clamp(1.0 - ((t * 42 + i * 28) % 90) / 90.0)
            c.save()
            c.translate(hx + 8 * math.sin(t * 3 + i), yy)
            c.scale(sc, sc)
            c.drawCircle(-11, -4, 14, P('#ff5c84', 0.9 * aa))
            c.drawCircle(11, -4, 14, P('#ff5c84', 0.9 * aa))
            tri = skia.Path()
            tri.moveTo(-24, 2)
            tri.lineTo(24, 2)
            tri.lineTo(0, 28)
            tri.close()
            c.drawPath(tri, P('#ff5c84', 0.9 * aa))
            c.restore()
    elif emotion in ('excited', 'proud'):
        for i, (sx, sy, r) in enumerate(((230, 230, 22), (775, 210, 26), (795, 340, 16))):
            twk = 0.55 + 0.45 * math.sin(t * 8 + i * 2.1)
            rr = r * twk
            p = skia.Path()
            p.moveTo(sx, sy - rr)
            p.quadTo(sx, sy, sx + rr, sy)
            p.quadTo(sx, sy, sx, sy + rr)
            p.quadTo(sx, sy, sx - rr, sy)
            p.quadTo(sx, sy, sx, sy - rr)
            p.close()
            c.drawPath(p, P('#ffd93b', 0.92))
    elif emotion == 'guilty':
        dy = (t * 48) % 44
        c.save()
        c.translate(740, 250 + dy)
        p = skia.Path()
        p.moveTo(0, -24)
        p.cubicTo(18, 0, 18, 22, 0, 26)
        p.cubicTo(-18, 22, -18, 0, 0, -24)
        p.close()
        c.drawPath(p, P('#66c8ff', 0.88))
        c.drawPath(p, P('#1b5b8a', stroke=3))
        c.restore()
    elif emotion == 'sleepy':
        from engine import text
        for i in range(2):
            yy = 250 - ((t * 36 + i * 45) % 90)
            aa = clamp(1.0 - ((t * 36 + i * 45) % 90) / 90.0)
            text(c, 'Z', 735 + i * 38, yy, 36 + i * 14, 'black', '#ffffff', a=0.85 * aa, stroke=4, stroke_col='#3b4a7a')
    elif emotion == 'zoomies':
        for i in range(6):
            ang = i * math.pi / 3 + t * 5
            x0, y0 = 500 + math.cos(ang) * 340, 500 + math.sin(ang) * 340
            x1, y1 = 500 + math.cos(ang) * 430, 500 + math.sin(ang) * 430
            c.drawLine(x0, y0, x1, y1, P('#ffe066', 0.72, stroke=8))


def sunlight_motes(c, t, seed=7, n=18):
    rnd = random.Random(seed)
    for i in range(n):
        x0, y0 = rnd.uniform(60, VW - 60), rnd.uniform(120, VH - 360)
        r = rnd.uniform(3, 8)
        x = x0 + 24 * math.sin(t * 0.6 + i)
        y = y0 + 18 * math.cos(t * 0.45 + i * 1.3)
        a = 0.16 + 0.12 * math.sin(t * 1.5 + i)
        c.drawCircle(x, y, r, P('#fff6d6', a, blur=r * 0.7))
