"""Episode 7 - props and helpers (copied from Episode 6) for every level of doing bag at Arby's (imported by scenes.py).

Copied from Episode 5 (labels, phone, speech bubbles, meters...); episode-specific dream props live in scenes.py."""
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


# =====================================================================================
# ======================= Episode 5: billionaire props =================================
# =====================================================================================
JO = '#4fc3a1'          # Jo: your best friend from the lemonade stand, later your co-founder
SUITS = ['#3d4a66', '#5a4a6a', '#4a5f5a', '#6a5040', '#44506e']
BILL = '#d6ead0'
BILL_INK = '#2f6b3a'
CASH = '#3fae5a'
GOLD = '#f2c14e'
LEMON = '#ffe14d'
SKY = ['#7fc3ff', '#cfe9ff']
SUNSET = ['#ff9d5c', '#ffd9a0']


def dollar_bill(c, x, y, s=1.0, rot=0.0, a=1.0, tape=False, glow=0.0, crumple=0.0):
    """a cartoon one-dollar note (no portrait), 300 x 130 at s=1."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    if glow > 0:
        rrect(c, -175, -90, 175, 90, 30, P(GOLD, 0.45 * glow * a, blur=26))
    rrect(c, -150, -65, 150, 65, 8, P('#000000', 0.25 * a, blur=6))
    rrect(c, -150, -65, 150, 65, 8, P(BILL, a))
    if crumple > 0:
        for i in range(6):
            rnd = random.Random(i + 3)
            x0, y0 = rnd.uniform(-140, 140), rnd.uniform(-60, 60)
            c.drawLine(x0, y0, x0 + rnd.uniform(-60, 60), y0 + rnd.uniform(-40, 40), P(BILL_INK, 0.25 * crumple * a, stroke=2))
    rrect(c, -138, -53, 138, 53, 6, P(BILL_INK, a, stroke=4))
    c.drawOval(skia.Rect(-52, -44, 52, 44), P('#bfd9b2', a))
    c.drawOval(skia.Rect(-52, -44, 52, 44), P(BILL_INK, a, stroke=4))
    text(c, '1', 0, 22, 62, 'anton', BILL_INK, a)
    for sx in (-1, 1):
        for sy in (-1, 1):
            text(c, '1', sx * 112, sy * 30 + 13, 34, 'anton', BILL_INK, a)
        text(c, 'ONE', sx * 92, 10, 24, 'black', BILL_INK, 0.8 * a)
    if tape:
        for sx in (-1, 1):
            c.save()
            c.translate(sx * 140, -62)
            c.rotate(sx * 35)
            c.drawRect(skia.Rect(-48, -14, 48, 14), P('#f5f0d8', 0.75 * a))
            c.restore()
    c.restore()


def cash_stack(c, x, y, s=1.0, n=5, a=1.0):
    """a stack of banded bills, (x, y) = bottom centre."""
    for i in range(n):
        yy = y - i * 22 * s
        rrect(c, x - 110 * s, yy - 22 * s, x + 110 * s, yy, 4 * s, P(mix(BILL, '#9cc79a', 0.4 if i % 2 else 0.2), a))
        c.drawLine(x - 110 * s, yy - 1, x + 110 * s, yy - 1, P(BILL_INK, 0.5 * a, stroke=2))
    top = y - n * 22 * s
    c.drawRect(skia.Rect(x - 24 * s, top, x + 24 * s, y), P(GOLD, 0.9 * a))


def coin(c, x, y, r, a=1.0, spin=0.0):
    w = r * abs(math.cos(spin))
    c.drawOval(skia.Rect(x - w, y - r, x + w, y + r), P(shader=rad(x - w * 0.3, y - r * 0.3, r * 1.6, ['#fff1a6', GOLD, '#b8860b']), a=a))
    if w > r * 0.3:
        c.drawOval(skia.Rect(x - w * 0.7, y - r * 0.7, x + w * 0.7, y + r * 0.7), P('#b8860b', 0.6 * a, stroke=r * 0.08))


def lemonade_stand(c, x, y, s=1.0, st=0.0, sign='LEMONADE', cups=3):
    """(x, y) = centre of the counter top; same stand the ep03 outro teased."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -260, -40, 260, 220, 10, P('#f0c060'))
    c.drawRect(skia.Rect(-260, 200, 260, 220), P('#c9873a'))
    c.drawRect(skia.Rect(-280, -60, 280, -30), P('#c9873a'))
    for i in range(7):
        c.drawRect(skia.Rect(-280 + i * 80, -260, -240 + i * 80, -180), P(LEMON if i % 2 else '#ffffff'))
    c.drawRect(skia.Rect(-280, -260, 280, -250), P('#c9873a'))
    c.drawRect(skia.Rect(-270, -250, -250, -40), P('#c9873a'))
    c.drawRect(skia.Rect(250, -250, 270, -40), P('#c9873a'))
    text(c, sign, 0, 110, fit(sign, 70, 460), 'anton', '#8a4b10')
    for i in range(cups):
        cx = -150 + i * (300 / max(1, cups - 1)) if cups > 1 else 0
        cup(c, cx, -60, 1.0)
    c.restore()


