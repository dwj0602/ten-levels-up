"""Episode 2 - every level of being a deep-sea diver."""
from engine import *
from scenekit import *

CORAL = '#ff6b5a'
TEAL = '#38c6d9'
WET = '#2b3446'
INK = '#05070d'
HULL = '#c9d2dc'


# ======================= small utilities =======================
def fit(s, size, maxw, f='anton'):
    while tw(s, size, f) > maxw and size > 18:
        size -= 2
    return size


def _pt(x0, y0, a, l):
    return x0 + math.sin(math.radians(a)) * l, y0 + math.cos(math.radians(a)) * l


def to_screen(x, y, h, rot, flip, lx, ly):
    s = h / 300.0
    lx, ly = lx * s, ly * s
    r = math.radians(rot)
    X = lx * math.cos(r) - ly * math.sin(r)
    Y = lx * math.sin(r) + ly * math.cos(r)
    return (x - X if flip else x + X), y + Y


def geom(kid):
    if kid:
        return dict(hipy=-110, neck=-196, sh_y=-184, tw=58, hr=40, leg=55)
    return dict(hipy=-126, neck=-226, sh_y=-212, tw=64, hr=34, leg=63)


def label_box(c, s, x, y, size=40, fg='#ffffff', bg='#0b1020', a=1.0, f='black', accent=None):
    w = tw(s, size, f)
    rrect(c, x - w / 2 - 22, y - size * 0.95, x + w / 2 + 22, y + size * 0.35, 12, P(bg, 0.86 * a))
    if accent:
        rrect(c, x - w / 2 - 22, y - size * 0.95, x + w / 2 + 22, y + size * 0.35, 12, P(accent, a, stroke=3))
    text(c, s, x, y, size, f, fg, a)


def big_num(c, s, x, y, size, a=1.0, color=YEL, sc=1.0):
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(sc, sc)
    text(c, s, 0, 0, size, 'anton', color, a, stroke=size * 0.06, stroke_col=INK, shadow=0.5)
    c.restore()


def slam(c, s, x, y, t_rel, size=120, color='#ffffff', rot=0):
    if t_rel < 0:
        return
    sc = lerp(1.7, 1.0, eout(t_rel / 0.18))
    a = clamp(t_rel / 0.08)
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(sc, sc)
    text(c, s, 0, 0, size, 'anton', color, a, stroke=size * 0.07, stroke_col=INK, shadow=0.6)
    c.restore()


def arrow(c, x0, y0, x1, y1, color=YEL, a=1.0, w=10, head=34):
    c.drawLine(x0, y0, x1, y1, P(color, a, stroke=w))
    ang = math.atan2(y1 - y0, x1 - x0)
    p = skia.Path()
    p.moveTo(x1 + math.cos(ang) * head * 0.6, y1 + math.sin(ang) * head * 0.6)
    p.lineTo(x1 + math.cos(ang + 2.5) * head, y1 + math.sin(ang + 2.5) * head)
    p.lineTo(x1 + math.cos(ang - 2.5) * head, y1 + math.sin(ang - 2.5) * head)
    p.close()
    c.drawPath(p, P(color, a))


def person_icon(c, x, y, s, color, a=1.0):
    c.drawCircle(x, y - 13 * s, 6 * s, P(color, a))
    rrect(c, x - 8 * s, y - 5 * s, x + 8 * s, y + 13 * s, 6 * s, P(color, a))


# ======================= water =======================
def sea(c, depth=0.0):
    """water from sunlit (0) to the black abyss (1)."""
    d = clamp(depth)
    top = mix('#46c0e4', '#06142a', d ** 0.55)
    mid = mix('#1679b5', '#030b19', d ** 0.5)
    bot = mix('#0a3f73', '#010308', d ** 0.45)
    vgrad(c, [top, mid, bot], [0, 0.5, 1])


_RAYS = [(random.Random(k).uniform(-250, W + 100), random.Random(k + 50).uniform(60, 170)) for k in range(9)]


def rays(c, st, a=0.08, color='#d8f6ff'):
    if a <= 0.004:
        return
    for i, (x, w) in enumerate(_RAYS):
        sway = 70 * math.sin(st * 0.45 + i * 1.7)
        p = skia.Path()
        p.moveTo(x + sway, -10)
        p.lineTo(x + sway + w, -10)
        p.lineTo(x + sway * 2 + w * 3 - 300, H)
        p.lineTo(x + sway * 2 - 300, H)
        p.close()
        c.drawPath(p, P(color, a * (0.7 + 0.3 * math.sin(st * 0.8 + i))))


def snow(c, t, n=60, seed=3, a=0.45, vy=-22, vx=5, rmax=2.6, region=(0, 0, W, H)):
    particles(c, t, n, seed, region, '#dfe9f5', a=a, rmin=0.8, rmax=rmax, vx=vx, vy=vy)


def bubbles(c, x, y, t, n=8, seed=0, life=2.2, rise=180, size=1.0, a=0.75, rate=1.0):
    rnd = random.Random(seed)
    for b in range(n):
        ph = rnd.random() * life
        age = (t * rate + ph) % life
        bx = x + (14 * math.sin(age * 4 + b) + rnd.uniform(-8, 8)) * size
        by = y - age * rise
        r = (3 + (b % 4) * 2.2) * size * (0.7 + age / life * 0.6)
        c.drawCircle(bx, by, r, P('#e6f7ff', a * (1 - age / life), stroke=max(1.2, 2.2 * size)))


def surface_band(c, st, y=0, a=0.35):
    for k in range(7):
        p = skia.Path()
        y0 = y + 14 + k * 16
        p.moveTo(-20, y0)
        for x in range(-20, W + 40, 40):
            p.lineTo(x, y0 + 7 * math.sin(x * 0.011 + st * 1.8 + k * 1.3))
        c.drawPath(p, P('#e9fbff', a * (1 - k / 8), stroke=3))


def beam(c, x, y, ang, L=900, spread=16, a=0.28, color='#fff4d6'):
    if a <= 0:
        return
    a0 = math.radians(ang - spread)
    a1 = math.radians(ang + spread)
    p = skia.Path()
    p.moveTo(x, y)
    p.lineTo(x + math.cos(a0) * L, y + math.sin(a0) * L)
    p.lineTo(x + math.cos(a1) * L, y + math.sin(a1) * L)
    p.close()
    c.drawPath(p, P(shader=rad(x, y, L, [(color, a), (color, a * 0.4), (color, 0)], [0, 0.45, 1])))


def seabed(c, y=820, color='#1a1712', seed=4, st=0.0, lit=0.0, litx=960):
    p = skia.Path()
    p.moveTo(-20, H + 20)
    x = -20
    while x <= W + 40:
        p.lineTo(x, y + 18 * math.sin(x * 0.006 + seed) + 9 * math.sin(x * 0.019 + seed * 2))
        x += 30
    p.lineTo(W + 40, H + 20)
    p.close()
    c.drawPath(p, P(color))
    if lit > 0:
        c.drawPath(p, P(shader=rad(litx, y + 40, 520, [('#b9a888', 0.55 * lit), ('#b9a888', 0)])))


# ======================= the diver =======================
def diver(c, x, y, h, t=0.0, rot=90, flip=False, pose=None, kid=False, body=WET, fins=CORAL, tank=YEL,
          view='side', helmet=False, kick=1.0, mask=True, mask_k=1.0, alpha=1.0, hose=True, beanie=None):
    """scuba (or helmet) diver built on engine.person. rot=90: swimming right, belly down. (x,y) = feet origin."""
    g = geom(kid)
    hy = g['neck'] - g['hr'] + 6
    hr = g['hr']
    if pose is None:
        s = math.sin(t * 2 * math.pi * 1.0) * kick
        pose = dict(larm=14, larm2=8, rarm=-12, rarm2=-6, lleg=4 + 13 * s, lleg2=8 + 22 * s,
                    rleg=4 - 13 * s, rleg2=8 - 22 * s)
    pz = dict(DEFAULT_POSE)
    pz.update(pose)
    if alpha < 1:
        c.saveLayerAlpha(None, int(255 * clamp(alpha)))

    def tf():
        c.save()
        c.translate(x, y)
        if flip:
            c.scale(-1, 1)
        c.rotate(rot)
        c.scale(h / 300.0, h / 300.0)

    if tank:
        tf()
        tx0, tx1 = -g['tw'] / 2 - 30, -g['tw'] / 2 + 12
        if helmet:
            tx0, tx1 = -g['tw'] / 2 - 20, -g['tw'] / 2 + 8
        y0 = g['neck'] - 2
        y1 = g['hipy'] - (6 if not helmet else 30)
        rrect(c, tx0, y0, tx1, y1, 15, P(shader=lin(tx0, 0, tx1, 0, [mix(tank, '#ffffff', 0.4), tank, mix(tank, '#000000', 0.4)], [0, 0.45, 1])))
        rrect(c, (tx0 + tx1) / 2 - 7, y0 - 15, (tx0 + tx1) / 2 + 7, y0 + 1, 3, P('#3a4152'))
        c.restore()
    c.save()
    if flip:
        c.translate(x, y)
        c.scale(-1, 1)
        c.translate(-x, -y)
    person(c, x, y, h, pose=pz, kid=kid, body=body, rot=rot)
    c.restore()
    tf()
    if fins:
        for side, a1k, a2k in ((-1, 'lleg', 'lleg2'), (1, 'rleg', 'rleg2')):
            x0, y0 = side * g['tw'] * 0.18, g['hipy']
            x1, y1 = _pt(x0, y0, pz[a1k], g['leg'] + 2)
            x2, y2 = _pt(x1, y1, pz[a2k], g['leg'])
            ang = pz[a2k]
            fx, fy = _pt(x2, y2, ang, 66)
            nx, ny = math.cos(math.radians(ang)) * 15, -math.sin(math.radians(ang)) * 15
            p = skia.Path()
            p.moveTo(x2 - nx * 0.7, y2 - ny * 0.7)
            p.lineTo(fx - nx * 1.5, fy - ny * 1.5)
            p.lineTo(fx + nx * 1.5, fy + ny * 1.5)
            p.lineTo(x2 + nx * 0.7, y2 + ny * 0.7)
            p.close()
            c.drawPath(p, P(fins if side > 0 else mix(fins, '#000000', 0.3)))
    if helmet:
        R = hr * 1.5
        rrect(c, -g['tw'] * 0.5, g['neck'] - 8, g['tw'] * 0.5, g['neck'] + 14, 7, P('#2b3142'))
        c.drawCircle(0, hy - 2, R, P(shader=rad(-R * 0.3, hy - R * 0.55, R * 1.7, ['#fff1a8', '#f2b81c', '#9c6b08'], [0, 0.5, 1])))
        if view == 'side':
            rrect(c, R * 0.12, hy - R * 0.5, R * 0.98, hy + R * 0.32, 12, P('#14202e'))
            rrect(c, R * 0.24, hy - R * 0.38, R * 0.86, hy + R * 0.2, 9, P(shader=lin(0, hy - R * 0.4, 0, hy + R * 0.2, ['#5a7d96', '#16283a'])))
            c.drawCircle(R * 0.55, hy + R * 0.62, R * 0.2, P('#2b3142'))
        else:
            rrect(c, -R * 0.6, hy - R * 0.5, R * 0.6, hy + R * 0.32, 14, P('#14202e'))
            rrect(c, -R * 0.48, hy - R * 0.38, R * 0.48, hy + R * 0.2, 10, P(shader=lin(0, hy - R * 0.4, 0, hy + R * 0.2, ['#5a7d96', '#16283a'])))
        c.drawOval(skia.Rect(-R * 0.55, hy - R * 0.85, -R * 0.1, hy - R * 0.55), P('#ffffff', 0.35))
        c.drawCircle(0, hy - 2, R, P('#7a5508', stroke=4))
    elif mask:
        k = mask_k
        if view == 'side':
            rrect(c, hr * 0.1, hy - hr * 0.6 * k, hr * (0.1 + 1.02 * k), hy + hr * 0.2 * k, 9, P('#1b2a3d'))
            rrect(c, hr * 0.24, hy - hr * 0.48 * k, hr * (0.1 + 0.9 * k), hy + hr * 0.08 * k, 7,
                  P(shader=lin(0, hy - hr * 0.5, 0, hy, ['#8fdcff', '#1d4f7a'])))
            c.drawLine(-hr * 0.95, hy - hr * 0.25, hr * 0.15, hy - hr * 0.25, P('#1b2a3d', stroke=7))
            if hose:
                c.drawCircle(hr * 0.78, hy + hr * 0.55, 9, P('#2b3142'))
                hp = skia.Path()
                hp.moveTo(hr * 0.78, hy + hr * 0.55)
                hp.cubicTo(hr * 0.3, hy + hr * 1.7, -g['tw'] * 0.9, g['neck'] + 12, -g['tw'] / 2 - 9, g['neck'] - 12)
                c.drawPath(hp, P('#2b3142', stroke=5))
        else:
            rrect(c, -hr * 0.78 * k, hy - hr * 0.58 * k, hr * 0.78 * k, hy + hr * 0.2 * k, 10, P('#1b2a3d'))
            rrect(c, -hr * 0.64 * k, hy - hr * 0.45 * k, hr * 0.64 * k, hy + hr * 0.07 * k, 8,
                  P(shader=lin(0, hy - hr * 0.5, 0, hy, ['#8fdcff', '#1d4f7a'])))
            c.drawLine(-hr * 0.98, hy - hr * 0.2, -hr * 0.78 * k, hy - hr * 0.2, P('#1b2a3d', stroke=7))
            c.drawLine(hr * 0.78 * k, hy - hr * 0.2, hr * 0.98, hy - hr * 0.2, P('#1b2a3d', stroke=7))
            if hose:
                c.drawCircle(0, hy + hr * 0.55, 10, P('#2b3142'))
    if beanie:
        c.drawArc(skia.Rect(-hr * 1.02, hy - hr * 1.05, hr * 1.02, hy + hr * 0.6), 180, 180, True, P(beanie))
        rrect(c, -hr * 1.05, hy - hr * 0.32, hr * 1.05, hy - hr * 0.08, 6, P(mix(beanie, '#000000', 0.25)))
        c.drawCircle(0, hy - hr * 1.05, hr * 0.22, P(mix(beanie, '#ffffff', 0.3)))
    c.restore()
    if alpha < 1:
        c.restore()


def helmet_top(x, y, h, rot=90, flip=False, kid=False):
    g = geom(kid)
    hy = g['neck'] - g['hr'] + 6
    R = g['hr'] * 1.5
    return to_screen(x, y, h, rot, flip, -R * 0.7, hy - R * 0.5)


def umbilical(c, x0, y0, x1, y1, sag=60, color=YEL, w=7, a=1.0):
    p = skia.Path()
    p.moveTo(x0, y0)
    p.cubicTo(x0 + (x1 - x0) * 0.3, y0 + sag, x0 + (x1 - x0) * 0.7, y1 + sag * 0.5, x1, y1)
    c.drawPath(p, P(color, a, stroke=w))


# ======================= vehicles and props =======================
def sub_alvin(c, x, y, s=1.0, t=0.0, lights=1.0, flip=False):
    """white research sub with a red sail; front (sphere) faces +x."""
    c.save()
    c.translate(x, y)
    c.scale(-s if flip else s, s)
    if lights > 0:
        beam(c, 210, 40, 22, 1100, 15, 0.26 * lights)
        beam(c, 190, 55, 50, 900, 13, 0.18 * lights)
    rrect(c, -300, 60, 160, 92, 10, P('#d6a21c'))
    for k in range(9):
        c.drawLine(-290 + k * 50, 62, -290 + k * 50, 90, P('#8a6510', stroke=4))
    body = skia.Path()
    body.moveTo(-290, -10)
    body.cubicTo(-290, -78, -200, -92, -40, -92)
    body.lineTo(120, -92)
    body.cubicTo(230, -92, 260, -30, 250, 20)
    body.cubicTo(240, 62, 200, 70, 140, 70)
    body.lineTo(-230, 70)
    body.cubicTo(-280, 70, -290, 40, -290, -10)
    body.close()
    c.drawPath(body, P(shader=lin(0, -92, 0, 70, ['#ffffff', '#e7ebf0', '#a9b2bf'], [0, 0.5, 1])))
    sail = skia.Path()
    sail.moveTo(-170, -90)
    sail.lineTo(-130, -170)
    sail.lineTo(10, -170)
    sail.lineTo(40, -90)
    sail.close()
    c.drawPath(sail, P(shader=lin(0, -170, 0, -90, ['#ff6a4d', '#c7321f'])))
    c.drawCircle(150, 22, 58, P('#8f99a8'))
    c.drawCircle(150, 22, 48, P(shader=rad(150, 22, 48, ['#d9eef8', '#5b6f82', '#22303f'], [0, 0.6, 1])))
    for (px, py, r) in ((176, 38, 11), (140, 44, 9), (186, 8, 8)):
        c.drawCircle(px, py, r, P('#0d1622'))
        c.drawCircle(px - 2, py - 2, r * 0.4, P('#ffffff', 0.5))
    for k in range(3):
        rrect(c, -330, -40 + k * 34, -292, -20 + k * 34, 6, P('#4a5466'))
    c.drawLine(200, 64, 250, 96, P('#5b6577', stroke=10))
    c.drawLine(250, 96, 290, 80, P('#5b6577', stroke=8))
    if lights > 0:
        for (lx, ly) in ((222, 40), (196, 58)):
            c.drawCircle(lx, ly, 16, P('#fff7da', 0.5 * lights, blur=10))
            c.drawCircle(lx, ly, 6, P('#ffffff', lights))
    c.restore()


def sub_deep(c, x, y, s=1.0, t=0.0, lights=1.0, flip=False):
    """full-ocean-depth sub: tall float with a titanium sphere underneath; front faces +x."""
    c.save()
    c.translate(x, y)
    c.scale(-s if flip else s, s)
    if lights > 0:
        beam(c, 120, 150, 70, 1000, 15, 0.3 * lights)
        beam(c, 120, 150, 35, 1000, 12, 0.2 * lights)
    float_ = skia.Path()
    float_.moveTo(-220, 60)
    float_.lineTo(-200, -170)
    float_.cubicTo(-190, -230, 160, -230, 180, -170)
    float_.lineTo(210, 60)
    float_.close()
    c.drawPath(float_, P(shader=lin(-220, 0, 210, 0, ['#ffd25c', '#f2a516', '#b57206'], [0, 0.5, 1])))
    rrect(c, -200, -40, 190, -10, 6, P('#ffffff', 0.85))
    for k in range(4):
        rrect(c, -150 + k * 85, -160, -110 + k * 85, -110, 6, P('#3a2a10', 0.25))
    rrect(c, -170, 60, 180, 96, 8, P('#2c3240'))
    c.drawCircle(10, 150, 82, P(shader=rad(-20, 120, 120, ['#f2f5f8', '#a8b1bd', '#5d6675'], [0, 0.55, 1])))
    for (px, py, r) in ((70, 160, 13), (40, 190, 10), (78, 124, 9)):
        c.drawCircle(px, py, r, P('#0a121d'))
        c.drawCircle(px - 3, py - 3, r * 0.35, P('#ffffff', 0.55))
    for sx in (-240, 230):
        rrect(c, sx - 16, -60, sx + 16, 20, 8, P('#3b4252'))
    if lights > 0:
        c.drawCircle(120, 150, 18, P('#fff7da', 0.5 * lights, blur=10))
        c.drawCircle(120, 150, 7, P('#ffffff', lights))
    c.restore()


def bathyscaphe(c, x, y, s=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -330, -90, 330, 40, 65, P(shader=lin(0, -90, 0, 40, ['#8c97a6', '#525c6b'])))
    rrect(c, -60, -150, 60, -88, 14, P('#5d6777'))
    c.drawCircle(0, 100, 62, P(shader=rad(-20, 80, 90, ['#c4ccd6', '#6b7584'])))
    c.drawCircle(30, 108, 9, P('#0a121d'))
    c.restore()


def boat(c, x, y, s=1.0, rock=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rock)
    c.scale(s, s)
    hull = skia.Path()
    hull.moveTo(-300, -40)
    hull.lineTo(320, -40)
    hull.lineTo(260, 40)
    hull.lineTo(-250, 40)
    hull.close()
    c.drawPath(hull, P(shader=lin(0, -40, 0, 40, ['#ffffff', '#cfd6df'])))
    c.drawRect(skia.Rect(-280, -14, 300, 2), P('#1f6fb8'))
    rrect(c, -60, -140, 170, -40, 12, P('#f4f6f9'))
    for k in range(3):
        rrect(c, -40 + k * 70, -122, 0 + k * 70, -88, 6, P('#22324a'))
    c.drawLine(-280, -40, -280, -90, P('#9aa3b1', stroke=6))
    c.drawLine(-280, -90, -180, -90, P('#9aa3b1', stroke=6))
    c.restore()


