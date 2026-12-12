"""Episode 3 - shared props and helpers for every level of a pro gamer (imported by scenes.py)."""
from engine import *
from scenekit import *

INK = '#05070d'
PURPLE = '#7a5cff'
PINK = '#ff4fd8'
TEAL = '#38c6d9'
CORAL = '#ff6b5a'
GREEN = '#2bd67b'
RED = '#e0463d'
BLUE = '#2b6fd6'
NIGHT = ['#120a2a', '#2a0f4a', '#0a0518']
SIS = '#a58ad6'      # big sister
MOM = '#d08a68'      # mom
GRANDPA = '#b8a58a'
COACH = '#4f86c6'
RIVAL = '#cf5a5a'
MATES = ['#6fb7a8', '#c9a04f', '#8fa0e0', '#d68fb0']
TAG = 'DRIFT'        # your gamer tag (the stick drifted left)
TIERS = [('BRONZE', '#c77b3a'), ('SILVER', '#c9d2dc'), ('GOLD', '#ffc933'), ('PLATINUM', '#38c6d9'),
         ('DIAMOND', '#8f7bff'), ('MASTER', '#ff4fd8')]


# ======================= small utilities =======================
def fit(s, size, maxw, f='anton'):
    while tw(s, size, f) > maxw and size > 18:
        size -= 2
    return size


def label_box(c, s, x, y, size=40, fg='#ffffff', bg='#0b1020', a=1.0, f='black', accent=None):
    if a <= 0:
        return
    w = tw(s, size, f)
    rrect(c, x - w / 2 - 22, y - size * 0.95, x + w / 2 + 22, y + size * 0.35, 12, P(bg, 0.88 * a))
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
    if a <= 0:
        return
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


def popk(t, t0, d=0.35):
    return back((t - t0) / d) if t >= t0 else 0.0


def scaled(c, x, y, k, fn):
    """draw fn() scaled by k around (x, y); skips when k <= 0."""
    if k <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    fn()
    c.restore()


def speech(c, lines, x, y, size=44, a=1.0, tail=(-1, 1), bg='#ffffff', fg='#14254f', f='anton', k=1.0):
    """speech bubble centred on (x, y); tail points toward (tail[0], tail[1]) direction from the bubble bottom."""
    if a <= 0 or k <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    if isinstance(lines, str):
        lines = [lines]
    w = max(tw(s, size, f) for s in lines) + 70
    h = len(lines) * size * 1.12 + 44
    rrect(c, -w / 2 + 6, -h / 2 + 10, w / 2 + 6, h / 2 + 10, 34, P('#000000', 0.3 * a, blur=10))
    rrect(c, -w / 2, -h / 2, w / 2, h / 2, 34, P(bg, a))
    p = skia.Path()
    tx = tail[0] * w * 0.22
    p.moveTo(tx - 26, h / 2 - 4)
    p.lineTo(tx + tail[0] * 70, h / 2 + 70 * tail[1])
    p.lineTo(tx + 26, h / 2 - 4)
    p.close()
    c.drawPath(p, P(bg, a))
    for i, s in enumerate(lines):
        yy = -h / 2 + 22 + size * 0.86 + i * size * 1.12
        text(c, s, 0, yy, size, f, fg, a)
    c.restore()


def confetti(c, t, t0, n=90, seed=3, region=(60, -40, 1860, 880), a=1.0):
    if t < t0:
        return
    rnd = random.Random(seed)
    x0, y0, x1, y1 = region
    cols = [YEL, PINK, TEAL, '#ffffff', CORAL, PURPLE]
    for i in range(n):
        x = rnd.uniform(x0, x1)
        sp = rnd.uniform(160, 380)
        age = t - t0 - rnd.uniform(0, 0.6)
        if age < 0:
            continue
        y = y0 + age * sp
        if y > y1 + 40:
            continue
        x += 30 * math.sin(age * rnd.uniform(2, 5) + i)
        c.save()
        c.translate(x, y)
        c.rotate(age * rnd.uniform(90, 360))
        c.drawRect(skia.Rect(-9, -4, 9, 4), P(rnd.choice(cols), a))
        c.restore()


def burst(c, x, y, t_rel, r=220, n=14, color=YEL, a=1.0):
    if t_rel < 0 or t_rel > 0.9:
        return
    k = eout(t_rel / 0.5)
    fa = a * (1 - ss(0.4, 0.9, t_rel))
    for i in range(n):
        ang = i / n * 2 * math.pi
        r0, r1 = r * 0.35 * k + 20, r * k
        c.drawLine(x + math.cos(ang) * r0, y + math.sin(ang) * r0, x + math.cos(ang) * r1, y + math.sin(ang) * r1,
                   P(color, fa, stroke=10))


def xmark(c, x, y, s=40, color=RED, a=1.0, w=12):
    c.drawLine(x - s, y - s, x + s, y + s, P(color, a, stroke=w))
    c.drawLine(x - s, y + s, x + s, y - s, P(color, a, stroke=w))


def checkmark(c, x, y, s=40, color=GREEN, a=1.0, w=12):
    p = skia.Path()
    p.moveTo(x - s, y)
    p.lineTo(x - s * 0.3, y + s * 0.7)
    p.lineTo(x + s, y - s * 0.7)
    c.drawPath(p, P(color, a, stroke=w))


def strike(c, x0, y, x1, k, color=RED, w=12, a=1.0):
    if k <= 0:
        return
    c.drawLine(x0, y, lerp(x0, x1, k), y + (k * 6), P(color, a, stroke=w))


# ======================= lights, crowds, arenas =======================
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


def arena_bg(c, st, beams=1.0):
    vgrad(c, NIGHT, [0, 0.55, 1])
    for i in range(6):
        sway = 25 * math.sin(st * 0.8 + i)
        beam(c, 160 + i * 320, -40, 90 + sway, 1100, 9, 0.12 * beams, color=[PURPLE, PINK, TEAL][i % 3])


def crowd(c, st, y0=900, a=1.0, seed=0, n=46, col='#05030c', bounce=1.0, glow=False):
    for k in range(n):
        rnd = random.Random(k + seed * 100)
        hx = rnd.uniform(-20, W + 20)
        hy = y0 + rnd.uniform(-30, 40) + 6 * bounce * math.sin(st * 6 + k)
        r = rnd.uniform(26, 40)
        c.drawCircle(hx, hy, r, P(col, a))
        c.drawRect(skia.Rect(hx - r - 4, hy + 20, hx + r + 4, H), P(col, a))
        if glow and rnd.random() < 0.3:
            c.drawCircle(hx + r * 0.9, hy - 40, 7, P('#fff4d6', a * (0.5 + 0.5 * math.sin(st * 3 + k))))