def cup(c, x, y, s=1.0, a=1.0):
    """paper cup of lemonade, (x, y) = bottom centre."""
    p = skia.Path()
    p.moveTo(x - 30 * s, y - 80 * s)
    p.lineTo(x + 30 * s, y - 80 * s)
    p.lineTo(x + 22 * s, y)
    p.lineTo(x - 22 * s, y)
    p.close()
    c.drawPath(p, P('#fff6c4', a))
    c.drawRect(skia.Rect(x - 28 * s, y - 70 * s, x + 28 * s, y - 62 * s), P(LEMON, a))
    c.drawPath(p, P('#e0c060', a, stroke=3 * s))


def pitcher(c, x, y, s=1.0, a=1.0, ice=True):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -60, -170, 60, 0, 18, P('#e9f6ff', 0.55 * a))
    rrect(c, -54, -120, 54, -6, 14, P(LEMON, 0.9 * a))
    if ice:
        for (ix, iy) in ((-25, -105), (15, -95), (-5, -70)):
            rrect(c, ix - 14, iy - 14, ix + 14, iy + 14, 4, P('#ffffff', 0.75 * a))
    c.drawArc(skia.Rect(40, -140, 110, -50), -90, 180, False, P('#e9f6ff', 0.8 * a, stroke=10))
    c.restore()


def park_bg(c, st, dusk=0.0, goal=True):
    top = mix(SKY[0], SUNSET[0], dusk)
    bot = mix(SKY[1], SUNSET[1], dusk)
    vgrad(c, [top, bot], x1=W, y1=760)
    sy = lerp(170, 520, dusk)
    c.drawCircle(1620, sy, 150, P(mix('#fff3b0', '#ffb36b', dusk), 0.35, blur=40))
    c.drawCircle(1620, sy, 78, P(mix('#fff7cf', '#ffcf8a', dusk)))
    for i, (cx, cy, k) in enumerate(((300, 170, 1.0), (820, 120, 0.8), (1250, 210, 0.7))):
        cloud(c, cx + (st * 12 + i * 200) % 300 - 150, cy, k, 0.85, mix('#ffffff', '#ffe2c4', dusk))
    c.drawRect(skia.Rect(0, 700, W, H), P(mix('#5aa05c', '#4f8a4e', dusk)))
    c.drawRect(skia.Rect(0, 760, W, H), P(mix('#4b8f4f', '#437a45', dusk)))
    for x, r in ((120, 120), (1830, 140)):
        c.drawRect(skia.Rect(x - 14, 540, x + 14, 720), P('#6b4a32'))
        c.drawCircle(x, 500, r, P(mix('#3f8d4c', '#3a7344', dusk)))
        c.drawCircle(x - 60, 560, r * 0.7, P(mix('#4a9a55', '#427f4a', dusk)))
    if goal:
        gx, gy = 1380, 700
        c.drawLine(gx, gy, gx, gy - 120, P('#ffffff', stroke=8))
        c.drawLine(gx + 260, gy, gx + 260, gy - 120, P('#ffffff', stroke=8))
        c.drawLine(gx, gy - 120, gx + 260, gy - 120, P('#ffffff', stroke=8))
        for i in range(1, 8):
            c.drawLine(gx + i * 32, gy - 120, gx + i * 32 + 20, gy, P('#ffffff', 0.35, stroke=2))


def cash_box(c, x, y, s=1.0, open_k=1.0, coins=0, a=1.0):
    """(x, y) = bottom centre."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -120, -90, 120, 0, 10, P('#5f6b7a', a))
    rrect(c, -110, -84, 110, -8, 8, P('#2a3140', a))
    for i in range(coins):
        rnd = random.Random(i)
        coin(c, rnd.uniform(-80, 80), rnd.uniform(-60, -24), 14, a)
    lid = skia.Path()
    if open_k <= 0.05:
        rrect(c, -124, -100, 124, -84, 6, P('#7c8796', a))
    else:
        ly = -90 - 70 * open_k
        lid.moveTo(-120, -90)
        lid.lineTo(-100, ly)
        lid.lineTo(100, ly)
        lid.lineTo(120, -90)
        lid.close()
        c.drawPath(lid, P('#7c8796', a))
        c.drawPath(lid, P('#5f6b7a', a, stroke=4))
    rrect(c, -20, -60, 20, -40, 4, P('#c9d2dc', a))
    c.restore()


def bike(c, x, y, s=1.0, st=0.0, col='#e0463d', broken=0.0, spin=0.0, a=1.0):
    """side-view bicycle facing right; (x, y) = ground under the middle."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if broken > 0:
        c.rotate(-4 * broken)
    R = 82
    rear, front = (-120, -R), (120, -R)
    for (wx, wy) in (rear, front):
        c.drawCircle(wx, wy, R, P('#1b1f2b', a, stroke=12))
        c.drawCircle(wx, wy, R - 10, P('#9aa3b2', 0.6 * a, stroke=2))
        for k in range(8):
            ang = spin + k * math.pi / 4
            c.drawLine(wx, wy, wx + math.cos(ang) * (R - 8), wy + math.sin(ang) * (R - 8), P('#c9d2dc', 0.7 * a, stroke=2))
        c.drawCircle(wx, wy, 9, P('#4a5163', a))
    bb = (-10, -70)
    seat = (-55, -190)
    head = (95, -185)
    fc = mix(col, '#7a5a3a', 0.6 * broken)
    for (p0, p1) in ((rear, bb), (bb, seat), (seat, rear), (bb, head), (seat, head), (head, front)):
        c.drawLine(p0[0], p0[1], p1[0], p1[1], P(fc, a, stroke=13))
    rrect(c, seat[0] - 40, seat[1] - 24, seat[0] + 30, seat[1] - 8, 8, P('#1b1f2b', a))
    c.drawLine(head[0], head[1], head[0] - 10, head[1] - 40, P('#2a2f3d', a, stroke=10))
    c.drawLine(head[0] - 30, head[1] - 42, head[0] + 20, head[1] - 46, P('#2a2f3d', a, stroke=10))
    c.drawCircle(bb[0], bb[1], 22, P('#4a5163', a, stroke=6))
    if broken > 0:
        ch = skia.Path()
        ch.moveTo(bb[0], bb[1] + 20)
        ch.cubicTo(-60, 10, -110, -10, rear[0], rear[1] + 20)
        c.drawPath(ch, P('#2a2f3d', a, stroke=5))
        for (rx, ry) in ((20, -120), (-60, -140), (60, -150)):
            c.drawCircle(rx, ry, 8, P('#a0522d', 0.8 * broken * a))
    else:
        c.drawLine(bb[0], bb[1] + 20, rear[0], rear[1] + 12, P('#2a2f3d', a, stroke=5))
        c.drawLine(bb[0], bb[1] - 20, rear[0], rear[1] - 12, P('#2a2f3d', a, stroke=5))
    c.restore()


