"""Biscuit, a golden retriever puppy drawn in code (skia), built to look as real as vector drawing allows.

Static fur layers are rendered once (thousands of fur strokes, volume shading, edge fringe) and cached as images.
Each frame only moves the layers (head tilt, ears, jaw, tail, breathing) and draws the eyes live.
"""
import math
import random
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
import skia  # noqa: E402
from engine import P, lin, rad, col, mix, clamp, noise1  # noqa: E402

CW, CH = 1000, 1300           # puppy canvas
LIGHT = (-0.55, -0.83)        # key light from the upper left (unit-ish vector toward the light)

# golden retriever puppy palette
FUR = dict(base='#e0aa6c', hi='#f7dcb0', lo='#a8682f', deep='#6e4220')
CREAM = dict(base='#f1d3a3', hi='#fff0d6', lo='#c99a62', deep='#9a6c3c')
EAR = dict(base='#cf8f4f', hi='#eab47a', lo='#8e5524', deep='#5f3516')


def blob(cx, cy, rx, ry, n=180, wob=None, rot=0.0):
    """Closed outline: list of (x, y). wob(theta) multiplies the radius."""
    pts = []
    cr, sr = math.cos(rot), math.sin(rot)
    for i in range(n):
        th = 2 * math.pi * i / n
        k = wob(th) if wob else 1.0
        x, y = math.cos(th) * rx * k, math.sin(th) * ry * k
        pts.append((cx + x * cr - y * sr, cy + x * sr + y * cr))
    return pts


def poly_path(pts):
    p = skia.Path()
    n = len(pts)
    mids = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
    p.moveTo(*mids[-1])
    for i in range(n):
        p.quadTo(pts[i][0], pts[i][1], mids[i][0], mids[i][1])
    p.close()
    return p


def spline_pts(ctrl, n_per=24):
    """Catmull-Rom through closed control points -> dense outline."""
    out = []
    m = len(ctrl)
    for i in range(m):
        p0, p1, p2, p3 = ctrl[i - 1], ctrl[i], ctrl[(i + 1) % m], ctrl[(i + 2) % m]
        for k in range(n_per):
            t = k / n_per
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    return out


def _shade(x, y, cx, cy, r):
    d = ((x - cx) * LIGHT[0] + (y - cy) * LIGHT[1]) / r
    return clamp(0.5 + 0.55 * d)