def big_screen(c, x0, y0, x1, y1, st, a=1.0, fight=0.0, seed=0):
    rrect(c, x0 - 14, y0 - 14, x1 + 14, y1 + 14, 18, P('#0b0f1a', a))
    game_screen(c, x0, y0, x1, y1, st, seed=seed, fight=fight)
    c.drawRect(skia.Rect(x0, y0, x1, y1), P(shader=rad((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) * 0.8,
                                                    [('#ffffff', 0.0), ('#000000', 0.25)])))


def booth_row(c, cx, base, st, n=5, sp=190, s=0.62, you=2, glow=1.0, body_cols=None, shake_amp=0.0):
    """a row of players seen from behind at a long stage desk."""
    rrect(c, cx - n * sp / 2 - 40, base - 250 * s, cx + n * sp / 2 + 40, base - 210 * s, 8, P('#1a1e2c'))
    for i in range(n):
        x = cx + (i - (n - 1) / 2) * sp
        sw = 230 * s
        rrect(c, x - sw / 2, base - 470 * s, x + sw / 2, base - 300 * s, 8, P('#0b0f1a'))
        rrect(c, x - sw / 2 + 8, base - 462 * s, x + sw / 2 - 8, base - 308 * s, 4,
              P(mix('#2b6fd6', PURPLE, i / max(1, n - 1)), 0.75 * glow))
        c.drawRect(skia.Rect(x - 6, base - 300 * s, x + 6, base - 250 * s), P('#2a2f3d'))
    for i in range(n):
        x = cx + (i - (n - 1) / 2) * sp
        bc = None if i == you else (body_cols[i % len(body_cols)] if body_cols else '#4a5163')
        dx = shake_amp * math.sin(st * 40 + i) if i == you else 0
        gamer_back(c, x + dx, base, 300 * s, st + i, body=bc, band=(i == you), headset=True, chair=(i == you))


# ======================= the gamer =======================
def head_pos(x, y, h, kid=False):
    k = h / 300.0
    neck, hr = (-196, 40) if kid else (-226, 34)
    return x, y + (neck - hr + 6) * k, hr * k


def headset(c, x, y, h, kid=False, col='#1b1f2b', glow=None, a=1.0):
    hx, hy, hr = head_pos(x, y, h, kid)
    r = hr * 1.18
    c.drawArc(skia.Rect(hx - r, hy - r, hx + r, hy + r), 195, 150, False, P(col, a, stroke=hr * 0.28))
    for sx in (-1, 1):
        rrect(c, hx + sx * r - hr * 0.26, hy - hr * 0.35, hx + sx * r + hr * 0.26, hy + hr * 0.45, hr * 0.2, P(col, a))
        if glow:
            rrect(c, hx + sx * r - hr * 0.12, hy - hr * 0.2, hx + sx * r + hr * 0.12, hy + hr * 0.3, hr * 0.1, P(glow, a))


def chair_back(c, x, seat_y, s=1.0, col=RED):
    rrect(c, x - 46 * s, seat_y - 82 * s, x + 46 * s, seat_y + 18 * s, 22 * s,
          P(shader=lin(x - 46 * s, 0, x + 46 * s, 0, [col, mix(col, '#000000', 0.45)])))
    rrect(c, x - 18 * s, seat_y - 70 * s, x + 18 * s, seat_y - 4 * s, 10 * s, P('#11131b', 0.85))
    c.drawRect(skia.Rect(x - 7 * s, seat_y + 18 * s, x + 7 * s, seat_y + 110 * s), P('#1d212c'))
    for dx in (-60, -25, 25, 60):
        c.drawLine(x, seat_y + 110 * s, x + dx * s, seat_y + 140 * s, P('#1d212c', stroke=8 * s))


def gamer_back(c, x, base, h, st, body=None, band=True, kid=False, headset=False, chair=True,
               chair_col=RED, typing=1.0, arms=None, pose=None, glow=TEAL):
    """player seen from behind, sitting; base = floor y under the chair."""
    k = h / 300.0
    seat_y = base - 140 * k
    hip = 110 if kid else 126
    py = seat_y + hip * k
    tp = math.sin(st * 13) * 5 * typing
    pz = pose or dict(larm=-42 + tp, larm2=-14, rarm=42 - tp, rarm2=14, lleg=0, lleg2=0, rleg=0, rleg2=0)
    if arms == 'up':
        pz = dict(larm=-150, larm2=-170, rarm=150, rarm2=170, lleg=0, lleg2=0, rleg=0, rleg2=0)
    c.save()
    c.clipRect(skia.Rect(-4000, -4000, 6000, seat_y + 10 * k))  # seated: legs are hidden by the seat
    person(c, x, py, h, back=True, kid=kid, body=body, band=band, pose=pz)
    c.restore()
    if headset:
        headset_on(c, x, py, h, kid, glow)
    if chair:
        chair_back(c, x, seat_y, k, chair_col)
    else:
        rrect(c, x - 60 * k, seat_y - 20 * k, x + 60 * k, seat_y + 20 * k, 10 * k, P('#1d212c'))


def headset_on(c, x, y, h, kid=False, glow=TEAL):
    hx, hy, hr = head_pos(x, y, h, kid)
    r = hr * 1.18
    col = '#1b1f2b'
    c.drawArc(skia.Rect(hx - r, hy - r, hx + r, hy + r), 195, 150, False, P(col, stroke=hr * 0.28))
    for sx in (-1, 1):
        rrect(c, hx + sx * r - hr * 0.26, hy - hr * 0.35, hx + sx * r + hr * 0.26, hy + hr * 0.45, hr * 0.2, P(col))
        if glow:
            rrect(c, hx + sx * r - hr * 0.12, hy - hr * 0.2, hx + sx * r + hr * 0.12, hy + hr * 0.3, hr * 0.1, P(glow))


def desk_front(c, cx, top, w=700, s=1.0, col='#3a2a20', legs=True, floor=None):
    rrect(c, cx - w / 2, top, cx + w / 2, top + 26 * s, 6, P(col))
    if legs:
        fy = floor if floor else top + 330 * s
        c.drawRect(skia.Rect(cx - w / 2 + 20, top + 26 * s, cx - w / 2 + 44, fy), P(mix(col, '#000000', 0.3)))
        c.drawRect(skia.Rect(cx + w / 2 - 44, top + 26 * s, cx + w / 2 - 20, fy), P(mix(col, '#000000', 0.3)))