def garage_bg(c, st):
    vgrad(c, ['#5a4e48', '#3e3632'], x1=W, y1=800)
    c.drawRect(skia.Rect(0, 800, W, H), P(shader=lin(0, 800, 0, H, ['#8d8a86', '#6b6865'])))
    c.drawLine(0, 800, W, 800, P('#2e2724', stroke=6))
    rrect(c, 120, 140, 760, 520, 6, P('#a88a62'))
    for i in range(10):
        for j in range(6):
            c.drawCircle(160 + i * 64, 180 + j * 64, 5, P('#6d5638'))
    c.drawLine(220, 220, 220, 380, P('#c9d2dc', stroke=12))
    rrect(c, 196, 200, 244, 240, 6, P('#e0463d'))
    c.drawCircle(400, 300, 46, P('#2a2f3d', stroke=10))
    c.drawLine(520, 220, 640, 420, P('#9aa3b2', stroke=14))
    rrect(c, 980, 120, 1800, 200, 6, P('#d8d2c4'))
    for i in range(8):
        c.drawLine(980, 130 + i * 9, 1800, 130 + i * 9, P('#b9b1a0', stroke=2))
    c.drawCircle(960, 90, 40, P('#fff4d6', 0.9))
    c.drawCircle(960, 90, 180, P('#fff4d6', 0.12, blur=30))


def laptop(c, x, y, w=520, screen=None, a=1.0, glow=0.6):
    """open laptop seen from the front, (x, y) = front edge centre of the base."""
    h = w * 0.62
    x0, y0, x1, y1 = x - w / 2, y - 30 - h, x + w / 2, y - 30
    if glow > 0:
        c.drawCircle(x, y0 + h / 2, w * 0.9, P(shader=rad(x, y0 + h / 2, w * 0.9, [('#7fd0ff', 0.25 * glow * a), ('#7fd0ff', 0)])))
    rrect(c, x0 - 14, y0 - 14, x1 + 14, y1 + 6, 14, P('#c9ced6', a))
    c.drawRect(skia.Rect(x0, y0, x1, y1), P('#0d1220', a))
    if screen:
        c.save()
        c.clipRect(skia.Rect(x0, y0, x1, y1))
        screen(c, x0, y0, x1, y1)
        c.restore()
    p = skia.Path()
    p.moveTo(x0 - 14, y1 + 6)
    p.lineTo(x1 + 14, y1 + 6)
    p.lineTo(x1 + 60, y)
    p.lineTo(x0 - 60, y)
    p.close()
    c.drawPath(p, P('#aab1bc', a))
    return x0, y0, x1, y1


def code_screen(st, seed=0):
    def f(c, x0, y0, x1, y1):
        rnd = random.Random(seed)
        n = int(st * 5) + 6
        cols = ['#7fd0ff', '#ff79c6', '#ffe14d', '#9ef0b0', '#c9d2dc']
        lh = (y1 - y0) / 14
        for i in range(min(n, 13)):
            ind = rnd.choice([0, 1, 1, 2, 2, 3])
            xx = x0 + 18 + ind * 26
            for k in range(rnd.randint(1, 4)):
                ww = rnd.uniform(30, 110)
                rrect(c, xx, y0 + 14 + i * lh, xx + ww, y0 + 14 + i * lh + lh * 0.5, 3, P(rnd.choice(cols), 0.85))
                xx += ww + 10
        if int(st * 2) % 2 == 0:
            yy = y0 + 14 + min(n, 13) * lh
            c.drawRect(skia.Rect(x0 + 18, yy, x0 + 30, yy + lh * 0.6), P('#ffffff'))
    return f