def platform(c, x, y, s=1.0, legs_to=None, lights=0.0):
    """oil platform; (x,y) = deck centre at the waterline. legs_to = y where legs end (screen)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    bottom = ((legs_to - y) / s) if legs_to else 260
    for lx in (-260, -90, 90, 260):
        c.drawLine(lx, -120, lx * 1.12, bottom, P('#3c4250', stroke=18))
    yy = 0
    while yy < bottom - 40:
        c.drawLine(-260 * (1 + 0.12 * yy / bottom), yy, 260 * (1 + 0.12 * yy / bottom), yy + 110, P('#3c4250', stroke=7))
        c.drawLine(260 * (1 + 0.12 * yy / bottom), yy, -260 * (1 + 0.12 * yy / bottom), yy + 110, P('#3c4250', stroke=7))
        yy += 110
    rrect(c, -330, -170, 330, -110, 6, P('#5a6272'))
    rrect(c, -300, -260, 40, -170, 6, P('#e3a326'))
    rrect(c, 60, -230, 300, -170, 6, P('#d8dde4'))
    tower = skia.Path()
    tower.moveTo(120, -230)
    tower.lineTo(170, -470)
    tower.lineTo(220, -230)
    c.drawPath(tower, P('#5a6272', stroke=8))
    for k in range(5):
        yk = -230 - k * 48
        xk = 120 + k * 10
        c.drawLine(xk, yk, 340 - xk, yk - 48, P('#5a6272', stroke=4))
    c.drawCircle(-200, -275, 42, P('#3c4250'))
    c.drawCircle(-200, -275, 34, P('#d8dde4'))
    text(c, 'H', -200, -262, 40, 'anton', '#3c4250')
    if lights > 0:
        for (lx, ly) in ((-280, -175), (300, -175), (170, -470), (-20, -265)):
            c.drawCircle(lx, ly, 6, P('#fff1c2', lights))
            c.drawCircle(lx, ly, 24, P('#ffd27a', 0.35 * lights, blur=10))
    c.restore()


def helicopter(c, x, y, s=1.0, t=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawLine(-60, 0, -260, -14, P('#e3e8ee', stroke=16))
    c.drawLine(-250, -14, -270, -60, P('#e3e8ee', stroke=10))
    c.drawOval(skia.Rect(-110, -55, 110, 50), P(shader=lin(0, -55, 0, 50, ['#ffffff', '#c3ccd8'])))
    c.drawRect(skia.Rect(-120, 10, 40, 22), P('#e0463d'))
    p = skia.Path()
    p.moveTo(40, -45)
    p.cubicTo(95, -40, 112, -5, 105, 10)
    p.lineTo(40, 10)
    p.close()
    c.drawPath(p, P('#22324a'))
    c.drawLine(-70, 62, 70, 62, P('#3c4250', stroke=6))
    c.drawLine(-40, 50, -40, 62, P('#3c4250', stroke=5))
    c.drawLine(40, 50, 40, 62, P('#3c4250', stroke=5))
    c.drawLine(0, -55, 0, -72, P('#3c4250', stroke=8))
    sp = math.sin(t * 40)
    c.drawLine(-250 * abs(sp) - 20, -74, 250 * abs(sp) + 20, -74, P('#2b3142', 0.8, stroke=7))
    c.drawOval(skia.Rect(-260, -80, 260, -68), P('#2b3142', 0.18))
    c.restore()


def dive_ship(c, x, y, s=1.0, cut=False):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    hull = skia.Path()
    hull.moveTo(-520, -60)
    hull.lineTo(560, -60)
    hull.lineTo(500, 70)
    hull.lineTo(-480, 70)
    hull.close()
    c.drawPath(hull, P(shader=lin(0, -60, 0, 70, ['#e85a3c', '#a83420'])))
    c.drawRect(skia.Rect(-520, -60, 560, -40), P('#f2f4f7'))
    rrect(c, 230, -220, 470, -60, 10, P('#f2f4f7'))
    for k in range(4):
        rrect(c, 250 + k * 55, -195, 285 + k * 55, -165, 5, P('#22324a'))
    c.drawLine(-380, -60, -300, -330, P('#f2b81c', stroke=14))
    c.drawLine(-300, -330, -120, -330, P('#f2b81c', stroke=12))
    if cut:
        rrect(c, -230, -150, 130, -62, 40, P('#8b95a5'))
        rrect(c, -230, -150, 130, -62, 40, P('#5d6777', stroke=6))
    c.restore()


def bell(c, x, y, s=1.0, light=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawLine(0, -110, 0, -2000, P('#9aa3b1', stroke=5))
    for sx in (-1, 1):
        c.drawLine(sx * 120, -70, sx * 120, 120, P('#f2b81c', stroke=14))
    c.drawLine(-120, -70, 120, -70, P('#f2b81c', stroke=12))
    c.drawLine(-120, 120, 120, 120, P('#f2b81c', stroke=12))
    c.drawCircle(0, 25, 95, P(shader=rad(-30, -5, 140, ['#eef2f6', '#a3adba', '#5b6574'], [0, 0.55, 1])))
    c.drawCircle(0, 25, 34, P('#11202f'))
    c.drawCircle(0, 25, 34, P('#5b6574', stroke=8))
    if light > 0:
        c.drawCircle(0, 25, 26, P('#ffd98a', 0.6 * light))
    c.restore()


def chamber(c, x, y, w=760, h=300, inside=None):
    rrect(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, h / 2, P(shader=lin(0, y - h / 2, 0, y + h / 2, ['#c9d1db', '#8e98a6', '#5d6777'], [0, 0.5, 1])))
    rrect(c, x - w / 2 + 22, y - h / 2 + 22, x + w / 2 - 22, y + h / 2 - 22, h / 2 - 22, P('#26303f'))
    if inside:
        c.save()
        rr = skia.RRect.MakeRectXY(skia.Rect(x - w / 2 + 22, y - h / 2 + 22, x + w / 2 - 22, y + h / 2 - 22), h / 2 - 22, h / 2 - 22)
        c.clipRRect(rr, doAntiAlias=True)
        c.drawRect(skia.Rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2), P(shader=lin(0, y - h / 2, 0, y + h / 2, ['#d9c9a8', '#a8946d'])))
        inside()
        c.restore()
    for k in range(5):
        xx = x - w / 2 + 60 + k * (w - 120) / 4
        c.drawCircle(xx, y - h / 2 + 11, 5, P('#5d6777'))
        c.drawCircle(xx, y + h / 2 - 11, 5, P('#5d6777'))


def gauge(c, x, y, r, frac, label='', unit='', val='', red_from=None, color=YEL):
    c.drawCircle(x, y, r + 14, P('#1b2130'))
    c.drawCircle(x, y, r, P(shader=rad(x, y - r * 0.3, r * 1.3, ['#ffffff', '#dfe4ea'])))
    a0, sweep = 135, 270
    if red_from is not None:
        c.drawArc(skia.Rect(x - r * 0.82, y - r * 0.82, x + r * 0.82, y + r * 0.82), a0 + sweep * red_from, sweep * (1 - red_from), False, P('#e0463d', stroke=r * 0.1, cap='butt'))
    for k in range(11):
        a = math.radians(a0 + sweep * k / 10)
        c.drawLine(x + math.cos(a) * r * 0.9, y + math.sin(a) * r * 0.9, x + math.cos(a) * r * 0.74, y + math.sin(a) * r * 0.74, P('#1b2130', stroke=r * 0.035))
    a = math.radians(a0 + sweep * clamp(frac))
    c.drawLine(x, y, x + math.cos(a) * r * 0.78, y + math.sin(a) * r * 0.78, P('#e0463d', stroke=r * 0.06))
    c.drawCircle(x, y, r * 0.09, P('#1b2130'))
    if val:
        text(c, val, x, y + r * 0.55, r * 0.3, 'anton', '#1b2130')
    if label:
        text(c, label, x, y - r * 0.3, r * 0.14, 'black', '#5d6777')


def depth_box(c, x, y, val, unit='m', label='DEPTH', size=92, a=1.0, col=YEL):
    if a <= 0:
        return
    s = '{:,.0f} {}'.format(val, unit) if isinstance(val, (int, float)) else str(val)
    w = max(tw(s, size, 'anton'), tw(label, size * 0.3, 'black')) + 60
    rrect(c, x - w / 2, y - size * 1.35, x + w / 2, y + size * 0.3, 18, P('#04070f', 0.72 * a))
    text(c, label, x, y - size * 1.0, size * 0.3, 'black', '#9fb4cc', a)
    text(c, s, x, y, size, 'anton', col, a)


# ======================= creatures =======================
def turtle(c, x, y, s=1.0, t=0.0, flip=False):
    c.save()
    c.translate(x, y)
    c.scale(-s if flip else s, s)
    fl = math.sin(t * 2.4) * 18
    for (fx, fy, ang, L) in ((70, 40, 40 + fl, 120), (-90, 45, 150 - fl * 0.5, 70)):
        c.save()
        c.translate(fx, fy)
        c.rotate(ang)
        c.drawOval(skia.Rect(0, -18, L, 18), P('#5f8a4a'))
        c.restore()
    c.drawOval(skia.Rect(-150, -80, 130, 70), P(shader=lin(0, -80, 0, 70, ['#9a7a3a', '#5c4520'])))
    for (hx, hy) in ((-70, -20), (0, -35), (65, -15), (-40, 30), (30, 25)):
        p = skia.Path()
        for k in range(6):
            a = math.radians(k * 60)
            px, py = hx + math.cos(a) * 30, hy + math.sin(a) * 26
            (p.moveTo if k == 0 else p.lineTo)(px, py)
        p.close()
        c.drawPath(p, P('#3e2e14', 0.6, stroke=4))
    c.drawOval(skia.Rect(-150, 40, 130, 82), P('#d9c48a'))
    c.drawOval(skia.Rect(120, -30, 210, 30), P('#6f9a58'))
    c.drawCircle(185, -8, 6, P('#111111'))
    for (fx, fy, ang, L) in ((60, 50, 25 + fl, 130), (-100, 55, 160 - fl * 0.5, 80)):
        c.save()
        c.translate(fx, fy)
        c.rotate(ang)
        c.drawOval(skia.Rect(0, -20, L, 20), P('#6f9a58'))
        c.restore()
    c.restore()


def snailfish(c, x, y, s=1.0, t=0.0, a=1.0, flip=False):
    c.save()
    c.translate(x, y)
    c.scale(-s if flip else s, s)
    wig = math.sin(t * 5)
    body = skia.Path()
    body.moveTo(120, 0)
    body.cubicTo(120, -60, 40, -70, -20, -45)
    body.cubicTo(-120, -20, -200, -8 + wig * 10, -260, wig * 22)
    body.cubicTo(-200, 14 + wig * 10, -120, 30, -20, 45)
    body.cubicTo(40, 70, 120, 60, 120, 0)
    body.close()
    fin = skia.Path()
    fin.moveTo(30, -55)
    fin.cubicTo(-60, -95, -180, -40 + wig * 8, -265, wig * 22)
    fin.cubicTo(-180, 40 + wig * 8, -60, 95, 30, 55)
    fin.close()
    c.drawPath(fin, P('#f3d3dd', 0.35 * a))
    c.drawPath(body, P(shader=lin(-260, 0, 120, 0, [('#f7dbe4', 0.55 * a), ('#f0c4d2', 0.85 * a), ('#fbe3ea', 0.95 * a)])))
    c.drawCircle(78, -14, 9, P('#3a2a33', 0.9 * a))
    c.drawPath(body, P('#ffffff', 0.35 * a, stroke=2))
    c.restore()


def amphipod(c, x, y, s=1.0, t=0.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.rotate(math.sin(t * 3 + x) * 12)
    for k in range(5):
        c.drawOval(skia.Rect(-26 + k * 10, -10 + abs(k - 2) * 1.5, -8 + k * 10, 10 - abs(k - 2) * 1.5), P('#f2e6d0', 0.85 * a))
    for k in range(4):
        c.drawLine(-18 + k * 10, 6, -24 + k * 10 + 4 * math.sin(t * 9 + k), 18, P('#e6d6b8', 0.7 * a, stroke=1.6))
    c.drawLine(24, -4, 40, -16, P('#e6d6b8', 0.7 * a, stroke=1.4))
    c.restore()


def tubeworms(c, x, y, t, n=7, s=1.0, seed=2):
    rnd = random.Random(seed)
    for k in range(n):
        bx = x + (k - n / 2) * 34 * s + rnd.uniform(-8, 8)
        hgt = rnd.uniform(220, 330) * s
        sway = math.sin(t * 1.3 + k) * 14 * s
        p = skia.Path()
        p.moveTo(bx, y)
        p.cubicTo(bx, y - hgt * 0.4, bx + sway * 0.5, y - hgt * 0.7, bx + sway, y - hgt)
        c.drawPath(p, P('#e9e4d6', stroke=20 * s))
        c.drawPath(p, P('#b7b0a0', stroke=4 * s))
        c.drawCircle(bx + sway, y - hgt - 6 * s, 22 * s, P('#e8352b'))
        c.drawCircle(bx + sway - 6 * s, y - hgt - 12 * s, 8 * s, P('#ff8a7a', 0.7))


def chimney(c, x, y, t, s=1.0, plume=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for k in range(26):
        rnd = random.Random(k)
        age = (t * 0.35 + rnd.random()) % 1.0
        px = 10 + math.sin(age * 5 + k) * 40 * age + rnd.uniform(-20, 20) * age
        py = -330 - age * 640
        r = 30 + age * 150
        c.drawCircle(px, py, r, P(mix('#15120f', '#3b3630', age), 0.85 * (1 - age) * plume))
    ch = skia.Path()
    ch.moveTo(-120, 0)
    ch.cubicTo(-90, -120, -70, -220, -40, -330)
    ch.lineTo(50, -330)
    ch.cubicTo(70, -220, 100, -110, 130, 0)
    ch.close()
    c.drawPath(ch, P(shader=lin(-120, 0, 130, 0, ['#4a3a2c', '#2a211a', '#16110d'], [0, 0.5, 1])))
    for (bx, by, r) in ((-70, -120, 26), (60, -70, 30), (-30, -230, 18), (40, -260, 16), (-90, -40, 34)):
        c.drawCircle(bx, by, r, P('#3c2f24'))
    c.drawOval(skia.Rect(-45, -345, 55, -320), P('#ff8a2a', 0.8))
    c.drawCircle(5, -335, 60, P('#ff7a1a', 0.25, blur=20))
    c.restore()


def plastic_bag(c, x, y, s=1.0, t=0.0, a=1.0):
    """crumpled supermarket-style bag lying on its side, handles as loops."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.rotate(-6 + math.sin(t * 0.7) * 2)
    for hx in (-55, 45):
        c.drawArc(skia.Rect(hx - 40, -195, hx + 40, -45), 180, 180, False, P('#f4f8fa', 0.75 * a, stroke=13))
    bag = skia.Path()
    bag.moveTo(-150, 40)
    bag.cubicTo(-165, -10, -130, -95, -100, -125)
    bag.lineTo(-20, -112)
    bag.lineTo(15, -128)
    bag.lineTo(95, -118)
    bag.cubicTo(135, -85, 170, -5, 150, 45)
    bag.cubicTo(70, 72, -70, 74, -150, 40)
    bag.close()
    c.drawPath(bag, P(shader=lin(-150, -120, 150, 60, [('#ffffff', 0.85 * a), ('#dfe8ee', 0.6 * a), ('#c6d3dc', 0.75 * a)])))
    for (x0, y0, x1, y1, x2, y2) in ((-110, -90, -80, -20, -100, 40), (-40, -100, -10, -30, -30, 50), (40, -105, 20, -40, 50, 50),
                                     (100, -90, 120, -20, 110, 40), (-130, -20, -40, 0, 60, -30)):
        p = skia.Path()
        p.moveTo(x0, y0)
        p.quadTo(x1, y1, x2, y2)
        c.drawPath(p, P('#9fb0bd', 0.55 * a, stroke=3))
    c.drawPath(bag, P('#ffffff', 0.9 * a, stroke=3))
    c.drawOval(skia.Rect(-60, -70, 20, -40), P('#ffffff', 0.5 * a))
    c.restore()


def coral(c, x, y, s, kind, col, t=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if kind == 0:
        for k in range(5):
            ang = -60 + k * 30 + math.sin(t + k) * 3
            p = skia.Path()
            p.moveTo(0, 0)
            ex, ey = math.sin(math.radians(ang)) * 120, -math.cos(math.radians(ang)) * 120
            p.quadTo(ex * 0.3, ey * 0.6, ex, ey)
            c.drawPath(p, P(col, stroke=22))
            c.drawCircle(ex, ey, 14, P(mix(col, '#ffffff', 0.3)))
    elif kind == 1:
        c.drawArc(skia.Rect(-110, -100, 110, 100), 180, 180, True, P(col))
        for k in range(6):
            c.drawArc(skia.Rect(-90 + k * 6, -80 + k * 12, 90 - k * 6, 80 - k * 12), 190, 160, False, P(mix(col, '#000000', 0.25), stroke=5))
    else:
        for k in range(7):
            sway = math.sin(t * 1.5 + k) * 12
            p = skia.Path()
            p.moveTo(-60 + k * 20, 0)
            p.cubicTo(-60 + k * 20, -60, -60 + k * 20 + sway, -100, -60 + k * 20 + sway * 1.5, -150)
            c.drawPath(p, P(col, stroke=9))
    c.restore()


def fish_school(c, t, x0, y0, n=14, seed=8, color='#ffd166', s=1.0, vx=60):
    rnd = random.Random(seed)
    for k in range(n):
        fx = (x0 + rnd.uniform(-220, 220) + t * vx) % (W + 400) - 200
        fy = y0 + rnd.uniform(-90, 90) + 10 * math.sin(t * 2 + k)
        sz = rnd.uniform(0.7, 1.2) * s
        p = skia.Path()
        p.moveTo(fx + 22 * sz, fy)
        p.quadTo(fx, fy - 12 * sz, fx - 18 * sz, fy)
        p.quadTo(fx, fy + 12 * sz, fx + 22 * sz, fy)
        p.close()
        c.drawPath(p, P(color, 0.9))
        t_ = skia.Path()
        t_.moveTo(fx - 16 * sz, fy)
        t_.lineTo(fx - 30 * sz, fy - 9 * sz)
        t_.lineTo(fx - 30 * sz, fy + 9 * sz)
        t_.close()
        c.drawPath(t_, P(color, 0.9))


# ======================= charts / misc =======================
def building(c, x, base, w, hgt, floors, a=1.0, col='#2a3550', win='#ffd27a'):
    c.drawRect(skia.Rect(x - w / 2, base - hgt, x + w / 2, base), P(col, a))
    fh = hgt / floors
    for k in range(floors):
        yy = base - (k + 1) * fh
        c.drawLine(x - w / 2, yy, x + w / 2, yy, P('#000000', 0.25 * a, stroke=max(1, fh * 0.08)))
        if fh > 9:
            for j in range(3):
                rrect(c, x - w / 2 + 10 + j * (w - 20) / 3, yy + fh * 0.25, x - w / 2 + 4 + (j + 1) * (w - 20) / 3, yy + fh * 0.7, 2, P(win, 0.6 * a))


def tank_icon(c, x, y, level, label, s=1.0, color=YEL):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -70, -230, 70, 230, 60, P('#1b2130'))
    c.save()
    c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(-58, -218, 58, 218), 52, 52), doAntiAlias=True)
    c.drawRect(skia.Rect(-58, -218, 58, 218), P('#3a4152'))
    top = 218 - 436 * clamp(level)
    c.drawRect(skia.Rect(-58, top, 58, 218), P(color))
    c.restore()
    rrect(c, -22, -270, 22, -228, 6, P('#5d6777'))
    text(c, label, 0, 300, 44, 'black', '#ffffff')
    c.restore()


def calendar(c, x, y, day, total, s=1.0, a=1.0, label='DAY'):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -170, -190, 170, 170, 26, P('#f4f6fa', a))
    rrect(c, -170, -190, 170, -100, 26, P('#e0463d', a))
    c.drawRect(skia.Rect(-170, -130, 170, -100), P('#e0463d', a))
    for sx in (-90, 90):
        rrect(c, sx - 10, -215, sx + 10, -165, 8, P('#2b3142', a))
    text(c, label, 0, -128, 46, 'black', '#ffffff', a)
    text(c, str(day), 0, 80, 170, 'anton', '#1b2130', a)
    if total:
        text(c, 'OF %d' % total, 0, 145, 40, 'black', '#5d6777', a)
    c.restore()