def fur_part(c, pts, cx, cy, r, pal, dirf, seed, density=1.0, flen=(9, 20), edge=(7, 18), edge_dir=0.55,
             edge_skip=None, ao=0.0):
    """Paint one furry body part: volume gradient, inner fur strokes, outward fringe on the outline."""
    path = poly_path(pts)
    rnd = random.Random(seed)
    lx, ly = cx + LIGHT[0] * r * 0.45, cy + LIGHT[1] * r * 0.45
    c.drawPath(path, P(shader=rad(lx, ly, r * 1.55, [pal['hi'], pal['base'], pal['lo'], pal['deep']], [0, 0.42, 0.82, 1])))
    b = path.computeTightBounds()
    c.save()
    c.clipPath(path, skia.ClipOp.kIntersect, True)
    n = int(b.width() * b.height() / 38 * density)
    for _ in range(n):
        x = b.left() + rnd.random() * b.width()
        y = b.top() + rnd.random() * b.height()
        if not path.contains(x, y):
            continue
        sh = clamp(_shade(x, y, cx, cy, r) + rnd.gauss(0, 0.12))
        tone = mix(mix(pal['deep'], pal['lo'], clamp(sh * 2)), mix(pal['base'], pal['hi'], clamp(sh * 2 - 1)), sh)
        a = dirf(x, y) + rnd.gauss(0, 0.22)
        L = rnd.uniform(*flen)
        bend = rnd.gauss(0, 0.35)
        x2, y2 = x + math.cos(a) * L, y + math.sin(a) * L
        mx, my = (x + x2) / 2 + math.cos(a + 1.57) * L * 0.18 * bend, (y + y2) / 2 + math.sin(a + 1.57) * L * 0.18 * bend
        s = skia.Path()
        s.moveTo(x, y)
        s.quadTo(mx, my, x2, y2)
        c.drawPath(s, P(tone, rnd.uniform(0.22, 0.55), stroke=rnd.uniform(1.0, 2.4)))
    if ao:
        c.drawPath(path, P(shader=rad(cx, cy, r * 1.15, [('#000000', 0), ('#000000', 0), ('#3a1e08', ao)], [0, 0.72, 1])))
    c.restore()
    # fringe: strands that break the outline, so it reads as fur, not a cut-out
    m = len(pts)
    for i in range(0, m):
        if edge_skip and edge_skip(pts[i][0], pts[i][1]):
            continue
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % m]
        tx, ty = x1 - x0, y1 - y0
        tl = math.hypot(tx, ty) or 1
        nx, ny = ty / tl, -tx / tl
        if path.contains(x0 + nx * 3, y0 + ny * 3):
            nx, ny = -nx, -ny
        for _ in range(3):
            fx, fy = x0 + tx * rnd.random(), y0 + ty * rnd.random()
            da = dirf(fx, fy)
            ax, ay = nx * (1 - edge_dir) + math.cos(da) * edge_dir, ny * (1 - edge_dir) + math.sin(da) * edge_dir
            al = math.hypot(ax, ay) or 1
            ax, ay = ax / al, ay / al
            L = rnd.uniform(*edge)
            sh = clamp(_shade(fx, fy, cx, cy, r) + rnd.gauss(0, 0.1))
            tone = mix(pal['lo'], pal['hi'], sh)
            sx, sy = fx - ax * L * 0.45, fy - ay * L * 0.45
            ex, ey = fx + ax * L * 0.55, fy + ay * L * 0.55
            s = skia.Path()
            s.moveTo(sx, sy)
            s.quadTo((sx + ex) / 2 + rnd.gauss(0, 2), (sy + ey) / 2 + rnd.gauss(0, 2), ex, ey)
            c.drawPath(s, P(tone, rnd.uniform(0.45, 0.85), stroke=rnd.uniform(0.9, 2.0)))


def _layer(fn):
    s = skia.Surface(CW, CH)
    cc = s.getCanvas()
    cc.clear(skia.ColorTRANSPARENT)
    fn(cc)
    return s.makeImageSnapshot()


# ---------------- shapes (puppy canvas coordinates) ----------------
HEAD_C = (500, 430)
NECK = (500, 690)
EYE_L, EYE_R = (418, 418), (582, 418)
NOSE = (500, 535)


def down_out(cx, cy, k=0.8):
    """Fur direction: flows away from a center and downward."""
    def f(x, y):
        a = math.atan2(y - cy, x - cx)
        return math.atan2(math.sin(a) * (1 - k) + k, math.cos(a) * (1 - k))
    return f


def radial_from(cx, cy):
    return lambda x, y: math.atan2(y - cy, x - cx)


def skull_pts():
    def w(th):
        s, cth = math.sin(th), math.cos(th)
        cheek = 0.07 * math.exp(-((th - 0.55) ** 2) / 0.08) + 0.07 * math.exp(-((th - (math.pi - 0.55)) ** 2) / 0.08)
        top = -0.04 * max(0, -s) ** 3
        return 1 + cheek + top + 0.012 * math.sin(th * 23)
    return blob(HEAD_C[0], HEAD_C[1] + 8, 222, 205, n=200, wob=w)


def muzzle_pts():
    return spline_pts([(440, 488), (500, 478), (560, 488), (606, 540), (598, 590), (556, 612), (500, 606),
                       (444, 612), (402, 590), (394, 540)], 16)