def dorm_bg(c, st):
    vgrad(c, ['#2d2550', '#1c1736'], x1=W, y1=820)
    c.drawRect(skia.Rect(0, 820, W, H), P(shader=lin(0, 820, 0, H, ['#3a2c3d', '#241a26'])))
    rrect(c, 1380, 150, 1760, 520, 8, P('#120e22'))
    vgrad(c, ['#0b1030', '#1c2758'], x0=1396, y0=166, x1=1744, y1=504)
    draw_img(c, starfield(w=348, h=338, n=50, seed=12), 1396, 166)
    c.drawCircle(1650, 250, 34, P('#f4f1e0'))
    c.drawLine(1570, 166, 1570, 504, P('#120e22', stroke=10))
    rrect(c, 160, 170, 420, 420, 6, P('#c9a04f', 0.8))
    text(c, 'DREAM', 290, 280, 54, 'anton', '#2d2550')
    text(c, 'BIG', 290, 360, 80, 'anton', '#2d2550')
    c.drawCircle(960, 120, 300, P('#ffd27a', 0.06, blur=40))


def growth_chart(c, x0, y0, x1, y1, k, pts=None, col=GREEN, a=1.0, crash=False, labels=None):
    """line chart drawn up to fraction k; pts in 0..1 (x, y-up)."""
    rrect(c, x0 - 30, y0 - 30, x1 + 30, y1 + 30, 20, P('#0b1020', 0.86 * a))
    for i in range(5):
        yy = lerp(y1, y0, i / 4)
        c.drawLine(x0, yy, x1, yy, P('#ffffff', 0.08 * a, stroke=2))
    pts = pts or [(0, 0.02), (0.15, 0.04), (0.3, 0.06), (0.45, 0.1), (0.6, 0.18), (0.72, 0.3), (0.84, 0.5), (1.0, 0.95)]
    p = skia.Path()
    last = None
    n = len(pts)
    for i in range(n - 1):
        (u0, v0), (u1, v1) = pts[i], pts[i + 1]
        if k <= u0:
            break
        q = clamp((k - u0) / max(1e-6, u1 - u0))
        xa, ya = lerp(x0, x1, u0), lerp(y1, y0, v0)
        xb, yb = lerp(x0, x1, lerp(u0, u1, q)), lerp(y1, y0, lerp(v0, v1, q))
        if last is None:
            p.moveTo(xa, ya)
        p.lineTo(xb, yb)
        last = (xb, yb)
    if last:
        c.drawPath(p, P(col, 0.35 * a, stroke=22, blur=8))
        c.drawPath(p, P(col, a, stroke=9))
        c.drawCircle(last[0], last[1], 14, P('#ffffff', a))
        c.drawCircle(last[0], last[1], 14, P(col, a, stroke=5))
    return last


def boardroom_bg(c, st, screen=None):
    vgrad(c, ['#2a3346', '#1a2030'], x1=W, y1=700)
    vgrad(c, ['#8fb8e0', '#d4e6f5'], x0=80, y0=110, x1=760, y1=560)
    skyline_static = random.Random(5)
    for i in range(9):
        bx = 90 + i * 76
        bh = skyline_static.uniform(120, 340)
        c.drawRect(skia.Rect(bx, 560 - bh, bx + 60, 560), P('#7d96b3', 0.8))
    for xx in (80, 306, 532, 760):
        c.drawLine(xx, 110, xx, 560, P('#1a2030', stroke=12))
    rrect(c, 900, 140, 1780, 600, 10, P('#0b0f1a'))
    if screen:
        c.save()
        c.clipRect(skia.Rect(916, 156, 1764, 584))
        screen(c, 916, 156, 1764, 584)
        c.restore()
    c.drawRect(skia.Rect(0, 700, W, H), P('#232836'))


def table_front(c, y=760, col='#5b3f2c'):
    p = skia.Path()
    p.moveTo(140, y)
    p.lineTo(1780, y)
    p.lineTo(1900, y + 140)
    p.lineTo(20, y + 140)
    p.close()
    c.drawPath(p, P(shader=lin(0, y, 0, y + 140, [mix(col, '#ffffff', 0.15), col])))
    c.drawRect(skia.Rect(20, y + 140, 1900, y + 170), P(mix(col, '#000000', 0.35)))


def seated(c, x, y, h, body=None, band=False, flip=False, pose=None, suit_tie=False):
    """person sitting behind a table: (x, y) = table top; legs hidden."""
    pz = pose or dict(larm=30, larm2=70, rarm=-30, rarm2=-70)
    c.save()
    c.clipRect(skia.Rect(-4000, -4000, 6000, y))
    person(c, x, y + h * 0.42, h, body=body, band=band, flip=flip, pose=pz)
    c.restore()
    if suit_tie:
        k = h / 300.0
        top = y + h * 0.42 - 226 * k
        p = skia.Path()
        p.moveTo(x - 7 * k, top + 6 * k)
        p.lineTo(x + 7 * k, top + 6 * k)
        p.lineTo(x + 10 * k, top + 60 * k)
        p.lineTo(x, top + 72 * k)
        p.lineTo(x - 10 * k, top + 60 * k)
        p.close()
        c.drawPath(p, P('#c8423b'))


def slide_screen(st, kind='app'):
    def f(c, x0, y0, x1, y1):
        c.drawRect(skia.Rect(x0, y0, x1, y1), P('#f4f6fa'))
        c.drawRect(skia.Rect(x0, y0, x1, y0 + 70), P('#14254f'))
        app_logo(c, x0 + 50, y0 + 35, 0.45)
        text(c, 'YOUR APP', x0 + 90, y0 + 50, 40, 'anton', LEMON, align='left')
        if kind == 'app':
            growth_chart(c, x0 + 90, y0 + 130, x1 - 380, y1 - 60, clamp(st / 2.0), col=GREEN)
            phone(c, x1 - 170, (y0 + y1) / 2 + 40, 0.55, screen=lambda cc: app_screen(cc, st))
    return f


