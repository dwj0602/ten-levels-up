"""Episode 6 - every level of a lucid dreamer. Shared helpers come from props.py (copied from Episode 5).

Story: at 9 you have a lucid dream by accident in a pudding-floored school hallway with a dark door at the end. You
learn the tricks (journal, reality checks, the 3 a.m. alarm), fly, direct your dreams, then the door returns as a
nightmare at Level 7. Your little brother Kit tells you to open it: behind it is your old bedroom. At Level 10 you
answer a scientist's math problem from inside a dream with your eyes (left-right, left-right: 2), and Kit roasts you.
"""
from props import *

KIT = '#6fb7a8'          # your little brother Kit
JOURNAL = '#d8433b'      # the red dream journal
DREAM = ['#1b0f3f', '#3a1a6e', '#7a3fa0']
LILAC = '#c9a8ff'
NAVY = '#14254f'
WARM = '#ffcf7a'

NAMES = ['The Accident', 'The Dream Journal', 'The Reality Check', 'The 3 A.M. Alarm', 'The First Flight',
         'The Director', 'The Door', 'Practice Mode', 'The Sleep Lab', 'The Conversation']

_cache = {}


def cached(key, fn):
    if key not in _cache:
        _cache[key] = layer(W, H, fn)
    return _cache[key]


def tline(C, i, frac):
    return C.L(i) + C.ld[i] * frac


def flash(c, st, d=0.35, color='#ffffff'):
    if 0 <= st < d:
        fill(c, color, 0.75 * (1 - st / d))


def zzz(c, x, y, t, a=1.0, size=44):
    for k in range(3):
        ph = (t * 0.6 + k / 3) % 1.0
        text(c, 'z', x + ph * 70 + k * 6, y - ph * 120, size * (0.6 + ph * 0.7), 'anton', '#cfe0ff', a * (1 - ph) * 0.9)


# ======================= dream props =======================
def dream_bg(c, st, stars=True, k=1.0):
    vgrad(c, DREAM, [0, 0.55, 1])
    if stars:
        draw_img(c, cached('stars', lambda cc: draw_img(cc, starfield(seed=61, n=300, tint='#e8dcff'), 0, 0)), 0, 0, alpha=0.8 * k)
        twinkles(c, st, n=26, seed=8, a=0.8 * k)
    c.drawCircle(1500, 260, 380, P(shader=rad(1500, 260, 380, [(PINK, 0.22 * k), (PINK, 0)])))
    c.drawCircle(380, 760, 460, P(shader=rad(380, 760, 460, [(TEAL, 0.16 * k), (TEAL, 0)])))


def head_on_pillow(c, x, y, r, body=None, kid=True):
    bc = body or GRAY
    c.drawCircle(x, y, r, P(shader=rad(x - r * 0.3, y - r * 0.4, r * 1.6, ['#d2d8e1', bc, GRAY_D], [0, 0.5, 1])))


def bed(c, x, y, w=620, s=1.0, sleeper=True, body=None, blanket='#5d6fb3', sit=0.0, wires=False, st=0.0, kid=False):
    """side view bed; (x, y) = floor point under the middle. sit 0..1 lifts the sleeper upright."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    hw = w / 2
    rrect(c, -hw - 20, -230, -hw + 14, 0, 8, P('#4a3a5a'))          # headboard
    rrect(c, hw - 14, -150, hw + 16, 0, 8, P('#4a3a5a'))
    rrect(c, -hw, -120, hw, -70, 10, P('#3a2e4a'))
    rrect(c, -hw + 6, -160, hw - 6, -110, 18, P('#e9ecf5'))           # mattress
    rrect(c, -hw + 20, -205, -hw + 150, -150, 24, P('#ffffff'))       # pillow
    if sleeper:
        if sit > 0:
            person(c, -hw + 120, -150, 230 if not kid else 200, body=body, kid=kid,
                   pose=dict(lleg=80, lleg2=0, rleg=84, rleg2=4, larm=20 + 30 * (1 - sit), larm2=40, rarm=30, rarm2=60),
                   rot=lerp(-80, 0, eout(sit)))
        else:
            head_on_pillow(c, -hw + 95, -195, 34 if not kid else 38, body=body)
        p = skia.Path()
        p.moveTo(-hw + 120, -150)
        p.cubicTo(-hw + 180, -230 + 30 * sit, hw - 120, -215, hw - 10, -160)
        p.lineTo(hw - 10, -110)
        p.lineTo(-hw + 110, -110)
        p.close()
        c.drawPath(p, P(blanket))
        c.drawPath(p, P('#000000', 0.15, stroke=4))
        if wires and sit <= 0:
            for k in range(5):
                c.drawCircle(-hw + 80 + k * 9, -222 + abs(k - 2) * 5, 6, P('#ffd27a'))
    c.restore()


def bunk_room(c, st, night=1.0, top=True, bottom=True, top_sit=0.0, glow=0.0):
    vgrad(c, [mix('#8fb0d8', '#1a1d3d', night), mix('#b6cbe6', '#272a52', night)], x1=W, y1=820)
    c.drawRect(skia.Rect(0, 820, W, H), P(mix('#9a7a5a', '#3a2e2a', night)))
    # window (kept out of the fact-card corner)
    rrect(c, 1280, 330, 1620, 640, 8, P('#e9ecf5', 0.9))
    vgrad(c, [mix('#7fc3ff', '#0b1030', night), mix('#cfe9ff', '#1c2758', night)], x0=1296, y0=346, x1=1604, y1=624)
    c.drawCircle(1530, 420, 34, P('#f4f1e0', night))
    c.drawCircle(1548, 408, 30, P(mix('#7fc3ff', '#0b1030', night), night))
    c.drawLine(1450, 346, 1450, 624, P('#e9ecf5', 0.9, stroke=10))
    # bunk
    for px in (420, 1060):
        c.drawRect(skia.Rect(px - 14, 250, px + 14, 820), P('#6b4a32'))
    for (by, who) in ((470, 'top'), (760, 'bottom')):
        rrect(c, 420, by, 1060, by + 40, 6, P('#6b4a32'))
        rrect(c, 430, by - 44, 1050, by + 4, 16, P('#e9ecf5'))
        rrect(c, 440, by - 72, 570, by - 36, 14, P('#ffffff'))
        if who == 'top' and top:
            if top_sit > 0:
                person(c, 560, by - 30, 200, kid=True, pose=dict(lleg=80, lleg2=0, rleg=84, rleg2=4, larm=15, larm2=30, rarm=25, rarm2=50),
                       rot=lerp(-80, 0, eout(top_sit)))
            else:
                head_on_pillow(c, 510, by - 70, 36)
            blank = skia.Path()
            blank.moveTo(560, by - 40)
            blank.cubicTo(640, by - 100 + 40 * top_sit, 950, by - 80, 1040, by - 44)
            blank.lineTo(1040, by)
            blank.lineTo(550, by)
            blank.close()
            c.drawPath(blank, P('#5d6fb3'))
        if who == 'bottom' and bottom:
            head_on_pillow(c, 510, by - 70, 36, body=KIT)
            blank = skia.Path()
            blank.moveTo(560, by - 40)
            blank.cubicTo(640, by - 104, 950, by - 84, 1040, by - 44)
            blank.lineTo(1040, by)
            blank.lineTo(550, by)
            blank.close()
            c.drawPath(blank, P('#d68f5a'))
    # ladder
    for k in range(5):
        c.drawLine(1080, 300 + k * 110, 1140, 300 + k * 110, P('#6b4a32', stroke=10))
    c.drawLine(1080, 260, 1080, 820, P('#6b4a32', stroke=10))
    c.drawLine(1140, 260, 1140, 820, P('#6b4a32', stroke=10))
    if glow > 0:
        c.drawCircle(560, 400, 420, P(shader=rad(560, 400, 420, [(LILAC, 0.35 * glow), (LILAC, 0)])))
    fill(c, '#05070f', 0.18 * night)


def hallway(c, st, z=1.0, door_open=0.0, pudding=0.0, dark=0.0, breathe=0.0, door_glow=0.0, inside=None):
    """one-point-perspective school hallway; the dark door sits at the vanishing point."""
    vx, vy = 960, 470
    c.save()
    cam(c, vx, vy + 40, z)
    wall = mix('#f2e2b6', '#2a2440', dark)
    wall_d = mix('#d9c48f', '#1b1730', dark)
    flo = mix(mix('#b8b1a3', '#c8955a', pudding), '#1d1a2c', dark)
    ceil = mix('#e9eef5', '#2a2a48', dark)
    fill(c, wall)
    # ceiling
    p = skia.Path()
    p.moveTo(-200, -100); p.lineTo(2120, -100); p.lineTo(1080, 360); p.lineTo(840, 360); p.close()
    c.drawPath(p, P(ceil))
    # floor
    p = skia.Path()
    p.moveTo(-200, 1180); p.lineTo(2120, 1180); p.lineTo(1080, 580); p.lineTo(840, 580); p.close()
    c.drawPath(p, P(flo))
    if pudding > 0:
        for k in range(7):
            yy = 600 + k * 85 + 18 * math.sin(st * 2.2 + k)
            ww = 140 + k * 150
            c.drawOval(skia.Rect(960 - ww, yy - 10 - k * 3, 960 + ww, yy + 10 + k * 3), P('#f1c48a', 0.35 * pudding))
    # side walls
    for sgn in (-1, 1):
        p = skia.Path()
        x_far = 960 + sgn * 120
        x_near = 960 + sgn * 1160
        p.moveTo(x_near, -100); p.lineTo(x_far, 360); p.lineTo(x_far, 580); p.lineTo(x_near, 1180); p.close()
        c.drawPath(p, P(wall_d))
        # lockers
        for k in range(9):
            f0 = k / 9
            f1 = (k + 0.8) / 9
            xa = lerp(x_near, x_far, f0 ** 0.55)
            xb = lerp(x_near, x_far, f1 ** 0.55)
            ta = lerp(140, 380, f0 ** 0.55)
            ba = lerp(980, 570, f0 ** 0.55)
            tb = lerp(140, 380, f1 ** 0.55)
            bb = lerp(980, 570, f1 ** 0.55)
            q = skia.Path()
            q.moveTo(xa, ta); q.lineTo(xb, tb); q.lineTo(xb, bb); q.lineTo(xa, ba); q.close()
            c.drawPath(q, P(mix('#4f86c6', '#28224a', dark)))
            c.drawPath(q, P('#000000', 0.25, stroke=3))
        # ceiling lights
        for k in range(4):
            f = (k + 0.4) / 4
            xx = lerp(960 + sgn * 500, 960 + sgn * 30, f ** 0.6)
            yy = lerp(30, 340, f ** 0.6)
            c.drawOval(skia.Rect(xx - 60 * (1 - f) - 8, yy - 8, xx + 60 * (1 - f) + 8, yy + 8), P('#ffffff', 0.8 * (1 - dark)))
    # the door at the end
    dw, dh = 110, 200
    bz = 1.0 + 0.04 * math.sin(st * 2.4) * breathe
    c.save()
    c.translate(960, 580)
    c.scale(bz, bz)
    if door_glow > 0:
        rrect(c, -dw / 2 - 30, -dh - 30, dw / 2 + 30, 10, 20, P(PURPLE, 0.5 * door_glow, blur=26))
    rrect(c, -dw / 2 - 10, -dh - 10, dw / 2 + 10, 0, 6, P('#1a1428'))
    if inside:
        c.save()
        c.clipRect(skia.Rect(-dw / 2, -dh, dw / 2, 0))
        inside(c, -dw / 2, -dh, dw / 2, 0)
        c.restore()
    else:
        rrect(c, -dw / 2, -dh, dw / 2, 0, 4, P('#06040c'))
    # door panel swinging open (hinge on the left)
    if door_open < 1.0:
        ow = dw * (1 - door_open * 0.92)
        rrect(c, -dw / 2, -dh, -dw / 2 + ow, 0, 4, P(shader=lin(-dw / 2, 0, dw / 2, 0, ['#2a1d40', '#120c1e'])))
        c.drawCircle(-dw / 2 + ow - 16, -dh / 2, 6, P('#8a7aa8'))
    c.restore()
    c.restore()


def red_journal(c, x, y, s=1.0, rot=0.0, open_k=0.0, pages=(), write_k=1.0, a=1.0, title='DREAMS'):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    if open_k <= 0:
        rrect(c, -150, -200, 150, 200, 14, P('#000000', 0.35 * a, blur=12))
        rrect(c, -150, -200, 150, 200, 14, P(JOURNAL, a))
        rrect(c, -150, -200, -120, 200, 8, P('#a8302a', a))
        text(c, title, 10, -60, 50, 'anton', '#ffe9d0', a)
        c.drawLine(-50, -30, 70, -30, P('#ffe9d0', a, stroke=4))
    else:
        rrect(c, -330, -220, 330, 220, 18, P(JOURNAL, a))
        for sx in (-1, 1):
            rrect(c, -310 if sx < 0 else 6, -205, -6 if sx < 0 else 310, 205, 10, P('#fbf6ea', a))
            for k in range(8):
                yy = -150 + k * 44
                c.drawLine(-290 if sx < 0 else 26, yy, -26 if sx < 0 else 290, yy, P('#9fb6d8', 0.5 * a, stroke=2))
        n = len(pages)
        for i, (ln, col_) in enumerate(pages):
            kk = clamp(write_k * n - i)
            if kk <= 0:
                continue
            left = i < 4
            x0 = -280 if left else 36
            yy = -160 + (i % 4) * 88 + 70
            c.save()
            c.clipRect(skia.Rect(x0 - 6, yy - 60, x0 - 6 + 270 * kk, yy + 20))
            text(c, ln, x0, yy, fit(ln, 54, 250, 'bold'), 'bold', col_, a, align='left')
            c.restore()
    c.restore()


def watch(c, x, y, s=1.0, digits='8:14', glitch=0.0, st=0.0, a=1.0):
    """wrist + digital watch, face centred at (x, y)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -700, -95, 160, 95, 90, P(GRAY, a))                        # forearm
    rrect(c, -110, -170, 110, 170, 30, P('#20242e', a))                  # strap
    rrect(c, -150, -120, 150, 120, 34, P('#2d3240', a))
    rrect(c, -122, -92, 122, 92, 18, P('#bcd3a0', a))
    s_ = digits
    if glitch > 0:
        rnd = random.Random(int(st * 9))
        s_ = ''.join(rnd.choice('0123456789') if ch.isdigit() and rnd.random() < glitch else ch for ch in digits)
    text(c, s_, 0, 40, fit(s_, 120, 220, 'anton'), 'anton', '#1f2a18', a)
    c.restore()