def mountain(c, x, base, w, hgt, a=1.0):
    p = skia.Path()
    p.moveTo(x - w / 2, base)
    pts = [(-0.5, 0), (-0.3, 0.42), (-0.18, 0.38), (-0.05, 0.86), (0.0, 1.0), (0.08, 0.84), (0.2, 0.6), (0.32, 0.5), (0.5, 0)]
    for (fx, fy) in pts:
        p.lineTo(x + fx * w, base - fy * hgt)
    p.close()
    c.drawPath(p, P(shader=lin(x - w / 2, 0, x + w / 2, 0, ['#8a8f99', '#5a606b', '#3b404a'], [0, 0.5, 1]), a=a))
    snowp = skia.Path()
    snowp.moveTo(x - 0.11 * w, base - 0.72 * hgt)
    snowp.lineTo(x, base - hgt)
    snowp.lineTo(x + 0.12 * w, base - 0.68 * hgt)
    snowp.lineTo(x + 0.03 * w, base - 0.76 * hgt)
    snowp.lineTo(x - 0.03 * w, base - 0.7 * hgt)
    snowp.close()
    c.drawPath(snowp, P('#f4f7fa', a))


# ======================= pool backgrounds =======================
WATER_Y = 585
DECK_X = 860
_cache = {}


def cached(key, fn):
    if key not in _cache:
        _cache[key] = layer(W, H, fn)
    return _cache[key]


def _pool_cross_bg(c):
    vgrad(c, ['#d8ecf6', '#a9d2e6'], x1=W, y1=WATER_Y)
    for k in range(6):
        x0 = 70 + k * 320
        rrect(c, x0, 80, x0 + 250, 330, 10, P('#f1faff'))
        rrect(c, x0, 80, x0 + 250, 330, 10, P('#8db3c7', stroke=6))
        c.drawLine(x0 + 125, 80, x0 + 125, 330, P('#8db3c7', stroke=5))
    c.drawRect(skia.Rect(0, 470, W, WATER_Y), P('#c3dde9'))
    c.drawRect(skia.Rect(DECK_X, WATER_Y, W, 900), P(shader=lin(0, WATER_Y, 0, 900, ['#56c8ec', '#1b84c0'])))
    for x in range(DECK_X, W, 70):
        c.drawLine(x, WATER_Y, x, 900, P('#9fe3f7', 0.22, stroke=2))
    for y in range(WATER_Y, 900, 70):
        c.drawLine(DECK_X, y, W, y, P('#9fe3f7', 0.22, stroke=2))
    c.drawRect(skia.Rect(DECK_X, 900, W, H), P('#7fc6dc'))
    c.drawRect(skia.Rect(0, 560, DECK_X, H), P(shader=lin(0, 560, 0, H, ['#efe9dc', '#cfc6b4'])))
    c.drawRect(skia.Rect(0, 556, DECK_X + 6, 572), P('#ffffff'))
    for x in range(0, DECK_X, 90):
        c.drawLine(x, 572, x, H, P('#b9b09e', 0.5, stroke=2))
    for y in range(572, H, 90):
        c.drawLine(0, y, DECK_X, y, P('#b9b09e', 0.5, stroke=2))
    rrect(c, 1290, 390, 1720, 460, 12, P('#1d5f99'))
    text(c, 'DEEP END', 1505, 444, 48, 'anton', '#ffffff')
    text(c, '4 m', 1040, 700, 110, 'anton', '#0e3d66', 0.75)
    for k in range(4):
        c.drawLine(1180, 560 + k * 4, 1180, 760, P('#c9d2dc', stroke=10))
    c.drawLine(1240, 560, 1240, 760, P('#c9d2dc', stroke=10))
    for yy in range(600, 760, 50):
        c.drawLine(1180, yy, 1240, yy, P('#c9d2dc', stroke=8))


def pool_cross(c, t, st, kid=True, kid_pose=None, kid_x=850):
    draw_img(c, cached('poolx', _pool_cross_bg), 0, 0)
    for k in range(5):
        p = skia.Path()
        y0 = WATER_Y + 4 + k * 10
        p.moveTo(DECK_X, y0)
        for x in range(DECK_X, W + 40, 40):
            p.lineTo(x, y0 + 4 * math.sin(x * 0.02 + st * 2 + k))
        c.drawPath(p, P('#e9fbff', 0.35 - k * 0.06, stroke=3))
    c.drawRect(skia.Rect(DECK_X, WATER_Y - 2, W, WATER_Y + 3), P('#ffffff', 0.5))
    if kid:
        s = 280 / 300.0
        pose = kid_pose or dict(POSE_SIT, rarm=40, rarm2=80, larm=30, larm2=70,
                                lleg2=6 * math.sin(st * 2.0), rleg2=6 * math.sin(st * 2.0 + 1.5))
        diver(c, kid_x, 560 + 110 * s, 280, t, rot=0, kid=True, view='front', pose=pose, fins=YEL, mask_k=1.45)


def _pool_under_bg(c):
    vgrad(c, ['#5fd0f0', '#1f8fc8', '#0f6aa3'], [0, 0.55, 1])
    for x in range(0, W, 80):
        c.drawLine(x, 130, x, 860, P('#9fe3f7', 0.16, stroke=2))
    for y in range(130, 860, 80):
        c.drawLine(0, y, W, y, P('#9fe3f7', 0.16, stroke=2))
    c.drawRect(skia.Rect(0, 860, W, H), P(shader=lin(0, 860, 0, H, ['#4fb5dc', '#2a86b8'])))
    for x in range(-800, W + 800, 180):
        c.drawLine(960 + (x - 960) * 0.45, 860, x, H, P('#3a9ac8', stroke=3))
    c.drawRect(skia.Rect(0, 856, W, 864), P('#2a7fae'))
    rrect(c, 760, 860, 1160, 900, 4, P('#13456e', 0.85))
    text(c, '4 m', 300, 560, 120, 'anton', '#0e3d66', 0.55)


def pool_under(c, st):
    draw_img(c, cached('poolu', _pool_under_bg), 0, 0)
    surface_band(c, st, 0, 0.45)
    rays(c, st, 0.07)
    for k in range(18):
        rnd = random.Random(k + 300)
        x = rnd.uniform(0, W)
        c.drawOval(skia.Rect(x - 60 + 30 * math.sin(st + k), 868 + rnd.uniform(0, 160), x + 60 + 30 * math.sin(st + k), 884 + rnd.uniform(0, 160)),
                   P('#e6fbff', 0.10 + 0.06 * math.sin(st * 1.7 + k)))


# ======================= OPEN =======================
def title_card(c, st, line2):
    fill(c, '#03111f')
    c.drawRect(skia.Rect(0, 0, W, H), P(shader=rad(960, 560, 900, [('#0d4f80', 0.75), ('#03111f', 0)])))
    rays(c, st, 0.05)
    for k in range(5):
        bubbles(c, 200 + k * 380, 1100, st, n=10, seed=k + 70, life=4.0, rise=300, size=1.2, a=0.45)
    a1 = eout(st / 0.5)
    text(c, 'YOU LIVE EVERY LEVEL OF', 960, 420 + (1 - a1) * 30, 68, 'black', '#ffffff', a1, shadow=0.4)
    size = fit(line2, 178, 1760)
    sc = lerp(1.25, 1.0, eout((st - 0.25) / 0.45))
    a2 = clamp((st - 0.25) / 0.25)
    c.save()
    c.translate(960, 610)
    c.scale(sc, sc)
    text(c, line2, 0, 0, size, 'anton', YEL, a2, shadow=0.5)
    c.restore()
    for i in range(10):
        on = st > 0.9 + i * 0.16
        x0 = 960 - 5 * 74 + i * 74
        rrect(c, x0, 690, x0 + 62, 708, 4, P(YEL if on else '#ffffff', 1.0 if on else 0.2))
    text(c, 'LEVEL 1', 960 - 5 * 74, 750, 28, 'bold', '#9aa6bd', clamp(st - 0.8), align='left')
    text(c, 'LEVEL 10', 960 + 5 * 74 - 12, 750, 28, 'bold', '#9aa6bd', clamp(st - 0.8), align='right')