def app_screen(c, st, sold=0.0, price='$90', item='bike'):
    """inside the phone (-136..136, -286..286): photo, price tag, SELL button."""
    vgrad(c, ['#f4f6fa', '#e6ebf3'], x0=-136, y0=-286, x1=136, y1=286)
    c.drawRect(skia.Rect(-136, -286, 136, -206), P('#14254f'))
    text(c, 'YOUR APP', 0, -220, 34, 'anton', LEMON)
    rrect(c, -110, -192, 110, 20, 16, P('#cfe9ff'))
    if item == 'bike':
        bike(c, 0, -10, 0.58, col='#e0463d')
    else:
        c.drawCircle(0, -90, 60, P('#c9a04f'))
    text(c, price, -100, 80, 56, 'anton', '#14254f', align='left')
    rrect(c, -110, 120, 110, 190, 30, P(GREEN))
    text(c, 'SELL IN 10s', 0, 168, 36, 'black', '#ffffff')
    if sold > 0:
        c.save()
        c.translate(0, -90)
        c.rotate(-14)
        sc = lerp(1.8, 1.0, eout(sold / 0.4))
        c.scale(sc, sc)
        rrect(c, -110, -42, 110, 34, 10, P(RED, clamp(sold * 3), stroke=8))
        text(c, 'SOLD', 0, 22, 70, 'anton', RED, clamp(sold * 3))
        c.restore()


def office_bg(c, st, night=0.0, people=True, empty=0.0):
    vgrad(c, [mix('#dfe7f0', '#1a2236', night), mix('#c9d4e2', '#121a2c', night)], x1=W, y1=640)
    skyline(c, st, speed=0, y=640, seed=9, col=mix('#9fb3c8', '#24304a', night), win=mix('#e8f0f8', '#ffd27a', night), a=0.9)
    c.drawRect(skia.Rect(0, 140, W, 160), P(mix('#b9c4d2', '#1d2638', night)))
    for xx in range(0, W + 1, 320):
        c.drawRect(skia.Rect(xx - 8, 140, xx + 8, 640), P(mix('#b9c4d2', '#1d2638', night)))
    c.drawRect(skia.Rect(0, 640, W, H), P(mix('#9aa3b2', '#2a3040', night)))
    c.drawRect(skia.Rect(0, 640, W, 652), P(mix('#7d8696', '#1a1f2b', night)))


def office_desk(c, x, y, s=1.0, st=0.0, who=None, screen_col=BLUE, a=1.0):
    """front-facing desk with monitor; who = body colour of the worker (seen from behind) or None."""
    k = s
    if who:
        person(c, x, y + 10 * k, 230 * k, back=True, body=who, band=(who == GRAY), pose=dict(larm=-40, larm2=-10, rarm=40, rarm2=10))
    rrect(c, x - 70 * k, y - 210 * k, x + 70 * k, y - 120 * k, 6, P('#14171f', a))
    rrect(c, x - 62 * k, y - 202 * k, x + 62 * k, y - 128 * k, 4, P(screen_col, 0.75 * a))
    c.drawRect(skia.Rect(x - 6 * k, y - 120 * k, x + 6 * k, y - 96 * k), P('#2a2f3d', a))
    rrect(c, x - 150 * k, y - 96 * k, x + 150 * k, y - 80 * k, 4, P('#e9edf3', a))
    c.drawRect(skia.Rect(x - 140 * k, y - 80 * k, x - 126 * k, y), P('#9aa3b2', a))
    c.drawRect(skia.Rect(x + 126 * k, y - 80 * k, x + 140 * k, y), P('#9aa3b2', a))