def chin_pts():
    return spline_pts([(456, 588), (544, 588), (560, 612), (532, 640), (500, 646), (468, 640), (440, 612)], 16)


def ear_pts(side):
    s = side
    base = [(318, 300), (272, 318), (236, 380), (222, 470), (232, 560), (262, 610), (300, 616), (326, 572),
            (338, 490), (346, 400), (350, 332)]
    return spline_pts([(500 + (x - 500) * s, y) for x, y in base], 14)


def body_pts():
    return spline_pts([(500, 640), (620, 668), (700, 760), (736, 900), (770, 1050), (800, 1160), (740, 1205),
                       (500, 1214), (260, 1205), (200, 1160), (230, 1050), (264, 900), (300, 760), (380, 668)], 18)


def chest_pts():
    return spline_pts([(500, 690), (588, 716), (618, 810), (590, 900), (540, 950), (500, 962), (460, 950), (410, 900), (382, 810), (412, 716)], 16)


def leg_pts(side):
    s = side
    base = [(436, 880), (490, 872), (494, 1000), (497, 1150), (492, 1188), (410, 1194), (402, 1150), (406, 1000)]
    return spline_pts([(500 + (x - 500) * s, y) for x, y in base], 14)


def paw_pts(side):
    cx = 500 + (-52) * side
    return blob(cx, 1184, 56, 34, n=120, wob=lambda th: 1 + 0.07 * math.sin(th * 4) * (math.sin(th) < 0))


def tail_pts():
    return spline_pts([(700, 1150), (790, 1120), (880, 1080), (930, 1040), (950, 1070), (900, 1130), (810, 1185),
                       (720, 1200)], 16)