def alarm_clock(c, x, y, s=1.0, digits='3:00', ring=0.0, st=0.0, a=1.0):
    dx, dy = shake(st, 10 * ring, seed=4)
    c.save()
    c.translate(x + dx, y + dy)
    c.scale(s, s)
    if ring > 0:
        for k in range(3):
            r = 200 + ((st * 2 + k / 3) % 1.0) * 140
            c.drawArc(skia.Rect(-r, -r, r, r), -50, 100, False, P(RED, 0.5 * ring * a, stroke=8))
            c.drawArc(skia.Rect(-r, -r, r, r), 130, 100, False, P(RED, 0.5 * ring * a, stroke=8))
    rrect(c, -220, -110, 220, 110, 30, P('#1b1e28', a))
    rrect(c, -190, -80, 190, 80, 14, P('#06070b', a))
    text(c, digits, 0, 50, 140, 'anton', '#ff4f45', a)
    rrect(c, -180, 110, -120, 140, 8, P('#1b1e28', a))
    rrect(c, 120, 110, 180, 140, 8, P('#1b1e28', a))
    c.restore()


def eyes_pair(c, x, y, s, look, a=1.0, glow=0.0):
    """two big open eyes; look in -1..1 moves the pupils left/right."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if glow > 0:
        c.drawCircle(0, 0, 420, P(shader=rad(0, 0, 420, [(TEAL, 0.4 * glow), (TEAL, 0)])))
    for sx in (-1, 1):
        ex = sx * 190
        c.drawOval(skia.Rect(ex - 150, -95, ex + 150, 95), P('#ffffff', a))
        c.save()
        cp = skia.Path()
        cp.addOval(skia.Rect(ex - 150, -95, ex + 150, 95))
        c.clipPath(cp, doAntiAlias=True)
        px = ex + look * 82
        c.drawCircle(px, 0, 70, P(shader=rad(px, 0, 70, ['#3fa9c9', '#1d5f7a'])))
        c.drawCircle(px, 0, 34, P('#0a0d14', a))
        c.drawCircle(px - 20, -22, 13, P('#ffffff', 0.9 * a))
        c.restore()
        c.drawOval(skia.Rect(ex - 150, -95, ex + 150, 95), P('#14254f', a, stroke=10))
    c.restore()


def lrlr(t, t0, per=0.42, n=2):
    """eye position for n left-right swings starting at t0 (returns -1..1, 0 at rest)."""
    u = (t - t0) / per
    if u < 0 or u > n * 2:
        return 0.0
    return -math.sin(u * math.pi)


def eog_trace(c, x0, y0, x1, y1, k, swings=2, a=1.0, col=TEAL, label=True):
    """eye-movement recording: flat, then LRLR square-ish swings, drawn up to fraction k."""
    rrect(c, x0, y0, x1, y1, 16, P('#070b14', 0.92 * a))
    my = (y0 + y1) / 2
    amp = (y1 - y0) * 0.32
    p = skia.Path()
    n = 120
    for i in range(n + 1):
        f = i / n
        if f > k:
            break
        xx = lerp(x0 + 20, x1 - 20, f)
        u = (f - 0.3) / 0.5
        v = 0.0
        if 0 <= u <= 1:
            v = math.sin(u * math.pi * 2 * swings)
            v = math.copysign(abs(v) ** 0.4, v)
        yy = my - v * amp + 3 * noise1(f * 40, 3)
        if i == 0:
            p.moveTo(xx, yy)
        else:
            p.lineTo(xx, yy)
    c.drawPath(p, P(col, a, stroke=6))
    if label:
        text(c, 'EYE MOVEMENTS', x0 + 24, y0 + 40, 28, 'black', '#9aa6bd', a, align='left')


def hypnogram(c, x0, y0, x1, y1, k, a=1.0, cycles=5):
    """sleep stages over the night: each ~90 min cycle dips to deep sleep then rises into REM (pink, longer later)."""
    rrect(c, x0 - 30, y0 - 80, x1 + 30, y1 + 90, 24, P('#0b1020', 0.85 * a))
    for i, lab in enumerate(('AWAKE', 'REM', 'LIGHT', 'DEEP')):
        yy = lerp(y0, y1, i / 3)
        c.drawLine(x0 + 150, yy, x1, yy, P('#ffffff', 0.08 * a, stroke=2))
        text(c, lab, x0 + 130, yy + 12, 30, 'black', PINK if lab == 'REM' else '#9aa6bd', a, align='right')
    xs = x0 + 160
    span = (x1 - xs)
    seg = span / cycles
    pts = []
    rem_blocks = []
    for ci in range(cycles):
        cx0 = xs + ci * seg
        remw = seg * (0.08 + 0.09 * ci)
        deep = 1.0 if ci < 2 else (0.67 if ci < 4 else 0.67)
        pts += [(cx0, 0.33 if ci else 0.0), (cx0 + seg * 0.15, 0.67), (cx0 + seg * 0.3, deep),
                (cx0 + seg * 0.55, deep), (cx0 + seg * 0.7, 0.67), (cx0 + seg - remw, 0.33)]
        rem_blocks.append((cx0 + seg - remw, cx0 + seg))
        pts.append((cx0 + seg - remw, 0.33))
    pts.append((x1, 0.0))
    xmax = lerp(xs, x1, k)
    p = skia.Path()
    started = False
    for (px, lv) in pts:
        if px > xmax:
            break
        yy = lerp(y0, y1, lv)
        if not started:
            p.moveTo(px, yy)
            started = True
        else:
            p.lineTo(px, yy)
    for (r0, r1) in rem_blocks:
        if r0 < xmax:
            rr = min(r1, xmax)
            rrect(c, r0, lerp(y0, y1, 1 / 3) - 16, rr, lerp(y0, y1, 1 / 3) + 16, 8, P(PINK, 0.9 * a))
    c.drawPath(p, P('#cfe0ff', a, stroke=6))
    for ci in range(cycles):
        cx0 = xs + ci * seg
        if cx0 + seg * 0.5 < xmax:
            text(c, '~90 MIN' if ci == 0 else '', cx0 + seg / 2, y1 + 60, 32, 'black', YEL, a)
    if xmax > xs:
        c.drawLine(xs, y1 + 22, min(xs + seg, xmax), y1 + 22, P(YEL, a, stroke=4))


def dream_flyer(c, x, y, h, st, a=1.0):
    person(c, x, y, h, pose=dict(larm=-150, larm2=-160, rarm=150, rarm2=165, lleg=-8 + 6 * math.sin(st * 3), lleg2=-12,
                                 rleg=10 - 6 * math.sin(st * 3), rleg2=-6), alpha=a)


def wind_lines(c, st, a=1.0, n=18, seed=3):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(100, 1820)
        sp = rnd.uniform(900, 1500)
        y = (rnd.uniform(0, 1400) + st * sp) % 1400 - 200
        L = rnd.uniform(60, 160)
        c.drawLine(x, y, x, y + L, P('#ffffff', 0.35 * a, stroke=4))


def dream_clouds(c, st, speed=60, a=1.0, seed=2, down=True):
    rnd = random.Random(seed)
    for i in range(9):
        x = rnd.uniform(-100, 1900)
        s = rnd.uniform(0.8, 2.0)
        y = (rnd.uniform(0, 1300) + (st * speed * s if down else -st * speed * s)) % 1400 - 200
        cloud(c, x, y, s, a * 0.5, color=rnd.choice(['#f6c9ff', '#ffd9f1', '#d8c9ff']))


def body_map(c, x, y, h, st, k_off=1.0, eyes=1.0, lungs=1.0, a=1.0):
    """standing silhouette: limbs fade gray (muscles off), eyes and lungs glow."""
    person(c, x, y, h, body='#5a6273', alpha=a * lerp(1.0, 0.55, k_off))
    hy = y - h * (226 / 300) - h * (34 / 300) + h * 6 / 300
    if eyes > 0:
        for sx in (-1, 1):
            glow_dot(c, x + sx * h * 0.035, hy - 2, h * 0.03, TEAL, eyes * a, flare=False)
    if lungs > 0:
        pulse = 1 + 0.12 * math.sin(st * 3)
        for sx in (-1, 1):
            c.drawOval(skia.Rect(x + sx * h * 0.07 - h * 0.05 * pulse, y - h * 0.68, x + sx * h * 0.07 + h * 0.05 * pulse,
                                 y - h * 0.5), P(PINK, 0.8 * lungs * a))


def beach(c, st):
    vgrad(c, ['#7fd3ff', '#cfefff'], x1=W, y1=640)
    c.drawCircle(1500, 230, 90, P('#fff3b0'))
    c.drawRect(skia.Rect(0, 560, W, 700), P('#2a9fd6'))
    for k in range(6):
        yy = 590 + k * 22
        xo = (st * 40 + k * 90) % 300
        for xx in range(-300, 2200, 300):
            c.drawLine(xx + xo, yy, xx + xo + 120, yy, P('#ffffff', 0.4, stroke=4))
    p = skia.Path()
    p.moveTo(0, 700); p.cubicTo(600, 660, 1300, 720, 1920, 680); p.lineTo(1920, 1080); p.lineTo(0, 1080); p.close()
    c.drawPath(p, P('#f2d59a'))
    # palm
    c.drawLine(300, 900, 360, 480, P('#8a5a32', stroke=26))
    for ang in (-160, -120, -60, -20, -90):
        r = math.radians(ang)
        c.drawLine(360, 480, 360 + 190 * math.cos(r), 480 + 110 * math.sin(r) + 40, P('#2f9a4a', stroke=22))


def mountain(c, st):
    vgrad(c, ['#9ab8e0', '#e6eef8'], x1=W, y1=H)
    for (cx, by, hh, ww, col_) in ((520, 860, 620, 700, '#7d8fb0'), (1300, 860, 720, 820, '#6a7ca0'), (960, 900, 420, 900, '#8ea0c0')):
        p = skia.Path()
        p.moveTo(cx - ww / 2, by); p.lineTo(cx, by - hh); p.lineTo(cx + ww / 2, by); p.close()
        c.drawPath(p, P(col_))
        q = skia.Path()
        q.moveTo(cx - ww * 0.12, by - hh * 0.78); q.lineTo(cx, by - hh); q.lineTo(cx + ww * 0.12, by - hh * 0.78)
        q.lineTo(cx + ww * 0.04, by - hh * 0.72); q.lineTo(cx - ww * 0.04, by - hh * 0.8); q.close()
        c.drawPath(q, P('#ffffff'))
    c.drawRect(skia.Rect(0, 860, W, H), P('#f4f7fc'))
    particles(c, st, 70, 5, (0, -50, W, H), '#ffffff', 0.8, 2, 5, vx=30, vy=70)


def city(c, st):
    vgrad(c, ['#ff9d5c', '#ffd9a0'], x1=W, y1=860)
    rnd = random.Random(3)
    x = 0
    while x < W:
        w = rnd.uniform(90, 180)
        h = rnd.uniform(220, 620)
        c.drawRect(skia.Rect(x, 860 - h, x + w - 10, 860), P('#4a3a6a'))
        for yy in range(int(880 - h), 840, 46):
            for xx in range(int(x + 16), int(x + w - 30), 38):
                if rnd.random() < 0.5:
                    c.drawRect(skia.Rect(xx, yy, xx + 18, yy + 22), P(WARM, 0.85))
        x += w
    c.drawRect(skia.Rect(0, 860, W, H), P('#2a2440'))


def space_view(c, st):
    fill(c, '#03040b')
    draw_img(c, cached('stars2', lambda cc: draw_img(cc, starfield(seed=12, n=420), 0, 0)), 0, 0)
    draw_earth(c, 960, 1300, 760, t=st)


def hoop(c, x, y, s=1.0, a=1.0, glow=0.0):
    """backboard + rim; (x, y) = rim centre."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if glow > 0:
        c.drawCircle(0, -60, 260, P(shader=rad(0, -60, 260, [(LILAC, 0.5 * glow), (LILAC, 0)])))
    rrect(c, -150, -230, 150, -20, 10, P('#ffffff', a))
    rrect(c, -150, -230, 150, -20, 10, P('#c84a3a', a, stroke=6))
    c.drawRect(skia.Rect(-50, -140, 50, -60), P('#c84a3a', a, stroke=5))
    c.drawLine(0, -20, 0, 0, P('#888888', a, stroke=8))
    c.drawOval(skia.Rect(-80, -8, 80, 12), P('#e0582a', a, stroke=8))
    for k in range(7):
        xx = -74 + k * 24.6
        c.drawLine(xx, 4, xx * 0.6, 90, P('#ffffff', 0.8 * a, stroke=3))
    for k in range(3):
        yy = 30 + k * 28
        c.drawLine(-70 + k * 8, yy, 70 - k * 8, yy, P('#ffffff', 0.6 * a, stroke=2))
    c.drawLine(0, -230, 0, -900, P('#555b6a', a, stroke=22))
    c.restore()