def scene_open(C):
    def A(c, t, st):
        sea(c, 1.0)
        c.save()
        cam(c, 1000, 640, 1.0 + 0.035 * st)
        snow(c, t, 90, 5, 0.5, vy=-14)
        seabed(c, 840, '#16130f', lit=0.9, litx=1250)
        sub_deep(c, 1000, lerp(560, 600, eout(st / 5)), 0.95, t, lights=1.0)
        c.restore()
        vignette(c, 0.7)
        v = lerp(10400, 10935, eout(clamp(st / max(0.5, C.E(0) + 0.3))))
        depth_box(c, 960, 250, v, 'm', 'BELOW THE SURFACE', 100, a=clamp(st / 0.3))
        if t > C.L(1):
            k = pop(t, C.L(1) + 0.05)
            c.save()
            c.translate(960, 345)
            c.scale(k, k)
            label_box(c, 'FEWER VISITORS THAN SPACE', 0, 0, 36, YEL, '#0b1020', accent=YEL)
            c.restore()

    def B(c, t, st):
        sea(c, 1.0)
        snow(c, t, 70, 7, 0.4, vy=-10)
        seabed(c, 700, '#15120e', seed=2)
        sx = lerp(420, 1180, eio(clamp(st / max(1.0, C.dur - C.L(2) - 0.5))))
        sx = lerp(420, 1180, eio(clamp(st / 2.6)))
        c.drawOval(skia.Rect(sx - 420, 600, sx + 420, 900), P(shader=rad(sx, 740, 420, [('#c9b896', 0.55), ('#c9b896', 0)])))
        beam(c, sx - 500, -100, 70, 950, 9, 0.22)
        prox = clamp(1 - abs(sx - 1180) / 500)
        pb = skia.Paint()
        pb.setImageFilter(skia.ImageFilters.Blur(16, 16))
        c.saveLayer(None, pb)
        plastic_bag(c, 1180, 720, 1.0, t, a=0.55 * prox)
        c.restore()
        c.drawRect(skia.Rect(0, 735, W, H), P(shader=lin(0, 735, 0, H, [('#15120e', 0.85), ('#15120e', 1.0)])))
        if st > 1.6:
            k = pop(st, 1.6)
            big_num(c, '?', 1180, 560, 220, a=clamp(k), sc=k)
        vignette(c, 0.75)

    arrows_ = [i * 30 for i in range(12)]

    def Win(c, t, st):
        dx, dy = shake(t, 5 * (1 - clamp(st / 1.2)))
        vgrad(c, ['#2a303b', '#14171d'])
        cx, cy, R = 760 + dx, 500 + dy, 300
        c.save()
        pth = skia.Path()
        pth.addCircle(cx, cy, R)
        c.clipPath(pth, doAntiAlias=True)
        sea(c, 1.0)
        snow(c, t, 80, 11, 0.6, vy=-30, rmax=3.5)
        c.drawCircle(cx, cy, R, P(shader=rad(cx - 80, cy - 90, R * 1.2, [('#5b7d9a', 0.35), ('#000000', 0.0)])))
        c.restore()
        c.drawCircle(cx, cy, R + 34, P('#8f99a8', stroke=56))
        c.drawCircle(cx, cy, R + 64, P('#3b4252', stroke=8))
        for k in range(12):
            a = math.radians(k * 30 + 15)
            c.drawCircle(cx + math.cos(a) * (R + 34), cy + math.sin(a) * (R + 34), 9, P('#5d6777'))
        pul = 0.5 + 0.5 * math.sin(st * 6)
        for i, ang in enumerate(arrows_):
            a = math.radians(ang)
            r0 = R + 210 - 26 * pul
            r1 = R + 95 - 26 * pul
            k = clamp((st - i * 0.04) / 0.3)
            arrow(c, cx + math.cos(a) * r0, cy + math.sin(a) * r0, cx + math.cos(a) * r1, cy + math.sin(a) * r1, YEL, k, 12, 36)
        k = pop(st, 0.3)
        c.save()
        c.translate(1500, 470)
        c.scale(k, k)
        text(c, 'NEARLY', 0, -150, 52, 'black', '#ffffff', clamp(k))
        text(c, '8 TONS', 0, 0, 160, 'anton', YEL, clamp(k), shadow=0.5)
        text(c, 'ON EVERY', 0, 80, 52, 'black', '#ffffff', clamp(k))
        text(c, 'SQUARE INCH', 0, 140, 52, 'black', '#ffffff', clamp(k))
        c.restore()

    def Fb(c, t, st):
        c.save()
        cam(c, 900, 560, 1.12 - 0.04 * st)
        pool_cross(c, t, st)
        c.restore()
        fill(c, '#ffffff', 0.6 * (1 - clamp(st / 0.5)))
        k = pop(st, 0.25)
        c.save()
        c.translate(960, 200)
        c.scale(k, k)
        label_box(c, '25 YEARS EARLIER', 0, 0, 48, '#ffffff', '#0b1020', accent=YEL)
        c.restore()

    def Ttl(c, t, st):
        title_card(c, st, 'BEING A DEEP-SEA DIVER')

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Win), (C.cut(4), Fb), (C.cut(5), Ttl)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 1: THE DEEP END =======================
def scene_pool(C):
    def A(c, t, st):
        z = lerp(1.0, 1.28, eio(clamp(st / 6.0)))
        c.save()
        cam(c, 900, 560, z)
        pool_cross(c, t, st)
        c.restore()
        if t > C.L(1):
            k = pop(t, C.L(1) + 0.1)
            label_box(c, 'TOO BIG', 560, 300, 44, '#14254f', YEL, a=clamp(k))
            arrow(c, 640, 320, 790, 400, YEL, clamp(k), 8, 28)
        if t > C.L(1) + C.ld[1] * 0.5:
            k = pop(t, C.L(1) + C.ld[1] * 0.5)
            label_box(c, 'BORROWED', 1330, 790, 44, '#14254f', YEL, a=clamp(k))
            arrow(c, 1190, 770, 960, 700, YEL, clamp(k), 8, 28)

    def B(c, t, st):
        c.save()
        cam(c, 960, 560, 1.0 + 0.03 * st)
        pool_under(c, st)
        breathe = t > C.L(3)
        bob = 10 * math.sin(st * 1.3)
        pose = dict(larm=50, larm2=30, rarm=-50, rarm2=-30, lleg=-10, lleg2=-4, rleg=10, rleg2=4) if breathe else \
            dict(larm=8, larm2=4, rarm=-8, rarm2=-4, lleg=-4, lleg2=-2, rleg=4, rleg2=2)
        diver(c, 960, 840 + bob, 520, t, rot=0, kid=True, view='front', pose=pose, fins=YEL, mask_k=1.45)
        g = geom(True)
        hx, hy = 960, 840 + bob + (g['neck'] - g['hr'] + 6) * 520 / 300
        if breathe:
            bt = t - C.L(3)
            for j in range(3):
                bubbles(c, hx, hy + 20, bt + j * 0.7, n=12, seed=j + 10, life=1.6, rise=420, size=1.8, a=0.85)
        c.restore()
        if not breathe and t > C.L(2):
            tr = t - C.L(2)
            for j in range(3):
                rr = 90 + ((tr * 1.6 + j / 3) % 1) * 140
                c.drawCircle(hx, hy, rr, P('#ff5a4f', 0.5 * (1 - ((tr * 1.6 + j / 3) % 1)), stroke=6))
            slam(c, "DON'T.", 1470, 420, tr, 150, '#ff5a4f', rot=-6)
        if breathe:
            bt = t - C.L(3)
            slam(c, 'BREATHE.', 1460, 420, bt, 140, '#ffffff', rot=-6)

    def Snore(c, t, st):
        pool_under(c, st)
        c.save()
        cam(c, 960, 560, 1.0 + 0.02 * st)
        diver(c, 900, 1500, 1300, t, rot=0, kid=True, view='front', pose=dict(larm=8, rarm=-8), fins=None, mask_k=1.3)
        c.restore()
        g = geom(True)
        hy = 1500 + (g['neck'] - g['hr'] + 6) * 1300 / 300
        cyc = st % 2.2
        inhale = cyc < 1.1
        bubbles(c, 900, hy + 140, st, n=14, seed=3, life=1.8, rise=520, size=2.2, a=0.8 if not inhale else 0.3)
        wob = math.sin(st * 30) * 4
        if inhale:
            k = clamp(cyc / 0.15)
            text(c, 'KHHHHH...', 1450 + wob, 330, 120, 'anton', '#ffffff', k, stroke=10, stroke_col='#0e3d66')
        else:
            k = clamp((cyc - 1.1) / 0.15)
            text(c, 'SHHHHH...', 1450 + wob, 640, 120, 'anton', '#ffffff', k, stroke=10, stroke_col='#0e3d66')

    def Ear(c, t, st):
        z = lerp(1.0, 1.6, eio(clamp(st / 3.0)))
        c.save()
        cam(c, 960, 520, z)
        pool_under(c, st)
        diver(c, 960, 860, 380, t, rot=0, kid=True, view='front', pose=dict(larm=40, larm2=60, rarm=-40, rarm2=-60), fins=YEL, mask_k=1.45)
        g = geom(True)
        hy = 860 + (g['neck'] - g['hr'] + 6) * 380 / 300
        hr = g['hr'] * 380 / 300
        for sx in (-1, 1):
            for j in range(3):
                ph = (st * 1.4 + j / 3) % 1
                c.drawArc(skia.Rect(960 + sx * hr - 30 - ph * 50, hy - 30 - ph * 50, 960 + sx * hr + 30 + ph * 50, hy + 30 + ph * 50),
                          -60 if sx > 0 else 120, 120, False, P('#ff4d4d', 0.9 * (1 - ph), stroke=6))
        c.restore()
        depth_box(c, 1560, 330, '4 m', '', 'DEEP END', 90, a=clamp(st / 0.3))

    def Sky(c, t, st):
        vgrad(c, ['#0d2340', '#0a1a30'])
        g1 = eout(clamp(st / 1.3))
        top = lerp(860, 250, g1)
        rrect(c, 620, top, 890, 860, 18, P(shader=lin(0, 250, 0, 860, ['#0b1d3d', '#3c7fd0', '#a9dcff'], [0, 0.6, 1])))
        for (cx_, cy_) in ((660, 640), (750, 480), (670, 350)):
            if cy_ > top + 40:
                cloud(c, cx_, cy_, 0.5, 0.85)
        text(c, 'ALL THE AIR', 755, top - 50, 40, 'black', '#ffffff', g1)
        text(c, 'ABOVE YOU', 755, top - 6, 40, 'black', '#ffffff', g1)
        k = pop(st, 1.2)
        if k > 0:
            text(c, '=', 1055, 640, 200, 'anton', YEL, clamp(k))
        g2 = eout(clamp((st - 1.6) / 0.8))
        wt = lerp(860, 660, g2)
        if g2 > 0:
            rrect(c, 1220, wt, 1490, 860, 14, P(shader=lin(0, 660, 0, 860, ['#56c8ec', '#0f5f99'])))
            text(c, '10 m', 1355, wt - 70, 64, 'anton', YEL, g2)
            text(c, 'OF WATER', 1355, wt - 20, 40, 'black', '#ffffff', g2)
        person(c, 755, 860, 90, kid=True)
        person(c, 1355, 860, 90, kid=True)
        c.drawLine(300, 862, 1620, 862, P('#5d6f8f', stroke=4))

    def Pop(c, t, st):
        pool_under(c, st)
        c.save()
        cam(c, 960, 540, 1.0 + 0.02 * st)
        g = geom(True)
        tt_ = clamp(st / 0.6)
        pose = dict(rarm=lerp(-8, 168, tt_), rarm2=lerp(-4, 252, tt_), larm=20, larm2=30)
        diver(c, 960, 1400, 1100, t, rot=0, kid=True, view='front', pose=pose, fins=None, mask_k=1.3)
        c.restore()
        hy = 1400 + (g['neck'] - g['hr'] + 6) * 1100 / 300
        hr = g['hr'] * 1100 / 300
        popt = C.ld[7] * 0.45
        if st < popt:
            for sx in (-1, 1):
                ph = (st * 1.6) % 1
                c.drawArc(skia.Rect(960 + sx * hr - 40 - ph * 60, hy - 40 - ph * 60, 960 + sx * hr + 40 + ph * 60, hy + 40 + ph * 60),
                          -60 if sx > 0 else 120, 120, False, P('#ff4d4d', 0.9 * (1 - ph), stroke=8))
        else:
            slam(c, 'POP!', 1500, 380, st - popt, 190, YEL, rot=8)
            for k in range(10):
                a = math.radians(k * 36)
                r0 = 130 + (st - popt) * 300
                c.drawLine(1500 + math.cos(a) * r0, 320 + math.sin(a) * r0, 1500 + math.cos(a) * (r0 + 40), 320 + math.sin(a) * (r0 + 40),
                           P(YEL, clamp(1 - (st - popt) * 1.5), stroke=8))

    def Card(c, t, st):
        vgrad(c, ['#0e5f8f', '#0a3a5c'])
        rays(c, st, 0.05)
        aside = eio(clamp((t - C.L(9)) / 0.6)) if t > C.L(9) else 0
        k = back(clamp(st / 0.5))
        cx = lerp(820, 560, aside)
        c.save()
        c.translate(cx, 560)
        c.rotate(-5 + 2 * math.sin(st))
        c.scale(k, k)
        rrect(c, -330, -205, 330, 205, 26, P('#000000', 0.35, blur=14))
        rrect(c, -330, -215, 330, 195, 26, P(shader=lin(-330, 0, 330, 0, ['#ffffff', '#dfe9f2'])))
        rrect(c, -330, -215, 330, -120, 26, P('#1d5f99'))
        c.drawRect(skia.Rect(-330, -150, 330, -120), P('#1d5f99'))
        text(c, 'SCUBA DIVER', 0, -150, 52, 'anton', '#ffffff')
        rrect(c, -290, -90, -110, 120, 14, P('#c9d6e3'))
        person(c, -200, 150, 170, kid=True)
        text(c, 'JUNIOR', 40, -40, 40, 'black', '#1d5f99', align='left')
        text(c, 'AGE 10+', 40, 30, 58, 'anton', '#1b2130', align='left')
        text(c, 'SHALLOW', 40, 95, 40, 'black', '#e0463d', align='left')
        text(c, 'WATER ONLY', 40, 140, 40, 'black', '#e0463d', align='left')
        c.restore()
        if aside > 0:
            yy = lerp(330, 820, (st * 0.6) % 1)
            arrow(c, 1350, 300, 1350, 300 + 480 * aside, YEL, aside, 16, 50)
            text(c, 'DEEPER', 1350, 250, 90, 'anton', YEL, aside, shadow=0.5)
            for j in range(4):
                c.drawCircle(1350 + 60 * math.sin(j + st), yy - j * 110, 8, P('#e6f7ff', 0.4 * aside, stroke=3))

    def Ocean(c, t, st):
        vgrad(c, ['#8fd3f5', '#d8f1ff'], y1=470)
        c.drawCircle(1480, 210, 70, P('#fff6d0'))
        c.drawCircle(1480, 210, 150, P('#fff1b0', 0.35, blur=40))
        c.drawRect(skia.Rect(0, 470, W, H), P(shader=lin(0, 470, 0, H, ['#1e8fc8', '#0a4a7e'])))
        for k in range(14):
            p = skia.Path()
            y0 = 480 + k * 34
            p.moveTo(-20, y0)
            for x in range(-20, W + 40, 40):
                p.lineTo(x, y0 + (5 + k) * 0.6 * math.sin(x * 0.008 + st * 1.4 + k * 0.7))
            c.drawPath(p, P('#e6fbff', 0.25, stroke=3))
        boat(c, 1250 + 20 * math.sin(st * 0.3), 500, 0.7, rock=2 * math.sin(st * 1.1))
        c.drawRect(skia.Rect(0, 600, 640, H), P('#8a6a44'))
        for x in range(0, 640, 80):
            c.drawLine(x, 600, x, H, P('#5c4528', stroke=4))
        diver(c, 330, 610, 330, t, rot=0, view='front', pose=dict(rarm=-120, rarm2=-125, larm=10), fins=None, mask=False)
        diver(c, 520, 610, 220, t, rot=0, kid=True, view='front', pose=dict(larm=20, rarm=-10), fins=None, mask=False)
        k = pop(st, 0.3)
        c.save()
        c.translate(1000, 280)
        c.scale(k, k)
        rrect(c, -300, -80, 300, 70, 30, P('#ffffff'))
        p = skia.Path()
        p.moveTo(-260, 40)
        p.lineTo(-560, 60)
        p.lineTo(-200, 66)
        c.drawPath(p, P('#ffffff'))
        text(c, 'NEXT TIME:', 0, -20, 40, 'black', '#5d6777')
        text(c, 'THE OCEAN.', 0, 45, 64, 'anton', '#14254f')
        c.restore()

    shots = [(0, A), (C.cut(2), B), (C.cut(4), Snore), (C.cut(5), Ear), (C.cut(6), Sky), (C.cut(7), Pop),
             (C.cut(8), Card), (C.cut(10), Ocean)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 2: OPEN WATER =======================
REEF_COLS = ['#ff7b6b', '#ffb347', '#c86dd7', '#ff8fb1', '#ffd166']


def reef_wall(c, t, x0=0, x1=760, top=360, seed=5, depth=0.0):
    p = skia.Path()
    p.moveTo(x0 - 50, top)
    y = top
    while y < H + 40:
        p.lineTo(x1 + 40 * math.sin(y * 0.01 + seed) + 30 * math.sin(y * 0.033), y)
        y += 30
    p.lineTo(x0 - 50, H + 40)
    p.close()
    c.drawPath(p, P(shader=lin(0, top, 0, H, [mix('#6b5a48', '#1a1a22', depth), mix('#3a3030', '#0a0a10', depth)])))
    rnd = random.Random(seed)
    for k in range(16):
        yy = top + 20 + rnd.uniform(0, 600)
        xx = rnd.uniform(x0 + 40, x1 - 20 + 40 * math.sin(yy * 0.01 + seed))
        coral(c, xx, yy, rnd.uniform(0.35, 0.7), k % 3, mix(REEF_COLS[k % 5], '#4a4a5a', clamp(depth * 1.3 + (yy - top) / 1400)), t)


def scene_reef(C):
    def Roll(c, t, st):
        sea(c, 0.15)
        c.drawRect(skia.Rect(0, 0, W, 330), P(shader=lin(0, 0, 0, 330, ['#8fd3f5', '#d8f1ff'])))
        rays(c, st, 0.07)
        rock = 2 * math.sin(st * 1.2)
        boat(c, 820, 330, 0.9, rock)
        for k in range(4):
            p = skia.Path()
            y0 = 330 + k * 8
            p.moveTo(-20, y0)
            for x in range(-20, W + 40, 40):
                p.lineTo(x, y0 + 6 * math.sin(x * 0.012 + st * 2 + k))
            c.drawPath(p, P('#e9fbff', 0.5 - k * 0.1, stroke=4))
        r = clamp(st / 1.1)
        ang = lerp(0, 200, eio(r))
        px = lerp(620, 560, r)
        py = lerp(250, 520, ein(r)) + max(0, st - 1.1) * 90
        py = min(py, 760)
        diver(c, px, py, 280, t, rot=ang if r < 1 else 200 + 20 * math.sin(st), view='side', flip=True)
        if 0.9 < st < 2.6:
            sp = st - 0.9
            for k in range(14):
                a = math.radians(-160 + k * 10)
                rr = 40 + sp * 260
                c.drawCircle(600 + math.cos(a) * rr, 330 + math.sin(a) * rr * 0.6, 8, P('#ffffff', clamp(1 - sp)))
        if st > 1.0:
            bubbles(c, px, py - 120, st, n=14, seed=4, life=1.8, rise=260, size=1.4)
        vignette(c, 0.4)

    def Wall(c, t, st):
        d = clamp(st / 4.0) * 0.35
        sea(c, 0.2 + d)
        rays(c, st, 0.07)
        oy = -st * 40
        c.save()
        c.translate(0, oy)
        reef_wall(c, t, 0, 700, 150, depth=d)
        c.restore()
        fish_school(c, t, 1400, 300, 12, 9, '#ffd166', 1.0, 50)
        diver(c, 1150, 520 + st * 20, 300, t, rot=150, view='side')
        bubbles(c, 1080, 360 + st * 20, st, n=10, seed=2)
        c.drawRect(skia.Rect(0, 700, W, H), P(shader=lin(0, 700, 0, H, [('#020a18', 0), ('#020a18', 0.85)])))
        vignette(c, 0.55)

    def Color(c, t, st):
        depth = clamp(st / 3.5)
        sea(c, 0.2 + depth * 0.35)
        rays(c, st, 0.06 * (1 - depth))
        names = [('RED', '#e8352b'), ('ORANGE', '#ff8a1f'), ('YELLOW', '#ffd21f'), ('GREEN', '#3cc96b'), ('BLUE', '#3d8bff')]
        for i, (nm, colr) in enumerate(names):
            fade = clamp(depth * (2.4 - i * 0.55)) if i < 3 else 0
            y = 300 + i * 110
            rrect(c, 1250, y - 70, 1700, y + 10, 14, P(mix(colr, '#1a2a40', fade * 0.92)))
            text(c, nm, 1475, y - 14, 48, 'anton', '#ffffff', 1 - fade * 0.7)
        text(c, 'COLORS AT DEPTH', 1475, 190, 40, 'black', YEL)
        if t > C.L(3):
            k = clamp((t - C.L(3)) / 0.3)
            rrect(c, 1240, 220, 1710, 320, 16, P(YEL, k, stroke=6))
        fin = mix('#ff3b2b', '#5a3a2a', clamp((t - C.L(3)) / 2.5) if t > C.L(3) else 0)
        diver(c, 640, 560, 420, t, rot=105, view='side', fins=fin)
        bubbles(c, 760, 330, st, n=10, seed=5)
        depth_box(c, 640, 210, lerp(5, 15, depth), 'm', 'DEPTH', 70, a=clamp(st / 0.3))

    def Turtle(c, t, st):
        sea(c, 0.3)
        rays(c, st, 0.07)
        reef_wall(c, t, -100, 300, 500, seed=8, depth=0.2)
        tx = lerp(1700, 700, st / 5.5)
        turtle(c, tx, 420 + 20 * math.sin(st), 1.1, t, flip=True)
        look = clamp((st - 0.6) / 0.6)
        diver(c, 980, 820, 300, t, rot=lerp(95, 70, look), view='side', flip=False)
        bubbles(c, 1000, 640, st, n=10, seed=6)
        rude_t = C.L(4) + C.ld[4] * 0.72
        if t > rude_t:
            slam(c, 'RUDE.', 1420, 760, t - rude_t, 130, YEL, rot=-8)

    def Floors(c, t, st):
        sea(c, 0.35)
        rays(c, st, 0.05)
        top, bot = 220, 860
        c.drawLine(560, top, 560, bot, P('#ffffff', 0.5, stroke=4))
        for m in range(0, 19, 3):
            y = top + (bot - top) * m / 18
            c.drawLine(540, y, 580, y, P('#ffffff', 0.8, stroke=4))
            text(c, '%d m' % m, 520, y + 14, 36, 'black', '#ffffff', align='right')
        g = eout(clamp(st / 1.5))
        building(c, 900, bot, 230, (bot - top) * g, 6, col='#24324d')
        if g > 0.99:
            text(c, '6 FLOORS', 900, top - 30, 56, 'anton', YEL)
        dy = top + (bot - top) * g
        diver(c, 1600, dy - 250, 240, t, rot=178, view='side')
        c.drawLine(1080, bot, 1720, bot, P(YEL, stroke=6))
        label_box(c, 'YOUR LIMIT: 18 m', 1290, bot - 40, 40, '#14254f', YEL, a=g)

    def Gauge(c, t, st):
        sea(c, 0.4)
        rays(c, st, 0.04)
        c.save()
        cam(c, 960, 540, 1.0 + 0.03 * st)
        diver(c, 560, 1050, 900, t, rot=12, view='front', pose=dict(larm=40, larm2=110, rarm=-20), fins=None)
        c.restore()
        fr = 0.75 - 0.05 * st
        gauge(c, 1250, 520, 250, fr, 'AIR', '', '%d BAR' % int(200 * fr), red_from=0.0)
        k = pop(st, 0.5)
        if k > 0:
            c.save()
            c.translate(1250, 160)
            c.scale(k, k)
            label_box(c, 'NEW BEST FRIEND', 0, 0, 40, '#14254f', YEL)
            c.restore()

    def Tanks(c, t, st):
        vgrad(c, ['#0c3556', '#071d33'])
        p = clamp(st / 4.5)
        tank_icon(c, 640, 520, 1 - p * 0.3, 'SURFACE', 1.0)
        tank_icon(c, 1280, 520, 1 - min(1.0, p * 0.9), 'AT 18 m', 1.0, CORAL)
        k = pop(st, 1.2)
        if k > 0:
            c.save()
            c.translate(960, 400)
            c.scale(k, k)
            text(c, '~3x', 0, 0, 140, 'anton', YEL, clamp(k), shadow=0.5)
            text(c, 'FASTER', 0, 60, 48, 'black', '#ffffff', clamp(k))
            c.restore()
        if t > C.L(8):
            wt = t - C.L(8)
            text(c, '...', 1280 + 120, 260, 90, 'anton', '#ffffff', clamp(wt / 0.3))

    def Edge(c, t, st):
        tilt = eio(clamp(st / 3.5))
        c.save()
        c.translate(0, -tilt * 260)
        vgrad(c, ['#2d9bd0', '#0d4f86', '#03142a', '#000000'], [0, 0.35, 0.65, 1], y0=0, y1=H + 300)
        rays(c, st, 0.06)
        p = skia.Path()
        p.moveTo(-40, 520)
        p.lineTo(980, 560)
        p.cubicTo(1060, 600, 1040, 900, 1020, H + 300)
        p.lineTo(-40, H + 300)
        p.close()
        c.drawPath(p, P(shader=lin(0, 520, 0, H + 300, ['#7a6450', '#3a2e26', '#0c0a0a'], [0, 0.45, 1])))
        for k in range(9):
            coral(c, 120 + k * 100, 545 + 4 * math.sin(k), 0.5, k % 3, REEF_COLS[k % 5], t)
        rnd = random.Random(77)
        for k in range(10):
            yy = 640 + rnd.uniform(0, 520)
            coral(c, rnd.uniform(80, 940), yy, 0.4, k % 3, mix(REEF_COLS[k % 5], '#2a2a35', clamp((yy - 600) / 600)), t)
        diver(c, 900, 470, 260, t, rot=120, view='side', kick=0.4)
        c.restore()
        if t > C.L(10):
            k = clamp((t - C.L(10)) / 0.5)
            big_num(c, '?', 1400, 760, 200 + 10 * math.sin(st * 3), a=k * 0.9, color='#ffffff')
        vignette(c, 0.6)

    shots = [(0, Roll), (C.cut(1), Wall), (C.cut(2), Color), (C.cut(4), Turtle), (C.cut(5), Floors), (C.cut(6), Gauge),
             (C.cut(7), Tanks), (C.cut(9), Edge)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 3: DEEP DIVER =======================
def gas_tank(c, x, y, h, col, label, a=1.0, cross=False):
    rrect(c, x - 62, y - h, x + 62, y, 55, P(shader=lin(x - 62, 0, x + 62, 0, [mix(col, '#ffffff', 0.35), col, mix(col, '#000000', 0.4)], [0, 0.45, 1]), a=a))
    rrect(c, x - 18, y - h - 40, x + 18, y - h + 4, 6, P('#5d6777', a))
    rrect(c, x - 62, y - h * 0.62, x + 62, y - h * 0.36, 4, P('#ffffff', 0.92 * a))
    words = label.split()
    for i, wd in enumerate(words):
        sz = fit(wd, 34, 112, 'black')
        text(c, wd, x, y - h * 0.5 + (i - (len(words) - 1) / 2) * 34 + 12, sz, 'black', '#1b2130', a)
    if cross:
        c.drawLine(x - 70, y - h * 0.98, x + 70, y - h * 0.68, P('#e0463d', a, stroke=14))
        c.drawLine(x + 70, y - h * 0.98, x - 70, y - h * 0.68, P('#e0463d', a, stroke=14))


def scene_deep(C):
    def Narc(c, t, st):
        sea(c, 0.5)
        rays(c, st, 0.04)
        c.save()
        c.translate(960, 540)
        c.rotate(3.5 * math.sin(st * 1.4))
        c.translate(-960, -540)
        snow(c, t, 50, 21, 0.35)
        diver(c, 900, 600 + 20 * math.sin(st * 0.9), 380, t, rot=95 + 6 * math.sin(st * 1.7), view='side')
        g = geom(False)
        hx, hy = to_screen(900, 600, 380, 95, False, 0, g['neck'] - g['hr'] + 6)
        for k in range(5):
            a = st * 2.4 + k * 1.256
            sx, sy = hx + math.cos(a) * 120, hy - 70 + math.sin(a) * 40
            text(c, '*', sx, sy + 20, 70, 'anton', YEL, 0.9)
        c.restore()
        depth_box(c, 1520, 300, '30 m', '', 'DEPTH', 90, a=clamp(st / 0.3))
        for i, (wd, x, y) in enumerate((('GIDDY', 560, 380), ('FOGGY', 1450, 560), ('CARELESS', 640, 830))):
            t0 = C.L(1) + C.ld[1] * (0.35 + i * 0.2)
            if t > t0:
                k = pop(t, t0)
                c.save()
                c.translate(x, y)
                c.scale(k, k)
                c.rotate(-4 + i * 4)
                label_box(c, wd, 0, 0, 54, '#14254f', YEL)
                c.restore()

    def Wrong(c, t, st):
        sea(c, 0.6)
        for k in range(9):
            yy = (k * 160 - st * 260) % (H + 200) - 100
            c.drawLine(80, yy, 200, yy, P('#ffffff', 0.25, stroke=4))
            c.drawLine(W - 200, yy, W - 80, yy, P('#ffffff', 0.25, stroke=4))
        snow(c, t, 70, 9, 0.4, vy=-260)
        diver(c, 900, 260, 360, t, rot=178, view='side', kick=1.4)
        k = pop(st, 0.2)
        c.save()
        c.translate(1330, 360)
        c.scale(k, k)
        c.drawCircle(-210, 120, 16, P('#ffffff', 0.9))
        c.drawCircle(-170, 80, 24, P('#ffffff', 0.9))
        c.drawOval(skia.Rect(-140, -150, 160, 60), P('#ffffff', 0.95))
        arrow(c, 10, 30, 10, -110, '#2bb35a', 1.0, 18, 50)
        text(c, 'UP!', 90, -20, 70, 'anton', '#2bb35a')
        c.restore()
        k2 = pop(st, 1.2)
        if k2 > 0:
            arrow(c, 560, 360, 560, 360 + 380 * clamp(k2), '#ff5a4f', clamp(k2), 20, 60)
            text(c, 'ACTUALLY', 560, 300, 44, 'black', '#ff5a4f', clamp(k2))

    def Gas(c, t, st):
        vgrad(c, ['#0f3d63', '#08223a'])
        rays(c, st, 0.03)
        specs = [('#c9d2dc', 'AIR', True), ('#ffb000', 'HELIUM MIX', False), ('#ffb000', 'HELIUM MIX', False), ('#3fd07a', 'OXYGEN', False)]
        for i, (col_, lab, cr) in enumerate(specs):
            k = pop(st, 0.1 + i * 0.25)
            if k <= 0:
                continue
            x = 420 + i * 300
            c.save()
            c.translate(x, 860)
            c.scale(1, k)
            c.translate(-x, -860)
            gas_tank(c, x, 860, 470, col_, lab, cross=cr and st > 1.4)
            c.restore()

    def Clank(c, t, st):
        vgrad(c, ['#8fd3f5', '#d8f1ff'], y1=520)
        c.drawRect(skia.Rect(0, 520, W, H), P(shader=lin(0, 520, 0, H, ['#1e8fc8', '#0a4a7e'])))
        c.drawRect(skia.Rect(0, 820, W, H), P('#6f6a60'))
        c.drawRect(skia.Rect(0, 820, W, 832), P('#d9d4c6'))
        x = 520 + st * 200
        k_ = 560 / 380.0
        step = abs(math.sin(st * 2 * math.pi * 1.4))
        for sx in (-1, 1):
            rrect(c, x + sx * 70 * k_ - 30, 820 - 300 * k_, x + sx * 70 * k_ + 30, 820 - 120 * k_, 26, P('#ffb000' if sx < 0 else '#3fd07a'))
        diver(c, x, 826 - 8 * step, 560, t, rot=0, view='front', pose=pose_walk(st, 1.4), fins=None, mask=True)
        for sx in (-1, 1):
            rrect(c, x + sx * 92 * k_ - 30, 820 - 290 * k_, x + sx * 92 * k_ + 30, 820 - 110 * k_, 26, P('#c9d2dc' if sx < 0 else '#ffb000'))
        n = int(st * 2.8)
        for k in range(n):
            tt_ = st - k / 2.8
            if tt_ < 0.7:
                slam(c, 'CLANK!', 520 + (k / 2.8) * 200 + (260 if k % 2 else -260), 300 - (k % 2) * 40, tt_, 90, YEL, rot=-8 + 16 * (k % 2))

    def Column(c, t, st):
        top, bot = 160, 860
        vgrad(c, ['#2d9bd0', '#0d4f86', '#03142a', '#01040b'], [0, 0.25, 0.6, 1])
        g = eout(clamp(st / 2.5))
        building(c, 760, bot, 150, (bot - top) * g, 100, col='#6a80ab')
        c.drawRect(skia.Rect(760 - 75, bot - (bot - top) * g, 760 + 75, bot), P('#d8e2f2', 0.6, stroke=3))
        c.drawLine(380, top, 380, bot, P('#ffffff', 0.5, stroke=4))
        for m in range(0, 333, 50):
            y = top + (bot - top) * m / 332
            c.drawLine(360, y, 400, y, P('#ffffff', 0.7, stroke=3))
            text(c, '%d' % m, 340, y + 12, 32, 'black', '#ffffff', 0.8, align='right')
        dy = top + (bot - top) * g
        diver(c, 1150, min(dy, 840) - 200, 190, t, rot=178, view='side')
        depth_box(c, 1500, 420, int(332 * g), 'm', 'DEEPEST SCUBA DIVE', 110)
        if t > C.L(6):
            k = pop(t, C.L(6))
            c.save()
            c.translate(760, top - 10 if g > 0.98 else dy - 10)
            c.scale(k, k)
            label_box(c, '100 STORIES', 0, 0, 40, '#14254f', YEL)
            c.restore()

    def Guess(c, t, st):
        vgrad(c, ['#0a2440', '#06162a'])
        text(c, 'DOWN', 400, 430, 70, 'anton', '#ffffff', align='right')
        text(c, 'UP', 400, 680, 70, 'anton', '#ffffff', align='right')
        dw = 220 * eout(clamp(st / 0.6))
        rrect(c, 440, 360, 440 + dw, 440, 12, P(CORAL))
        text(c, '12 MIN', 460 + dw, 425, 56, 'anton', CORAL, clamp(st / 0.6), align='left')
        grow = t > C.L(8)
        if not grow:
            rrect(c, 440, 610, 760, 690, 12, P('#3a4152'))
            text(c, '???', 600, 675, 70, 'anton', '#ffffff', 0.6 + 0.4 * math.sin(st * 6))
        else:
            gw = 320 + (t - C.L(8)) * 900
            rrect(c, 440, 610, min(W + 50, 440 + gw), 690, 12, P(YEL))
            if 440 + gw > W:
                arrow(c, W - 220, 760, W - 80, 760, YEL, 1.0, 10, 36)
                text(c, 'KEEPS GOING', W - 320, 775, 40, 'black', YEL, align='right')

    def Stops(c, t, st):
        vgrad(c, ['#2d9bd0', '#0d4f86', '#041a33'], [0, 0.4, 1])
        rays(c, st, 0.05)
        c.drawLine(760, 0, 760, H, P('#e9e4d6', stroke=6))
        stops = [820, 700, 580, 470, 370, 280]
        p = clamp(st / 4.2)
        idx = min(len(stops) - 1, int(p * len(stops)))
        frac = (p * len(stops)) % 1
        y = stops[idx] - (stops[min(idx + 1, len(stops) - 1)] - stops[idx]) * -ss(0.7, 1.0, frac) * (1 if idx < len(stops) - 1 else 0)
        for k, sy in enumerate(stops):
            c.drawLine(730, sy, 790, sy, P(YEL, 0.8, stroke=6))
            text(c, 'STOP', 830, sy + 14, 32, 'black', YEL, 0.7 if k <= idx else 0.25, align='left')
        diver(c, 700, y + 140, 240, t, rot=-5, view='side', kick=0.2,
              pose=dict(rarm=150, rarm2=150, larm=20, lleg=0, lleg2=0, rleg=4, rleg2=2))
        bubbles(c, 720, y - 60, st, n=8, seed=13)
        hrs = 15 * eout(p)
        c.drawCircle(1450, 470, 210, P('#f4f6fa'))
        c.drawCircle(1450, 470, 210, P('#1b2130', stroke=14))
        am = st * 360 * 1.6
        c.drawLine(1450, 470, 1450 + math.sin(math.radians(am)) * 160, 470 - math.cos(math.radians(am)) * 160, P('#e0463d', stroke=8))
        c.drawCircle(1450, 470, 12, P('#1b2130'))
        text(c, '%d HOURS' % round(hrs) if hrs > 0.5 else '0 HOURS', 1450, 780, 90, 'anton', YEL, shadow=0.5)

    def Rig(c, t, st):
        vgrad(c, ['#1b2346', '#c2566a', '#f7b267'], [0, 0.6, 1], y1=600)
        c.drawCircle(960, 600, 120, P('#ffd59a', 0.9))
        c.drawCircle(960, 600, 260, P('#ffb46b', 0.3, blur=50))
        c.drawRect(skia.Rect(0, 600, W, H), P(shader=lin(0, 600, 0, H, ['#3a3f6b', '#121633'])))
        for k in range(10):
            p_ = skia.Path()
            y0 = 610 + k * 40
            p_.moveTo(-20, y0)
            for x in range(-20, W + 40, 40):
                p_.lineTo(x, y0 + 4 * math.sin(x * 0.01 + st * 1.4 + k))
            c.drawPath(p_, P('#ffcf9a', 0.18, stroke=3))
        c.save()
        cam(c, 1250, 560, 1.0 + 0.04 * st)
        platform(c, 1250, 600, 0.9, legs_to=760, lights=1.0)
        c.restore()
        k = pop(st, 0.5)
        c.save()
        c.translate(600, 330)
        c.scale(k, k)
        label_box(c, 'DIVING. EVERY DAY.', 0, 0, 56, '#14254f', YEL)
        c.restore()

    shots = [(0, Narc), (C.cut(2), Wrong), (C.cut(3), Gas), (C.cut(4), Clank), (C.cut(5), Column), (C.cut(7), Guess),
             (C.cut(9), Stops), (C.cut(10), Rig)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 4: DIVE SCHOOL =======================
def murk(c, st, a=1.0):
    vgrad(c, ['#4a3a24', '#2a2015', '#140f09'], [0, 0.5, 1])
    particles(c, st, 90, 17, (0, 0, W, H), '#b49a6a', a=0.35 * a, rmin=1.5, rmax=5, vx=10, vy=-6)


def arc_glow(c, x, y, st, k=1.0):
    fl = 0.7 + 0.3 * noise1(st * 25, 4)
    c.drawCircle(x, y, 260 * fl * k, P('#9fd8ff', 0.18 * k, blur=60))
    c.drawCircle(x, y, 70 * fl * k, P('#dff4ff', 0.6 * k, blur=20))
    c.drawCircle(x, y, 14 * k, P('#ffffff', k))
    for j in range(16):
        rnd = random.Random(j)
        age = (st * 1.8 + rnd.random()) % 1.0
        ang = rnd.uniform(-2.6, -0.4)
        sp = rnd.uniform(160, 340)
        c.drawCircle(x + math.cos(ang) * sp * age, y + math.sin(ang) * sp * age + 200 * age * age, 4, P('#ffd27a', (1 - age) * k))


def boot_pose(st=0.0):
    return dict(larm=30, larm2=70, rarm=-20, rarm2=-60, lleg=-6, lleg2=-4, rleg=6, rleg2=4)


def scene_school(C):
    def Weld(c, t, st):
        murk(c, st)
        c.drawRect(skia.Rect(1000, 520, 1300, 560), P('#5d5448'))
        c.drawRect(skia.Rect(1130, 300, 1170, 900), P('#4a4238'))
        diver(c, 860, 900, 400, t, rot=0, view='side', helmet=True, fins=None, tank='#c9d2dc',
              pose=dict(larm=110, larm2=90, rarm=100, rarm2=80, lleg=60, lleg2=-30, rleg=50, rleg2=-40))
        arc_glow(c, 1125, 540, st)
        bubbles(c, 1120, 520, st, n=10, seed=33, life=1.6, rise=320, size=1.2, a=0.5)
        hx, hy = helmet_top(860, 900, 400, 0, False)
        umbilical(c, hx, hy, 760, -60, sag=-30)
        vignette(c, 0.7)

    def Sign(c, t, st):
        vgrad(c, ['#7cc4ea', '#cfeaf7'], y1=720)
        c.drawRect(skia.Rect(0, 720, W, H), P('#9a9488'))
        c.drawRect(skia.Rect(160, 300, 1000, 720), P('#e8e2d6'))
        for k in range(4):
            rrect(c, 210 + k * 200, 470, 330 + k * 200, 600, 6, P('#5a7d96'))
        rrect(c, 140, 200, 1020, 300, 10, P('#1d5f99'))
        text(c, 'COMMERCIAL DIVING SCHOOL', 580, 268, fit('COMMERCIAL DIVING SCHOOL', 64, 840), 'anton', '#ffffff')
        c.drawRect(skia.Rect(1180, 440, 1700, 720), P(shader=lin(1180, 0, 1700, 0, ['#c9d2dc', '#8e98a6'])))
        c.drawOval(skia.Rect(1180, 410, 1700, 470), P('#56c8ec'))
        c.drawOval(skia.Rect(1180, 410, 1700, 470), P('#8e98a6', stroke=8))
        bubbles(c, 1440, 450, st, n=10, seed=3, life=1.5, rise=40, size=1.3)
        c.drawLine(1500, 720, 1560, 160, P('#f2b81c', stroke=14))
        c.drawLine(1560, 160, 1400, 200, P('#f2b81c', stroke=10))
        c.drawLine(1400, 200, 1400, 430, P('#9aa3b1', stroke=4))
        z = 1.0 + 0.03 * st
        person(c, 1100, 760, 230, pose=pose_walk(st), body='#3b63b8')

    def Rig(c, t, st):
        vgrad(c, ['#cfeaf7', '#e8f6ff'], y1=300)
        c.drawRect(skia.Rect(0, 300, W, H), P(shader=lin(0, 300, 0, H, ['#3a8fbf', '#0f3d63'])))
        c.drawRect(skia.Rect(0, 220, 700, 300), P('#7a7f88'))
        rrect(c, 380, 120, 560, 220, 10, P('#3b4252'))
        for k in range(3):
            c.drawCircle(420 + k * 50, 160, 14, P('#f4f6fa'))
            c.drawLine(420 + k * 50, 160, 420 + k * 50 + 8, 150, P('#e0463d', stroke=3))
        text(c, 'AIR', 470, 208, 30, 'black', YEL)
        seabed(c, 900, '#3a3226', seed=7)
        dx = 1150
        diver(c, dx, 905, 430, t, rot=0, view='side', helmet=True, fins=None, tank='#c9d2dc', pose=boot_pose())
        hx, hy = helmet_top(dx, 905, 430, 0, False)
        umbilical(c, 540, 220, hx, hy, sag=380, w=9)
        for j in range(8):
            u = ((st * 0.5 + j / 8) % 1)
            p0 = (540, 220)
            bx = lerp(540, hx, u)
            by = lerp(220, hy, u) + 380 * 4 * u * (1 - u) * 0.75
            c.drawCircle(bx, by, 7, P('#ffffff', 0.9))
        bubbles(c, hx + 60, hy - 30, st, n=10, seed=8)
        k1 = pop(st, 0.6)
        if k1 > 0:
            label_box(c, 'HELMET', 1500, 380, 44, '#14254f', YEL, a=clamp(k1))
            arrow(c, 1420, 400, hx + 60, hy + 40, YEL, clamp(k1), 7, 26)
        k2 = pop(st, 2.2)
        if k2 > 0:
            label_box(c, 'AIR FROM THE SURFACE', 760, 520, 40, '#14254f', YEL, a=clamp(k2))

    def Radio(c, t, st):
        murk(c, st, 0.6)
        c.save()
        cam(c, 960, 540, 1.0 + 0.03 * st)
        diver(c, 760, 1700, 1500, t, rot=0, view='side', helmet=True, fins=None, tank='#c9d2dc', pose=boot_pose())
        c.restore()
        for j in range(3):
            ph = (st * 1.2 + j / 3) % 1
            c.drawArc(skia.Rect(900 - 120 - ph * 200, 300 - 120 - ph * 200, 900 + 120 + ph * 200, 300 + 120 + ph * 200), -80, 60, False, P(YEL, 1 - ph, stroke=8))
        for i, wd in enumerate(('LEFT.', 'DOWN.', 'STOP.')):
            t0 = C.L(3) + 0.3 + i * (C.ld[3] / 3)
            if t > t0:
                k = pop(t, t0)
                c.save()
                c.translate(1430, 300 + i * 190)
                c.scale(k, k)
                rrect(c, -170, -70, 170, 50, 26, P('#ffffff'))
                text(c, wd, 0, 12, 70, 'anton', '#14254f')
                c.restore()

    def Murk(c, t, st):
        vgrad(c, ['#2a2015', '#0d0905'])
        particles(c, st, 140, 19, (0, 0, W, H), '#8a744c', a=0.5, rmin=2, rmax=7, vx=14, vy=-4)
        c.drawRect(skia.Rect(0, 470, W, 610), P('#3b342b'))
        for k in range(6):
            c.drawCircle(320 + k * 260, 540, 22, P('#2a241d'))
        c.drawRect(skia.Rect(0, 470, W, 610), P(shader=lin(0, 470, 0, 610, ['#6b6052', '#3b342b', '#221d17'])))
        for k in range(6):
            c.drawCircle(320 + k * 260, 540, 22, P('#7a6e5e'))
            c.drawCircle(320 + k * 260, 540, 12, P('#2a241d'))
        hx = 700 + 200 * math.sin(st * 0.8)
        for (dx, ph) in ((0, 0), (260, 1.3)):
            x = hx + dx
            y = 540 + 20 * math.sin(st * 1.5 + ph)
            c.drawLine(x - 160, 1000, x - 10, y + 60, P('#2b3142', stroke=70))
            rrect(c, x - 55, y - 20, x + 45, y + 80, 34, P('#e0a43a'))
            for f in range(4):
                rrect(c, x - 52 + f * 25, y - 60, x - 32 + f * 25, y + 10, 10, P('#e0a43a'))
            rrect(c, x + 30, y + 10, x + 70, y + 40, 14, P('#e0a43a'))
        c.drawRect(skia.Rect(0, 0, W, H), P(shader=rad(hx + 130, 560, 520, [('#000000', 0), ('#000000', 0.75)])))
        k = pop(st, 0.4)
        c.save()
        c.translate(1400, 300)
        c.scale(k, k)
        label_box(c, 'VISIBILITY: ZERO', 0, 0, 50, '#ffffff', '#5a1f1a', accent='#ff5a4f')
        c.restore()

    def Sparks(c, t, st):
        murk(c, st, 0.5)
        c.drawRect(skia.Rect(0, 380, W, 700), P(shader=lin(0, 380, 0, 700, ['#6b6458', '#4a443b'])))
        c.drawLine(0, 540, W, 540, P('#2a261f', stroke=8))
        x = 300 + st * 260
        c.drawLine(300, 540, x, 540, P('#c7a26a', stroke=12))
        arc_glow(c, x, 540, st, 1.2)
        bubbles(c, x, 520, st, n=12, seed=34, life=1.4, rise=380, size=1.3, a=0.6)
        t0 = C.L(5) + C.ld[5] * 0.58
        if t > t0:
            slam(c, 'WITH SPARKS.', 1250, 300, t - t0, 120, YEL, rot=-5)

    def Tender(c, t, st):
        vgrad(c, ['#9fd8f2', '#e2f4fc'], y1=560)
        c.drawRect(skia.Rect(0, 560, W, H), P(shader=lin(0, 560, 0, H, ['#2a86b8', '#0d3d63'])))
        c.drawRect(skia.Rect(0, 520, 1100, 600), P('#8a8f99'))
        c.drawRect(skia.Rect(0, 600, 1100, H), P('#6f747d'))
        for k in range(5):
            c.drawOval(skia.Rect(240, 470 - k * 14, 460, 520 - k * 14), P('#f2b81c', stroke=12))
        person(c, 600, 522, 330, pose=dict(larm=50, larm2=80, rarm=-40, rarm2=-70), body='#e86a2b')
        rrect(c, 560, 210, 640, 236, 10, P('#ffffff'))
        c.drawArc(skia.Rect(562, 170, 638, 250), 180, 180, True, P('#ffffff'))
        hose = skia.Path()
        hose.moveTo(660, 420)
        hose.cubicTo(900, 440, 1050, 480, 1110, 560)
        hose.cubicTo(1160, 640, 1250, 760, 1400, 900)
        c.drawPath(hose, P('#f2b81c', stroke=9))
        bubbles(c, 1420, 880, st, n=14, seed=40, life=2.4, rise=340, size=1.4)
        if t > C.L(7):
            k = pop(t, C.L(7))
            c.save()
            c.translate(600, 120 + 70)
            c.scale(k, k)
            label_box(c, 'TENDER', 0, 0, 70, '#14254f', YEL)
            c.restore()

    def Months(c, t, st):
        vgrad(c, ['#0c2a46', '#06162a'])
        m = 1 + int(clamp(st / 4.2) * 6)
        calendar(c, 520, 540, m, 0, 1.1, label='MONTH')
        n = 2 + int(st * 2.2)
        for k in range(n):
            c.drawOval(skia.Rect(1100, 760 - k * 22, 1500, 820 - k * 22), P('#f2b81c', stroke=12))
        person(c, 1650, 840, 260, pose=POSE_SIT, body='#e86a2b')
        for k in range(3):
            bubbles(c, 900 + k * 120, 900, st + k, n=4, seed=50 + k, life=3, rise=200, size=1.0, a=0.35)

    def SuitUp(c, t, st):
        vgrad(c, ['#9fd8f2', '#e2f4fc'], y1=620)
        c.drawRect(skia.Rect(0, 620, W, H), P('#6f747d'))
        z = lerp(1.0, 1.3, eout(clamp(st / 1.0)))
        c.save()
        cam(c, 960, 520, z)
        person(c, 960, 960, 760, pose=dict(rarm=-95, rarm2=-95, larm=20, larm2=40), body='#2b6fd6')
        c.drawArc(skia.Rect(860, 200, 1060, 380), 180, 180, True, P('#f2f4f7'))
        rrect(c, 840, 286, 1080, 312, 10, P('#f2f4f7'))
        c.restore()
        t0 = C.L(9) + C.ld[9] * 0.7
        if t > t0:
            slam(c, 'SUIT UP.', 1420, 420, t - t0, 170, YEL, rot=-6)

    shots = [(0, Weld), (C.cut(1), Sign), (C.cut(2), Rig), (C.cut(3), Radio), (C.cut(4), Murk), (C.cut(5), Sparks),
             (C.cut(6), Tender), (C.cut(8), Months), (C.cut(9), SuitUp)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 5: OFFSHORE DIVER =======================
def sea_surface_scene(c, st, sky=('#1b2346', '#c2566a', '#f7b267'), horizon=560, water=('#3a3f6b', '#121633'), glint='#ffcf9a'):
    vgrad(c, list(sky), [0, 0.6, 1] if len(sky) == 3 else None, y1=horizon)
    c.drawRect(skia.Rect(0, horizon, W, H), P(shader=lin(0, horizon, 0, H, list(water))))
    for k in range(10):
        p_ = skia.Path()
        y0 = horizon + 10 + k * 42
        p_.moveTo(-20, y0)
        for x in range(-20, W + 40, 40):
            p_.lineTo(x, y0 + (3 + k * 0.6) * math.sin(x * 0.01 + st * 1.4 + k))
        c.drawPath(p_, P(glint, 0.16, stroke=3))


def scene_offshore(C):
    def Under(c, t, st):
        sea(c, 0.55)
        rays(c, st, 0.05)
        c.save()
        cam(c, 960, 600, 1.0 + 0.03 * st)
        platform(c, 960, -180, 1.6, legs_to=1100)
        seabed(c, 860, '#2b2a2a', seed=3)
        rrect(c, -50, 800, W + 50, 850, 24, P('#4a5466'))
        c.drawLine(-50, 812, W + 50, 812, P('#6b7587', stroke=4))
        diver(c, 1180, 820, 300, t, rot=0, view='side', helmet=True, fins=None, tank='#c9d2dc',
              pose=dict(larm=120, larm2=110, rarm=110, rarm2=95, lleg=70, lleg2=-20, rleg=60, rleg2=-30))
        hx, hy = helmet_top(1180, 820, 300, 0, False)
        umbilical(c, hx, hy, 900, -40, sag=-60)
        beam(c, 1260, 640, 120, 500, 14, 0.3)
        fish_school(c, t, 500, 420, 10, 31, '#d9e6f2', 0.9, 40)
        c.restore()
        vignette(c, 0.6)

    def Heli(c, t, st):
        sea_surface_scene(c, st)
        platform(c, 1450, 560, 0.55, legs_to=620, lights=0.8)
        u = clamp(st / 3.6)
        hx = lerp(200, 1380, eio(u))
        hy = lerp(240, 330, eio(u))
        helicopter(c, hx, hy, 0.8, t)

    def Clock(c, t, st):
        day = 0.5 + 0.5 * math.sin(st * 2.2)
        sky = (mix('#0a1030', '#5fb6e6', day), mix('#1a2150', '#bfe3f5', day))
        sea_surface_scene(c, st, sky=sky, water=(mix('#0d1230', '#2a86b8', day), mix('#05081a', '#0d3d63', day)), glint='#e9fbff')
        ang = st * 2.2
        c.save()
        c.clipRect(skia.Rect(0, 0, W, 560))
        c.drawCircle(960 + math.cos(ang - 1.57) * 700, 560 + math.sin(ang - 1.57) * 420, 50, P('#fff1b0', day))
        c.drawCircle(960 - math.cos(ang - 1.57) * 700, 560 - math.sin(ang - 1.57) * 420, 40, P('#e8eef7', 1 - day))
        c.restore()
        platform(c, 960, 560, 0.75, legs_to=640, lights=1 - day)
        cx, cy = 1560, 330
        c.drawCircle(cx, cy, 120, P('#f4f6fa'))
        c.drawCircle(cx, cy, 120, P('#1b2130', stroke=10))
        for k in range(12):
            a = math.radians(k * 30)
            c.drawLine(cx + math.cos(a) * 98, cy + math.sin(a) * 98, cx + math.cos(a) * 110, cy + math.sin(a) * 110, P('#1b2130', stroke=4))
        c.drawLine(cx, cy, cx + math.sin(st * 6) * 90, cy - math.cos(st * 6) * 90, P('#e0463d', stroke=6))
        c.drawLine(cx, cy, cx + math.sin(st * 0.5) * 60, cy - math.cos(st * 0.5) * 60, P('#1b2130', stroke=9))
        label_box(c, 'WEEKS OFFSHORE', 960, 250, 50, '#14254f', YEL, a=clamp(st / 0.4))

    def Profile(c, t, st):
        vgrad(c, ['#0c2a46', '#06162a'])
        x0, x1, y0, y1 = 360, 1700, 230, 820
        c.drawLine(x0, y0, x1, y0, P('#5fb6e6', stroke=4))
        c.drawLine(x0, y0, x0, y1, P('#ffffff', 0.5, stroke=3))
        text(c, 'SURFACE', x0 - 20, y0 + 12, 30, 'black', '#5fb6e6', align='right')
        text(c, 'DEPTH', x0 - 20, y1, 30, 'black', '#9fb4cc', align='right')
        pts = [(0, 0), (0.08, 1.0), (0.35, 1.0), (0.42, 0.6), (0.55, 0.6), (0.6, 0.4), (0.75, 0.4), (0.8, 0.2), (0.95, 0.2), (1.0, 0.0)]
        P_ = [(x0 + (x1 - x0) * a, y0 + (y1 - y0) * b) for a, b in pts]
        u = clamp(st / 3.8)
        path = skia.Path()
        path.moveTo(*P_[0])
        L_ = sum(math.dist(P_[i], P_[i + 1]) for i in range(len(P_) - 1))
        acc, tgt = 0.0, u * L_
        cur = P_[0]
        for i in range(len(P_) - 1):
            d = math.dist(P_[i], P_[i + 1])
            if acc + d >= tgt:
                f = (tgt - acc) / d if d else 0
                cur = (lerp(P_[i][0], P_[i + 1][0], f), lerp(P_[i][1], P_[i + 1][1], f))
                path.lineTo(*cur)
                break
            path.lineTo(*P_[i + 1])
            acc += d
            cur = P_[i + 1]
        c.drawPath(path, P(YEL, stroke=10))
        c.drawCircle(cur[0], cur[1], 16, P('#ffffff'))
        for (a, b) in pts[3:9:2]:
            xx = x0 + (x1 - x0) * (a + 0.065)
            yy = y0 + (y1 - y0) * b
            if u * L_ > 0:
                text(c, 'STOP', xx, yy - 24, 34, 'black', YEL, clamp((cur[0] - xx + 80) / 60))

    def Soda(c, t, st):
        vgrad(c, ['#2a0f14', '#12060a'])
        shake_x = 18 * math.sin(st * 40) * (1 - clamp((st - 1.6) / 0.2))
        bx, by = 560 + shake_x, 620
        bot = skia.Path()
        bot.moveTo(bx - 80, by + 220)
        bot.lineTo(bx - 80, by - 60)
        bot.cubicTo(bx - 80, by - 140, bx - 30, by - 160, bx - 30, by - 230)
        bot.lineTo(bx + 30, by - 230)
        bot.cubicTo(bx + 30, by - 160, bx + 80, by - 140, bx + 80, by - 60)
        bot.lineTo(bx + 80, by + 220)
        bot.close()
        c.drawPath(bot, P('#7fd38a', 0.55))
        c.drawPath(bot, P('#ffffff', 0.6, stroke=4))
        opened = st > 1.6
        if not opened:
            rrect(c, bx - 36, by - 260, bx + 36, by - 226, 6, P('#e0463d'))
        for k in range(30):
            rnd = random.Random(k)
            age = (st * (2.5 if opened else 0.6) + rnd.random()) % 1
            yy = by + 200 - age * (420 if opened else 380)
            if opened and yy < by - 230:
                yy = by - 230 - (age * 600 - 400)
            c.drawCircle(bx + rnd.uniform(-60, 60) * (1 if yy > by - 150 else 0.3), yy, rnd.uniform(3, 8), P('#ffffff', 0.7, stroke=2))
        rrect(c, 1080, 470, 1760, 690, 110, P('#7a1220'))
        rrect(c, 1100, 490, 1740, 670, 90, P('#c42b3a'))
        for k in range(14):
            rnd = random.Random(k + 40)
            bx2 = 1150 + ((rnd.random() * 560 + st * 120) % 560)
            grow = clamp((st - rnd.random() * 1.5) / 0.6)
            c.drawCircle(bx2, 580 + rnd.uniform(-50, 50), 6 + 20 * grow, P('#ffffff', 0.75, stroke=3))
        text(c, 'YOUR BLOOD', 1420, 760, 40, 'black', '#ff9aa5')

    def Bends(c, t, st):
        vgrad(c, ['#3a0d14', '#12060a'])
        for k in range(20):
            rnd = random.Random(k)
            c.drawCircle(rnd.uniform(100, W - 100), rnd.uniform(150, 850) - st * 60, rnd.uniform(8, 30), P('#ffffff', 0.3, stroke=3))
        slam(c, 'THE BENDS', 960, 560, st, 220, '#ff5a4f')

    def Chamber(c, t, st):
        vgrad(c, ['#9fd8f2', '#e2f4fc'], y1=700)
        c.drawRect(skia.Rect(0, 700, W, H), P('#6f747d'))

        def inside():
            person(c, 860, 790, 380, pose=dict(POSE_SIT, rarm=120, rarm2=170), body=GRAY)
            rrect(c, 930, 440, 1020, 545, 10, P('#e0463d'))
            text(c, 'SNACK', 975, 505, 24, 'black', '#ffffff')
        chamber(c, 860, 570, 1240, 470, inside)
        fr = 0.8 - 0.12 * st
        gauge(c, 1680, 420, 120, fr, 'PRESSURE')
        c.drawRect(skia.Rect(300, 800, 1420, 822), P('#4a5466'))
        if t > C.L(7):
            for i, (s_, col_) in enumerate((('SNACKS: YES', '#2bb35a'), ('LEAVING: NO', '#e0463d'))):
                t0 = C.L(7) + i * C.ld[7] * 0.5
                if t > t0:
                    k = pop(t, t0)
                    c.save()
                    c.translate(560 + i * 640, 230)
                    c.scale(k, k)
                    label_box(c, s_, 0, 0, 52, '#ffffff', col_)
                    c.restore()

    def Bell(c, t, st):
        u = clamp(st / 6.0)
        sea(c, 0.4 + 0.5 * u)
        rays(c, st, 0.05 * (1 - u))
        snow(c, t, 70, 23, 0.4, vy=-60)
        bell(c, 960, 380 + 60 * math.sin(st * 0.4), 1.4, light=1.0)
        if t > C.L(9):
            k = pop(t, C.L(9))
            c.save()
            c.translate(960, 800)
            c.scale(k, k)
            label_box(c, 'LEVEL 6: ONE MONTH UNDER PRESSURE', 0, 0, 48, '#14254f', YEL)
            c.restore()
        vignette(c, 0.6)

    shots = [(0, Under), (C.cut(1), Heli), (C.cut(2), Clock), (C.cut(3), Profile), (C.cut(4), Soda), (C.cut(5), Bends),
             (C.cut(6), Chamber), (C.cut(8), Bell)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 6: SATURATION DIVER =======================
def scene_sat(C):
    def Days(c, t, st):
        vgrad(c, ['#3b4252', '#1b2130'])
        for k in range(12):
            c.drawCircle(120 + k * 160, 120, 10, P('#5d6777'))
            c.drawCircle(120 + k * 160, 960, 10, P('#5d6777'))
        d = 1 + int(27 * eout(clamp(st / max(0.5, C.ld[0] + 0.6))))
        k = back(clamp(st / 0.4))
        calendar(c, 960, 560, d, 28, 1.25 * k)
        label_box(c, 'UNDER PRESSURE', 960, 220, 50, '#14254f', YEL, a=clamp(st / 0.4))

    def Ship(c, t, st):
        z = lerp(1.0, 2.3, eio(clamp((st - 0.6) / 2.4)))
        c.save()
        cam(c, 905, 380, z)
        sea_surface_scene(c, st, sky=('#7cc4ea', '#d8f1ff'), horizon=470, water=('#1e8fc8', '#0a3a5c'), glint='#e9fbff')
        dive_ship(c, 960, 470, 1.3, cut=True)
        for k in range(3):
            px = 700 + k * 95
            rrect(c, px - 40, 400, px + 40, 412, 4, P('#d9d4c6'))
            person(c, px, 398, 70, pose=POSE_SIT, body=GRAY)
        c.restore()
        if st > 1.4:
            k = pop(st, 1.4)
            c.save()
            c.translate(960, 820)
            c.scale(k, k)
            label_box(c, 'HOME: A STEEL CHAMBER', 0, 0, 48, '#14254f', YEL)
            c.restore()

    def Same(c, t, st):
        sea_surface_scene(c, st, sky=('#7cc4ea', '#d8f1ff'), horizon=300, water=('#1e8fc8', '#06162a'), glint='#e9fbff')
        dive_ship(c, 600, 300, 0.75, cut=True)
        seabed(c, 820, '#2b2a2a', seed=9)
        diver(c, 1350, 830, 230, t, rot=0, view='side', helmet=True, fins=None, tank='#c9d2dc', pose=boot_pose())
        u = clamp(st / 1.6)
        y0, y1 = 250, 250 + (790 - 250) * u
        yy = y0
        while yy < y1:
            c.drawLine(560, yy, 560, min(yy + 20, y1), P(YEL, stroke=6))
            yy += 36
        if u >= 1:
            c.drawLine(560, 790, 1290, 790, P(YEL, stroke=6))
            k = pop(st, 1.6)
            c.save()
            c.translate(1000, 560)
            c.scale(k, k)
            label_box(c, 'SAME PRESSURE', 0, 0, 64, '#14254f', YEL)
            c.restore()
        gauge(c, 330, 560, 110, 0.62, 'CHAMBER')
        gauge(c, 1640, 560, 110, 0.62, 'SEAFLOOR')

    def Full(c, t, st):
        vgrad(c, ['#0c2a46', '#06162a'])
        lvl = clamp(st / 2.4)
        c.save()
        cam(c, 760, 540, 1.0)
        top = 900 - 760 * lvl
        c.saveLayer(None, None)
        person(c, 760, 900, 760, body='#3a4a66')
        p_ = skia.Paint()
        p_.setBlendMode(skia.BlendMode.kSrcATop)
        p_.setColor(col('#38c6d9', 0.85))
        c.drawRect(skia.Rect(0, top, W, H), p_)
        c.restore()
        c.restore()
        for k in range(18):
            rnd = random.Random(k)
            bx, by = 760 + rnd.uniform(-60, 60), lerp(880, top + 30, (st * 0.5 + rnd.random()) % 1)
            if by > top:
                c.drawCircle(bx, by, rnd.uniform(4, 9), P('#e6fbff', 0.7, stroke=2))
        text(c, '%d%%' % int(100 * lvl), 1380, 520, 160, 'anton', YEL, shadow=0.5)
        text(c, 'FULL OF GAS', 1380, 600, 50, 'black', '#ffffff')
        if lvl >= 1:
            k = pop(st, 2.5)
            c.save()
            c.translate(1380, 760)
            c.scale(k, k)
            label_box(c, 'STAY LONGER: SAME TRIP HOME', 0, 0, 38, '#14254f', YEL)
            c.restore()

    def Deco(c, t, st):
        vgrad(c, ['#1e6fa3', '#082440', '#020a16'], [0, 0.4, 1])
        rows = [30, 60, 90, 120, 150, 180]
        for i, m in enumerate(rows):
            t0 = 0.3 + i * 0.6
            if st < t0:
                continue
            k = pop(st, t0)
            y = 230 + i * 110
            c.save()
            c.translate(0, 0)
            text(c, '%d m' % m, 560, y + 16, 54, 'anton', '#ffffff', clamp(k), align='right')
            arrow(c, 600, y, 720, y, YEL, clamp(k), 6, 22)
            for d in range(i + 1):
                rrect(c, 760 + d * 80, y - 34, 820 + d * 80, y + 26, 8, P('#f4f6fa', clamp(k)))
                rrect(c, 760 + d * 80, y - 34, 820 + d * 80, y - 18, 8, P('#e0463d', clamp(k)))
            text(c, '%d DAY%s' % (i + 1, '' if i == 0 else 'S'), 780 + (i + 1) * 80, y + 16, 44, 'black', YEL, clamp(k), align='left')
            c.restore()
        label_box(c, 'TRIP HOME', 1500, 200, 46, '#14254f', YEL, a=clamp(st / 0.3))

    def Bellx(c, t, st):
        sea_surface_scene(c, st, sky=('#7cc4ea', '#d8f1ff'), horizon=160, water=('#1e8fc8', '#020a16'), glint='#e9fbff')
        dive_ship(c, 960, 160, 0.6)
        seabed(c, 900, '#2b2a2a', seed=11)
        u = clamp(st / 2.4)
        back_ = clamp((st - 3.2) / 1.5)
        y = lerp(260, 700, eio(u)) - lerp(0, 440, eio(back_))
        bell(c, 960, y, 1.0, light=1.0)
        if u >= 1 and back_ <= 0:
            diver(c, 1260, 905, 200, t, rot=0, view='side', helmet=True, fins=None, tank='#c9d2dc', pose=boot_pose())
        arrow(c, 1500, 300 if back_ <= 0 else 760, 1500, 760 if back_ <= 0 else 300, YEL, 0.8, 10, 34)

    def Voice(c, t, st):
        vgrad(c, ['#0c2a46', '#06162a'])
        text(c, 'AIR', 300, 380, 60, 'anton', '#9fb4cc', align='right')
        text(c, 'HELIUM', 300, 700, 60, 'anton', YEL, align='right')
        for row, (y, fq, amp, colr) in enumerate(((360, 0.012, 60, '#9fb4cc'), (680, 0.07, 45, YEL))):
            p_ = skia.Path()
            for x in range(360, 1700, 6):
                env = math.sin(math.pi * (x - 360) / 1340)
                v = y + amp * env * math.sin(x * fq - st * (6 if row == 0 else 30)) * (0.8 + 0.2 * math.sin(x * 0.003 + st))
                (p_.moveTo if x == 360 else p_.lineTo)(x, v)
            c.drawPath(p_, P(colr, stroke=6))
        k = pop(st, 0.8)
        c.save()
        c.translate(1500, 210)
        c.scale(k, k)
        label_box(c, 'HELIUM + OXYGEN', 0, 0, 44, '#14254f', YEL)
        c.restore()

    def Balloon(c, t, st):
        vgrad(c, ['#3b4252', '#1b2130'])
        rrect(c, 300, 260, 620, 860, 50, P('#1b2130'))
        rrect(c, 320, 290, 600, 830, 36, P(shader=lin(0, 290, 0, 830, ['#2b6fd6', '#14254f'])))
        text(c, 'HOME', 460, 420, 54, 'anton', '#ffffff')
        c.drawCircle(460, 620, 70, P('#2bb35a'))
        text(c, 'CALLING', 460, 740, 36, 'black', '#cfe0ff')
        k = pop(st, 0.3)
        c.save()
        c.translate(1060, 430)
        c.scale(k, k)
        rrect(c, -330, -120, 330, 110, 40, P('#ffffff'))
        p_ = skia.Path()
        p_.moveTo(-280, 60)
        p_.lineTo(-420, 160)
        p_.lineTo(-200, 100)
        c.drawPath(p_, P('#ffffff'))
        x = -250
        for i, ch in enumerate('HI MOM!'):
            dy = 22 * math.sin(st * 18 + i * 1.1)
            text(c, ch, x, 30 + dy, 110, 'anton', '#e0463d', align='left')
            x += tw(ch, 110, 'anton') + 6
        c.restore()
        bx, by = 1560, 300 + 20 * math.sin(st * 1.3)
        c.drawOval(skia.Rect(bx - 90, by - 120, bx + 90, by + 110), P(shader=rad(bx - 30, by - 50, 160, ['#ff8a7a', '#e0463d', '#9c1f17'], [0, 0.5, 1])))
        p_ = skia.Path()
        p_.moveTo(bx, by + 110)
        p_.lineTo(bx - 14, by + 130)
        p_.lineTo(bx + 14, by + 130)
        p_.close()
        c.drawPath(p_, P('#9c1f17'))
        s_ = skia.Path()
        s_.moveTo(bx, by + 130)
        s_.cubicTo(bx - 40, by + 220, bx + 40, by + 300, bx, by + 420)
        c.drawPath(s_, P('#ffffff', stroke=3))

    def Lock(c, t, st):
        vgrad(c, ['#3b4252', '#1b2130'])
        def crew():
            for k in range(3):
                person(c, 520 + k * 300, 760, 300, pose=dict(POSE_SIT, rarm=40, rarm2=80), body=[GRAY, '#6b7a5a', '#7a5a6b'][k])
        chamber(c, 960, 560, 1500, 520, crew)
        rrect(c, 820, 140, 1100, 260, 30, P('#8e98a6'))
        c.drawCircle(960, 200, 46, P('#3b4252'))
        u = clamp(st / 1.6)
        ty = lerp(170, 470, eio(u))
        rrect(c, 860, ty - 20, 1060, ty + 20, 8, P('#c9d2dc'))
        c.drawOval(skia.Rect(890, ty - 60, 1030, ty - 10), P('#ffffff'))
        c.drawCircle(940, ty - 40, 20, P('#e8a33a'))
        c.drawCircle(985, ty - 42, 16, P('#5fae4a'))
        label_box(c, 'AIRLOCK', 1300, 200, 44, '#14254f', YEL, a=clamp(st / 0.3))

    def Choice(c, t, st):
        vgrad(c, ['#0c1430', '#050914'])
        text(c, 'WOULD YOU SIGN UP?', 960, 250, fit('WOULD YOU SIGN UP?', 110, 1300), 'anton', '#ffffff', eout(st / 0.4), shadow=0.5)
        text(c, '28 DAYS. SEALED IN.', 960, 340, 50, 'black', YEL, clamp(st / 0.5))
        hov = int(st * 1.6) % 2
        for i, (s_, colr, x) in enumerate((('SIGN UP', '#2bb35a', 620), ('NO THANKS', '#e0463d', 1300))):
            k = pop(st, 0.3 + i * 0.15)
            if k <= 0:
                continue
            on = (i == hov)
            c.save()
            c.translate(x, 600)
            c.scale(k * (1.08 if on else 1.0), k * (1.08 if on else 1.0))
            rrect(c, -260, -110, 260, 110, 40, P(colr))
            if on:
                rrect(c, -275, -125, 275, 125, 46, P('#ffffff', stroke=6))
            text(c, s_, 0, 28, fit(s_, 84, 460), 'anton', '#ffffff')
            c.restore()

    shots = [(0, Days), (C.cut(1), Ship), (C.cut(2), Same), (C.cut(3), Full), (C.cut(4), Deco), (C.cut(5), Bellx),
             (C.cut(6), Voice), (C.cut(7), Balloon), (C.cut(8), Lock), (C.cut(9), Choice)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 7: THE HUMAN LIMIT =======================
def scene_limit(C):
    def Stop(c, t, st):
        sea(c, 0.85)
        snow(c, t, 70, 41, 0.4, vy=-30)
        c.save()
        cam(c, 960, 520, 1.0 + 0.05 * st)
        diver(c, 960, 900, 560, t, rot=0, view='front', helmet=True, fins=None, tank='#c9d2dc', pose=dict(larm=30, larm2=40, rarm=-30, rarm2=-40))
        c.restore()
        pul = 0.5 + 0.5 * math.sin(st * 5)
        c.drawRect(skia.Rect(0, 0, W, H), P(shader=rad(960, 540, 1100, [('#ff2a2a', 0), ('#ff2a2a', 0), ('#ff2a2a', 0.35 * pul * clamp(st / 1.5))], [0, 0.55, 1])))
        t0 = C.ld[0] * 0.8
        if st > t0:
            slam(c, 'STOP.', 1450, 420, st - t0, 170, '#ff5a4f', rot=-6)

    def Years(c, t, st):
        sea(c, 0.8)
        for i in range(8):
            y = 300 + i * 220 - st * 160
            if -50 < y < 900:
                c.drawLine(1300, y, 1420, y, P('#ffffff', 0.5, stroke=4))
                text(c, '%d m' % (40 + i * 20), 1450, y + 14, 40, 'black', '#ffffff', 0.8, align='left')
        snow(c, t, 70, 43, 0.4, vy=-200)
        diver(c, 760, 760, 420, t, rot=0, view='front', helmet=True, fins=None, tank='#c9d2dc', pose=boot_pose())
        hx, hy = helmet_top(760, 760, 420, 0, False)
        umbilical(c, hx, hy, 560, -40, sag=-40)
        yr = 1 + int(clamp(st / 3.8) * 9)
        label_box(c, 'YEAR %d' % yr, 1000, 260, 60, '#14254f', YEL)

    def Nerves(c, t, st):
        amp = 10 * clamp(st / 2.0)
        dx, dy = shake(t, amp)
        c.save()
        c.translate(dx, dy)
        sea(c, 0.9)
        person(c, 760, 900, 700, body='#2b3446')
        for k in range(7):
            rnd = random.Random(k + int(st * 8))
            x0, y0 = 760 + rnd.uniform(-80, 80), rnd.uniform(300, 800)
            p_ = skia.Path()
            p_.moveTo(x0, y0)
            for j in range(5):
                p_.lineTo(x0 + rnd.uniform(-60, 60), y0 + (j + 1) * 30)
            c.drawPath(p_, P(YEL, 0.8, stroke=5))
        c.restore()
        v = lerp(120, 150, eout(clamp(st / 1.5)))
        depth_box(c, 1450, 400, v, 'm', 'DEPTH', 110, col='#ff5a4f' if v >= 149.5 else YEL)

    def Shake(c, t, st):
        dx, dy = shake(t, 12)
        c.save()
        c.translate(dx, dy)
        vgrad(c, ['#2a0f14', '#12060a'])
        items = (('HANDS TREMBLE', 420), ('STOMACH FLIPS', 960), ('ROOM SPINS', 1500))
        for i, (s_, x) in enumerate(items):
            t0 = C.ld[3] * i / 3
            if st < t0:
                continue
            k = pop(st, t0)
            c.save()
            c.translate(x, 520)
            c.scale(k, k)
            c.drawCircle(0, -40, 170, P('#ff5a4f', 0.15))
            if i == 0:
                c.rotate(8 * math.sin(st * 30))
                rrect(c, -60, -60, 60, 70, 30, P('#f0c9a8'))
                for f in range(4):
                    rrect(c, -58 + f * 30, -150, -34 + f * 30, -40, 12, P('#f0c9a8'))
                c.save()
                c.rotate(-40)
                rrect(c, 40, 0, 70, 90, 14, P('#f0c9a8'))
                c.restore()
            elif i == 1:
                c.rotate(25 * math.sin(st * 6))
                c.drawOval(skia.Rect(-90, -110, 90, 50), P('#ff8a7a'))
                c.drawOval(skia.Rect(-40, -80, 40, 0), P('#ffb0a5'))
            else:
                c.rotate(st * 200)
                for r_ in range(1, 6):
                    c.drawArc(skia.Rect(-r_ * 24, -40 - r_ * 24, r_ * 24, -40 + r_ * 24), r_ * 70, 260, False, P('#ffffff', stroke=10))
            c.restore()
            text(c, s_, x, 800, 54, 'anton', '#ffffff', clamp(k))
        c.restore()

    def Record(c, t, st):
        top, bot = 200, 860
        vgrad(c, ['#1e6fa3', '#082440', '#020a16'], [0, 0.35, 1])
        g = eout(clamp((st - 0.6) / 3.2))
        c.drawLine(380, top, 380, bot, P('#ffffff', 0.5, stroke=4))
        for m in range(0, 535, 100):
            y = top + (bot - top) * m / 534
            c.drawLine(360, y, 400, y, P('#ffffff', 0.7, stroke=3))
            text(c, '%d' % m, 340, y + 12, 32, 'black', '#ffffff', 0.8, align='right')
        dy = top + (bot - top) * g
        c.drawLine(380, dy, 900, dy, P(YEL, 0.6, stroke=3))
        diver(c, 760, min(dy, bot) - 10, 230, t, rot=0, view='front', helmet=True, fins=None, tank='#c9d2dc', pose=boot_pose())
        k = pop(st, 0.1)
        c.save()
        c.translate(1400, 320)
        c.scale(k, k)
        text(c, '1988', 0, 0, 150, 'anton', '#ffffff', clamp(k), shadow=0.5)
        text(c, 'MEDITERRANEAN SEA', 0, 60, 40, 'black', '#9fb4cc', clamp(k))
        c.restore()
        depth_box(c, 1400, 600, int(534 * g), 'm', 'OPEN SEA', 110)
        if t > C.L(5):
            slam(c, 'WORLD RECORD', 1400, 800, t - C.L(5) - C.ld[5] * 0.4, 80, YEL, rot=-4)

    def Fields(c, t, st):
        top, bot = 200, 860
        vgrad(c, ['#082440', '#020a16'])
        c.drawLine(560, top, 560, bot, P(YEL, stroke=6))
        text(c, '534 m', 520, (top + bot) / 2, 60, 'anton', YEL, align='right')
        fh = (bot - top) / 5.84
        n = int(clamp(st / 2.0) * 6.99)
        for k in range(min(n, 6)):
            y1 = bot - k * fh
            y0 = max(top, y1 - fh + 6)
            rrect(c, 700, y0, 1500, y1 - 4, 8, P('#2f8f4e'))
            for j in range(1, 10):
                c.drawLine(700 + j * 80, y0 + 4, 700 + j * 80, y1 - 8, P('#ffffff', 0.5, stroke=2))
            c.drawRect(skia.Rect(700, y0, 1500, y1 - 4), P('#ffffff', 0.8, stroke=3))
        if n >= 6:
            label_box(c, '5+ FOOTBALL FIELDS', 1100, 150 + 20, 48, '#14254f', YEL)

    def Walls(c, t, st):
        sea(c, 0.95)
        snow(c, t, 60, 47, 0.35, vy=-20)
        diver(c, 960, 760, 380, t, rot=0, view='front', helmet=True, fins=None, tank='#c9d2dc', pose=boot_pose())
        u = eout(clamp(st / 1.6))
        c.drawArc(skia.Rect(960 - 330, 480 - 330, 960 + 330, 480 + 330), -90, 360 * u, False, P('#c9d2dc', stroke=36))
        c.drawArc(skia.Rect(960 - 330, 480 - 330, 960 + 330, 480 + 330), -90, 360 * u, False, P('#ffffff', 0.5, stroke=6))
        if u > 0.99:
            k = pop(st, 1.7)
            label_box(c, 'WALLS', 1500, 300, 70, '#14254f', YEL, a=clamp(k))

    shots = [(0, Stop), (C.cut(1), Years), (C.cut(2), Nerves), (C.cut(3), Shake), (C.cut(4), Record), (C.cut(6), Fields),
             (C.cut(7), Walls)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 8: SUB PILOT =======================
def sphere_inside(c, cx, cy, R, t, beanies=False):
    c.drawCircle(cx, cy, R + 30, P('#8f99a8'))
    c.drawCircle(cx, cy, R, P(shader=rad(cx, cy - R * 0.3, R * 1.3, ['#5b6677', '#2b3342'])))
    c.save()
    pth = skia.Path()
    pth.addCircle(cx, cy, R)
    c.clipPath(pth, doAntiAlias=True)
    for (px, py, r) in ((cx, cy + R * 0.55, 34), (cx - R * 0.55, cy + R * 0.62, 26), (cx + R * 0.55, cy + R * 0.62, 26)):
        c.drawCircle(px, py, r, P('#0a121d'))
        c.drawCircle(px, py, r * 0.7, P('#fff4d6', 0.25))
    rrect(c, cx - R * 0.8, cy - R * 0.75, cx + R * 0.8, cy - R * 0.45, 12, P('#1b2130'))
    for k in range(8):
        c.drawCircle(cx - R * 0.65 + k * R * 0.18, cy - R * 0.6, 7, P(['#2bb35a', '#e0463d', YEL][k % 3]))
    s = R / 300
    person(c, cx, cy + R * 0.42, 300 * s, pose=dict(POSE_SIT, rarm=60, rarm2=90, larm=40, larm2=80), body=GRAY)
    person(c, cx - R * 0.5, cy + R * 0.5, 260 * s, rot=-70, pose=dict(POSE_SIT, lleg=40, rleg=45), body='#6b7a5a')
    person(c, cx + R * 0.5, cy + R * 0.5, 260 * s, rot=70, flip=True, pose=dict(POSE_SIT, lleg=40, rleg=45), body='#7a5a6b')
    if beanies:
        g = geom(False)
        for (px, py, hh, rot, colr) in ((cx, cy + R * 0.42, 300 * s, 0, '#e0463d'), (cx - R * 0.5, cy + R * 0.5, 260 * s, -70, '#2b6fd6'),
                                        (cx + R * 0.5, cy + R * 0.5, 260 * s, 70, '#2bb35a')):
            hy_ = g['neck'] - g['hr'] + 6
            hx, hyy = to_screen(px, py, hh, rot, False, 0, hy_)
            hr = g['hr'] * hh / 300
            c.drawArc(skia.Rect(hx - hr * 1.05, hyy - hr * 1.1, hx + hr * 1.05, hyy + hr * 0.5), 180, 180, True, P(colr))
            c.drawCircle(hx, hyy - hr * 1.1, hr * 0.25, P(mix(colr, '#ffffff', 0.4)))
    c.restore()
    c.drawCircle(cx, cy, R, P('#c9d2dc', stroke=10))


def scene_alvin(C):
    def Sink(c, t, st):
        u = clamp(st / 5.0)
        sea(c, 0.3 + 0.5 * u)
        rays(c, st, 0.06 * (1 - u))
        snow(c, t, 70, 51, 0.4, vy=-90)
        sub_alvin(c, 920, 520 + 20 * math.sin(st * 0.6), 1.25, t, lights=u, flip=False)
        mins = int(120 * eout(u))
        label_box(c, '%d:%02d' % (mins // 60, mins % 60), 1560, 260, 80, YEL, '#04070f')
        text(c, 'TIME TO THE BOTTOM', 1560, 150, 30, 'black', '#9fb4cc')

    def Inside(c, t, st):
        vgrad(c, ['#03101f', '#010409'])
        snow(c, t, 40, 53, 0.3)
        z = lerp(1.15, 1.0, eout(clamp(st / 1.5)))
        c.save()
        cam(c, 960, 520, z)
        sphere_inside(c, 960, 500, 360, t)
        c.restore()
        label_box(c, 'ABOUT 2 m WIDE', 1580, 820, 40, '#14254f', YEL, a=clamp((st - 0.6) / 0.3))

    def Dives(c, t, st):
        sea(c, 0.55)
        snow(c, t, 50, 55, 0.35, vy=-30)
        sub_alvin(c, 700, 560, 1.0, t, lights=0.8)
        n = int(5000 * eout(clamp(st / 3.0)))
        k = clamp(st / 0.3)
        text(c, '{:,}{}'.format(n, '+' if n >= 5000 else ''), 1400, 520, 170, 'anton', YEL, k, shadow=0.5)
        text(c, 'DIVES', 1400, 600, 60, 'black', '#ffffff', k)
        label_box(c, 'ALVIN', 700, 280, 54, '#14254f', '#ffffff', a=k)

    def Cold(c, t, st):
        vgrad(c, ['#03101f', '#010409'])
        sphere_inside(c, 800, 520, 360, t, beanies=True)
        mx, my = 1250, 700
        rrect(c, mx - 50, my - 90, mx + 50, my + 30, 14, P('#f4f6fa'))
        c.drawArc(skia.Rect(mx + 30, my - 70, mx + 90, my - 10), -90, 180, False, P('#f4f6fa', stroke=12))
        for k in range(3):
            p_ = skia.Path()
            x0 = mx - 25 + k * 25
            p_.moveTo(x0, my - 100)
            for j in range(6):
                p_.lineTo(x0 + 10 * math.sin(st * 3 + j + k), my - 100 - j * 22 - (st * 30) % 22)
            c.drawPath(p_, P('#ffffff', 0.5, stroke=4))
        tx = 1600
        rrect(c, tx - 30, 220, tx + 30, 720, 30, P('#f4f6fa'))
        c.drawCircle(tx, 740, 60, P('#2b6fd6'))
        rrect(c, tx - 14, 520, tx + 14, 740, 14, P('#2b6fd6'))
        text(c, 'INSIDE', tx + 60, 520, 34, 'black', '#ffffff', align='left')
        text(c, '45-50°F', tx + 60, 565, 40, 'anton', YEL, align='left')

    def Bottle(c, t, st):
        vgrad(c, ['#0c2a46', '#06162a'])
        k = pop(st, 0.1)
        c.save()
        c.translate(620, 520)
        c.scale(k, k)
        rrect(c, -230, -230, 230, 230, 36, P('#f4f6fa'))
        c.drawOval(skia.Rect(-90, -20, 90, 70), P('#5d6777', stroke=14))
        rrect(c, -70, -150, 70, -30, 12, P('#5d6777', stroke=14))
        rrect(c, -60, 70, 60, 140, 10, P('#5d6777'))
        c.drawCircle(0, 0, 200, P('#e0463d', stroke=26))
        c.drawLine(-140, 140, 140, -140, P('#e0463d', stroke=26))
        c.restore()
        text(c, 'NO BATHROOM', 620, 840, 64, 'anton', '#ffffff', clamp(k))
        t0 = C.ld[4] * 0.55
        if st > t0:
            k2 = pop(st, t0)
            c.save()
            c.translate(1380, 520)
            c.scale(k2, k2)
            c.rotate(8 * math.sin(st * 3))
            rrect(c, -80, -150, 80, 230, 40, P('#bfe6f2', 0.8))
            rrect(c, -40, -230, 40, -140, 10, P('#bfe6f2', 0.8))
            rrect(c, -50, -270, 50, -220, 10, P('#2b6fd6'))
            c.restore()
            text(c, 'A BOTTLE.', 1380, 840, 64, 'anton', YEL, clamp(k2))

    def Light(c, t, st):
        top, bot = 160, 860
        vgrad(c, ['#7fd3f5', '#1679b5', '#03101f', '#010308'], [0, 0.15, 0.42, 1])
        c.drawLine(480, top, 480, bot, P('#ffffff', 0.5, stroke=4))
        for km in (0, 1, 2, 3):
            y = top + (bot - top) * km / 3
            c.drawLine(460, y, 500, y, P('#ffffff', 0.7, stroke=3))
            text(c, '{:,} m'.format(km * 1000), 440, y + 12, 34, 'black', '#ffffff', 0.85, align='right')
        y1 = top + (bot - top) / 3
        u = clamp(st / 1.0)
        c.drawLine(520, y1, 520 + 1100 * u, y1, P(YEL, stroke=5))
        if u >= 1:
            text(c, 'LAST SUNLIGHT', 1100, y1 - 24, 44, 'anton', YEL)
        sub_alvin(c, 1200, top + (bot - top) * 0.8, 0.55, t, lights=1.0)

    def Vent(c, t, st):
        sea(c, 1.0)
        snow(c, t, 50, 57, 0.3)
        c.save()
        cam(c, 960, 600, 1.0 + 0.03 * st)
        seabed(c, 860, '#1a1612', seed=5, lit=1.0, litx=900)
        tubeworms(c, 640, 870, t, n=7, s=0.9, seed=3)
        chimney(c, 960, 880, t, 1.25)
        tubeworms(c, 1300, 880, t, n=6, s=0.85, seed=5)
        beam(c, -60, 480, 8, 1500, 13, 0.25)
        c.restore()
        vignette(c, 0.6)
        if t > C.L(7):
            k = pop(t, C.L(7) + 0.2)
            c.save()
            c.translate(1450, 330)
            c.scale(k, k)
            label_box(c, 'TOO MUCH PRESSURE', 0, 0, 44, '#14254f', YEL)
            label_box(c, 'TO BOIL', 0, 80, 44, '#14254f', YEL)
            c.restore()
        if t > C.L(8):
            k = pop(t, C.L(8) + 0.3)
            label_box(c, 'TUBE WORMS', 640, 420, 40, '#14254f', '#ffffff', a=clamp(k))

    def Year(c, t, st):
        sea(c, 1.0)
        c.save()
        cam(c, 960, 600, 1.08)
        seabed(c, 860, '#1a1612', seed=5, lit=1.0, litx=900)
        tubeworms(c, 640, 870, t, n=7, s=0.9, seed=3)
        chimney(c, 960, 880, t, 1.25)
        c.restore()
        fill(c, '#000000', 0.45)
        slam(c, '1977', 960, 520, st - 0.3, 230, YEL)
        if st > 0.8:
            text(c, 'FIRST VENTS DISCOVERED', 960, 620, 54, 'black', '#ffffff', clamp((st - 0.8) / 0.3))

    def Limit(c, t, st):
        top, bot = 150, 870
        vgrad(c, ['#1679b5', '#03101f', '#010308'], [0, 0.25, 1])
        c.drawLine(420, top, 420, bot, P('#ffffff', 0.5, stroke=4))
        for km in range(0, 12, 2):
            y = top + (bot - top) * km / 11
            c.drawLine(400, y, 440, y, P('#ffffff', 0.7, stroke=3))
            text(c, '%d km' % km, 380, y + 12, 34, 'black', '#ffffff', 0.85, align='right')
        ya = top + (bot - top) * 6.5 / 11
        u = eout(clamp(st / 1.4))
        sub_alvin(c, 800, lerp(top + 60, ya - 60, u), 0.5, t, lights=0.8)
        c.drawLine(440, ya, 1200, ya, P('#ff5a4f', stroke=6))
        text(c, "ALVIN'S LIMIT: 6.5 km", 1220, ya + 14, 44, 'anton', '#ff5a4f', align='left')
        t0 = C.ld[10] * 0.55
        if st > t0:
            k = clamp((st - t0) / 0.6)
            arrow(c, 1000, ya + 40, 1000, ya + 40 + (bot - ya - 60) * k, YEL, 1.0, 12, 40)
            text(c, '11 km', 1060, bot - 10, 60, 'anton', YEL, k, align='left')

    shots = [(0, Sink), (C.cut(1), Inside), (C.cut(2), Dives), (C.cut(3), Cold), (C.cut(4), Bottle), (C.cut(5), Light),
             (C.cut(6), Vent), (C.cut(9), Year), (C.cut(10), Limit)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 9: THE HADAL ZONE =======================
def trench_profile(c, top=170, bot=860, x_scale=300, hadal=0.0, t=0.0):
    sea_y = top + (bot - top) * 4 / 11
    p = skia.Path()
    p.moveTo(-20, H + 20)
    p.lineTo(-20, sea_y)
    p.lineTo(820, sea_y + 10)
    p.cubicTo(900, sea_y + 40, 930, bot - 60, 960, bot)
    p.cubicTo(990, bot - 60, 1020, sea_y + 40, 1100, sea_y + 10)
    p.lineTo(W + 20, sea_y)
    p.lineTo(W + 20, H + 20)
    p.close()
    vgrad(c, ['#1679b5', '#03101f', '#010308'], [0, 0.3, 1], y0=top, y1=bot)
    c.drawRect(skia.Rect(0, 0, W, top), P('#9fd8f2'))
    c.drawLine(0, top, W, top, P('#e9fbff', stroke=4))
    if hadal > 0:
        y6 = top + (bot - top) * 6 / 11
        c.drawRect(skia.Rect(0, y6, W, bot + 40), P('#ff3a2a', 0.16 * hadal * (0.8 + 0.2 * math.sin(t * 3))))
        c.drawLine(0, y6, W, y6, P('#ff5a4f', hadal, stroke=4))
    c.drawPath(p, P(shader=lin(0, sea_y, 0, H, ['#3a3530', '#1a1714'])))
    c.drawLine(x_scale, top, x_scale, bot, P('#ffffff', 0.5, stroke=4))
    for km in range(0, 12, 2):
        y = top + (bot - top) * km / 11
        c.drawLine(x_scale - 20, y, x_scale + 20, y, P('#ffffff', 0.7, stroke=3))
        text(c, '%d km' % km, x_scale - 30, y + 12, 32, 'black', '#ffffff', 0.85, align='right')


def scene_hadal(C):
    def Trench(c, t, st):
        hz = clamp((st - 0.4) / 0.8)
        trench_profile(c, hadal=hz, t=t)
        y6 = 170 + 690 * 6 / 11
        if hz > 0:
            text(c, 'HADAL ZONE', 1250, y6 + 70, 64, 'anton', '#ff8a7a', hz, align='left')
            text(c, '6 - 11 km DOWN', 1250, y6 + 120, 40, 'black', '#ffffff', hz, align='left')
        k = pop(st, 0.6)
        c.save()
        c.translate(820, 300)
        c.scale(k, k)
        label_box(c, 'NAMED AFTER THE UNDERWORLD', 0, 0, 40, '#ffffff', '#5a1f1a', accent='#ff5a4f')
        c.restore()
        if t > C.L(1):
            u = clamp((t - C.L(1)) / 0.5)
            c.drawCircle(960, 820, 40 + 10 * math.sin(st * 4), P(YEL, u, stroke=5))
            text(c, 'ONLY IN TRENCHES', 700, 760, 40, 'black', YEL, u, align='right')

    def Hull(c, t, st):
        sea(c, 1.0)
        snow(c, t, 70, 61, 0.4, vy=-40)
        c.save()
        cam(c, 960, 560, 1.0 + 0.04 * st)
        sub_deep(c, 900, 470, 1.35, t, lights=1.0)
        c.restore()
        k = pop(st, 0.6)
        if k > 0:
            label_box(c, 'TITANIUM HULL', 1480, 820, 50, '#14254f', YEL, a=clamp(k))
            arrow(c, 1340, 790, 1020, 700, YEL, clamp(k), 8, 30)

    def Ride(c, t, st):
        vgrad(c, ['#010409', '#000000'])
        snow(c, t, 140, 63, 0.55, vy=-420, rmax=3.2)
        sub_deep(c, 760, 500, 0.6, t, lights=0.6)
        v = lerp(6000, 8000, clamp(st / 3.0))
        depth_box(c, 1420, 380, v, 'm', 'DEPTH', 100)
        hrs = lerp(1.5, 3.0, clamp(st / 3.0))
        text(c, 'HOUR %d' % int(hrs + 0.5), 1420, 520, 54, 'black', '#9fb4cc')

    def Fish(c, t, st):
        vgrad(c, ['#010409', '#000000'])
        snow(c, t, 70, 65, 0.4, vy=-12)
        beam(c, 120, 560, -5, 1700, 14, 0.32)
        beam(c, 120, 600, 12, 1500, 10, 0.2)
        sub_deep(c, -120, 470, 1.0, t, lights=0.0)
        fx = lerp(1900, 1000, eout(clamp(st / 4.5)))
        a = clamp((2000 - fx) / 300)
        snailfish(c, fx, 560 + 30 * math.sin(st * 0.8), 1.25, t, a=a, flip=True)
        if t > C.L(5):
            k = pop(t, C.L(5) + 0.4)
            label_box(c, 'PALE. SEE-THROUGH. GHOSTLY.', 1150, 300, 40, '#14254f', '#ffffff', a=clamp(k))

    def Rec(c, t, st):
        top, bot = 200, 860
        vgrad(c, ['#03101f', '#000000'])
        c.drawLine(420, top, 420, bot, P('#ffffff', 0.5, stroke=4))
        for m in range(7000, 10001, 500):
            y = top + (bot - top) * (m - 7000) / 3000
            c.drawLine(400, y, 440, y, P('#ffffff', 0.7, stroke=3))
            text(c, '{:,} m'.format(m), 380, y + 12, 32, 'black', '#ffffff', 0.85, align='right')
        yf = top + (bot - top) * (8336 - 7000) / 3000
        u = eout(clamp(st / 1.2))
        c.drawLine(440, yf, 440 + 700 * u, yf, P(YEL, stroke=5))
        snailfish(c, 900, yf - 60, 0.6, t, a=1.0, flip=True)
        text(c, '8,336 m', 1160, yf + 16, 80, 'anton', YEL, u, align='left')
        text(c, 'DEEPEST FISH EVER FILMED', 1160, yf - 70, 40, 'black', '#ffffff', u, align='left')
        if t > C.L(7):
            k = clamp((t - C.L(7)) / 0.5)
            c.drawRect(skia.Rect(440, yf + 30, 1800, bot), P('#ff3a2a', 0.15 * k))
            text(c, 'NO FISH SEEN DEEPER', 1120, (yf + bot) / 2 + 30, 64, 'anton', '#ff8a7a', k)

    def Amph(c, t, st):
        vgrad(c, ['#020509', '#000000'])
        beam(c, 200, 300, 25, 1600, 18, 0.3)
        snow(c, t, 50, 67, 0.3, vy=-10)
        for k in range(26):
            rnd = random.Random(k)
            x = (rnd.uniform(500, 1700) + st * rnd.uniform(-40, 40))
            y = rnd.uniform(380, 840) + 20 * math.sin(st * 2 + k)
            amphipod(c, x, y, rnd.uniform(1.4, 2.6), t + k, a=clamp(1 - abs(y - 610) / 400))

    def Gauge(c, t, st):
        vgrad(c, ['#1b2130', '#0b0f18'])
        c.save()
        cam(c, 900, 520, 1.0 + 0.03 * st)
        rrect(c, 520, 220, 1280, 820, 40, P('#2b3142'))
        rrect(c, 580, 280, 1220, 760, 26, P('#06090f'))
        text(c, 'DEPTH', 900, 380, 50, 'black', '#5fb6e6')
        v = 8400 + int(st * 37)
        text(c, '{:,} m'.format(v), 900, 560, 170, 'anton', '#7dffb0')
        rrect(c, 640, 640, 1160, 690, 12, P('#1b2130'))
        rrect(c, 640, 640, 640 + 520 * (v / 10935), 690, 12, P('#7dffb0'))
        tap = abs(math.sin(st * 5)) if st < 2 else 0
        c.drawLine(1500, 1100, 1180 - tap * 30, 620 - tap * 20, P('#3b4252', stroke=70))
        c.drawCircle(1180 - tap * 30, 620 - tap * 20, 44, P('#4a5466'))
        c.restore()
        t0 = C.ld[9] * 0.55
        if st > t0:
            slam(c, 'THE BOTTOM?', 1560, 190, st - t0, 96, YEL, rot=-5)

    shots = [(0, Trench), (C.cut(2), Hull), (C.cut(3), Ride), (C.cut(4), Fish), (C.cut(6), Rec), (C.cut(8), Amph),
             (C.cut(9), Gauge)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 10: CHALLENGER DEEP =======================
def scene_bottom(C):
    def Desc(c, t, st):
        vgrad(c, ['#010409', '#000000'])
        snow(c, t, 120, 71, 0.5, vy=lerp(-380, -60, clamp(st / 3.5)), rmax=3)
        sub_deep(c, 900, 470, 1.0, t, lights=1.0)
        v = lerp(10500, 10935, eout(clamp(st / 3.2)))
        depth_box(c, 1460, 330, v, 'm', 'DEPTH', 100)
        k = pop(st, 0.2)
        c.save()
        c.translate(1460, 470)
        c.scale(k, k)
        label_box(c, 'DEEPEST PLACE ON EARTH', 0, 0, 40, '#14254f', YEL)
        c.restore()

    def Column(c, t, st):
        top, bot = 150, 860
        vgrad(c, ['#3fb8e0', '#0b4f86', '#03101f', '#000000'], [0, 0.15, 0.45, 1], y0=top, y1=bot)
        c.drawRect(skia.Rect(0, 0, W, top), P('#9fd8f2'))
        c.drawLine(0, top, W, top, P('#e9fbff', stroke=4))
        u = eout(clamp(st / 1.5))
        arrow(c, 700, bot - 40, 700, lerp(bot - 60, top + 40, u), YEL, 1.0, 14, 44)
        arrow(c, 700, lerp(bot - 60, top + 40, u), 700, bot - 40, YEL, u, 14, 44)
        text(c, '11 km', 1020, 520, 200, 'anton', YEL, u, shadow=0.5, align='left')
        text(c, 'OF WATER ABOVE YOU', 1030, 600, 48, 'black', '#ffffff', u, align='left')
        sub_deep(c, 700, bot - 60, 0.22, t, lights=1.0)
        seabed(c, bot + 10, '#16130f', seed=6)

    def Mtn(c, t, st):
        top, bot = 160, 860
        vgrad(c, ['#3fb8e0', '#0b4f86', '#03101f', '#000000'], [0, 0.15, 0.45, 1], y0=top, y1=bot)
        c.drawRect(skia.Rect(0, 0, W, top), P('#9fd8f2'))
        c.drawLine(0, top, W, top, P('#e9fbff', stroke=4))
        hgt = (bot - top) * 8849 / 10935
        u = clamp(st / 1.4)
        drop = (1 - eout(u)) * -900
        mountain(c, 960, bot + drop, 900, hgt)
        c.drawRect(skia.Rect(0, bot, W, H), P('#16130f'))
        if u >= 1:
            pk = bot - hgt
            k = pop(st, 1.45)
            c.drawLine(1180, top + 6, 1180, pk, P(YEL, clamp(k), stroke=6))
            c.drawLine(1150, top + 6, 1210, top + 6, P(YEL, clamp(k), stroke=6))
            c.drawLine(1150, pk, 1210, pk, P(YEL, clamp(k), stroke=6))
            label_box(c, 'STILL 1+ MILE UNDERWATER', 1520, (top + pk) / 2 + 20, 40, '#14254f', YEL, a=clamp(k))
            label_box(c, "WORLD'S TALLEST MOUNTAIN", 960, 760, 38, '#ffffff', '#0b1020', a=clamp(k))

    def Time(c, t, st):
        vgrad(c, ['#0a1830', '#050b18'])
        x0, x1, y = 300, 1620, 600
        c.drawLine(x0, y, x1, y, P('#ffffff', 0.4, stroke=8))
        u = clamp(st / 3.0)
        c.drawLine(x0, y, lerp(x0, x1, u), y, P(YEL, stroke=8))
        yr = int(lerp(1960, 2012, u))
        if u < 1:
            text(c, str(yr), lerp(x0, x1, u), y - 60, 90, 'anton', YEL)
        bathyscaphe(c, x0 + 40, 380, 0.45)
        text(c, '1960', x0, y + 80, 60, 'anton', '#ffffff')
        text(c, 'FIRST 2 PEOPLE', x0, y + 130, 34, 'black', '#9fb4cc')
        if u >= 1:
            text(c, '2012', x1, y + 80, 60, 'anton', '#ffffff')
            text(c, 'NEXT VISIT', x1, y + 130, 34, 'black', '#9fb4cc')
            k = pop(st, 3.05)
            c.save()
            c.translate(960, 300)
            c.scale(k, k)
            text(c, '52 YEARS', 0, 0, 120, 'anton', '#ffffff', clamp(k), shadow=0.5)
            text(c, 'OF NOBODY', 0, 60, 46, 'black', '#ff8a7a', clamp(k))
            c.restore()

    def Guess(c, t, st):
        vgrad(c, ['#0a1830', '#050b18'])
        text(c, 'HOW MANY PEOPLE', 960, 260, 90, 'anton', '#ffffff', eout(st / 0.4))
        text(c, 'HAVE BEEN HERE?', 960, 360, 90, 'anton', '#ffffff', eout(st / 0.4))
        sc = 1.0
        if t > C.L(5):
            sc = lerp(1.0, 0.45, eout((t - C.L(5)) / 0.6))
        big_num(c, '???', 960, 680, 260, a=0.8 + 0.2 * math.sin(st * 6), sc=sc)

    def Reveal(c, t, st):
        vgrad(c, ['#0a1830', '#050b18'])
        n1 = int(27 * eout(clamp(st / 1.0)))
        text(c, str(n1), 480, 330, 160, 'anton', YEL, shadow=0.5)
        text(c, 'CHALLENGER DEEP', 480, 400, 40, 'black', '#ffffff')
        for k in range(27):
            r_, c_ = divmod(k, 9)
            person_icon(c, 480 - 4 * 46 + c_ * 46, 500 + r_ * 60, 1.6, YEL, 1.0 if k < n1 else 0.1)
        u = clamp((st - 1.2) / 1.6)
        n2 = int(746 * eout(u))
        if st > 1.2:
            text(c, '700+', 1380, 330, 160, 'anton', '#ffffff', clamp(u * 3), shadow=0.5)
            text(c, 'SPACE', 1380, 400, 40, 'black', '#9fb4cc', clamp(u * 3))
            for k in range(746):
                r_, c_ = divmod(k, 40)
                if k < n2:
                    person_icon(c, 1000 + c_ * 19.5, 460 + r_ * 22, 0.62, '#cfe0ff', 0.9)

    def Touch(c, t, st):
        vgrad(c, ['#020509', '#000000'])
        snow(c, t, 50, 73, 0.35, vy=-8)
        land = clamp(st / 1.2)
        sy = lerp(330, 420, eout(land))
        seabed(c, 800, '#16130f', seed=8, lit=1.0, litx=1000)
        sub_deep(c, 900, sy, 1.0, t, lights=1.0)
        if st > 1.0:
            pt = st - 1.0
            for k in range(22):
                rnd = random.Random(k)
                ang = rnd.uniform(math.pi * 1.05, math.pi * 1.95)
                r = 40 + pt * rnd.uniform(60, 160)
                x = 910 + math.cos(ang) * r * 2.2
                y = 800 + math.sin(ang) * r * 0.6
                c.drawCircle(x, y, 40 + pt * 50, P('#8a7a62', 0.22 * clamp(1 - pt / 3), blur=22))
        vignette(c, 0.6)

    def Bag(c, t, st):
        z = 1.1 - 0.15 * eio(clamp((t - C.L(10)) / 2.0)) if t > C.L(10) else 1.1
        vgrad(c, ['#020509', '#000000'])
        c.save()
        cam(c, 1100, 700, z)
        snow(c, t, 50, 75, 0.35, vy=-8)
        seabed(c, 800, '#16130f', seed=8)
        sx = lerp(700, 1150, eio(clamp(st / 2.2)))
        c.drawOval(skia.Rect(sx - 420, 650, sx + 420, 950), P(shader=rad(sx, 790, 420, [('#c9b896', 0.55), ('#c9b896', 0)])))
        beam(c, 600, 300, 30, 1200, 12, 0.25)
        sub_deep(c, 560, 470, 0.9, t, lights=0.0)
        rev = clamp(1 - abs(sx - 1150) / 450)
        plastic_bag(c, 1150, 790, 1.05, t, a=0.25 + 0.75 * rev)
        c.drawRect(skia.Rect(0, 820, W, H), P(shader=lin(0, 820, 0, H, [('#16130f', 0.9), ('#16130f', 1.0)])))
        c.restore()
        vignette(c, 0.6)

    shots = [(0, Desc), (C.cut(1), Column), (C.cut(2), Mtn), (C.cut(3), Time), (C.cut(4), Guess), (C.cut(6), Reveal),
             (C.cut(7), Touch), (C.cut(8), Bag)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= CLOSE =======================
NAMES = ['The Deep End', 'Open Water', 'Deep Diver', 'Dive School', 'Offshore Diver', 'Saturation Diver',
         'The Human Limit', 'Sub Pilot', 'The Hadal Zone', 'Challenger Deep']


def controller(c, x, y, s=1.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-200, -60)
    p.cubicTo(-120, -110, 120, -110, 200, -60)
    p.cubicTo(270, -10, 290, 130, 230, 150)
    p.cubicTo(180, 165, 150, 90, 100, 70)
    p.lineTo(-100, 70)
    p.cubicTo(-150, 90, -180, 165, -230, 150)
    p.cubicTo(-290, 130, -270, -10, -200, -60)
    p.close()
    c.drawPath(p, P(shader=lin(0, -110, 0, 160, ['#3a4152', '#151924']), a=a))
    c.drawRect(skia.Rect(-150, -20, -70, 6), P('#c9d2dc', a))
    c.drawRect(skia.Rect(-123, -47, -97, 33), P('#c9d2dc', a))
    for (bx, by, colr) in ((130, -40, '#2bb35a'), (170, -5, '#e0463d'), (90, -5, '#2b6fd6'), (130, 30, YEL)):
        c.drawCircle(bx, by, 16, P(colr, a))
    c.restore()


def scene_close(C):
    def A(c, t, st):
        vgrad(c, ['#03111f', '#0b2a46'])
        rays(c, st, 0.03)
        text(c, 'WHICH LEVEL WOULD YOU STOP AT?', 960, 170, 84, 'anton', '#ffffff', eout(st / 0.4), shadow=0.5)
        cyc = int(st * 3) % 10
        ref = (1, 5) if t < C.L(1) + 0.5 else (cyc,)
        for i, nm in enumerate(NAMES):
            r_, c_ = divmod(i, 5)
            x, y = 240 + c_ * 360, 290 + r_ * 250
            k = pop(st, 0.2 + i * 0.07, 0.35)
            if k <= 0:
                continue
            c.save()
            c.translate(x, y + 100)
            c.scale(k, k)
            on = i in ref
            rrect(c, -160, -110, 160, 110, 20, P(YEL if on else '#16213f'))
            text(c, str(i + 1), 0, 10, 110, 'anton', '#14254f' if on else YEL)
            text(c, nm.upper(), 0, 80, fit(nm.upper(), 26, 290, 'black'), 'black', '#14254f' if on else '#ffffff')
            c.restore()
        if t > C.L(1):
            k = back((t - C.L(1)) / 0.35)
            c.save()
            c.translate(960, 860)
            c.scale(k, k)
            rrect(c, -330, -60, 330, 50, 30, P('#ffffff'))
            p = skia.Path()
            p.moveTo(-200, 40)
            p.lineTo(-240, 90)
            p.lineTo(-150, 45)
            c.drawPath(p, P('#ffffff'))
            text(c, 'COMMENT YOUR LEVEL', 0, 14, 48, 'black', '#14254f')
            c.restore()

    def B(c, t, st):
        vgrad(c, ['#120a2a', '#2a0f4a', '#0a0518'], [0, 0.55, 1])
        for i in range(6):
            sway = 25 * math.sin(st * 0.8 + i)
            x = 160 + i * 320
            beam(c, x, -40, 90 + sway, 1100, 9, 0.12, color=['#7a5cff', '#ff4fd8', '#38c6d9'][i % 3])
        rrect(c, 1180, 250, 1760, 600, 18, P('#0b0f1a'))
        rrect(c, 1195, 265, 1745, 585, 12, P(shader=lin(1195, 265, 1745, 585, ['#38c6d9', '#7a5cff', '#ff4fd8'])))
        controller(c, 1470, 430, 0.9)
        for k in range(40):
            rnd = random.Random(k)
            hx = rnd.uniform(0, W)
            hy = 900 + rnd.uniform(-30, 40) + 6 * math.sin(st * 6 + k)
            c.drawCircle(hx, hy, rnd.uniform(26, 40), P('#05030c'))
            c.drawRect(skia.Rect(hx - 40, hy + 20, hx + 40, H), P('#05030c'))
        text(c, 'NEXT TIME', 640, 400, 60, 'black', YEL, eout(st / 0.4))
        text(c, 'EVERY LEVEL OF A', 640, 500, 80, 'anton', '#ffffff', eout(st / 0.5), shadow=0.5)
        text(c, 'PRO GAMER', 640, 650, 170, 'anton', '#ffffff', eout((st - 0.15) / 0.5), shadow=0.5)
        k = back((st - 0.8) / 0.4)
        if k > 0:
            c.save()
            c.translate(640, 800)
            c.scale(k, k)
            rrect(c, -190, -50, 190, 50, 14, P('#e0463d'))
            text(c, 'SUBSCRIBE', 0, 18, 52, 'black', '#ffffff')
            c.restore()
        fade = ss(C.dur - 0.9, C.dur, t)
        fill(c, '#000000', fade)

    shots = [(0, A), (C.cut(2), B)]
    return lambda c, t: run_shots(c, t, shots)


BUILDERS = dict(open=scene_open, pool=scene_pool, reef=scene_reef, deep=scene_deep, school=scene_school,
                offshore=scene_offshore, sat=scene_sat, limit=scene_limit, alvin=scene_alvin, hadal=scene_hadal,
                bottom=scene_bottom, close=scene_close)