# ---------------- static layers ----------------
class Puppy:
    def __init__(self, seed=7):
        self.seed = seed
        self.L = {}
        self.L['shadow'] = _layer(self._shadow)
        self.L['tail'] = _layer(self._tail)
        self.L['body'] = _layer(self._body)
        self.L['ear_l'] = _layer(lambda c: self._ear(c, -1))
        self.L['ear_r'] = _layer(lambda c: self._ear(c, 1))
        self.L['skull'] = _layer(self._skull)
        self.L['chin'] = _layer(self._chin)
        self.L['muzzle'] = _layer(self._muzzle)

    def _shadow(self, c):
        c.drawOval(skia.Rect(150, 1170, 960, 1250), P('#2a1a10', 0.55, blur=22))
        c.drawOval(skia.Rect(300, 1185, 720, 1225), P('#1a0e06', 0.5, blur=10))

    def _tail(self, c):
        fur_part(c, tail_pts(), 830, 1120, 150, FUR, lambda x, y: math.atan2(-0.35, 1), self.seed + 1,
                 flen=(14, 30), edge=(14, 30), edge_dir=0.4)

    def _body(self, c):
        fur_part(c, body_pts(), 500, 930, 330, FUR, down_out(500, 640, 0.85), self.seed + 2, flen=(12, 26),
                 edge=(10, 24), ao=0.35)
        # haunch volume
        for sx in (-1, 1):
            c.drawOval(skia.Rect(500 + sx * 210 - 120, 980, 500 + sx * 210 + 120, 1200),
                       P(shader=rad(500 + sx * 230, 1060, 170, [('#fff3dc', 0.18), ('#fff3dc', 0.0)])))
        for side in (-1, 1):
            fur_part(c, leg_pts(side), 500 + side * 52, 1020, 150, FUR, lambda x, y: 1.57, self.seed + 4 + side,
                     flen=(8, 16), edge=(5, 11), edge_dir=0.8)
            lp = leg_pts(side)
            c.save()
            c.clipPath(poly_path(lp), skia.ClipOp.kIntersect, True)
            c.drawRect(skia.Rect(0, 0, CW, CH), P(shader=lin(500 + side * 10, 0, 500 + side * 95, 0,
                       [('#5a3214', 0.35), ('#fff1d8', 0.10), ('#5a3214', 0.30)], [0, 0.45, 1])))
            c.restore()
            fur_part(c, paw_pts(side), 500 + side * 52, 1182, 70, CREAM, lambda x, y: 1.57, self.seed + 6 + side,
                     flen=(5, 10), edge=(4, 8), edge_dir=0.6)
            px = 500 + side * 52
            c.drawOval(skia.Rect(px - 56, 1150, px + 56, 1220), P(shader=lin(0, 1150, 0, 1220, [('#ffffff', 0.10), ('#5a3214', 0.35)])))
            for k in (-1, 0, 1):   # toe grooves
                s = skia.Path()
                s.moveTo(px + k * 19, 1178)
                s.quadTo(px + k * 21, 1196, px + k * 18, 1212)
                c.drawPath(s, P('#7a4f2a', 0.55, stroke=2.4))
        fur_part(c, chest_pts(), 500, 800, 190, CREAM, down_out(500, 690, 0.9), self.seed + 3, flen=(14, 30),
                 edge=(12, 26), edge_dir=0.75)
        # neck shadow cast by the head
        c.drawOval(skia.Rect(330, 600, 670, 760), P('#3d2008', 0.45, blur=34))

    def _ear(self, c, side):
        pts = ear_pts(side)
        cx = 500 + side * -215
        fur_part(c, pts, cx, 460, 190, EAR, lambda x, y: 1.57 + side * -0.12 + 0.25 * math.sin(y / 30),
                 self.seed + 10 + side, flen=(16, 34), edge=(10, 26), edge_dir=0.7, ao=0.3)

    def _skull(self, c):
        fur_part(c, skull_pts(), 500, 430, 240, FUR, radial_from(500, 470), self.seed + 20, flen=(8, 18),
                 edge=(8, 20), edge_dir=0.35)
        # forehead highlight and brow bumps
        c.drawOval(skia.Rect(370, 260, 630, 400), P(shader=rad(500, 320, 150, [('#fff1d8', 0.30), ('#fff1d8', 0)])))
        for ex, ey in (EYE_L, EYE_R):
            c.drawOval(skia.Rect(ex - 52, ey - 66, ex + 52, ey - 22), P(shader=rad(ex, ey - 44, 55, [('#fae3bd', 0.45), ('#fae3bd', 0)])))
            c.drawOval(skia.Rect(ex - 46, ey - 36, ex + 46, ey + 38), P('#6b3d18', 0.22, blur=10))   # socket
        c.drawOval(skia.Rect(380, 470, 620, 640), P('#f6dcb2', 0.55, blur=24))
        # stop (dip between the eyes) and cheek shading
        c.drawOval(skia.Rect(478, 410, 522, 470), P('#7a4a22', 0.12, blur=12))

    def _chin(self, c):
        fur_part(c, chin_pts(), 500, 620, 80, CREAM, lambda x, y: 1.57, self.seed + 30, flen=(6, 13),
                 edge=(5, 12), edge_dir=0.7)
        c.drawOval(skia.Rect(440, 585, 560, 615), P('#5a3216', 0.45, blur=8))
        c.drawOval(skia.Rect(450, 615, 550, 660), P('#7a4a22', 0.30, blur=10))

    def _muzzle(self, c):
        pts = muzzle_pts()
        fur_part(c, pts, 500, 530, 120, CREAM, radial_from(500, 540), self.seed + 40, density=1.2, flen=(5, 11),
                 edge=(9, 20), edge_dir=0.6)
        # whisker dots
        rnd = random.Random(self.seed + 41)
        for side in (-1, 1):
            for k in range(9):
                x = 500 + side * rnd.uniform(52, 92)
                y = rnd.uniform(560, 592)
                c.drawCircle(x, y, 1.6, P('#8a5a34', 0.6))
        # nose
        n = skia.Path()
        nx, ny = NOSE
        n.moveTo(nx - 46, ny - 18)
        n.cubicTo(nx - 30, ny - 34, nx + 30, ny - 34, nx + 46, ny - 18)
        n.cubicTo(nx + 54, ny + 2, nx + 24, ny + 26, nx, ny + 32)
        n.cubicTo(nx - 24, ny + 26, nx - 54, ny + 2, nx - 46, ny - 18)
        n.close()
        c.drawPath(n, P('#2a160c', 0.5, blur=8))
        c.drawPath(n, P(shader=rad(nx - 10, ny - 16, 62, ['#5a4038', '#2b1e1b', '#120c0b'], [0, 0.5, 1])))
        rnd2 = random.Random(5)
        c.save()
        c.clipPath(n, skia.ClipOp.kIntersect, True)
        for _ in range(260):   # leathery texture
            x, y = nx + rnd2.uniform(-48, 48), ny + rnd2.uniform(-32, 32)
            c.drawCircle(x, y, rnd2.uniform(0.6, 1.6), P('#000000' if rnd2.random() < 0.6 else '#6d5550', 0.35))
        c.restore()
        for sx in (-1, 1):   # nostrils
            s = skia.Path()
            s.moveTo(nx + sx * 30, ny - 4)
            s.quadTo(nx + sx * 14, ny + 2, nx + sx * 12, ny + 14)
            s.quadTo(nx + sx * 22, ny + 6, nx + sx * 34, ny + 4)
            s.close()
            c.drawPath(s, P('#050303', 0.95))
        c.drawOval(skia.Rect(nx - 30, ny - 28, nx + 6, ny - 14), P('#ffffff', 0.55, blur=4))
        c.drawOval(skia.Rect(nx - 20, ny - 26, nx - 6, ny - 19), P('#ffffff', 0.8, blur=1.2))
        # philtrum + upper lip line
        s = skia.Path()
        s.moveTo(nx, ny + 30)
        s.lineTo(nx, ny + 58)
        c.drawPath(s, P('#3a2216', 0.85, stroke=3.2))
        for sx in (-1, 1):
            s = skia.Path()
            s.moveTo(nx, ny + 58)
            s.cubicTo(nx + sx * 20, ny + 72, nx + sx * 52, ny + 70, nx + sx * 70, ny + 56)
            c.drawPath(s, P('#3a2216', 0.85, stroke=3.4))
            c.drawPath(s, P('#3a2216', 0.25, stroke=9, blur=3))

    # ---------------- per frame ----------------
    def draw(self, c, st):
        """st: dict with tilt (deg), hx, hy, ear_l, ear_r (deg), blink 0..1, look (dx, dy), mouth 0..1,
        tail (deg), breathe 0..1, brow 0..1 (raised), emotion (str), blush (0..1), tongue (0..1)."""
        S = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kNone)
        L = self.L
        emo = st.get('emotion') or 'happy'
        c.drawImage(L['shadow'], 0, 0, S)
        c.save()
        c.translate(720, 1170)
        c.rotate(st.get('tail', 0))
        c.translate(-720, -1170)
        c.drawImage(L['tail'], 0, 0, S)
        c.restore()
        b = st.get('breathe', 0)
        chest_puff = 0.025 if emo == 'proud' else 0.0
        c.save()
        c.translate(500, 1210)
        c.scale(1 + 0.006 * b + chest_puff, 1 + 0.012 * b + chest_puff)
        c.translate(-500, -1210)
        c.drawImage(L['body'], 0, 0, S)
        c.restore()
        self._collar(c, st)
        if st.get('body_fx'):
            st['body_fx'](c)
        # head group
        c.save()
        c.translate(st.get('hx', 0), st.get('hy', 0) - 6 * b)
        c.translate(*NECK)
        c.rotate(st.get('tilt', 0))
        c.translate(-NECK[0], -NECK[1])
        c.drawImage(L['skull'], 0, 0, S)
        for key, side in (('ear_l', -1), ('ear_r', 1)):
            piv = (500 + side * -170, 318)
            c.save()
            c.translate(*piv)
            c.rotate(st.get(key, 0) * side * -1)
            c.translate(-piv[0], -piv[1])
            c.drawImage(L[key], 0, 0, S)
            c.restore()
        self._eyes(c, st)
        blush = float(st.get('blush', 0.0))
        if emo == 'heartwarming':
            blush = max(blush, 0.78)
        elif emo in ('proud', 'excited', 'happy'):
            blush = max(blush, 0.25 if emo == 'happy' else 0.45)
        if blush > 0.02:
            self._blush(c, blush)
        m = clamp(st.get('mouth', 0))
        tongue = float(st.get('tongue', 0.0))
        if emo in ('excited', 'zoomies') and m < 0.35:
            tongue = max(tongue, 0.85)
        if m > 0.02 or tongue > 0.05:
            self._mouth_inside(c, max(m, 0.32 * tongue), tongue=tongue, t=st.get('t', 0))
        c.save()
        c.translate(0, 34 * max(m, 0.22 * tongue))
        c.drawImage(L['chin'], 0, 0, S)
        c.restore()
        c.drawImage(L['muzzle'], 0, 0, S)
        if st.get('head_fx'):
            st['head_fx'](c)
        c.restore()

    def _blush(self, c, alpha):
        for sx in (-1, 1):
            bx = 500 + sx * 138
            by = 532
            c.drawOval(skia.Rect(bx - 40, by - 22, bx + 40, by + 22),
                       P('#ff7b96', 0.36 * clamp(alpha), blur=12))

    def _collar(self, c, st):
        s = skia.Path()
        s.moveTo(372, 676)
        s.quadTo(500, 740, 628, 676)
        c.drawPath(s, P('#5c0c14', 0.6, stroke=30, blur=3))
        c.drawPath(s, P(shader=lin(0, 670, 0, 720, ['#e0414f', '#a3121f']), stroke=24))
        c.drawPath(s, P('#ff8a92', 0.35, stroke=4))
        sw = 4 * math.sin(st.get('t', 0) * 3.1)
        c.drawCircle(500 + sw, 742, 22, P('#7a5a00', 0.5, blur=4))
        c.drawCircle(500 + sw, 738, 20, P(shader=rad(494 + sw, 730, 26, ['#fff2a8', '#f2c230', '#a87b05'])))
        c.drawCircle(500 + sw, 738, 20, P('#6b4d00', 0.6, stroke=2))

    def _eyes(self, c, st):
        bl = clamp(st.get('blink', 0))
        lx, ly = st.get('look', (0, 0))
        brow = st.get('brow', 0)
        emo = st.get('emotion') or 'happy'
        t = st.get('t', 0)

        # Proud / blissful curved happy eyes (^ ^) when not blinking
        if emo == 'proud' and bl < 0.7:
            for side, (ex, ey) in ((-1, EYE_L), (1, EYE_R)):
                s = skia.Path()
                s.moveTo(ex - 34, ey + 8)
                s.quadTo(ex, ey - 24, ex + 34, ey + 8)
                c.drawPath(s, P('#1c0f07', 0.95, stroke=9))
                c.drawPath(s, P('#5a3214', 0.4, stroke=14, blur=3))
                # happy raised brow
                b = skia.Path()
                by = ey - 54
                b.moveTo(ex - 26, by + 4)
                b.quadTo(ex, by - 10, ex + 26, by + 4)
                c.drawPath(b, P('#f3d09c', 0.45, stroke=10, blur=4))
            return

        if emo == 'side_eye':
            lx = 1.45 if lx >= 0 else -1.45
            ly = -0.15
            bl = max(bl, 0.38)
        elif emo == 'guilty':
            lx = 1.3 * math.sin(t * 2.6)
            ly = -0.35
        elif emo == 'puppy_eyes':
            ly = -0.25

        # Fully closed eyes (blink peak / deep sleepy): draw a soft closed eyelid curve instead of
        # leaving the dark eye rim as an empty outlined circle.
        if bl >= 0.7:
            for side, (ex, ey) in ((-1, EYE_L), (1, EYE_R)):
                s = skia.Path()
                s.moveTo(ex - 34, ey - 4)
                s.quadTo(ex, ey + 18, ex + 34, ey - 4)
                c.drawPath(s, P('#3a200e', 0.35, stroke=12, blur=3))
                c.drawPath(s, P('#1c0f07', 0.95, stroke=7))
                for k in (-1, 0, 1):   # tiny lashes on the closed lid
                    lx0 = ex + k * 16
                    ly0 = ey + 8 - abs(k) * 4
                    c.drawLine(lx0, ly0, lx0 + k * 5, ly0 + 11, P('#1c0f07', 0.8, stroke=3))
            return

        for side, (ex, ey) in ((-1, EYE_L), (1, EYE_R)):
            es = st.get('eye_scale', 1.0)
            if emo == 'puppy_eyes':
                es = max(es, 1.22)
            elif emo == 'dramatic':
                es = max(es, 1.24)
            elif emo in ('excited', 'zoomies'):
                es = max(es, 1.12)
            rx, ry = 38 * es, 31 * es
            # dark rim (dogs have pigmented eyelids)
            c.drawOval(skia.Rect(ex - rx - 5, ey - ry - 5, ex + rx + 5, ey + ry + 5), P('#1c0f07', 0.95))
            c.save()
            eye = skia.Path()
            eye.addOval(skia.Rect(ex - rx, ey - ry, ex + rx, ey + ry))
            c.clipPath(eye, skia.ClipOp.kIntersect, True)
            # sclera peek on side_eye / dramatic / guilty for hilarious comic readability
            if emo in ('side_eye', 'dramatic', 'guilty'):
                c.drawRect(skia.Rect(ex - rx, ey - ry, ex + rx, ey + ry), P('#f7f2ea'))
            else:
                c.drawRect(skia.Rect(ex - rx, ey - ry, ex + rx, ey + ry), P('#140a05'))
            ix, iy = ex + lx * 11, ey + ly * 7
            iris_r = 25 if emo == 'dramatic' else (33 if emo == 'puppy_eyes' else 31)
            c.drawCircle(ix, iy, iris_r, P(shader=rad(ix - 4, iy + 6, iris_r + 3, ['#8a5426', '#5a3214', '#2a160a', '#120804'], [0, 0.45, 0.8, 1])))
            rnd = random.Random(side)
            for k in range(40):   # iris fibres
                a = rnd.uniform(0, 2 * math.pi)
                c.drawLine(ix + math.cos(a) * 10, iy + math.sin(a) * 10, ix + math.cos(a) * (iris_r - 3), iy + math.sin(a) * (iris_r - 3),
                           P('#b57a3e' if k % 3 else '#2a1408', 0.18, stroke=1.2))
            pupil_r = 9 if emo == 'dramatic' else (18 if emo == 'puppy_eyes' else 15)
            c.drawCircle(ix, iy, pupil_r, P('#030202'))
            # wet shine: window reflection + small fill light
            c.drawOval(skia.Rect(ex - 24, ey - 24, ex - 4, ey - 8), P('#ffffff', 0.94, blur=1.4))
            c.drawOval(skia.Rect(ex - 30, ey - 28, ex + 4, ey - 2), P('#ffffff', 0.25, blur=6))
            c.drawCircle(ex + 14, ey + 14, 4.5, P('#ffffff', 0.6, blur=1.2))
            if emo in ('puppy_eyes', 'excited', 'heartwarming'):
                # extra glistening anime-puppy twin sparkle!
                c.drawCircle(ex - 16, ey + 10, 6.5, P('#ffffff', 0.88, blur=0.8))
                c.drawCircle(ex + 16, ey - 14, 5.0, P('#ffffff', 0.82, blur=0.8))
            if emo == 'puppy_eyes':
                # watery lower-rim shimmer
                c.drawOval(skia.Rect(ex - rx * 0.7, ey + ry * 0.45, ex + rx * 0.7, ey + ry * 1.05),
                           P('#dff4ff', 0.35, blur=5))
            c.drawOval(skia.Rect(ex - rx, ey + ry * 0.2, ex + rx, ey + ry * 1.2), P('#fff6ea', 0.10, blur=6))
            c.drawRect(skia.Rect(ex - rx, ey - ry, ex + rx, ey - ry + 16), P('#000000', 0.40, blur=6))
            # upper lid (blink / side_eye) in fur color
            lid_y = ey - ry - 2 + (2 * ry + 6) * bl + (-4 if brow > 0.5 else 0)
            lid = skia.Path()
            lid.moveTo(ex - rx - 8, ey - ry - 10)
            lid.lineTo(ex + rx + 8, ey - ry - 10)
            lid.lineTo(ex + rx + 8, lid_y - 4)
            lid.quadTo(ex, lid_y + (2 if emo == 'side_eye' else 10), ex - rx - 8, lid_y - 4)
            lid.close()
            c.drawPath(lid, P(shader=lin(0, ey - ry - 10, 0, lid_y + 8, ['#d9a266', '#b67b42'])))
            c.restore()
            # lid line
            if bl > 0.05:
                s = skia.Path()
                s.moveTo(ex - rx, lid_y + 1)
                s.quadTo(ex, lid_y + (4 if emo == 'side_eye' else 13), ex + rx, lid_y + 1)
                c.drawPath(s, P('#1c0f07', 0.95, stroke=4))
            # brow fur (emotion-specific expression)
            s = skia.Path()
            by = ey - 50 - 10 * brow
            if emo in ('puppy_eyes', 'guilty'):
                # upturned pleading inner eyebrows!
                s.moveTo(ex - 28 * side, by - 14)
                s.quadTo(ex, by - 4, ex + 28 * side, by + 12)
            elif emo == 'side_eye':
                # one arched skeptical brow, one flat
                arch = -14 if side == 1 else 4
                s.moveTo(ex - 28, by + 4)
                s.quadTo(ex, by + arch, ex + 28, by + 4)
            elif emo == 'confused':
                arch = -14 if side == -1 else 10
                s.moveTo(ex - 28, by + 4)
                s.quadTo(ex, by + arch, ex + 28, by + 2)
            else:
                s.moveTo(ex - 30 * side * -1 - 10, by + 6)
                s.quadTo(ex, by - 6, ex + 30 * side, by + 4)
            c.drawPath(s, P('#f3d09c', 0.48, stroke=11, blur=4))

    def _mouth_inside(self, c, m, tongue=0.0, t=0.0):
        nx, ny = NOSE
        top = ny + 58
        h = 10 + 46 * m
        r = skia.Rect(nx - 62, top - 6, nx + 62, top + h)
        c.drawOval(r, P('#2a0d0d'))
        c.drawOval(skia.Rect(nx - 50, top - 2, nx + 50, top + h * 0.6), P('#4a1616', 0.8))
        # tongue (longer & bouncy when panting/excited!)
        extra = 28 * clamp(tongue) + (4 * math.sin(t * 14) * clamp(tongue))
        c.drawOval(skia.Rect(nx - 38, top + h * 0.30, nx + 38, top + h + 12 + extra),
                   P(shader=rad(nx - 8, top + h * 0.6, 54 + extra * 0.5, ['#ffadb8', '#e66778', '#b03e4d'])))
        c.drawLine(nx, top + h * 0.42, nx, top + h + extra * 0.7, P('#a8404c', 0.6, stroke=2.4))