def monitor(c, x, bottom, w, h, st, a=1.0, screen=None, seed=0, fight=0.0):
    """front-facing monitor; (x, bottom) = bottom centre of the stand base."""
    sy = bottom - 70
    rrect(c, x - 90, bottom - 14, x + 90, bottom, 7, P('#2a2f3d', a))
    c.drawRect(skia.Rect(x - 13, sy, x + 13, bottom - 10), P('#2a2f3d', a))
    x0, y0, x1, y1 = x - w / 2, sy - h, x + w / 2, sy
    rrect(c, x0 - 12, y0 - 12, x1 + 12, y1 + 12, 12, P('#14171f', a))
    if screen:
        screen(c, x0, y0, x1, y1)
    else:
        game_screen(c, x0, y0, x1, y1, st, seed=seed, fight=fight)
    return x0, y0, x1, y1


def game_screen(c, x0, y0, x1, y1, st, seed=0, fight=0.0, dim=0.0):
    """an invented top-down team game: two bases, a lane, a river, blue (you) vs red units."""
    w, h = x1 - x0, y1 - y0
    c.save()
    c.clipRect(skia.Rect(x0, y0, x1, y1), doAntiAlias=True)
    c.drawRect(skia.Rect(x0, y0, x1, y1), P(shader=lin(x0, y0, x1, y1, ['#21493a', '#163126', '#1d3d33'])))
    for i in range(7):
        rnd = random.Random(seed * 31 + i)
        cx, cy = x0 + rnd.random() * w, y0 + rnd.random() * h
        c.drawCircle(cx, cy, h * rnd.uniform(0.06, 0.12), P('#2d5e47', 0.8))
    lane = skia.Path()
    lane.moveTo(x0 + 0.08 * w, y1 - 0.1 * h)
    lane.cubicTo(x0 + 0.35 * w, y1 - 0.25 * h, x0 + 0.65 * w, y0 + 0.25 * h, x1 - 0.08 * w, y0 + 0.1 * h)
    c.drawPath(lane, P('#7a6a4a', stroke=h * 0.09))
    riv = skia.Path()
    riv.moveTo(x0, y0 + 0.15 * h)
    riv.cubicTo(x0 + 0.4 * w, y0 + 0.35 * h, x0 + 0.6 * w, y0 + 0.65 * h, x1, y1 - 0.1 * h)
    c.drawPath(riv, P('#2f7fb3', stroke=h * 0.07))
    c.drawCircle(x0 + 0.08 * w, y1 - 0.1 * h, h * 0.11, P('#2b6fd6'))
    c.drawCircle(x0 + 0.08 * w, y1 - 0.1 * h, h * 0.06, P('#9fd3ff'))
    c.drawCircle(x1 - 0.08 * w, y0 + 0.1 * h, h * 0.11, P('#c8423b'))
    c.drawCircle(x1 - 0.08 * w, y0 + 0.1 * h, h * 0.06, P('#ffb3a8'))
    meet = 0.5 + 0.08 * math.sin(st * 0.7 + seed)
    for i in range(5):
        u = clamp(meet - 0.05 - 0.04 * i + 0.015 * math.sin(st * 3 + i))
        bx = lerp(x0 + 0.1 * w, x1 - 0.1 * w, u) + 0.04 * w * math.sin(i * 2.1)
        by = lerp(y1 - 0.12 * h, y0 + 0.12 * h, u) + 0.05 * h * math.cos(i * 1.7 + st)
        c.drawCircle(bx, by, h * 0.035, P('#4fa3ff'))
        c.drawCircle(bx, by, h * 0.035, P('#ffffff', 0.8, stroke=h * 0.008))
        u2 = clamp(meet + 0.05 + 0.04 * i + 0.015 * math.sin(st * 3.3 + i))
        rx = lerp(x0 + 0.1 * w, x1 - 0.1 * w, u2) + 0.04 * w * math.sin(i * 1.3 + 1)
        ry = lerp(y1 - 0.12 * h, y0 + 0.12 * h, u2) + 0.05 * h * math.cos(i * 2.3 + st)
        if fight < 0.95 or i > 2:
            c.drawCircle(rx, ry, h * 0.035, P('#ff5b50'))
            c.drawCircle(rx, ry, h * 0.035, P('#ffffff', 0.8, stroke=h * 0.008))
    if fight > 0:
        mx, my = lerp(x0 + 0.1 * w, x1 - 0.1 * w, meet), lerp(y1 - 0.12 * h, y0 + 0.12 * h, meet)
        for i in range(10):
            ang = i * 0.63 + st * 7
            rr = h * (0.05 + 0.12 * ((st * 3 + i * 0.37) % 1.0))
            c.drawCircle(mx + math.cos(ang) * rr, my + math.sin(ang) * rr, h * 0.012 + h * 0.01 * fight, P(YEL, fight))
        c.drawCircle(mx, my, h * 0.14 * fight, P('#fff4d6', 0.35 * fight, blur=h * 0.04))
    # HUD bits: health bars
    rrect(c, x0 + 0.03 * w, y0 + 0.04 * h, x0 + 0.3 * w, y0 + 0.08 * h, 3, P('#000000', 0.5))
    rrect(c, x0 + 0.03 * w, y0 + 0.04 * h, x0 + (0.03 + 0.27 * (0.6 + 0.3 * math.sin(st))) * w, y0 + 0.08 * h, 3, P('#4fdc7a'))
    if dim > 0:
        c.drawRect(skia.Rect(x0, y0, x1, y1), P('#000000', dim))
    c.restore()


def result_screen(word, color):
    def f(c, x0, y0, x1, y1):
        c.drawRect(skia.Rect(x0, y0, x1, y1), P(shader=lin(x0, y0, x0, y1, [mix(color, '#000000', 0.55), mix(color, '#000000', 0.85)])))
        size = fit(word, (y1 - y0) * 0.42, (x1 - x0) * 0.85)
        text(c, word, (x0 + x1) / 2, (y0 + y1) / 2 + size * 0.36, size, 'anton', color)
    return f