def ball(c, x, y, r, a=1.0, rot=0.0):
    c.drawCircle(x, y, r, P(shader=rad(x - r * 0.3, y - r * 0.35, r * 1.4, ['#ffad5c', '#e0661f', '#a8420f']), a=a))
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.drawLine(-r, 0, r, 0, P('#4a1f08', a, stroke=3))
    c.drawArc(skia.Rect(-r * 0.6, -r, r * 0.6, r), 0, 360, False, P('#4a1f08', a, stroke=3))
    c.restore()


def ball_arc(c, x0, y0, x1, y1, h, u, r=36, miss=False):
    if u <= 0:
        return
    u = clamp(u)
    xx = lerp(x0, x1 + (50 if miss else 0), u)
    yy = lerp(y0, y1, u) - h * 4 * u * (1 - u)
    ball(c, xx, yy, r, rot=u * 600)


def gym_bg(c, st, dream=0.0):
    if dream > 0:
        dream_bg(c, st, k=dream)
    else:
        vgrad(c, ['#d9c7a0', '#b89a6a'], x1=W, y1=640)
        c.drawRect(skia.Rect(0, 640, W, H), P('#8a6a40'))
        for k in range(6):
            c.drawRect(skia.Rect(0, 120 + k * 90, W, 126 + k * 90), P('#a08055', 0.5))
    p = skia.Path()
    p.moveTo(-100, 1080); p.lineTo(2020, 1080); p.lineTo(1500, 640); p.lineTo(420, 640); p.close()
    c.drawPath(p, P(mix('#d79a55', '#4a2f7a', dream)))
    c.drawLine(560, 760, 1360, 760, P('#ffffff', 0.7, stroke=6))
    for k in range(10):
        c.drawLine(420 + k * 120, 640, -100 + k * 240, 1080, P('#000000', 0.06, stroke=3))


def coin_cup(c, st, x, y, s=1.0, tosses=3, per=1.1, hits=(False, True, True)):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    # cup
    p = skia.Path()
    p.moveTo(520, -140); p.lineTo(680, -140); p.lineTo(655, 40); p.lineTo(545, 40); p.close()
    c.drawPath(p, P('#e9ecf5'))
    c.drawOval(skia.Rect(520, -152, 680, -128), P('#c9cfdc'))
    person(c, -40, 120, 330, pose=dict(rarm=-70 - 40 * math.sin(min(1, (st % per) / 0.3) * math.pi), rarm2=-60))
    for i in range(tosses):
        u = (st - i * per) / (per * 0.75)
        if 0 < u < 1:
            hit = hits[i % len(hits)]
            xx = lerp(30, 600 if hit else 720, u)
            yy = lerp(-150, -140, u) - 360 * 4 * u * (1 - u)
            c.drawCircle(xx, yy, 18, P('#ffd75a'))
            c.drawCircle(xx, yy, 18, P('#b08a20', stroke=3))
        if u >= 1 and u < 1.6:
            (checkmark if hits[i % len(hits)] else xmark)(c, 600, -260, 40)
    c.restore()


def lab_room(c, st, z=1.0, fx=960, fy=560, night=1.0, monitor_fn=None, sleeper_sit=0.0, cam_blink=True):
    c.save()
    cam(c, fx, fy, z)
    vgrad(c, [mix('#dfe6ee', '#111a2c', night), mix('#c5ced9', '#0b1220', night)])
    c.drawRect(skia.Rect(0, 820, W, H), P(mix('#8f97a3', '#1c2230', night)))
    # monitor rack on the right
    rrect(c, 1320, 330, 1820, 660, 18, P('#1b1f2a'))
    rrect(c, 1340, 350, 1800, 640, 10, P('#05070d'))
    if monitor_fn:
        monitor_fn(c, 1340, 350, 1800, 640)
    rrect(c, 1540, 660, 1600, 820, 6, P('#2a2f3c'))
    # camera in the corner (left, under the HUD)
    rrect(c, 120, 170, 250, 240, 12, P('#2a2f3c'))
    c.drawCircle(250, 205, 26, P('#0b0e15'))
    if cam_blink and int(st * 1.5) % 2 == 0:
        glow_dot(c, 140, 186, 8, '#ff3b3b', 1.0, flare=False)
    # bed + sleeper with wires
    bed(c, 760, 860, 760, 1.1, wires=True, st=st, sit=sleeper_sit)
    if sleeper_sit <= 0:
        hx, hy = 760 - 1.1 * 380 + 1.1 * 95, 860 - 1.1 * 195
        for k in range(5):
            p = skia.Path()
            p.moveTo(hx - 30 + k * 10, hy - 30)
            p.cubicTo(hx + 40 + k * 30, hy - 240 - k * 10, 1200, 300, 1340, 420 + k * 30)
            c.drawPath(p, P(['#ffd27a', '#ff79c6', '#7fd0ff', '#2bd67b', '#ffffff'][k], 0.8, stroke=4))
    fill(c, '#05070f', 0.15 * night)
    c.restore()


def brain(c, x, y, s, st, glow=0.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-300, 40)
    p.cubicTo(-330, -170, -150, -260, 20, -250)
    p.cubicTo(220, -250, 330, -130, 320, 10)
    p.cubicTo(320, 120, 230, 170, 120, 160)
    p.cubicTo(60, 220, -40, 200, -80, 150)
    p.cubicTo(-200, 170, -290, 130, -300, 40)
    p.close()
    c.drawPath(p, P('#e8a8b8', a))
    c.save()
    c.clipPath(p, doAntiAlias=True)
    if glow > 0:
        pulse = 0.8 + 0.2 * math.sin(st * 5)
        c.drawCircle(-220, -60, 230, P(shader=rad(-220, -60, 230, [(YEL, 0.95 * glow * pulse), (YEL, 0)])))
    rnd = random.Random(7)
    for k in range(14):
        q = skia.Path()
        x0 = rnd.uniform(-260, 260)
        y0 = rnd.uniform(-200, 120)
        q.moveTo(x0, y0)
        q.cubicTo(x0 + rnd.uniform(-60, 60), y0 + rnd.uniform(-60, 60), x0 + rnd.uniform(-60, 60),
                  y0 + rnd.uniform(-60, 60), x0 + rnd.uniform(-90, 90), y0 + rnd.uniform(-50, 50))
        c.drawPath(q, P('#b0647a', 0.8 * a, stroke=7))
    c.restore()
    c.drawPath(p, P('#8a4a5c', a, stroke=8))
    rrect(c, 40, 150, 110, 300, 30, P('#d48ea0', a))     # brain stem
    c.restore()


def phone_msgs(msgs, who='KIT', st=0.0, t0s=None, size=32):
    def scr(cc):
        vgrad(cc, ['#141824', '#0d1019'], x0=-136, y0=-286, x1=136, y1=286)
        cc.drawCircle(-90, -230, 26, P(KIT))
        text(cc, who, -54, -218, 34, 'black', '#ffffff', align='left')
        cc.drawLine(-136, -190, 136, -190, P('#2a3040', stroke=2))
        yy = -160
        for i, (m, me) in enumerate(msgs):
            if t0s is None or st >= t0s[i]:
                k = clamp((st - (t0s[i] if t0s else 0)) / 0.2)
                yy += msg_bubble(cc, m, 120 if me else -120, yy, 240, size, me=me, a=k) + 16
    return scr


def doodle_icons(c, x, y, n, lit, cols=20, sp=56, col_on=YEL, col_off='#3a4566', k=1.0, s=2.2):
    for i in range(n):
        r_, c_ = divmod(i, cols)
        kk = clamp(k * n - i)
        if kk <= 0:
            continue
        person_icon(c, x + c_ * sp, y + r_ * sp * 1.3, s, col_on if i < lit else col_off, kk)


# ======================= OPEN =======================
def title_card(c, st):
    dream_bg(c, st)
    dream_clouds(c, st, speed=30, a=0.8)
    fill(c, '#120a2a', 0.35)
    a1 = eout(st / 0.5)
    text(c, 'YOU LIVE EVERY LEVEL OF', 960, 420 + (1 - a1) * 30, 68, 'black', '#ffffff', a1, shadow=0.4)
    line2 = 'A LUCID DREAMER'
    size = fit(line2, 178, 1760)
    sc = lerp(1.25, 1.0, eout((st - 0.25) / 0.45))
    a2 = clamp((st - 0.25) / 0.25)
    c.save()
    c.translate(960, 610)
    c.scale(sc, sc)
    text(c, line2, 0, 0, size, 'anton', LILAC, a2, shadow=0.5, stroke=6, stroke_col=INK)
    c.restore()
    for i in range(10):
        on = st > 0.9 + i * 0.16
        x0 = 960 - 5 * 74 + i * 74
        rrect(c, x0, 690, x0 + 62, 708, 4, P(YEL if on else '#ffffff', 1.0 if on else 0.2))
    text(c, 'LEVEL 1', 960 - 5 * 74, 750, 28, 'bold', '#cfc0ee', clamp(st - 0.8), align='left')
    text(c, 'LEVEL 10', 960 + 5 * 74 - 12, 750, 28, 'bold', '#cfc0ee', clamp(st - 0.8), align='right')