def calendar_page(c, x, y, s, top, big, a=1.0, col=RED, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    rrect(c, -150, -170, 150, 170, 16, P('#000000', 0.25 * a, blur=10))
    rrect(c, -150, -170, 150, 170, 16, P('#fbf8f0', a))
    rrect(c, -150, -170, 150, -80, 16, P(col, a))
    c.drawRect(skia.Rect(-150, -100, 150, -80), P(col, a))
    text(c, top, 0, -110, fit(top, 44, 270, 'black'), 'black', '#ffffff', a)
    text(c, big, 0, 90, fit(big, 150, 260), 'anton', '#14254f', a)
    c.restore()


def big_check(c, x, y, s, amount, a=1.0, rot=0.0, payee='YOU'):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    rrect(c, -420, -170, 420, 170, 14, P('#000000', 0.3 * a, blur=12))
    rrect(c, -420, -170, 420, 170, 14, P('#eef6ea', a))
    rrect(c, -404, -154, 404, 154, 10, P(BILL_INK, a, stroke=3))
    text(c, 'PAY TO THE ORDER OF', -370, -80, 28, 'black', BILL_INK, a, align='left')
    text(c, payee, -370, -20, 54, 'anton', '#14254f', a, align='left')
    rrect(c, 40, -70, 380, 10, 10, P('#ffffff', a))
    text(c, amount, 210, -10, fit(amount, 66, 320), 'anton', '#14254f', a)
    c.drawLine(-370, 90, 0, 90, P(BILL_INK, a, stroke=3))
    c.drawLine(60, 90, 380, 90, P(BILL_INK, a, stroke=3))
    p = skia.Path()
    p.moveTo(80, 80)
    p.cubicTo(120, 30, 150, 110, 190, 60)
    p.cubicTo(220, 30, 250, 100, 300, 70)
    c.drawPath(p, P('#14254f', a, stroke=4))
    c.restore()


def boat(c, x, y, s=1.0, a=1.0, st=0.0):
    c.save()
    c.translate(x, y + 6 * math.sin(st * 2) * s)
    c.scale(s, s)
    hull = skia.Path()
    hull.moveTo(-220, -40)
    hull.lineTo(240, -40)
    hull.lineTo(180, 40)
    hull.lineTo(-180, 40)
    hull.close()
    c.drawPath(hull, P('#ffffff', a))
    c.drawLine(-200, 0, 210, 0, P(BLUE, a, stroke=10))
    rrect(c, -120, -110, 120, -40, 14, P('#f4f6fa', a))
    for i in range(4):
        rrect(c, -100 + i * 55, -95, -60 + i * 55, -60, 6, P('#14254f', a))
    rrect(c, -60, -150, 60, -110, 10, P('#e9edf3', a))
    c.restore()


def door_card(c, x, y, title, sub, col, a=1.0, k=1.0, glow=0.0):
    if k <= 0 or a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    if glow > 0:
        rrect(c, -280, -230, 280, 230, 40, P(col, 0.5 * glow * a, blur=30))
    rrect(c, -260, -210, 260, 210, 30, P('#0b1020', 0.92 * a))
    rrect(c, -260, -210, 260, 210, 30, P(col, a, stroke=8))
    text(c, title, 0, -30, fit(title, 120, 460), 'anton', col, a)
    text(c, sub, 0, 80, fit(sub, 44, 460, 'black'), 'black', '#ffffff', a)
    c.restore()


def stock_chart(c, x0, y0, x1, y1, k, a=1.0, down=True):
    pts = ([(0, 0.8), (0.1, 0.85), (0.2, 0.78), (0.3, 0.82), (0.4, 0.6), (0.5, 0.65), (0.6, 0.4), (0.7, 0.45),
            (0.8, 0.22), (0.9, 0.25), (1.0, 0.06)] if down else
           [(0, 0.1), (0.1, 0.12), (0.2, 0.2), (0.3, 0.18), (0.4, 0.35), (0.5, 0.33), (0.6, 0.5), (0.7, 0.55),
            (0.8, 0.7), (0.9, 0.75), (1.0, 0.95)])
    return growth_chart(c, x0, y0, x1, y1, k, pts=pts, col=RED if down else GREEN, a=a)


def cardboard_box(c, x, y, s=1.0, a=1.0, items=True):
    """(x, y) = bottom centre."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if items:
        c.drawLine(-40, -120, -60, -200, P('#3f8d4c', a, stroke=10))
        c.drawCircle(-62, -210, 26, P('#4a9a55', a))
        rrect(c, 10, -180, 70, -110, 6, P('#e9edf3', a))
    rrect(c, -110, -130, 110, 0, 6, P('#c9975a', a))
    c.drawRect(skia.Rect(-110, -130, 110, -110), P('#b3844a', a))
    rrect(c, -30, -90, 30, -70, 4, P('#8a6236', a))
    c.restore()


def kid_bedroom(c, st, night=0.6, dollar=True, glow=0.0):
    vgrad(c, [mix('#8fb0d8', '#22284a', night), mix('#b6cbe6', '#2b2f52', night)], x1=W, y1=800)
    c.drawRect(skia.Rect(0, 800, W, H), P(mix('#9a7a5a', '#4a3a30', night)))
    rrect(c, 1380, 160, 1740, 500, 8, P('#ffffff', 0.9))
    vgrad(c, [mix('#7fc3ff', '#0b1030', night), mix('#cfe9ff', '#1c2758', night)], x0=1396, y0=176, x1=1724, y1=484)
    if night > 0.4:
        c.drawCircle(1640, 260, 30, P('#f4f1e0', night))
    c.drawLine(1560, 176, 1560, 484, P('#ffffff', 0.9, stroke=10))
    # bed
    rrect(c, 300, 560, 1180, 820, 18, P('#6b4a32'))
    rrect(c, 300, 600, 1180, 720, 26, P('#7d96c8'))
    rrect(c, 330, 560, 520, 640, 30, P('#f4f6fa'))
    rrect(c, 260, 420, 320, 820, 10, P('#5b3f2c'))
    # rocket poster
    rrect(c, 640, 200, 900, 470, 6, P('#f0c060', 0.85))
    rocket_f9(c, 770, 440, 220)
    if dollar:
        dollar_bill(c, 1060, 300, 0.8, rot=-4, tape=True, glow=glow)
    fill(c, '#05070f', 0.25 * night)


def email_card(c, x, y, s, frm, subj, body, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -460, -200, 460, 200, 26, P('#000000', 0.3 * a, blur=14))
    rrect(c, -460, -200, 460, 200, 26, P('#f4f6fa', a))
    c.drawCircle(-380, -120, 40, P(BLUE, a))
    text(c, frm[0], -380, -104, 44, 'anton', '#ffffff', a)
    text(c, frm, -320, -128, 36, 'black', '#14254f', a, align='left')
    text(c, subj, -320, -84, 30, 'bold', '#5a6375', a, align='left')
    c.drawLine(-420, -40, 420, -40, P('#d0d6e0', a, stroke=3))
    for i, ln in enumerate(wrap(body, 46, 820, 'black')):
        text(c, ln, -420, 30 + i * 58, 46, 'black', '#14254f', a, align='left')
    c.restore()


def unicorn(c, x, y, s=1.0, horn=1.0, a=1.0, col='#f4f1fb', mane=('#ff79c6', '#7fd0ff', LEMON)):
    """a simple unicorn head in profile, facing right; (x, y) = neck base."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    head = skia.Path()
    head.moveTo(-110, 0)
    head.cubicTo(-120, -120, -80, -230, 0, -270)
    head.cubicTo(60, -300, 120, -280, 150, -250)
    head.lineTo(250, -160)
    head.cubicTo(280, -130, 270, -90, 230, -85)
    head.cubicTo(170, -80, 120, -110, 80, -120)
    head.cubicTo(60, -60, 70, -20, 90, 0)
    head.close()
    c.drawPath(head, P(col, a))
    c.drawPath(head, P('#c9c2e0', a, stroke=6))
    for i, mc in enumerate(mane):
        m = skia.Path()
        m.moveTo(-10 - i * 30, -265 + i * 20)
        m.cubicTo(-90 - i * 30, -230 + i * 30, -130 - i * 20, -120, -120 - i * 10, 0)
        c.drawPath(m, P(mc, a, stroke=26))
    c.drawCircle(130, -210, 12, P('#14254f', a))
    c.drawCircle(234, -112, 6, P('#8a80a8', a))
    ear = skia.Path()
    ear.moveTo(40, -270)
    ear.lineTo(60, -340)
    ear.lineTo(90, -280)
    ear.close()
    c.drawPath(ear, P(col, a))
    if horn > 0:
        hp = skia.Path()
        L = 170 * horn
        hp.moveTo(95, -285)
        hp.lineTo(95 + 0.55 * L, -285 - 0.84 * L)
        hp.lineTo(130, -270)
        hp.close()
        c.drawPath(hp, P(shader=lin(95, -285, 95 + 0.55 * L, -285 - 0.84 * L, ['#ffd27a', '#fff6c4'])))
        for k in range(1, 4):
            q = k / 4
            c.drawLine(lerp(95, 95 + 0.55 * L, q) + 4, lerp(-285, -285 - 0.84 * L, q) + 4,
                       lerp(130, 95 + 0.55 * L, q) - 2, lerp(-270, -285 - 0.84 * L, q) + 6, P('#d9a441', a, stroke=4))
    c.restore()


def cereal_bowl(c, x, y, s=1.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawOval(skia.Rect(-120, -40, 120, 20), P('#f4f6fa', a))
    for i in range(14):
        rnd = random.Random(i)
        c.drawCircle(rnd.uniform(-95, 95), rnd.uniform(-30, 0), 13, P(rnd.choice(['#f0c060', '#e0a040', '#ff9d5c']), a))
    bowl = skia.Path()
    bowl.moveTo(-125, -10)
    bowl.cubicTo(-110, 90, 110, 90, 125, -10)
    bowl.close()
    c.drawPath(bowl, P(BLUE, a))
    c.restore()


def bell(c, x, y, s=1.0, swing=0.0, a=1.0, glow=0.0):
    """brass bell hanging from (x, y)."""
    c.save()
    c.translate(x, y)
    c.rotate(swing)
    c.scale(s, s)
    if glow > 0:
        c.drawCircle(0, 160, 240, P(GOLD, 0.35 * glow * a, blur=40))
    c.drawRect(skia.Rect(-10, 0, 10, 40), P('#6b4a32', a))
    b = skia.Path()
    b.moveTo(-40, 40)
    b.cubicTo(-110, 60, -100, 170, -170, 240)
    b.lineTo(170, 240)
    b.cubicTo(100, 170, 110, 60, 40, 40)
    b.close()
    c.drawPath(b, P(shader=lin(-170, 0, 170, 0, ['#8a5a10', '#ffd86b', '#e0a83a', '#7a4a0a'], [0, 0.35, 0.6, 1]), a=a))
    rrect(c, -185, 232, 185, 256, 12, P('#c98f20', a))
    c.drawCircle(0, 270, 26, P('#6b4a10', a))
    c.restore()


def ticker_band(c, y, st, items, a=1.0, speed=160, col='#0b0f1a'):
    c.drawRect(skia.Rect(0, y - 40, W, y + 22), P(col, 0.92 * a))
    x = -(st * speed) % 2600
    for rep in range(3):
        xx = x + rep * 2600 - 2600
        for (name, val, up) in items:
            if -400 < xx < W + 400:
                text(c, name, xx, y, 40, 'anton', '#ffffff', a, align='left')
                text(c, val, xx + tw(name, 40, 'anton') + 20, y, 40, 'anton', GREEN if up else RED, a, align='left')
            xx += tw(name, 40, 'anton') + tw(val, 40, 'anton') + 90


def exchange_bg(c, st, beams=1.0):
    vgrad(c, ['#0d1430', '#1c2550', '#0a0f24'], [0, 0.6, 1])
    for i in range(5):
        x0 = 100 + i * 360
        rrect(c, x0, 180, x0 + 300, 360, 10, P('#05070f'))
        for r_ in range(4):
            rnd = random.Random(i * 10 + r_)
            up = rnd.random() > 0.3
            rrect(c, x0 + 16, 200 + r_ * 40, x0 + 16 + rnd.uniform(120, 260), 224 + r_ * 40, 4,
                  P(GREEN if up else RED, 0.55 + 0.25 * math.sin(st * 3 + i + r_)))
    for i in range(4):
        beam(c, 300 + i * 440, -60, 90 + 12 * math.sin(st * 0.7 + i), 1000, 8, 0.12 * beams, color=GOLD)


def penthouse_bg(c, st, dusk=1.0):
    vgrad(c, [mix('#3a4a7a', '#0d1430', dusk), mix('#ffb38a', '#3b2c5a', dusk * 0.6)], x1=W, y1=760)
    c.drawCircle(1400, 640, 260, P('#ffb36b', 0.25 * (1 - dusk * 0.5), blur=60))
    skyline(c, st, speed=0, y=760, seed=33, col='#141a30', win='#ffd27a', a=1.0)
    skyline(c, st, speed=0, y=760, seed=7, col='#0d1224', win='#ffe9a8', a=0.95)
    for xx in range(0, W + 1, 480):
        c.drawRect(skia.Rect(xx - 10, 0, xx + 10, 760), P('#0a0d18'))
    c.drawRect(skia.Rect(0, 760, W, H), P(shader=lin(0, 760, 0, H, ['#2a2230', '#14101a'])))


def money_bar(c, x, base, w, h, col, label, val, a=1.0):
    if h > 0:
        rrect(c, x - w / 2, base - h, x + w / 2, base, 14, P(col, a))
    text(c, val, x, base - h - 24, 64, 'anton', col, a)
    text(c, label, x, base + 58, 40, 'black', '#ffffff', a)


def thought(c, x, y, w, h, a=1.0, k=1.0):
    """cloud-shaped thought bubble with small dots trailing down-left."""
    if k <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    for (dx, dy, r) in ((-w * 0.3, 0, h * 0.42), (0, -h * 0.12, h * 0.5), (w * 0.3, 0, h * 0.42),
                        (-w * 0.12, h * 0.15, h * 0.4), (w * 0.14, h * 0.16, h * 0.4)):
        c.drawCircle(dx, dy, r, P('#ffffff', a))
    rrect(c, -w * 0.42, -h * 0.3, w * 0.42, h * 0.38, h * 0.3, P('#ffffff', a))
    c.drawCircle(-w * 0.42, h * 0.62, 18, P('#ffffff', a))
    c.drawCircle(-w * 0.5, h * 0.82, 11, P('#ffffff', a))
    c.restore()


def app_logo(c, x, y, s=1.0, a=1.0):
    """your company's logo: a yellow rounded square with a camera lens and a price tag."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -60, -60, 60, 60, 26, P(LEMON, a))
    c.drawCircle(-6, 4, 30, P('#14254f', a))
    c.drawCircle(-6, 4, 16, P('#7fd0ff', a))
    tag = skia.Path()
    tag.moveTo(18, -40)
    tag.lineTo(46, -40)
    tag.lineTo(46, -12)
    tag.lineTo(30, 4)
    tag.lineTo(4, -22)
    tag.close()
    c.drawPath(tag, P(RED, a))
    c.drawCircle(36, -30, 5, P(LEMON, a))
    c.restore()


def tie(c, x, feet_y, h, col='#c8423b'):
    """tie on a standing, front-facing adult person() drawn at (x, feet_y) with height h."""
    k = h / 300.0
    top = feet_y - 226 * k
    p = skia.Path()
    p.moveTo(x - 7 * k, top + 6 * k)
    p.lineTo(x + 7 * k, top + 6 * k)
    p.lineTo(x + 10 * k, top + 60 * k)
    p.lineTo(x, top + 72 * k)
    p.lineTo(x - 10 * k, top + 60 * k)
    p.close()
    c.drawPath(p, P(col))


def bill_rain(c, st, n=26, seed=4, a=0.9, region=(60, -200, 1860, 1080), speed=170):
    rnd = random.Random(seed)
    x0, y0, x1, y1 = region
    span = y1 - y0
    for i in range(n):
        x = rnd.uniform(x0, x1)
        ph = rnd.random()
        sp = rnd.uniform(0.7, 1.3) * speed
        y = y0 + (ph * span + st * sp) % span
        x += 40 * math.sin(st * rnd.uniform(1, 2.5) + i)
        dollar_bill(c, x, y, 0.32, rot=rnd.uniform(-40, 40) + st * rnd.uniform(-60, 60), a=a)


def server_rack(c, x, y, s=1.0, st=0.0, hot=0.0):
    """(x, y) = bottom centre."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -130, -520, 130, 0, 10, P('#1b1f2b'))
    for i in range(8):
        yy = -500 + i * 62
        rrect(c, -112, yy, 112, yy + 50, 6, P('#2a3040'))
        for j in range(4):
            on = 0.5 + 0.5 * math.sin(st * (6 + j) + i * 1.7)
            colr = mix(GREEN, RED, hot)
            c.drawCircle(-90 + j * 22, yy + 25, 6, P(colr, 0.4 + 0.6 * on))
        rrect(c, 10, yy + 18, 96, yy + 32, 4, P('#14171f'))
    c.restore()
    if hot > 0:
        for i in range(10):
            ph = (st * 0.6 + i * 0.13) % 1.0
            c.drawCircle(x + (i - 5) * 22 * s + 20 * math.sin(st + i), y - 540 * s - ph * 260 * s, (20 + ph * 50) * s,
                         P('#9aa3b2', 0.45 * hot * (1 - ph)))