# ======================= props =======================
def controller(c, x, y, s=1.0, a=1.0, sticky=0.0, lit=None, rot=0.0, body=('#3a4152', '#151924'), lstick=(0, 0)):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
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
    c.drawPath(p, P(shader=lin(0, -110, 0, 160, list(body)), a=a))
    c.drawRect(skia.Rect(-150, -20, -70, 6), P('#c9d2dc', a))
    c.drawRect(skia.Rect(-123, -47, -97, 33), P('#c9d2dc', a))
    c.drawCircle(-40, 40, 26, P('#0c0f16', a))
    c.drawCircle(40, 40, 26, P('#0c0f16', a))
    c.drawCircle(-40 + lstick[0], 40 + lstick[1], 17, P('#4a5163', a))
    c.drawCircle(40, 40, 17, P('#2a2f3d', a))
    btns = ((130, -40, '#2bb35a'), (170, -5, '#e0463d'), (90, -5, '#2b6fd6'), (130, 30, YEL))
    for i, (bx, by, colr) in enumerate(btns):
        on = lit[i] if lit else 0.0
        if on > 0:
            c.drawCircle(bx, by, 30, P(colr, 0.6 * on * a, blur=10))
        c.drawCircle(bx, by, 16, P(mix(colr, '#ffffff', 0.5 * on), a))
    if sticky > 0:
        for (gx, gy, gr) in ((120, -20, 22), (-110, 10, 16), (150, 20, 14), (40, -60, 12), (-60, 60, 10)):
            c.drawCircle(gx, gy, gr, P('#c8a44a', 0.55 * sticky * a))
            c.drawCircle(gx - gr * 0.3, gy - gr * 0.3, gr * 0.3, P('#fff3c4', 0.6 * sticky * a))
    c.restore()


def keyboard(c, x, y, w=620, s=1.0, st=0.0, mash=0.0, a=1.0):
    h = w * 0.3
    rrect(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 16, P('#1b1f2b', a))
    cols, rows = 14, 4
    kw = (w - 40) / cols
    kh = (h - 34) / rows
    for r_ in range(rows):
        for c_ in range(cols):
            kx = x - w / 2 + 20 + c_ * kw
            ky = y - h / 2 + 17 + r_ * kh
            on = 0.0
            if mash > 0:
                on = mash * (0.5 + 0.5 * math.sin(st * 31 + r_ * 7.3 + c_ * 3.1)) ** 4
            colr = mix('#3a4152', [YEL, PINK, TEAL][(r_ + c_) % 3], on)
            rrect(c, kx + 3, ky + 3, kx + kw - 3, ky + kh - 3, 5, P(colr, a))


def tv(c, x, y, w, h, st, screen=None, a=1.0):
    """flat TV on a low cabinet; (x, y) = bottom centre of the screen."""
    x0, y0, x1, y1 = x - w / 2, y - h, x + w / 2, y
    c.drawRect(skia.Rect(x - 20, y, x + 20, y + 40), P('#14171f', a))
    rrect(c, x0 - 14, y0 - 14, x1 + 14, y1 + 14, 10, P('#0c0e14', a))
    if screen:
        screen(c, x0, y0, x1, y1)
    return x0, y0, x1, y1


def split_race(st, win=None):
    """two-player racing split screen on the TV; win = 'P1' shows the winner banner."""
    def f(c, x0, y0, x1, y1):
        w, h = x1 - x0, y1 - y0
        for half, (col, off) in enumerate((('#2b6fd6', 0.0), ('#c8423b', 0.6))):
            hx0 = x0 + half * w / 2
            c.save()
            c.clipRect(skia.Rect(hx0, y0, hx0 + w / 2, y1))
            c.drawRect(skia.Rect(hx0, y0, hx0 + w / 2, y0 + h * 0.45), P(shader=lin(0, y0, 0, y0 + h * 0.45, ['#7fc8ff', '#cfe9ff'])))
            c.drawRect(skia.Rect(hx0, y0 + h * 0.45, hx0 + w / 2, y1), P('#3f8d4c'))
            road = skia.Path()
            mx = hx0 + w / 4
            road.moveTo(mx - w * 0.02, y0 + h * 0.45)
            road.lineTo(mx + w * 0.02, y0 + h * 0.45)
            road.lineTo(mx + w * 0.22, y1)
            road.lineTo(mx - w * 0.22, y1)
            road.close()
            c.drawPath(road, P('#555b66'))
            for k in range(6):
                u = ((st * (1.6 if half == 0 else 1.3) + k / 6 + off) % 1.0)
                yy = y0 + h * 0.45 + (h * 0.55) * u ** 2
                ww = 2 + 10 * u
                c.drawRect(skia.Rect(mx - ww / 2, yy, mx + ww / 2, yy + 4 + 26 * u ** 2), P('#ffffff', 0.9))
            rrect(c, mx - w * 0.06, y1 - h * 0.22, mx + w * 0.06, y1 - h * 0.06, 8, P(col))
            rrect(c, mx - w * 0.04, y1 - h * 0.27, mx + w * 0.04, y1 - h * 0.18, 6, P(mix(col, '#ffffff', 0.4)))
            c.restore()
        c.drawLine(x0 + w / 2, y0, x0 + w / 2, y1, P('#000000', stroke=6))
        if win:
            text(c, 'P1 WINS!', x0 + w / 4, y0 + h * 0.3, h * 0.2, 'anton', YEL, stroke=6, stroke_col=INK)
            text(c, 'P2', x0 + 3 * w / 4, y0 + h * 0.3, h * 0.16, 'anton', '#ffffff', 0.6)
    return f


def beanbag(c, x, y, s=1.0, col='#4a6fd1'):
    c.drawOval(skia.Rect(x - 120 * s, y - 70 * s, x + 120 * s, y + 40 * s), P(shader=rad(x - 30 * s, y - 40 * s, 170 * s, [mix(col, '#ffffff', 0.25), col, mix(col, '#000000', 0.4)], [0, 0.5, 1])))


def kid_on_floor(c, x, y, h, st, body=None, band=True, arms_up=0.0, slump=0.0, bag='#4a6fd1', play=1.0):
    """kid sitting on a beanbag, seen from behind, holding a controller (hidden in front)."""
    k = h / 300.0
    tp = math.sin(st * 11) * 4 * play
    pz = dict(larm=lerp(-22 + tp, -160, arms_up), larm2=lerp(25, -175, arms_up), rarm=lerp(22 - tp, 160, arms_up),
              rarm2=lerp(-25, 175, arms_up), lleg=0, lleg2=0, rleg=0, rleg2=0)
    person(c, x, y + 20 * k + 30 * slump * k, h, kid=True, back=True, body=body, band=band, pose=pz,
           rot=slump * 8)
    beanbag(c, x, y + 10 * k, 1.05 * k, bag)