def scene_open(C):
    def A(c, t, st):   # asleep in the lab; a question from above
        lab_room(c, st, z=lerp(1.0, 1.25, eio(clamp(st / 4.5))), fx=520, fy=640)
        for k in range(3):
            r = 60 + ((st * 1.2 + k / 3) % 1.0) * 220
            c.drawArc(skia.Rect(660 - r, 150 - r, 660 + r, 150 + r), 40, 100, False, P(LILAC, 0.5 * (1 - (r - 60) / 220), stroke=6))
        if t > C.L(1) - 0.1:
            k = popk(t, C.L(1) - 0.1)
            scaled(c, 960, 330, k, lambda: speech(c, '8 - 6 = ?', 0, 0, 96, tail=(-1, 1)))

    def B(c, t, st):   # body off, mouth off, eyes on
        vgrad(c, ['#0b1030', '#1c1446'])
        body_map(c, 960, 860, 640, st, k_off=clamp(st / 0.8), eyes=clamp((t - C.L(3)) / 0.4), lungs=0.0)
        k1 = popk(st, 0.3)
        scaled(c, 520, 560, k1, lambda: label_box(c, 'BODY: OFF', 0, 0, 64, '#ffffff', RED))
        k2 = popk(t, tline(C, 2, 0.5))
        scaled(c, 1400, 380, k2, lambda: label_box(c, 'MOUTH: OFF', 0, 0, 64, '#ffffff', RED))
        k3 = popk(t, C.L(3) + 0.3)
        scaled(c, 1400, 260, k3, lambda: label_box(c, 'EYES: ON', 0, 0, 72, INK, TEAL))
        if k3 > 0:
            arrow(c, 1240, 270, 1020, 300, TEAL, k3)

    def Cc(c, t, st):  # left right left right... 2
        dream_bg(c, st)
        look = lrlr(t, C.L(4) + 0.15, per=0.45)
        eyes_pair(c, 960, 360, 1.05, look, glow=0.6)
        eog_trace(c, 360, 600, 1560, 840, clamp((t - C.L(4)) / 2.4))
        for i, lab in enumerate(('L', 'R', 'L', 'R')):
            if t > C.L(4) + 0.15 + i * 0.45:
                text(c, lab, 760 + i * 130, 700, 64, 'anton', YEL)
        if t > C.L(5):
            slam(c, '= 2', 1360, 280, t - C.L(5), 170, YEL)
            checkmark(c, 1560, 220, 50, a=clamp((t - C.L(5) - 0.2) / 0.2))

    def D(c, t, st):   # 20 years ago
        bunk_room(c, st, top_sit=0.0)
        zzz(c, 600, 360, st)
        k = popk(st, 0.2)
        scaled(c, 960, 160, k, lambda: label_box(c, '20 YEARS EARLIER', 0, 0, 64, INK, YEL))

    def E(c, t, st):
        title_card(c, st)

    shots = [(0, A), (C.cut(2), B), (C.cut(4), Cc), (C.cut(6), D), (C.cut(7), E)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 1: THE ACCIDENT =======================
def scene_first(C):
    def A(c, t, st):   # pudding hallway, kid walks toward the door
        hallway(c, st, z=lerp(1.0, 1.1, st / 5), pudding=clamp((st - 1.0) / 1.5))
        wob = 10 * math.sin(st * 4)
        person(c, 960 + wob, 1000, 360, kid=True, back=True, pose=pose_walk(st, 1.2), shadow=True)
        if st > 3.0:
            text(c, 'PUDDING?', 1420, 860, 60, 'anton', WARM, clamp((st - 3) / 0.3), stroke=4, stroke_col=INK)

    def B(c, t, st):   # the dark door; wait... I'm dreaming
        z = lerp(1.15, 2.2, eio(clamp(st / 4.0)))
        hallway(c, st, z=z, pudding=1.0, door_glow=0.6 + 0.4 * math.sin(st * 3))
        if t > C.L(3):
            person(c, 760, 1060, 420, kid=True, pose=dict(larm=-30, larm2=-120, rarm=30, rarm2=120), shadow=False)
            if t < C.L(4):
                k = popk(t, C.L(3) + 0.2)
                scaled(c, 560, 420, k, lambda: big_num(c, '?', 0, 0, 200, color=YEL))
        if t > C.L(4):
            flash(c, t - C.L(4), 0.3, LILAC)
            slam(c, "I'M DREAMING!", 1200, 420, t - C.L(4) - 0.1, 120, LILAC, rot=-4)

    def Cc(c, t, st):  # the hallway melts, wake up in the bunk
        if st < 1.2:
            hallway(c, st, z=2.0, pudding=1.0)
            m = eio(st / 1.2)
            for k in range(14):
                x = k * 140 + 40
                L = m * (300 + 400 * noise1(k * 1.7, 2))
                rrect(c, x, -40, x + 120, L, 60, P('#2a1a4a', 0.95))
            fill(c, '#ffffff', ss(0.9, 1.2, st))
        else:
            u = st - 1.2
            bunk_room(c, st, top_sit=clamp(u / 0.6))
            flash(c, u, 0.4)
            if t > C.L(6):
                zzz(c, 560, 640, st, a=clamp((t - C.L(6)) / 0.3))
                k = popk(t, C.L(6) + 0.2)
                scaled(c, 280, 690, k, lambda: label_box(c, 'KIT', 0, 0, 56, INK, KIT))
                if k > 0:
                    arrow(c, 340, 690, 440, 700, KIT, k, w=8, head=26)

    def D(c, t, st):   # breakfast: do you know when you're dreaming? obviously not
        vgrad(c, ['#ffe6b0', '#ffd08a'])
        c.drawRect(skia.Rect(0, 760, W, H), P('#b9895a'))
        rrect(c, 360, 700, 1560, 760, 10, P('#8a5a32'))
        for (x, col_, flip) in ((640, None, False), (1280, KIT, True)):
            person(c, x, 880, 300, kid=True, body=col_, flip=flip)
        for xx in (760, 1160):
            c.drawOval(skia.Rect(xx - 70, 680, xx + 70, 712), P('#ffffff'))
        k1 = popk(st, 0.25)
        scaled(c, 560, 330, k1, lambda: speech(c, ['DO YOU KNOW WHEN', "YOU'RE DREAMING?"], 0, 0, 52, tail=(1, 1)))
        k2 = popk(t, tline(C, 7, 0.75))
        scaled(c, 1380, 380, k2, lambda: speech(c, 'OBVIOUSLY NOT.', 0, 0, 60, tail=(-1, 1), bg=KIT, fg=INK))

    def E(c, t, st):   # about half of adults
        vgrad(c, ['#0b1030', '#1c1446'])
        text(c, '100 ADULTS', 960, 200, 64, 'anton', '#ffffff', eout(st / 0.4))
        doodle_icons(c, 445, 300, 100, 55, cols=20, sp=54, col_on=LILAC, k=clamp(st / 1.2), s=2.0)
        if st > 1.6:
            k = popk(st, 1.6)
            scaled(c, 960, 830, k, lambda: label_box(c, 'ABOUT HALF: AT LEAST 1 LUCID DREAM', 0, 0, 52, INK, LILAC))

    def F(c, t, st):   # decide to do it on purpose: the red notebook
        vgrad(c, ['#1a1d3d', '#272a52'])
        c.drawCircle(960, 300, 600, P(shader=rad(960, 300, 600, [(WARM, 0.35), (WARM, 0)])))
        rrect(c, 300, 700, 1620, 760, 10, P('#6b4a32'))
        person(c, 600, 900, 330, kid=True, pose=dict(rarm=-40, rarm2=-60), flip=False)
        k = popk(st, 0.4)
        scaled(c, 1120, 520, k, lambda: red_journal(c, 0, 0, 0.9, rot=-6))
        if t > tline(C, 9, 0.55):
            slam(c, 'ON PURPOSE.', 1120, 860, t - tline(C, 9, 0.55), 80, YEL)

    shots = [(0, A), (C.cut(2), B), (C.cut(5), Cc), (C.cut(7), D), (C.cut(8), E), (C.cut(9), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 2: THE DREAM JOURNAL =======================
def scene_journal(C):
    def A(c, t, st):   # notebook next to the pillow, pen on a string
        bunk_room(c, st)
        c.save()
        cam(c, 760, 520, lerp(1.0, 1.35, eio(clamp(st / 4))))
        red_journal(c, 760, 360, 0.42, rot=8)
        p = skia.Path()
        p.moveTo(820, 300)
        p.cubicTo(880, 240, 900, 330, 860, 360)
        c.drawPath(p, P('#ffffff', 0.9, stroke=3))
        c.drawLine(860, 360, 900, 420, P(BLUE, stroke=10))
        c.restore()
        if st > 1.6:
            k = popk(st, 1.6)
            scaled(c, 1320, 230, k, lambda: label_box(c, 'STEP 1: WRITE IT DOWN', 0, 0, 50, INK, YEL))

    def B(c, t, st):   # night one: a dog. maybe.
        vgrad(c, ['#2a2440', '#1a1530'])
        red_journal(c, 960, 520, 1.25, open_k=1.0, pages=[('NIGHT 1:', NAVY), ('a dog.', NAVY), ('maybe?', RED)],
                    write_k=clamp(st / 2.2))

    def Cc(c, t, st):  # sleep cycles: the hypnogram
        vgrad(c, ['#0b1030', '#1c1446'])
        k = clamp((t - C.L(4) + 0.4) / 3.6) if t > C.L(4) - 0.4 else 0.04
        hypnogram(c, 200, 330, 1720, 700, k)
        if t > C.L(4):
            kk = popk(t, tline(C, 4, 0.55))
            scaled(c, 1450, 840, kk, lambda: label_box(c, '4 TO 6 CYCLES A NIGHT', 0, 0, 44, '#ffffff', NAVY))
        if t > C.L(5):
            kk = popk(t, C.L(5) + 0.3)
            scaled(c, 520, 200, kk, lambda: label_box(c, 'REM = VIVID DREAMS', 0, 0, 52, INK, PINK))
        if t > C.L(6):
            arrow(c, 1100, 230, 1650, 230, PINK, clamp((t - C.L(6)) / 0.5))
            text(c, 'LONGER TOWARD MORNING', 1380, 210, 36, 'black', PINK, clamp((t - C.L(6)) / 0.5))
        if t > C.L(7):
            alarm_clock(c, 1720, 520, 0.5, '7:00', ring=1.0, st=st)

    def D(c, t, st):   # week three: the same dream keeps coming back
        vgrad(c, ['#2a2440', '#1a1530'])
        pages = [('NIGHT 9: HALLWAY', NAVY), ('NIGHT 12: HALLWAY', NAVY), ('NIGHT 15: HALLWAY', NAVY),
                 ('NIGHT 17: DOOR', NAVY), ('NIGHT 19: HALLWAY', NAVY), ('NIGHT 20: HALLWAY', NAVY),
                 ('NIGHT 21: DOOR!!', RED)]
        red_journal(c, 960, 520, 1.25, open_k=1.0, pages=pages, write_k=clamp(st / 2.6))
        if st > 2.6:
            c.drawOval(skia.Rect(1000, 600, 1340, 690), P(RED, clamp((st - 2.6) / 0.3), stroke=8))

    def E(c, t, st):   # the hallway, the door, you run
        hallway(c, st, z=1.15, dark=0.55, door_glow=0.8)
        x = 960 + 0
        yy = lerp(760, 1060, eout(clamp(st / 2.5)))
        hh = lerp(180, 520, eio(clamp(st / 2.5)))
        person(c, x, yy, hh, kid=True, pose=pose_run(st), shadow=True)
        if t > tline(C, 9, 0.7):
            slam(c, 'RUN.', 1440, 420, t - tline(C, 9, 0.7), 140, RED, rot=4)

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Cc), (C.cut(8), D), (C.cut(9), E)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 3: THE REALITY CHECK =======================
def scene_checks(C):
    def A(c, t, st):   # the watch
        vgrad(c, ['#ffe6b0', '#ffd08a'])
        c.save()
        cam(c, 1000, 540, lerp(0.9, 1.08, eio(clamp(st / 4))))
        watch(c, 1100, 560, 1.4, '8:14')
        c.restore()
        if st > 1.5:
            k = popk(st, 1.5)
            scaled(c, 520, 220, k, lambda: label_box(c, 'REALITY CHECK', 0, 0, 64, INK, YEL))

    def B(c, t, st):   # look away, look back: awake vs dream
        c.drawRect(skia.Rect(0, 0, 960, H), P('#ffe6b0'))
        dream_bg(c, st)
        c.drawRect(skia.Rect(0, 0, 960, H), P('#ffe6b0'))
        c.drawLine(960, 0, 960, H, P('#ffffff', stroke=8))
        text(c, 'AWAKE', 480, 220, 80, 'anton', NAVY)
        text(c, 'IN A DREAM', 1440, 220, 80, 'anton', LILAC)
        away = (t > C.L(2) + 0.6) and (t < C.L(2) + 1.6)
        watch(c, 600, 560, 0.75, '8:14', a=0.35 if away else 1.0)
        watch(c, 1560, 560, 0.75, '8:14', glitch=clamp((t - C.L(2) - 1.4) / 0.5) if t > C.L(3) - 0.5 else 0.0, st=st,
              a=0.35 if away else 1.0)
        if t > C.L(3):
            checkmark(c, 480, 820, 50, a=clamp((t - C.L(3)) / 0.3))
            xmark(c, 1440, 820, 50, a=clamp((t - tline(C, 3, 0.5)) / 0.3))

    def Cc(c, t, st):  # check in class, lunch, bus: 20 times a day
        vgrad(c, ['#7fc3ff', '#cfe9ff'])
        places = ('CLASS', 'LUNCH', 'BUS')
        for i, pl in enumerate(places):
            k = popk(t, tline(C, 4, 0.12 + i * 0.16))
            x = 360 + i * 600
            scaled(c, x, 470, k, lambda pl=pl: (rrect(c, -230, -230, 230, 230, 30, P('#ffffff')),
                                                 person(c, 0, 170, 280, kid=False, pose=dict(rarm=-80, rarm2=-150)),
                                                 label_box(c, pl, 0, -170, 52, '#ffffff', NAVY)))
        n = int(lerp(1, 20, clamp((t - C.L(4)) / 3.2)))
        big_num(c, 'x%d' % n, 960, 900 - 40, 130)

    def D(c, t, st):   # Kit: does the watch owe you money?
        vgrad(c, ['#cfe9ff', '#9ec9ef'])
        c.drawRect(skia.Rect(0, 800, W, H), P('#8fa0b0'))
        person(c, 700, 900, 400, pose=dict(rarm=-95, rarm2=-170))
        person(c, 1250, 900, 300, kid=True, body=KIT, flip=True)
        k = popk(st, 0.6)
        scaled(c, 1350, 360, k, lambda: speech(c, ['DOES THE WATCH', 'OWE YOU MONEY?'], 0, 0, 56, tail=(-1, 1), bg=KIT, fg=INK))

    def E(c, t, st):   # a big study: one week of reality checks barely helped
        vgrad(c, ['#0b1030', '#1c1446'])
        k = popk(st, 0.1)
        def card():
            rrect(c, -520, -260, 520, 260, 24, P('#f4f6fa'))
            text(c, 'BIG STUDY', 0, -170, 56, 'anton', NAVY)
            text(c, 'REALITY CHECKS ALONE, 1 WEEK', 0, -100, 44, 'black', '#3a4566')
            rrect(c, -420, -20, 420, 50, 35, P('#d8deea'))
            rrect(c, -420, -20, -420 + 840 * 0.08 * clamp((st - 0.6) / 0.8), 50, 35, P(RED))
            text(c, 'HOW MUCH IT HELPED', 0, 120, 40, 'black', '#3a4566')
        scaled(c, 960, 480, k, card)
        if t > C.L(7):
            stamp(c, 'BARELY HELPED', 1180, 820, t - C.L(7), 90, RED)

    def F(c, t, st):   # stubborn; the 3 a.m. alarm
        vgrad(c, ['#1a1d3d', '#272a52'])
        if t < C.L(9):
            watch(c, 1100, 520, 1.1, '9:41')
            k = popk(st, 0.3)
            scaled(c, 520, 840, k, lambda: label_box(c, 'CHECK #1,412', 0, 0, 60, INK, YEL))
        else:
            u = t - C.L(9)
            alarm_clock(c, 960, 480, 1.4, '3:00', ring=clamp((u - 1.2) / 0.3), st=st)
            flash(c, u, 0.3)

    shots = [(0, A), (C.cut(2), B), (C.cut(4), Cc), (C.cut(5), D), (C.cut(6), E), (C.cut(8), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 4: THE 3 A.M. ALARM =======================
def scene_alarm(C):
    def A(c, t, st):   # 3 a.m., freezing floor
        bunk_room(c, st, top_sit=clamp((st - 1.2) / 0.6))
        alarm_clock(c, 1470, 760, 0.55, '3:00', ring=1.0 - clamp((st - 2.0) / 0.4), st=st)
        if t > C.L(1):
            c.drawRect(skia.Rect(0, 820, W, H), P('#bfe6ff', 0.35 * clamp((t - C.L(1)) / 0.5)))
            k = popk(t, C.L(1) + 0.3)
            scaled(c, 1500, 960 - 60, k, lambda: label_box(c, 'FREEZING FLOOR', 0, 0, 48, INK, '#bfe6ff'))

    def B(c, t, st):   # 5 hours, a few minutes up, back to sleep
        vgrad(c, ['#0b1030', '#1c1446'])
        x0, x1 = 260, 1660
        rrect(c, x0, 480, x1, 560, 40, P('#1b2238'))
        k = clamp(st / 2.4)
        rrect(c, x0, 480, lerp(x0, 1100, k), 560, 40, P(BLUE))
        text(c, '10 PM', x0, 640, 44, 'black', '#cfe0ff', align='left')
        text(c, '5 HOURS OF SLEEP', 680, 450, 52, 'anton', '#ffffff', clamp(st / 0.6))
        if st > 2.4:
            c.drawLine(1100, 440, 1100, 600, P(YEL, stroke=8))
            text(c, '3 AM', 1100, 660, 52, 'anton', YEL)
            rrect(c, 1110, 480, lerp(1110, 1240, clamp((st - 2.6) / 0.5)), 560, 10, P(YEL))
        if st > 3.2:
            rrect(c, 1250, 480, lerp(1250, x1, clamp((st - 3.2) / 0.8)), 560, 40, P(PURPLE))
            text(c, 'BACK TO SLEEP', 1460, 450, 44, 'anton', LILAC, clamp((st - 3.2) / 0.4))

    def Cc(c, t, st):  # repeat one sentence
        bunk_room(c, st, night=1.0, glow=0.4)
        k = eout(clamp((st - 0.2) / 0.5))
        thought(c, 800, 270, 920, 280, k=k)
        if k > 0.8:
            text(c, "NEXT TIME I'M DREAMING,", 800, 250, 54, 'anton', NAVY, clamp((st - 0.7) / 0.3))
            text(c, "I'LL REMEMBER I'M DREAMING.", 800, 318, 54, 'anton', PURPLE, clamp((st - 1.6) / 0.3))

    def D(c, t, st):   # Australia: 47 people, 17%
        vgrad(c, ['#0b1030', '#1c1446'])
        text(c, 'AUSTRALIAN STUDY', 960, 170, 64, 'anton', '#ffffff', eout(st / 0.4))
        doodle_icons(c, 560, 270, 47, 47, cols=16, sp=54, col_on='#cfe0ff', k=clamp(st / 1.0), s=2.0)
        text(c, '47 PEOPLE', 960, 520, 56, 'anton', '#cfe0ff', clamp((st - 1.0) / 0.3))
        if t > C.L(5):
            u = t - C.L(5)
            bar_meter(c, 460, 680, 1000, 60, 0.17 * clamp(u / 0.8), 'LUCID DREAMS, WEEK 1', col=YEL, val='%d%%' % int(17 * clamp(u / 0.8)))
        if t > C.L(6):
            text(c, 'NOT GREAT.', 960, 840, 60, 'anton', RED, clamp((t - C.L(6)) / 0.3))

    def E(c, t, st):   # fell asleep within 5 minutes: almost half
        vgrad(c, ['#0b1030', '#1c1446'])
        clock_face(c, 520, 480, 200, 0)
        sweep = clamp(st / 2.0) * 30
        c.drawArc(skia.Rect(320, 280, 720, 680), -90, sweep, True, P(GREEN, 0.6))
        text(c, 'ASLEEP IN UNDER 5 MIN', 520, 800, 50, 'anton', GREEN, clamp(st / 0.4))
        if st > 1.2:
            u = st - 1.2
            bar_meter(c, 860, 500, 900, 70, 0.46 * clamp(u / 0.9), 'LUCID DREAMS', col=GREEN)
            k = popk(st, 2.2)
            scaled(c, 1310, 700, k, lambda: label_box(c, 'ALMOST HALF THE TIME', 0, 0, 60, INK, GREEN))

    def F(c, t, st):   # train falling asleep like a sport
        vgrad(c, ['#1a1d3d', '#272a52'])
        bed(c, 900, 900, 900, 1.0, kid=True)
        rrect(c, 1240, 160, 1760, 360, 20, P('#05070d'))
        rrect(c, 1240, 160, 1760, 360, 20, P(YEL, stroke=6))
        text(c, 'TIME TO SLEEP', 1500, 220, 36, 'black', YEL)
        secs = int(clamp(st / 2.2) * 240)
        text(c, '%d:%02d' % (secs // 60, secs % 60), 1500, 330, 100, 'anton', '#ff4f45')
        zzz(c, 640, 560, st, a=clamp((st - 1.0) / 0.4))
        if st > 1.4:
            k = popk(st, 1.4)
            scaled(c, 520, 220, k, lambda: label_box(c, 'NEW RECORD', 0, 0, 60, INK, YEL))

    def G(c, t, st):   # night 11: this time you know
        hallway(c, st, z=1.35, dark=0.35, door_glow=0.9)
        person(c, 960, 1040, 420, back=True, pose=dict(larm=10, rarm=-10))
        k = popk(st, 0.2)
        scaled(c, 360, 260, k, lambda: label_box(c, 'NIGHT 11', 0, 0, 60, INK, YEL))
        if t > tline(C, 9, 0.75):
            u = t - tline(C, 9, 0.75)
            c.drawCircle(960, 760, 420, P(shader=rad(960, 760, 420, [(LILAC, 0.5 * clamp(u / 0.4)), (LILAC, 0)])))
            slam(c, 'YOU KNOW.', 1450, 520, u, 110, LILAC)

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Cc), (C.cut(4), D), (C.cut(7), E), (C.cut(8), F), (C.cut(9), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 5: THE FIRST FLIGHT =======================
def scene_fly(C):
    def A(c, t, st):   # turn your back on the door and jump
        hallway(c, st, z=1.2, dark=0.3, door_glow=0.6)
        jump = clamp((t - tline(C, 1, 0.6)) / 0.8)
        y = 1040 - 900 * ein(jump)
        if jump <= 0:
            person(c, 960, y, 440, pose=dict(larm=20, rarm=-20), shadow=True)
        else:
            dream_flyer(c, 960, y, 440, st)
        if jump > 0.6:
            fill(c, '#ffffff', ss(0.6, 1.0, jump))

    def B(c, t, st):   # straight up into a purple sky
        dream_bg(c, st)
        dream_clouds(c, st, speed=300, a=1.0)
        wind_lines(c, st, a=1.0)
        dx, dy = shake(t, 6)
        c.save()
        c.translate(dx, dy)
        dream_flyer(c, 960, 760 + 30 * math.sin(st * 2), 460, st)
        c.restore()
        flash(c, st, 0.4)
        if t > C.L(3):
            k = popk(t, C.L(3) + 0.2)
            scaled(c, 1450, 300, k, lambda: label_box(c, 'MORE REAL THAN REAL', 0, 0, 56, INK, LILAC))

    def Cc(c, t, st):  # meanwhile: your real body hasn't moved
        dream_bg(c, st)
        dream_clouds(c, st, speed=240, a=0.8)
        dream_flyer(c, 480, 740, 360, st)
        text(c, 'IN THE DREAM', 480, 200, 60, 'anton', LILAC)
        c.drawRect(skia.Rect(960, 0, W, H), P('#141a33'))
        c.drawLine(960, 0, 960, H, P('#ffffff', stroke=8))
        bed(c, 1440, 820, 620, 0.9)
        text(c, 'IN REAL LIFE', 1440, 200, 60, 'anton', '#cfe0ff')
        k = popk(st, 1.2)
        scaled(c, 1440, 380, k, lambda: label_box(c, '0 INCHES', 0, 0, 64, INK, YEL))

    def D(c, t, st):   # REM: muscles off, except eyes and breathing
        vgrad(c, ['#0b1030', '#1c1446'])
        body_map(c, 960, 900, 700, st, k_off=clamp(st / 0.8), eyes=clamp((st - 1.2) / 0.4), lungs=clamp((st - 2.2) / 0.4))
        k1 = popk(st, 0.4)
        scaled(c, 480, 600, k1, lambda: label_box(c, 'MUSCLES: OFF', 0, 0, 60, '#ffffff', RED))
        k2 = popk(st, 1.3)
        scaled(c, 1450, 300, k2, lambda: label_box(c, 'EYES: ON', 0, 0, 60, INK, TEAL))
        k3 = popk(st, 2.3)
        scaled(c, 1450, 520, k3, lambda: label_box(c, 'BREATHING: ON', 0, 0, 60, INK, PINK))

    def E(c, t, st):   # you yell... awake
        if t < C.L(7):
            dream_bg(c, st)
            dream_clouds(c, st, speed=300)
            dream_flyer(c, 960, 800, 420, st)
            dx, dy = shake(t, 14)
            slam(c, 'WOOOOO!', 960 + dx, 380 + dy, st - 0.3, 200, YEL, rot=-5)
        else:
            u = t - C.L(7)
            bunk_room(c, st, top_sit=1.0)
            flash(c, u, 0.4)
            slam(c, 'AWAKE.', 1450, 230, u, 120, '#ffffff')

    def F(c, t, st):   # lesson 1: stay calm; grinning in the dark
        bunk_room(c, st, top_sit=0.0, glow=0.5 + 0.2 * math.sin(st * 2))
        k = popk(st, 0.2)
        scaled(c, 1340, 240, k, lambda: label_box(c, 'LESSON 1: STAY CALM', 0, 0, 56, INK, YEL))
        if t > C.L(9):
            k2 = popk(t, tline(C, 9, 0.5))
            scaled(c, 830, 280, k2, lambda: speech(c, 'I CAN FLY.', 0, 0, 56, tail=(-1, 1), bg=LILAC, fg=INK))
            text(c, 'shh.', 1400, 760, 60, 'black', '#cfe0ff', clamp((t - tline(C, 9, 0.8)) / 0.3))

    shots = [(0, A), (C.cut(2), B), (C.cut(4), Cc), (C.cut(5), D), (C.cut(6), E), (C.cut(8), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 6: THE DIRECTOR =======================
def scene_director(C):
    def clapper(c, x, y, s, k, take='TAKE 1'):
        def f():
            rrect(c, -200, -60, 200, 140, 10, P('#1b1e28'))
            text(c, take, 0, 80, 56, 'anton', '#ffffff')
            c.save()
            c.translate(-200, -60)
            c.rotate(-18 * (1 - k))
            rrect(c, 0, -50, 400, 0, 8, P('#ffffff'))
            for i in range(6):
                q = skia.Path()
                q.moveTo(20 + i * 70, -50); q.lineTo(60 + i * 70, -50); q.lineTo(40 + i * 70, 0); q.lineTo(0 + i * 70, 0); q.close()
                c.drawPath(q, P('#1b1e28'))
            c.restore()
        scaled(c, x, y, s, f)

    def A(c, t, st):   # beach, turn around: a snowy mountain
        u = clamp((t - tline(C, 1, 0.45)) / 0.9)
        beach(c, st)
        if u > 0:
            r = 1300 * eio(u)
            c.save()
            pth = skia.Path()
            pth.addCircle(960, 600, r)
            c.clipPath(pth, doAntiAlias=True)
            mountain(c, st)
            c.restore()
        person(c, 960, 960, 380, flip=u > 0.3, pose=dict(rarm=-60 if u > 0.2 else 10, rarm2=-90 if u > 0.2 else 10), shadow=True)
        if st > 1.6:
            clapper(c, 1560, 280, 0.75, clamp((st - 1.6) / 0.3), 'TAKE 1' if u <= 0 else 'TAKE 2')

    def B(c, t, st):   # spin: whole new worlds
        worlds = (beach, mountain, city, space_view)
        idx = int(st / 0.9) % 4
        u = (st / 0.9) % 1.0
        worlds[idx](c, st)
        if u > 0.75:
            ang = (u - 0.75) / 0.25
            fill(c, '#ffffff', 0.6 * math.sin(ang * math.pi))
        person(c, 960, 960, 380, flip=(int(st * 6) % 2 == 0), shadow=True)
        for k in range(3):
            c.drawArc(skia.Rect(780 - k * 30, 600 - k * 20, 1140 + k * 30, 1000 + k * 20), (st * 400 + k * 120) % 360, 70,
                      False, P(LILAC, 0.7, stroke=8))

    def Cc(c, t, st):  # time works differently: walking takes ~50% longer
        vgrad(c, ['#0b1030', '#1c1446'])
        text(c, 'GERMAN LAB STUDY: WALK THE SAME STEPS', 960, 200, 56, 'anton', '#ffffff', eout(st / 0.4))
        u = clamp((st - 0.6) / 4.0)
        X0, X1 = 600, 1700
        rrect(c, X0, 420, X1, 480, 30, P('#1b2238'))
        rrect(c, X0, 700, X1, 760, 30, P('#1b2238'))
        aw = lerp(0, 700, clamp(u * 1.5))
        dr = lerp(0, 1050, u)
        rrect(c, X0, 420, X0 + max(60, aw), 480, 30, P(YEL))
        rrect(c, X0, 700, X0 + max(60, dr), 760, 30, P(LILAC))
        person(c, X0 + aw, 420, 150, pose=pose_walk(st) if aw < 700 else None)
        person(c, X0 + dr, 700, 150, pose=pose_walk(st * 0.66))
        text(c, 'AWAKE', X0 - 30, 470, 52, 'anton', YEL, align='right')
        text(c, 'LUCID DREAM', X0 - 30, 750, 52, 'anton', LILAC, align='right')
        if t > C.L(5):
            k = popk(t, tline(C, 5, 0.5))
            scaled(c, 1150, 845, k, lambda: label_box(c, 'ABOUT 50% LONGER', 0, 0, 60, INK, LILAC))

    def D(c, t, st):   # dream legs are lazy
        mountain(c, st)
        person(c, 700 + st * 30, 960, 360, pose=pose_walk(st * 0.35), shadow=True)
        k = popk(st, 0.3)
        scaled(c, 1300, 300, k, lambda: label_box(c, 'DREAM LEGS: LAZY', 0, 0, 60, INK, YEL))

    def E(c, t, st):   # a year without the hallway; level 7 worst, level 10 best
        vgrad(c, ['#0b1030', '#1c1446'])
        if t < C.L(8):
            k = popk(st, 0.1)
            scaled(c, 960, 500, k, lambda: (calendar_page(c, 0, 0, 1.2, 'NO HALLWAY', '1 YEAR', col=PURPLE)))
        else:
            u = t - C.L(8)
            k1 = popk(u, 0.0)
            scaled(c, 560, 520, k1, lambda: door_card(c, 0, 0, 'LEVEL 7', 'WORST NIGHT', RED))
            k2 = popk(u, tline(C, 8, 0.5) - C.L(8))
            scaled(c, 1360, 520, k2, lambda: door_card(c, 0, 0, 'LEVEL 10', 'BEST NIGHT', YEL, glow=0.6))

    def F(c, t, st):   # exam week: the door is open a crack
        hallway(c, st, z=lerp(1.2, 1.8, eio(clamp(st / 4))), dark=0.75, door_open=0.12, breathe=0.6,
                inside=lambda cc, x0, y0, x1, y1: cc.drawRect(skia.Rect(x0, y0, x1, y1), P('#000000')))
        k = popk(st, 0.3)
        scaled(c, 1480, 220, k, lambda: label_box(c, 'EXAM WEEK', 0, 0, 56, '#ffffff', RED))

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Cc), (C.cut(6), D), (C.cut(7), E), (C.cut(9), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 7: THE DOOR =======================
def scene_door(C):
    def A(c, t, st):   # exam stress, bad sleep
        vgrad(c, ['#1a1d3d', '#272a52'])
        rrect(c, 300, 680, 1620, 740, 10, P('#6b4a32'))
        for k in range(6):
            rrect(c, 1100 + k * 6, 640 - k * 22, 1460 + k * 6, 666 - k * 22, 4, P('#f4f6fa'))
        person(c, 700, 900, 380, pose=dict(larm=150, larm2=170, rarm=-150, rarm2=-170))
        alarm_clock(c, 1500, 470, 0.45, '2:47', st=st)
        if t > C.L(1):
            for i, w_ in enumerate(('EXAMS', 'BAD SLEEP', 'THE HALLWAY')):
                k = popk(t, tline(C, 1, 0.1 + i * 0.3))
                scaled(c, 560 + i * 450, 240, k, lambda w_=w_, i=i: label_box(c, w_, 0, 0, 56, INK if i < 2 else '#ffffff', (YEL, CORAL, RED)[i]))

    def B(c, t, st):   # something behind the door is breathing; wake up gasping
        if t < C.L(3) + 0.9:
            hallway(c, st, z=lerp(1.5, 2.4, eio(clamp(st / 4))), dark=0.9, door_open=0.15, breathe=1.0, door_glow=0.3,
                    inside=lambda cc, x0, y0, x1, y1: cc.drawRect(skia.Rect(x0, y0, x1, y1), P('#000000')))
            pulse = 0.5 + 0.5 * math.sin(st * 2.4)
            fill(c, '#000000', 0.2 + 0.15 * pulse)
            if t > C.L(2):
                text(c, 'hhhhhh...', 1280, 520, 70, 'black', '#9a8ab8', clamp((t - C.L(2)) / 0.4) * pulse)
        else:
            u = t - C.L(3) - 0.9
            vgrad(c, ['#1a1d3d', '#272a52'])
            c.drawRect(skia.Rect(0, 820, W, H), P('#2a2230'))
            rrect(c, 1280, 300, 1620, 600, 8, P('#e9ecf5', 0.9))
            vgrad(c, ['#0b1030', '#1c2758'], x0=1296, y0=316, x1=1604, y1=584)
            bed(c, 960, 900, 900, 1.0, sit=clamp(u / 0.3))
            flash(c, u, 0.3)
            dx, dy = shake(t, 6 * (1 - clamp(u / 1.5)))
            for k in range(3):
                c.drawLine(560 + dx + k * 30, 420 + dy, 540 + dx + k * 30, 380 + dy, P('#cfe0ff', 0.8, stroke=6))

    def Cc(c, t, st):  # notebook: door, door, door
        vgrad(c, ['#2a2440', '#1a1530'])
        red_journal(c, 960, 520, 1.25, open_k=1.0, pages=[('DOOR.', RED), ('DOOR.', RED), ('DOOR.', RED)],
                    write_k=clamp(st / 2.0))

    def D(c, t, st):   # research: results are mixed
        vgrad(c, ['#0b1030', '#1c1446'])
        k = popk(st, 0.1)
        def card():
            rrect(c, -560, -250, 560, 250, 24, P('#f4f6fa'))
            text(c, 'LUCID DREAMING VS NIGHTMARES', 0, -160, 52, 'anton', NAVY)
            tilt = 8 * math.sin(st * 2.2)
            c.save()
            c.translate(0, 40)
            c.rotate(tilt)
            c.drawLine(-260, 0, 260, 0, P('#3a4566', stroke=10))
            for sx in (-1, 1):
                c.drawLine(sx * 240, 0, sx * 240, 70, P('#3a4566', stroke=4))
                c.drawOval(skia.Rect(sx * 240 - 80, 70, sx * 240 + 80, 100), P('#3a4566'))
            c.restore()
            c.drawLine(0, 40, 0, 200, P('#3a4566', stroke=10))
        scaled(c, 960, 480, k, card)
        if t > tline(C, 5, 0.55):
            stamp(c, 'RESULTS: MIXED', 1260, 860, t - tline(C, 5, 0.55), 80, PURPLE)

    def E(c, t, st):   # Kit, taller now: so open it
        vgrad(c, ['#ffe6b0', '#ffd08a'])
        c.drawRect(skia.Rect(0, 820, W, H), P('#b9895a'))
        person(c, 760, 920, 380)
        person(c, 1180, 920, 440, body=KIT, flip=True)
        c.drawLine(1050, 470, 1050, 1000, P('#ffffff', 0.0))
        k = popk(st, 0.7)
        scaled(c, 1330, 300, k, lambda: speech(c, 'SO OPEN IT.', 0, 0, 64, tail=(-1, 1), bg=KIT, fg=INK))
        text(c, 'TALLER NOW', 1180, 1000 - 960 + 900, 0, 'black', '#ffffff', 0.0)

    def F(c, t, st):   # would you open the door?
        hallway(c, st, z=1.2, dark=0.85, door_open=0.1, breathe=0.8, door_glow=0.5,
                inside=lambda cc, x0, y0, x1, y1: cc.drawRect(skia.Rect(x0, y0, x1, y1), P('#000000')))
        fill(c, '#05070f', 0.45)
        text(c, 'WOULD YOU OPEN THE DOOR?', 960, 250, 84, 'anton', '#ffffff', eout(st / 0.4), shadow=0.5)
        k1 = popk(st, 0.4)
        scaled(c, 560, 720, k1, lambda: label_box(c, 'OPEN IT', 0, 0, 80, INK, YEL))
        k2 = popk(st, 0.6)
        scaled(c, 1360, 720, k2, lambda: label_box(c, 'RUN', 0, 0, 80, '#ffffff', RED))

    def G(c, t, st):   # walk toward it, hand shaking... open it: your old bedroom
        u_open = clamp((t - C.L(9) - 0.3) / 1.0)
        z = lerp(1.2, 3.6, eio(clamp(st / 4.0))) + 2.2 * eio(clamp((t - C.L(9) - 0.8) / 2.0))

        def inside(cc, x0, y0, x1, y1):
            cc.save()
            cc.translate(x0, y0)
            cc.scale((x1 - x0) / W, (y1 - y0) / H * 1.0)
            bunk_room(cc, st, night=0.8, top=False, bottom=True, glow=0.6)
            cc.restore()
            cc.drawRect(skia.Rect(x0, y0, x1, y1), P(WARM, 0.25))
        hallway(c, st, z=z, dark=0.7 * (1 - u_open), door_open=lerp(0.1, 1.0, u_open), door_glow=0.4 + u_open,
                inside=inside)
        if t < C.L(9):
            dx, dy = shake(t, 5)
            person(c, 1160 + dx, 1180 + dy, 700, back=True, pose=dict(rarm=-40, rarm2=-60))
        if u_open > 0.6:
            k = popk(t, C.L(9) + 2.2)
            scaled(c, 960, 860, k, lambda: label_box(c, 'YOUR OLD BEDROOM', 0, 0, 60, INK, WARM))

    shots = [(0, A), (C.cut(2), B), (C.cut(4), Cc), (C.cut(5), D), (C.cut(6), E), (C.cut(7), F), (C.cut(8), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 8: PRACTICE MODE =======================
def scene_practice(C):
    HX, HY = 1440, 470

    def A(c, t, st):   # real gym: bad free throws, a nickname
        gym_bg(c, st)
        hoop(c, HX, HY, 1.0)
        person(c, 560, 940, 380, pose=dict(rarm=-150, rarm2=-170, larm=-140, larm2=-160))
        u = (st - 0.6) / 1.2
        ball_arc(c, 600, 560, HX + 140, HY - 120, 420, u, miss=True)
        for i, x in enumerate((900, 1060)):
            person(c, x, 950, 300, body=MATES[i], flip=True)
        if t > C.L(1):
            k = popk(t, tline(C, 1, 0.6))
            scaled(c, 980, 360, k, lambda: speech(c, '"BRICK"', 0, 0, 70, tail=(1, 1)))

    def B(c, t, st):   # dream court: make a hoop appear, swish, miss, swish
        gym_bg(c, st, dream=1.0)
        appear = clamp(st / 0.8)
        hoop(c, HX, HY, appear, glow=1.0 - appear * 0.5)
        if st < 1.0:
            particles(c, st, 40, 9, (HX - 300, HY - 300, HX + 300, HY + 100), LILAC, 0.8, 2, 6)
        person(c, 560, 940, 380, pose=dict(rarm=-150, rarm2=-170, larm=-140, larm2=-160))
        if t > C.L(3):
            for i, ok in enumerate((True, False, True)):
                t0 = C.L(3) + i * 0.6
                u = (t - t0) / 0.55
                if 0 < u < 1:
                    ball_arc(c, 600, 560, HX + (0 if ok else 110), HY, 300, u, r=32)
                if u >= 1:
                    (checkmark if ok else xmark)(c, 700 + i * 180, 220, 40, a=clamp((u - 1) / 0.3))

    def Cc(c, t, st):  # researchers in Germany: coins into a cup
        vgrad(c, ['#0b1030', '#1c1446'])
        text(c, 'GERMAN STUDIES: COIN TOSS', 640, 200, 60, 'anton', '#ffffff', eout(st / 0.4))
        coin_cup(c, st % 3.6, 500, 640, 1.0)
        if t > C.L(5):
            k = popk(t, tline(C, 5, 0.6))
            scaled(c, 960, 880, k, lambda: label_box(c, 'DREAM PRACTICE, BETTER NEXT MORNING', 0, 0, 50, INK, GREEN))

    def D(c, t, st):   # small studies. but real.
        vgrad(c, ['#0b1030', '#1c1446'])
        slam(c, 'SMALL STUDIES.', 960, 460, st - 0.1, 110, '#cfe0ff')
        slam(c, 'BUT REAL.', 960, 640, st - 0.9, 130, YEL)

    def E(c, t, st):   # saturday: 5 for 5, the nickname dies
        gym_bg(c, st)
        hoop(c, HX, HY, 1.0)
        person(c, 560, 940, 380, pose=dict(rarm=-150, rarm2=-170, larm=-140, larm2=-160))
        made = min(5, int(st / 0.5))
        u = (st % 0.5) / 0.45
        if st < 2.5:
            ball_arc(c, 600, 560, HX, HY, 300, u, r=32)
        rrect(c, 760, 120, 1180, 300, 16, P('#05070d'))
        text(c, 'FREE THROWS', 970, 175, 36, 'black', YEL)
        text(c, '%d / 5' % made, 970, 270, 90, 'anton', '#ff4f45')
        if t > tline(C, 7, 0.55):
            u2 = t - tline(C, 7, 0.55)
            label_box(c, '"BRICK"', 1700, 600, 70, INK, '#ffffff')
            strike(c, 1570, 576, 1830, clamp(u2 / 0.3))

    def F(c, t, st):   # email: sleep lab wants lucid dreamers; wires, strangers
        if t < C.L(9):
            vgrad(c, ['#0b1030', '#1c1446'])
            k = popk(st, 0.1)
            scaled(c, 960, 500, k, lambda: email_card(c, 0, 0, 1.15, 'UNIVERSITY SLEEP LAB', 'LUCID DREAMERS WANTED',
                                                      'Overnight study. Paid. Must be able to signal from a dream.'))
        else:
            u = t - C.L(9)
            lab_room(c, st, z=lerp(1.0, 1.15, clamp(u / 4)))
            for i, w_ in enumerate(('OVERNIGHT', 'WIRES', 'STRANGERS')):
                k = popk(t, tline(C, 9, 0.05 + i * 0.3))
                scaled(c, 760 + i * 400, 170, k, lambda w_=w_: label_box(c, w_, 0, 0, 50, INK, YEL))

    shots = [(0, A), (C.cut(2), B), (C.cut(4), Cc), (C.cut(6), D), (C.cut(7), E), (C.cut(8), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 9: THE SLEEP LAB =======================
def scene_lab(C):
    def mon_trace(k, swings=2):
        def f(c, x0, y0, x1, y1):
            eog_trace(c, x0 + 10, y0 + 10, x1 - 10, y1 - 10, k, swings=swings, label=False)
        return f

    def A(c, t, st):   # wires, camera, crinkly sheets
        lab_room(c, st, z=lerp(1.25, 1.0, eio(clamp(st / 4))), fx=900, fy=560, night=0.3, monitor_fn=mon_trace(0.25))
        for i, (w_, x, y) in enumerate((('WIRES', 600, 330), ('CAMERA', 420, 300), ('CRINKLY SHEETS', 960, 900 - 80))):
            k = popk(t, tline(C, 1, 0.08 + i * 0.28))
            if t > C.L(1):
                scaled(c, x if i != 1 else 300, y if i != 1 else 320, k, lambda w_=w_: label_box(c, w_, 0, 0, 46, INK, YEL))

    def B(c, t, st):   # the rule: signal with your eyes
        vgrad(c, ['#0b1030', '#1c1446'])
        text(c, 'THE RULE', 960, 200, 70, 'anton', YEL, eout(st / 0.4))
        eyes_pair(c, 960, 480, 0.9, lrlr(t, tline(C, 2, 0.5), per=0.4))
        for i, lab in enumerate(('L', 'R', 'L', 'R')):
            if t > tline(C, 2, 0.5) + i * 0.4:
                text(c, lab, 720 + i * 160, 760, 90, 'anton', YEL)
        text(c, 'LUCID? SIGNAL WITH YOUR EYES', 960, 880 - 20, 50, 'black', '#ffffff', clamp((st - 0.5) / 0.4))

    def Cc(c, t, st):  # night one: too nervous to sleep
        lab_room(c, st, night=1.0, monitor_fn=mon_trace(0.0), sleeper_sit=1.0)
        k = popk(st, 0.2)
        scaled(c, 1500, 220, k, lambda: label_box(c, 'NIGHT 1', 0, 0, 60, INK, YEL))
        alarm_clock(c, 1100, 300, 0.4, ['11:58', '1:23', '3:41', '5:07'][min(3, int(st / 0.6))], st=st)

    def D(c, t, st):   # night four: lucid; the screen shows the swings
        k = clamp((t - C.L(4) - 0.3) / 2.2)
        lab_room(c, st, z=lerp(1.0, 1.6, eio(clamp(st / 3))), fx=1570, fy=500, night=1.0, monitor_fn=mon_trace(k))
        kk = popk(st, 0.2)
        scaled(c, 520, 900 - 40, kk, lambda: label_box(c, 'NIGHT 4', 0, 0, 60, INK, YEL))
        if t > C.L(5):
            k2 = popk(t, C.L(5) + 0.2)
            scaled(c, 1100, 230, k2, lambda: label_box(c, 'YOUR SLEEPING EYES', 0, 0, 52, INK, TEAL))

    def E(c, t, st):   # the front of the brain lights up
        vgrad(c, ['#0b1030', '#1c1446'])
        g = clamp((t - tline(C, 6, 0.45)) / 0.6)
        brain(c, 960, 520, 1.25, st, glow=g)
        text(c, 'BRAIN SCANNER STUDY', 960, 190, 56, 'anton', '#ffffff', eout(st / 0.4))
        if g > 0:
            arrow(c, 380, 300, 560, 420, YEL, g)
            text(c, 'FRONT', 330, 280, 54, 'anton', YEL, g)
            text(c, 'WITHIN SECONDS', 1500, 300, 50, 'anton', YEL, g)
        if t > C.L(7):
            k = popk(t, C.L(7) + 0.2)
            scaled(c, 960, 880, k, lambda: label_box(c, 'THINKING ABOUT YOUR OWN THINKING', 0, 0, 52, INK, YEL))

    def F(c, t, st):   # morning: can we talk to you while you're asleep?
        lab_room(c, st, night=0.0, sleeper_sit=1.0, monitor_fn=mon_trace(1.0))
        person(c, 1250, 920, 400, body='#e9ecf5', flip=True, pose=dict(larm=20, larm2=60))
        rrect(c, 1190, 650, 1270, 760, 6, P('#c9a04f'))
        if t > C.L(9):
            k = popk(t, C.L(9) + 0.1)
            scaled(c, 1180, 300, k, lambda: speech(c, ['CAN WE TALK TO YOU', "WHILE YOU'RE ASLEEP?"], 0, 0, 56, tail=(1, 1)))

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Cc), (C.cut(4), D), (C.cut(6), E), (C.cut(8), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 10: THE CONVERSATION =======================
def scene_talk(C):
    def A(c, t, st):   # asleep, the experiment
        lab_room(c, st, z=lerp(1.0, 1.3, eio(clamp(st / 3.5))), fx=560, fy=620)
        k = popk(st, 1.6)
        scaled(c, 1300, 230, k, lambda: label_box(c, 'AGE 30', 0, 0, 56, INK, YEL))

    def B(c, t, st):   # 4 labs, 4 countries, 36 dreamers
        vgrad(c, ['#0b1030', '#1c1446'])
        k0 = popk(t, C.L(1) - 0.1)
        scaled(c, 960, 165, k0, lambda: label_box(c, 'A REAL EXPERIMENT', 0, 0, 64, INK, YEL))
        if t < tline(C, 1, 0.3) + 0.3:   # fill the stage until the lab cards land
            a = 1 - clamp((t - tline(C, 1, 0.3)) / 0.3)
            text(c, '2021', 960, 520, 260, 'anton', '#ffffff', a * clamp((t - C.L(1) + 0.1) / 0.3))
        for i, ctry in enumerate(('USA', 'FRANCE', 'GERMANY', 'NETHERLANDS')):
            k = popk(t, tline(C, 1, 0.3 + i * 0.1))
            x = 300 + i * 440
            scaled(c, x, 420, k, lambda ctry=ctry: (rrect(c, -190, -150, 190, 150, 24, P('#f4f6fa')),
                                                     text(c, 'LAB', 0, -50, 50, 'anton', NAVY),
                                                     text(c, ctry, 0, 50, fit(ctry, 60, 340), 'anton', PURPLE)))
        if t > tline(C, 1, 0.75):
            u = t - tline(C, 1, 0.75)
            doodle_icons(c, 540, 700, 36, 36, cols=18, sp=50, col_on=LILAC, k=clamp(u / 0.8), s=1.8)
            text(c, '36 DREAMERS', 960, 900 - 30, 56, 'anton', LILAC, clamp(u / 0.3))

    def Cc(c, t, st):  # a voice from the sky: 8 minus 6
        dream_bg(c, st)
        dream_clouds(c, st, speed=40)
        dream_flyer(c, 960, 860 + 20 * math.sin(st * 1.6), 300, st)
        for k in range(4):
            r = 80 + ((st * 1.0 + k / 4) % 1.0) * 500
            c.drawArc(skia.Rect(960 - r, -200 - r * 0.3, 960 + r, -200 + r * 1.2), 30, 120, False,
                      P('#ffffff', 0.5 * (1 - (r - 80) / 500), stroke=8))
        if t > C.L(3):
            slam(c, '8 - 6', 960, 380, t - C.L(3), 220, '#ffffff')

    def D(c, t, st):   # LRLR: 2. correct
        dream_bg(c, st)
        eyes_pair(c, 960, 380, 1.05, lrlr(t, C.L(4) + 0.1, per=0.42), glow=0.7)
        eog_trace(c, 360, 600, 1560, 840, clamp((t - C.L(4)) / 2.0))
        if t > tline(C, 4, 0.72):
            slam(c, '2', 1520, 320, t - tline(C, 4, 0.72), 240, YEL)
        if t > C.L(4) + 2.0:
            k = popk(t, C.L(4) + 2.0)
            scaled(c, 420, 300, k, lambda: label_box(c, 'CORRECT', 0, 0, 64, INK, GREEN))

    def E(c, t, st):   # guess how often... lower... 29 of 158
        vgrad(c, ['#0b1030', '#1c1446'])
        if t < C.L(6):
            big_num(c, '?', 960, 600, 360, color=LILAC, sc=1 + 0.05 * math.sin(st * 4))
            text(c, 'HOW OFTEN DID DREAMERS GET IT RIGHT?', 960, 200, 60, 'anton', '#ffffff', eout(st / 0.4))
        elif t < C.L(7):
            slam(c, 'LOWER.', 960, 600, t - C.L(6), 220, RED)
        else:
            u = t - C.L(7)
            n = int(lerp(0, 29, clamp(u / 1.2)))
            big_num(c, '%d' % n, 600, 520, 300, color=GREEN)
            text(c, 'CORRECT', 600, 620, 56, 'anton', GREEN)
            big_num(c, '158', 1320, 520, 300, color='#ffffff', a=clamp((u - 0.6) / 0.3))
            text(c, 'TRIES', 1320, 620, 56, 'anton', '#ffffff', clamp((u - 0.6) / 0.3))
            text(c, 'OUT OF', 960, 450, 56, 'black', '#9aa6bd', clamp((u - 0.4) / 0.3))
            if u > 2.6:
                k = popk(u, 2.6)
                scaled(c, 960, 820, k, lambda: label_box(c, 'MOST OF THE TIME: NO ANSWER', 0, 0, 56, '#ffffff', NAVY))

    def F(c, t, st):   # it worked: first time people talked back from inside a dream
        vgrad(c, ['#0b1030', '#1c1446'])
        c.drawCircle(1440, 480, 420, P(shader=rad(1440, 480, 420, [(LILAC, 0.5), (LILAC, 0)])))
        thought(c, 1440, 470, 640, 420, a=0.12, k=1.0)
        dream_flyer(c, 1440, 640, 280, st)
        rrect(c, 200, 380, 720, 640, 20, P('#1b1f2a'))
        eog_trace(c, 220, 400, 700, 620, 1.0, label=False)
        u = clamp(st / 1.2)
        for k in range(8):
            f = (k / 8 + st * 0.6) % 1.0
            if f < u:
                x = lerp(720, 1200, f)
                c.drawCircle(x, 510 + 30 * math.sin(f * 8), 9, P(YEL))
        if st > 1.0:
            k = popk(st, 1.0)
            scaled(c, 960, 210, k, lambda: label_box(c, 'FIRST TIME EVER', 0, 0, 70, INK, YEL))

    def G(c, t, st):   # texts with Kit
        vgrad(c, ['#ffe6b0', '#ffd08a'])
        t0s = [0.3, C.L(10) - C.cut(9) + 0.2]
        phone(c, 960, 520, 1.3, rot=-3, screen=phone_msgs([('I did math in my sleep.', True),
                                                             ("You can't even do math awake.", False)], st=st, t0s=t0s,
                                                            size=30))
        if t > C.L(10) + 0.4:
            text(c, 'haha', 1400, 300, 0, 'black', '#ffffff', 0.0)
            slam(c, 'ROASTED.', 1450, 760, t - C.L(10) - 1.4, 100, CORAL, rot=-6)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(4), D), (C.cut(5), E), (C.cut(8), F), (C.cut(9), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= CLOSE =======================
def scene_close(C):
    def A(c, t, st):
        dream_bg(c, st, k=0.6)
        text(c, 'WHICH LEVEL WOULD YOU STOP AT?', 960, 170, 84, 'anton', '#ffffff', eout(st / 0.4), shadow=0.5)
        cyc = int(st * 3) % 10
        ref = (4, 6) if t < C.L(1) + 0.3 else (cyc,)
        for i, nm in enumerate(NAMES):
            r_, c_ = divmod(i, 5)
            x, y = 240 + c_ * 360, 270 + r_ * 240
            k = pop(st, 0.2 + i * 0.07, 0.35)
            if k <= 0:
                continue
            c.save()
            c.translate(x, y + 100)
            c.scale(k, k)
            on = i in ref
            rrect(c, -160, -110, 160, 110, 20, P(LILAC if on else '#1d1540'))
            text(c, str(i + 1), 0, 10, 110, 'anton', NAVY if on else LILAC)
            text(c, nm.upper(), 0, 80, fit(nm.upper(), 26, 290, 'black'), 'black', NAVY if on else '#ffffff')
            c.restore()
        if t > C.L(1):
            k = back((t - C.L(1)) / 0.35)
            c.save()
            c.translate(960, 812)
            c.scale(k, k)
            rrect(c, -330, -60, 330, 50, 30, P('#ffffff'))
            p = skia.Path()
            p.moveTo(-200, 40)
            p.lineTo(-240, 90)
            p.lineTo(-150, 45)
            c.drawPath(p, P('#ffffff'))
            text(c, 'COMMENT YOUR LEVEL', 0, 14, 48, 'black', NAVY)
            c.restore()

    def B(c, t, st):   # next time: scientist (a call from Stockholm before sunrise)
        vgrad(c, ['#0b1030', '#3a2a5a', '#e08a5a'], [0, 0.7, 1])
        rrect(c, 1080, 720, 1840, 820, 16, P('#4a3a6a'))
        ring = 1.0
        phone(c, 1460, 470, 0.85, rot=-8 + 4 * math.sin(st * 30) * ring,
              screen=lambda cc: (vgrad(cc, ['#1a2a4a', '#0b1020'], x0=-136, y0=-286, x1=136, y1=286),
                                 text(cc, 'INCOMING CALL', 0, -150, 30, 'black', '#9aa6bd'),
                                 text(cc, 'STOCKHOLM', 0, -80, 48, 'anton', '#ffffff'),
                                 text(cc, '5:02 AM', 0, 0, 40, 'black', YEL)), glow=0.8)
        text(c, 'NEXT TIME', 560, 330, 60, 'black', '#cfc0ee', eout(st / 0.4))
        text(c, 'EVERY LEVEL OF A', 560, 430, 80, 'anton', '#ffffff', eout(st / 0.5))
        text(c, 'SCIENTIST', 560, 590, 150, 'anton', YEL, eout((st - 0.15) / 0.5), stroke=10, stroke_col=INK)
        k = back((st - 0.8) / 0.4)
        if k > 0:
            c.save()
            c.translate(560, 760)
            c.scale(k, k)
            rrect(c, -190, -50, 190, 50, 14, P(RED))
            text(c, 'SUBSCRIBE', 0, 18, 52, 'black', '#ffffff')
            c.restore()
        fade = ss(C.dur - 0.9, C.dur, t)
        fill(c, '#000000', fade)

    shots = [(0, A), (C.cut(2), B)]
    return lambda c, t: run_shots(c, t, shots)


BUILDERS = dict(open=scene_open, first=scene_first, journal=scene_journal, checks=scene_checks, alarm=scene_alarm,
                fly=scene_fly, director=scene_director, door=scene_door, practice=scene_practice, lab=scene_lab,
                talk=scene_talk, close=scene_close)