def phone(c, x, y, s=1.0, rot=0.0, screen=None, a=1.0, glow=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    if glow > 0:
        rrect(c, -170, -320, 170, 320, 50, P(TEAL, 0.35 * glow, blur=30))
    rrect(c, -150, -300, 150, 300, 40, P('#0d0f15', a))
    rrect(c, -136, -286, 136, 286, 30, P('#141824', a))
    if screen:
        c.save()
        c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(-136, -286, 136, 286), 30, 30), doAntiAlias=True)
        screen(c)
        c.restore()
    rrect(c, -40, -276, 40, -262, 7, P('#0d0f15', a))
    c.restore()


def msg_bubble(c, s, x, y, w, size=30, me=False, a=1.0, f='bold'):
    lines = wrap(s, size, w - 40, f)
    h = len(lines) * size * 1.2 + 26
    x0 = x if not me else x - w
    rrect(c, x0, y, x0 + w, y + h, 20, P('#2b6fd6' if me else '#e9edf3', a))
    for i, ln in enumerate(lines):
        text(c, ln, x0 + 20, y + 13 + size * 0.95 + i * size * 1.2, size, f, '#ffffff' if me else '#14254f', a, align='left')
    return h


def badge(c, x, y, r, tier, a=1.0, glow=0.0):
    name, colr = TIERS[tier]
    if glow > 0:
        c.drawCircle(x, y, r * 1.5, P(colr, 0.4 * glow * a, blur=r * 0.4))
    p = skia.Path()
    for i in range(6):
        ang = math.radians(60 * i - 90)
        px, py = x + math.cos(ang) * r, y + math.sin(ang) * r
        if i == 0:
            p.moveTo(px, py)
        else:
            p.lineTo(px, py)
    p.close()
    c.drawPath(p, P(shader=lin(x, y - r, x, y + r, [mix(colr, '#ffffff', 0.45), colr, mix(colr, '#000000', 0.45)]), a=a))
    c.drawPath(p, P(mix(colr, '#000000', 0.55), a, stroke=r * 0.08))
    for j in range(min(3, tier // 2 + 1)):
        cy = y - r * 0.18 + j * r * 0.28
        ch = skia.Path()
        ch.moveTo(x - r * 0.42, cy)
        ch.lineTo(x, cy - r * 0.22)
        ch.lineTo(x + r * 0.42, cy)
        c.drawPath(ch, P('#ffffff', 0.85 * a, stroke=r * 0.1))


def trophy(c, x, y, s=1.0, a=1.0, glow=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if glow > 0:
        c.drawCircle(0, -90, 190, P(shader=rad(0, -90, 190, [(YEL, 0.35 * glow), (YEL, 0)])))
    gold = lin(-80, -200, 80, 0, ['#fff1a6', YEL, '#c98f00'])
    p = skia.Path()
    p.moveTo(-90, -200)
    p.lineTo(90, -200)
    p.cubicTo(90, -100, 40, -70, 14, -60)
    p.lineTo(14, -20)
    p.lineTo(-14, -20)
    p.lineTo(-14, -60)
    p.cubicTo(-40, -70, -90, -100, -90, -200)
    p.close()
    c.drawPath(p, P(shader=gold, a=a))
    c.drawPath(skia.Path().addCircle(-100, -150, 40), P('#d8a400', a, stroke=12))
    c.drawPath(skia.Path().addCircle(100, -150, 40), P('#d8a400', a, stroke=12))
    rrect(c, -60, -24, 60, 6, 6, P('#d8a400', a))
    rrect(c, -80, 6, 80, 36, 8, P('#2a2f3d', a))
    c.restore()


def medal(c, x, y, s=1.0, col='#c9d2dc', a=1.0, plastic=True):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for sx in (-1, 1):
        p = skia.Path()
        p.moveTo(sx * 20, -150)
        p.lineTo(sx * 60, -150)
        p.lineTo(sx * 20, -40)
        p.lineTo(-sx * 10, -40)
        p.close()
        c.drawPath(p, P(RED if sx < 0 else BLUE, a))
    c.drawCircle(0, 20, 70, P(shader=rad(-20, 0, 100, ['#ffffff', col, mix(col, '#000000', 0.4)], [0, 0.4, 1]), a=a))
    c.drawCircle(0, 20, 52, P(mix(col, '#000000', 0.3), a, stroke=6))
    text(c, '1', 0, 46, 70, 'anton', mix(col, '#000000', 0.5), a)
    c.restore()


def gift_card(c, x, y, s=1.0, a=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    rrect(c, -150, -95, 150, 95, 16, P(shader=lin(-150, -95, 150, 95, [PURPLE, PINK]), a=a))
    rrect(c, -130, -10, -60, 30, 6, P(YEL, a))
    text(c, 'GIFT CARD', 40, -40, 34, 'anton', '#ffffff', a)
    text(c, '$20', 70, 50, 60, 'anton', '#ffffff', a)
    c.restore()


def pc_tower(c, x, y, s=1.0, st=0.0):
    """(x, y) = bottom centre."""
    rrect(c, x - 70 * s, y - 230 * s, x + 70 * s, y, 12 * s, P(shader=lin(x - 70 * s, 0, x + 70 * s, 0, ['#2d3242', '#161a24'])))
    rrect(c, x - 50 * s, y - 200 * s, x + 50 * s, y - 60 * s, 8 * s, P('#0b0e15'))
    for i in range(3):
        cy = y - 175 * s + i * 45 * s
        c.drawCircle(x, cy, 17 * s, P(shader=rad(x, cy, 17 * s, [PINK, PURPLE, '#0b0e15'], [0, 0.6, 1])))
        c.save()
        c.translate(x, cy)
        c.rotate(st * 400 + i * 30)
        c.drawLine(-14 * s, 0, 14 * s, 0, P('#ffffff', 0.4, stroke=3 * s))
        c.restore()
    c.drawCircle(x + 45 * s, y - 25 * s, 5 * s, P(TEAL))


def car(c, x, y, s=1.0, st=0.0, col='#e06b4a', inside=None):
    """side-view hatchback driving right; (x, y) = ground under the middle."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    bob = 3 * math.sin(st * 9)
    c.translate(0, bob)
    body = skia.Path()
    body.moveTo(-300, -40)
    body.lineTo(-300, -120)
    body.cubicTo(-290, -150, -260, -160, -230, -160)
    body.lineTo(-170, -160)
    body.lineTo(-100, -250)
    body.lineTo(120, -250)
    body.lineTo(210, -160)
    body.lineTo(280, -150)
    body.cubicTo(310, -140, 320, -110, 320, -80)
    body.lineTo(320, -40)
    body.close()
    c.drawPath(body, P(shader=lin(0, -250, 0, -40, [mix(col, '#ffffff', 0.25), col, mix(col, '#000000', 0.3)])))
    win = skia.Path()
    win.moveTo(-150, -165)
    win.lineTo(-92, -238)
    win.lineTo(110, -238)
    win.lineTo(190, -165)
    win.close()
    c.drawPath(win, P('#bfe3f7'))
    if inside:
        c.save()
        c.clipPath(win, doAntiAlias=True)
        inside(c)
        c.restore()
    c.drawPath(win, P('#ffffff', 0.18))
    c.drawLine(10, -238, 10, -165, P(mix(col, '#000000', 0.2), stroke=12))
    c.drawLine(-280, -110, 300, -110, P(mix(col, '#000000', 0.25), stroke=3))
    c.drawCircle(300, -95, 14, P('#fff4c4'))
    c.restore()
    for wx in (-190, 200):
        cx, cy = x + wx * s, y - 40 * s + bob * s
        c.drawCircle(cx, cy, 58 * s, P('#15171d'))
        c.drawCircle(cx, cy, 30 * s, P('#9aa3b2'))
        c.save()
        c.translate(cx, cy)
        c.rotate(st * 720)
        c.drawLine(-28 * s, 0, 28 * s, 0, P('#4a5163', stroke=6 * s))
        c.drawLine(0, -28 * s, 0, 28 * s, P('#4a5163', stroke=6 * s))
        c.restore()


def skyline(c, st, speed=0.0, y=780, seed=4, col='#1f2747', win='#ffd27a', a=1.0):
    rnd = random.Random(seed)
    span = 2400
    off = (st * speed) % span
    x = -200
    blds = []
    while x < span:
        w_, h_ = rnd.uniform(120, 220), rnd.uniform(150, 380)
        blds.append((x, w_, h_, rnd.random()))
        x += w_ + rnd.uniform(10, 50)
    for rep in (0, 1):
        for (bx, w_, h_, r) in blds:
            xx = bx - off + rep * span
            if xx > W + 40 or xx + w_ < -40:
                continue
            c.drawRect(skia.Rect(xx, y - h_, xx + w_, y), P(col, a))
            rr = random.Random(int(bx))
            for wy in range(int(y - h_ + 24), int(y - 20), 46):
                for wx in range(int(xx + 18), int(xx + w_ - 26), 44):
                    if rr.random() < 0.42:
                        c.drawRect(skia.Rect(wx, wy, wx + 20, wy + 26), P(win, 0.7 * a))


def globe_route(c, st, cx=960, cy=520, r=330, u=1.0, a0=(-0.62, -0.05), a1=(0.55, 0.12), plane=True, spin=0.012,
                pins=True, light=(-0.4, -0.5)):
    """Earth with a dotted flight arc from a0 to a1 (positions relative to the radius), drawn up to u."""
    draw_earth(c, cx, cy, r, t=st, spin=spin, light=light, night=0.55)
    p0 = (cx + a0[0] * r, cy + a0[1] * r)
    p1 = (cx + a1[0] * r, cy + a1[1] * r)
    mid = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - r * 0.55)
    pts = []
    for i in range(61):
        q = i / 60
        x = (1 - q) ** 2 * p0[0] + 2 * (1 - q) * q * mid[0] + q * q * p1[0]
        y = (1 - q) ** 2 * p0[1] + 2 * (1 - q) * q * mid[1] + q * q * p1[1]
        pts.append((x, y))
    n = int(60 * clamp(u))
    for i in range(0, n, 2):
        c.drawLine(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], P(YEL, stroke=7))
    if pins:
        c.drawCircle(p0[0], p0[1], 13, P('#ffffff'))
        c.drawCircle(p0[0], p0[1], 13, P(INK, stroke=4))
        if u >= 1:
            c.drawCircle(p1[0], p1[1], 16, P(YEL))
            c.drawCircle(p1[0], p1[1], 16, P(INK, stroke=4))
    if plane and 0 < u < 1:
        i = max(1, n)
        x, y = pts[min(60, i)]
        px, py = pts[max(0, i - 1)]
        ang = math.degrees(math.atan2(y - py, x - px))
        c.save()
        c.translate(x, y)
        c.rotate(ang)
        pl = skia.Path()
        pl.moveTo(30, 0)
        pl.lineTo(-24, -8)
        pl.lineTo(-24, 8)
        pl.close()
        c.drawPath(pl, P('#ffffff'))
        wing = skia.Path()
        wing.moveTo(4, 0)
        wing.lineTo(-10, -30)
        wing.lineTo(-18, -30)
        wing.lineTo(-10, 0)
        wing.lineTo(-18, 30)
        wing.lineTo(-10, 30)
        wing.close()
        c.drawPath(wing, P('#ffffff'))
        c.restore()
    return p0, p1


def clock_face(c, x, y, r, hours, a=1.0, face='#f4f1e8', rim='#1d2233'):
    c.drawCircle(x, y, r + 12, P(rim, a))
    c.drawCircle(x, y, r, P(face, a))
    for i in range(12):
        ang = math.radians(i * 30)
        c.drawLine(x + math.sin(ang) * r * 0.8, y - math.cos(ang) * r * 0.8, x + math.sin(ang) * r * 0.92,
                   y - math.cos(ang) * r * 0.92, P('#3a4152', a, stroke=max(3, r * 0.04)))
    ha = math.radians((hours % 12) * 30)
    ma = math.radians((hours % 1) * 360)
    c.drawLine(x, y, x + math.sin(ha) * r * 0.5, y - math.cos(ha) * r * 0.5, P('#14254f', a, stroke=r * 0.07))
    c.drawLine(x, y, x + math.sin(ma) * r * 0.75, y - math.cos(ma) * r * 0.75, P(RED, a, stroke=r * 0.04))
    c.drawCircle(x, y, r * 0.06, P('#14254f', a))


def hourglass(c, x, y, s, frac, st, a=1.0):
    """frac = share of sand already fallen."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -150, -260, 150, -230, 10, P('#8a5a2b', a))
    rrect(c, -150, 230, 150, 260, 10, P('#8a5a2b', a))
    glass = skia.Path()
    glass.moveTo(-120, -230)
    glass.lineTo(120, -230)
    glass.cubicTo(120, -100, 20, -40, 14, 0)
    glass.cubicTo(20, 40, 120, 100, 120, 230)
    glass.lineTo(-120, 230)
    glass.cubicTo(-120, 100, -20, 40, -14, 0)
    glass.cubicTo(-20, -40, -120, -100, -120, -230)
    glass.close()
    c.drawPath(glass, P('#cfe9ff', 0.18 * a))
    c.save()
    c.clipPath(glass, doAntiAlias=True)
    top_h = 200 * (1 - frac)
    c.drawRect(skia.Rect(-130, -10 - top_h, 130, -10), P(YEL, a))
    bot_h = 200 * frac
    c.drawRect(skia.Rect(-130, 230 - bot_h, 130, 230), P(YEL, a))
    if frac < 1:
        c.drawLine(0, -10, 0, 230 - bot_h, P(YEL, a, stroke=6))
    c.restore()
    c.drawPath(glass, P('#e8f4ff', 0.8 * a, stroke=6))
    c.restore()


def week_strip(c, x, y, k, a=1.0, off_day=6):
    days = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN']
    for i, d in enumerate(days):
        q = clamp(k * 7 - i)
        bx = x + (i - 3) * 150
        on = i != off_day
        rrect(c, bx - 64, y - 64, bx + 64, y + 64, 14, P(YEL if (on and q > 0.5) else '#1b2238', a))
        text(c, d, bx, y + 14, 40, 'anton', '#14254f' if (on and q > 0.5) else '#9aa6bd', a)
        if not on and k >= 1:
            text(c, 'OFF', bx, y + 110, 34, 'black', '#9aa6bd', a)


def bar_meter(c, x, y, w, h, frac, label, col=YEL, a=1.0, val=None):
    rrect(c, x, y, x + w, y + h, h / 2, P('#1b2238', a))
    if frac > 0:
        rrect(c, x, y, x + max(h, w * clamp(frac)), y + h, h / 2, P(col, a))
    text(c, label, x, y - 20, 40, 'black', '#ffffff', a, align='left')
    if val:
        text(c, val, x + w, y - 20, 44, 'anton', col, a, align='right')


def career_bar(c, st, years_show=4, total=15, y=560, a=1.0, label='A WHOLE CAREER'):
    x0, x1 = 200, 1720
    rrect(c, x0, y - 26, x1, y + 26, 26, P('#2a2f3d', a))
    for i in range(total + 1):
        xx = lerp(x0, x1, i / total)
        c.drawRect(skia.Rect(xx - 2, y + 34, xx + 2, y + 54), P('#8b93a6', a))
    k = eout(clamp((st - 0.4) / 1.2))
    seg = lerp(x0, x0 + (x1 - x0) * years_show / total, k)
    rrect(c, x0, y - 26, seg, y + 26, 26, P(YEL, a))
    text(c, label, 960, y - 110, 60, 'black', '#ffffff', a)
    text(c, 'YEARS', x1, y + 110, 40, 'black', '#8b93a6', a, align='right')


def stadium(c, st, z=1.0, fx=960, fy=560, lights=1.0, fill_k=1.0, seed=5):
    """a stadium bowl full of fans (dots) around a central stage."""
    vgrad(c, ['#07040f', '#1a0b33', '#0a0518'], [0, 0.5, 1])
    c.save()
    cam(c, fx, fy, z)
    for ring in range(9):
        ry0 = 640 - ring * 52
        rx = 560 + ring * 150
        ryy = 150 + ring * 40
        c.drawOval(skia.Rect(960 - rx, ry0 - ryy, 960 + rx, ry0 + ryy), P(mix('#2a1450', '#120826', ring / 9)))
    rnd = random.Random(seed)
    pts = []
    for ring in range(9):
        ry0 = 640 - ring * 52
        rx = 560 + ring * 150
        ryy = 150 + ring * 40
        nn = 60 + ring * 22
        for i in range(nn):
            ang = i / nn * 2 * math.pi + rnd.uniform(-0.02, 0.02)
            px = 960 + math.cos(ang) * (rx - 40)
            py = ry0 + math.sin(ang) * (ryy - 14)
            pts.append((px, py, rnd.random(), rnd.choice([YEL, PINK, TEAL, '#ffffff', '#c9d2dc'])))
    for (px, py, r, colr) in pts:
        if r > fill_k:
            continue
        bob = 2.5 * math.sin(st * 7 + px * 0.05)
        c.drawCircle(px, py + bob, 6.5, P(colr, 0.85))
    c.drawOval(skia.Rect(560, 520, 1360, 760), P('#0e0820'))
    rrect(c, 760, 560, 1160, 640, 14, P('#2a1b4a'))
    for i in range(5):
        x = 800 + i * 80
        rrect(c, x - 26, 546, x + 26, 578, 4, P(mix(BLUE, PURPLE, i / 4)))
    rrect(c, 700, 360, 1220, 520, 10, P('#0b0f1a'))
    game_screen(c, 712, 372, 1208, 508, st, seed=4)
    c.restore()
    for i in range(6):
        sway = 20 * math.sin(st * 0.9 + i)
        beam(c, 120 + i * 336, -60, 90 + sway + (i - 2.5) * 6, 1200, 7, 0.14 * lights, color=[PURPLE, PINK, TEAL][i % 3])


def fridge(c, x, y, s=1.0, open_k=1.0, st=0.0):
    """(x, y) = bottom centre."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -120, -520, 120, 0, 18, P('#dfe4ea'))
    rrect(c, -110, -510, 110, -10, 12, P('#f4f6f8'))
    c.drawRect(skia.Rect(-110, -330, 110, -320), P('#c3cad5'))
    # inside (door open to the right)
    rrect(c, -100, -500, 100, -20, 8, P('#cfe6f2'))
    for yy in (-400, -280, -160):
        c.drawLine(-100, yy, 100, yy, P('#9fb8c8', stroke=6))
    c.drawCircle(-40, -296, 18, P('#e9e2c4'))
    door = skia.Path()
    dw = 230 * (1 - 0.75 * open_k)
    door.moveTo(110, -520)
    door.lineTo(110 + dw, -540 * (1 - 0.0) + 10)
    door.lineTo(110 + dw, 20)
    door.lineTo(110, 0)
    door.close()
    c.drawPath(door, P('#e8ecf0'))
    c.drawPath(door, P('#c3cad5', stroke=4))
    for i in range(4):
        dy = ((st * 0.8 + i * 0.27) % 1.0)
        c.drawCircle(-100 + i * 60, -470 + dy * 380, 6, P('#9fd3ff', 0.7 * (1 - dy)))
    c.restore()


def bunk(c, x, y, s=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for px in (-200, 200):
        c.drawRect(skia.Rect(px - 12, -520, px + 12, 0), P('#6b4a32'))
    for by in (-420, -150):
        rrect(c, -200, by, 200, by + 40, 6, P('#6b4a32'))
        rrect(c, -190, by - 40, 190, by + 4, 16, P('#8fa0e0'))
        rrect(c, -180, by - 60, -80, by - 30, 12, P('#ffffff'))
    c.restore()


def campus(c, st, a=1.0):
    vgrad(c, ['#7fc3ff', '#cfe9ff'], x1=W, y1=700)
    c.drawRect(skia.Rect(0, 700, W, H), P('#5aa05c'))
    c.drawRect(skia.Rect(0, 760, W, H), P('#4b8f4f'))
    cx = 960
    rrect(c, cx - 520, 330, cx + 520, 720, 6, P('#d9cdb8'))
    tri = skia.Path()
    tri.moveTo(cx - 560, 330)
    tri.lineTo(cx, 170)
    tri.lineTo(cx + 560, 330)
    tri.close()
    c.drawPath(tri, P('#cbbda4'))
    c.drawPath(tri, P('#a99a80', stroke=8))
    for i in range(8):
        x = cx - 455 + i * 130
        rrect(c, x - 26, 360, x + 26, 700, 6, P(shader=lin(x - 26, 0, x + 26, 0, ['#f6f0e4', '#c7b99f'])))
    rrect(c, cx - 560, 700, cx + 560, 740, 4, P('#b9aa8f'))
    for x in (280, 1640):
        c.drawRect(skia.Rect(x - 10, 560, x + 10, 720), P('#5b3b20'))
        c.drawCircle(x, 520, 110, P('#3f8d4c'))
        c.drawCircle(x - 60, 560, 80, P('#4a9a55'))


def pennant(c, x, y, s, col, a=1.0, word='U'):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(0, -40)
    p.lineTo(170, 0)
    p.lineTo(0, 40)
    p.close()
    c.drawPath(p, P(col, a))
    c.drawRect(skia.Rect(-10, -50, 0, 60), P('#5b3b20', a))
    text(c, word, 60, 12, 30, 'anton', '#ffffff', a)
    c.restore()


def jersey(c, x, y, s=1.0, col='#2b4fb0', tag=TAG, num='7'):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-150, -240)
    p.lineTo(-60, -270)
    p.cubicTo(-30, -240, 30, -240, 60, -270)
    p.lineTo(150, -240)
    p.lineTo(250, -150)
    p.lineTo(190, -80)
    p.lineTo(140, -120)
    p.lineTo(140, 240)
    p.lineTo(-140, 240)
    p.lineTo(-140, -120)
    p.lineTo(-190, -80)
    p.lineTo(-250, -150)
    p.close()
    c.drawPath(p, P(shader=lin(-200, -270, 200, 240, [mix(col, '#ffffff', 0.15), col, mix(col, '#000000', 0.3)])))
    c.drawLine(-140, -120, -140, 240, P(YEL, stroke=10))
    c.drawLine(140, -120, 140, 240, P(YEL, stroke=10))
    text(c, tag, 0, -110, fit(tag, 86, 250), 'anton', '#ffffff')
    text(c, num, 0, 130, 220, 'anton', YEL, stroke=10, stroke_col=mix(col, '#000000', 0.4))
    c.restore()


def letter(c, x, y, s=1.0, a=1.0, rot=0.0, lines=('ESPORTS', 'SCHOLARSHIP'), head='CONGRATULATIONS!'):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    rrect(c, -260, -330, 260, 330, 10, P('#000000', 0.3 * a, blur=14))
    rrect(c, -250, -340, 250, 320, 8, P('#fbf8f0', a))
    c.drawCircle(0, -250, 50, P('#2b4fb0', a))
    text(c, 'U', 0, -228, 60, 'anton', YEL, a)
    text(c, head, 0, -140, 40, 'black', '#2b4fb0', a)
    for i, ln in enumerate(lines):
        text(c, ln, 0, -50 + i * 80, fit(ln, 76, 440), 'anton', '#14254f', a)
    for i in range(4):
        rrect(c, -190, 150 + i * 34, 190 - (i % 2) * 80, 164 + i * 34, 5, P('#d7d2c4', a))
    c.restore()


def envelope(c, x, y, s=1.0, open_k=0.0, a=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    rrect(c, -260, -160, 260, 160, 10, P('#efe4cc', a))
    flap = skia.Path()
    fy = lerp(30, -330, open_k)
    flap.moveTo(-260, -160)
    flap.lineTo(0, fy)
    flap.lineTo(260, -160)
    flap.close()
    c.drawPath(flap, P('#e2d4b4', a))
    v = skia.Path()
    v.moveTo(-260, 160)
    v.lineTo(0, -10)
    v.lineTo(260, 160)
    c.drawPath(v, P('#cdbd99', a, stroke=4))
    if open_k < 0.3:
        c.drawCircle(0, 30, 34, P(RED, a))
    c.restore()


def scoreboard(c, x, y, left, right, ls, rs, a=1.0, w=900, tag='', lcol=BLUE, rcol=RED):
    rrect(c, x - w / 2, y - 90, x + w / 2, y + 90, 22, P('#0b0f1a', 0.92 * a))
    rrect(c, x - w / 2, y - 90, x - w / 2 + 18, y + 90, 8, P(lcol, a))
    rrect(c, x + w / 2 - 18, y - 90, x + w / 2, y + 90, 8, P(rcol, a))
    text(c, left, x - w / 2 + 50, y + 20, fit(left, 56, w * 0.3, 'black'), 'black', '#ffffff', a, align='left')
    text(c, right, x + w / 2 - 50, y + 20, fit(right, 56, w * 0.3, 'black'), 'black', '#ffffff', a, align='right')
    text(c, '%s - %s' % (ls, rs), x, y + 40, 130, 'anton', YEL, a)
    if tag:
        label_box(c, tag, x, y - 120, 40, '#14254f', YEL, a)


def rocking_chair(c, x, y, s, ang):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    c.drawArc(skia.Rect(-220, -80, 220, 60), 20, 140, False, P('#6b4a32', stroke=16))
    c.drawRect(skia.Rect(-120, -170, 120, -140), P('#8a5f3f'))
    c.drawRect(skia.Rect(-120, -170, -95, 20), P('#6b4a32'))
    c.drawRect(skia.Rect(95, -170, 120, 20), P('#6b4a32'))
    rrect(c, 70, -480, 120, -150, 10, P('#8a5f3f'))
    for yy in (-440, -360, -280):
        c.drawLine(70, yy, 120, yy - 10, P('#6b4a32', stroke=8))
    c.restore()
