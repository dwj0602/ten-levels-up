"""Extra Short x02 - Level 10 of being a scientist: the Nobel Prize call (the Nobel Prizes turned 125, Dec 10 2026).

Facts: nobelprize.org (the call comes minutes before the announcement, a 2 a.m. call in California, a winner who
slept through it; 18 carat gold medal; up to three laureates per prize; SEK 12 million in 2026), EFE (Dec 10 2026
ceremony, about 1,500 guests, 125 years since 1901), AIP Inside Science (average science laureate is 58).
No real people are shown; the medal is drawn without a face. The plastic microscope is the story's recurring object.
Line map for c1 (level 10, "The Call"):
 0 phone rings at 2 AM, Sweden       1 this is level 10              2 one winner slept through it
 3 you've won, world finds out        4 guess the average age         5 58
 6 decades of failed experiments      7 Stockholm, ~1,500 watch you   8 gold medal + diploma
 9 over a million dollars (fact)     10 the prize turned 125         11 the microscope in your pocket
"""
import math
import random

from engine import *
from scenekit import *

INK = '#05070d'
NAVY2 = '#0d1a3a'
GOLD = '#f2c14e'
GOLD_D = '#b8861f'
SKY = ['#1b2f6b', '#2d4fa3', '#5b7fd6']
NIGHT = ['#0b1230', '#141f4a', '#0a0f24']
TOY_B = '#2b8cff'
TOY_R = '#ff4f5e'


def fit(s, size, maxw, f='anton'):
    while tw(s, size, f) > maxw and size > 18:
        size -= 2
    return size


def big_num(c, s, x, y, size, a=1.0, color=YEL, sc=1.0):
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(sc, sc)
    text(c, s, 0, 0, size, 'anton', color, a, stroke=size * 0.06, stroke_col=INK, shadow=0.5)
    c.restore()


def label(c, s, x, y, size=64, a=1.0, color='#ffffff', bg='#0b0f1a'):
    if a <= 0:
        return
    w = tw(s, size, 'black')
    rrect(c, x - w / 2 - 30, y - size * 1.0, x + w / 2 + 30, y + size * 0.35, 20, P(bg, 0.85 * a))
    text(c, s, x, y, size, 'black', color, a)


def toy_microscope(c, x, y, s=1.0, a=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    rrect(c, -90, -20, 90, 20, 10, P(TOY_B, a))                       # base
    c.drawLine(40, -10, 40, -170, P(TOY_R, a, stroke=26))             # arm
    rrect(c, -60, -90, 30, -74, 6, P('#e8edf5', a))                   # stage
    c.save()
    c.translate(-10, -150)
    c.rotate(-25)
    rrect(c, -22, -90, 22, 60, 14, P('#f4f6fb', a))                   # tube
    rrect(c, -28, -110, 28, -80, 10, P(TOY_B, a))                     # eyepiece
    rrect(c, -16, 60, 16, 92, 6, P('#9aa3b2', a))                     # lens
    c.restore()
    c.drawCircle(40, -120, 18, P(YEL, a))                             # knob
    c.restore()


def phone(c, x, y, s=1.0, a=1.0, ring=0.0, screen='#1f8a4c', big=False):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if ring > 0:
        for k in range(3):
            ph = (ring * 1.4 + k / 3) % 1.0
            c.drawCircle(0, 0, 90 + ph * 160, P('#ffffff', 0.35 * (1 - ph) * a, stroke=6))
    rrect(c, -70, -130, 70, 130, 22, P('#10131c', a))
    rrect(c, -60, -118, 60, 118, 16, P(screen, a))
    c.restore()


def medal(c, x, y, r, a=1.0, spin=0.0):
    sx = max(0.08, abs(math.cos(spin)))
    c.save()
    c.translate(x, y)
    p = skia.Path()
    p.moveTo(-r * 0.55, -r * 2.4)
    p.lineTo(-r * 0.15, -r * 0.8)
    p.lineTo(r * 0.15, -r * 0.8)
    p.lineTo(r * 0.55, -r * 2.4)
    p.close()
    c.drawPath(p, P('#2357c9', a))
    c.scale(sx, 1)
    c.drawCircle(0, 0, r * 1.25, P(GOLD, 0.25 * a, blur=r * 0.3))
    c.drawCircle(0, 0, r, P(shader=rad(-r * 0.3, -r * 0.35, r * 1.6, ['#fff2b8', GOLD, GOLD_D], [0, 0.45, 1]), a=a))
    c.drawCircle(0, 0, r * 0.82, P(GOLD_D, a, stroke=r * 0.05))
    for k in range(9):   # laurel leaves, no face
        for side in (-1, 1):
            ang = math.radians(200 - k * 16) if side < 0 else math.radians(-20 + k * 16)
            lx, ly = math.cos(ang) * r * 0.58, math.sin(ang) * r * 0.58 + r * 0.08
            c.drawOval(skia.Rect(lx - r * 0.07, ly - r * 0.13, lx + r * 0.07, ly + r * 0.13), P(GOLD_D, a))
    c.drawCircle(0, -r * 0.05, r * 0.2, P('#fff2b8', 0.9 * a))
    c.restore()


def diploma(c, x, y, s=1.0, a=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    rrect(c, -160, -210, 160, 210, 10, P('#f6efe0', a))
    rrect(c, -140, -190, 140, 190, 6, P(GOLD_D, a, stroke=5))
    for j in range(6):
        c.drawLine(-100, -80 + j * 40, 100 - (j % 2) * 40, -80 + j * 40, P('#b9ae98', a, stroke=8))
    c.drawCircle(70, 140, 34, P('#c8323c', a))
    c.restore()


def bedroom(c, st, lamp=0.0):
    vgrad(c, ['#0a1030', '#121a40', '#070b1e'])
    rrect(c, 180, 120, 620, 520, 16, P('#162457'))                    # window
    c.drawLine(400, 120, 400, 520, P('#0a1030', stroke=12))
    c.drawLine(180, 320, 620, 320, P('#0a1030', stroke=12))
    c.drawCircle(520, 210, 46, P('#e9eefc', 0.9))
    twinkles(c, st, 14, 3, 0.8, (190, 130, 610, 510))
    # bed
    rrect(c, 160, 640, 1300, 760, 24, P('#2d3f7a'))
    rrect(c, 160, 600, 1300, 680, 30, P('#e6ebf5'))
    rrect(c, 200, 560, 420, 640, 30, P('#ffffff'))
    rrect(c, 140, 470, 190, 860, 12, P('#3a2a1e'))
    # nightstand
    rrect(c, 1380, 640, 1720, 900, 14, P('#3a2a1e'))
    rrect(c, 1360, 620, 1740, 660, 10, P('#4a3626'))
    if lamp > 0:
        c.drawRect(skia.Rect(0, 0, W, H), P(shader=rad(1560, 560, 900, [('#ffe9a8', 0.35 * lamp), ('#ffe9a8', 0)])))


def hall(c, st):
    vgrad(c, ['#0a1a4a', '#16307a', '#0a1230'])
    for i in range(7):   # gold pillars / panels
        x = 140 + i * 280
        c.drawRect(skia.Rect(x, 80, x + 40, 640), P(GOLD, 0.25))
    c.drawRect(skia.Rect(0, 600, W, 700), P(shader=lin(0, 600, 0, 700, ['#3a2a6a', '#1d1640'])))
    # flowers along the stage edge
    rr = random.Random(4)
    for i in range(40):
        x = 40 + i * 47
        c.drawCircle(x, 640 + rr.uniform(-10, 10), 22, P(['#ffd21f', '#ff8fb0', '#ffffff'][i % 3], 0.9))


def audience(c, st, y0=930, a=1.0):
    rr = random.Random(9)
    for row in range(3):
        for k in range(26):
            x = k * 76 + (row % 2) * 38 - 10
            y = y0 + row * 60 + math.sin(st * 2 + k) * 2
            r = 30 + rr.uniform(-3, 3)
            col_ = mix('#0b0f22', '#24306a', row * 0.3)
            c.drawCircle(x, y - 40, r * 0.7, P(col_, a))
            rrect(c, x - r, y - 10, x + r, y + 80, r * 0.6, P(col_, a))


def lab(c):
    vgrad(c, ['#dff3ff', '#a9d6f5', '#7fb6e0'])
    for i in range(5):
        c.drawRect(skia.Rect(100 + i * 380, 110, 300 + i * 380, 420), P('#ffffff', 0.35))
    rrect(c, 0, 690, W, 760, 6, P('#e9eef5'))
    c.drawRect(skia.Rect(0, 760, W, H), P('#5b6b82'))


def flask(c, x, y, s=1.0, col_='#39d27a'):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-20, -140)
    p.lineTo(20, -140)
    p.lineTo(20, -70)
    p.lineTo(80, 0)
    p.lineTo(-80, 0)
    p.lineTo(-20, -70)
    p.close()
    c.drawPath(p, P('#ffffff', 0.55))
    q = skia.Path()
    q.moveTo(-50, -35)
    q.lineTo(50, -35)
    q.lineTo(80, 0)
    q.lineTo(-80, 0)
    q.close()
    c.drawPath(q, P(col_, 0.9))
    c.drawPath(p, P('#ffffff', 0.9, stroke=5))
    c.restore()


# ======================= OPEN =======================
def scene_open(C):
    def A(c, t, st):
        hall(c, st)
        c.save()
        cam(c, 960, 480, 1.0 + 0.03 * st)
        text(c, 'THE VERY TOP OF', 960, 330, 96, 'anton', '#ffffff', eout(st / 0.4), shadow=0.5)
        text(c, 'SCIENCE', 960, 560, 230, 'anton', YEL, eout((st - 0.2) / 0.4), stroke=12, stroke_col=INK, shadow=0.5)
        c.restore()
        audience(c, st)
        vignette(c, 0.5)
    return lambda c, t: run_shots(c, t, [(0, A)])


# ======================= LEVEL 10 =======================
def scene_c1(C):
    def A(c, t, st):   # line 0: phone rings at 2 AM, Sweden
        c.save()
        cam(c, 1300, 600, 1.0 + 0.05 * st)
        bedroom(c, st, lamp=0.0)
        person(c, 760, 610, 300, rot=-90)          # asleep under the covers
        rrect(c, 640, 590, 1300, 660, 30, P('#e6ebf5'))
        ring = st if st > 0.6 else 0.0
        jit = math.sin(st * 60) * 4 if ring else 0
        phone(c, 1560 + jit, 560, 0.9, ring=ring, screen='#1f8a4c' if ring else '#10131c')
        c.restore()
        a = eout(clamp((st - 0.3) / 0.3))
        rrect(c, 620, 110, 1300, 290, 30, P('#05070d', 0.75 * a))
        text(c, '2:00 AM', 960, 250, 150, 'anton', '#ff5a4f', a)
        if st > 1.6:
            label(c, 'CALLER: SWEDEN', 1220, 880, 64, eout((st - 1.6) / 0.3), color=YEL)
        vignette(c, 0.5)

    def B(c, t, st):   # line 1: this is level 10
        c.save()
        cam(c, 1300, 600, 1.08 + 0.03 * st)
        bedroom(c, st)
        person(c, 760, 610, 300, rot=-90)
        rrect(c, 640, 590, 1300, 660, 30, P('#e6ebf5'))
        phone(c, 1560 + math.sin(st * 60) * 4, 560, 0.9, ring=st + 2)
        c.restore()
        fill(c, INK, 0.35)
        big_num(c, 'LEVEL 10', 960, 470, 230, eout(st / 0.3), sc=0.8 + 0.2 * back(clamp(st / 0.4)))
        label(c, 'THE TOP OF SCIENCE', 960, 640, 70, eout((st - 0.3) / 0.4))
        vignette(c, 0.5)

    def Cs(c, t, st):  # line 2: one winner slept through it; you almost do too
        c.save()
        cam(c, 900, 600, 1.15 + 0.04 * st)
        bedroom(c, st)
        reach = eout(clamp((st - 1.6) / 0.8))
        person(c, 760, 610, 300, rot=-90, pose=dict(DEFAULT_POSE, rarm=lerp(-8, -150, reach), rarm2=lerp(-2, -170, reach)))
        rrect(c, 640, 590, 1300, 660, 30, P('#e6ebf5'))
        phone(c, 1560 + math.sin(st * 60) * 4, 560, 0.9, ring=st + 4)
        c.restore()
        for k in range(3):
            ph = (st * 0.6 + k / 3) % 1.0
            text(c, 'Z', 620 + ph * 160 + k * 20, 430 - ph * 220, 70 + 40 * ph, 'anton', '#ffffff', (1 - ph) * (1 - reach))
        label(c, 'ONE WINNER SLEPT THROUGH IT', 960, 200, 64, eout(st / 0.4), color=YEL)
        vignette(c, 0.5)

    def D(c, t, st):   # line 3: you've won; the world finds out in minutes
        vgrad(c, NIGHT)
        c.drawRect(skia.Rect(0, 0, W, H), P(shader=rad(700, 520, 700, [('#2d4fa3', 0.6), ('#0b1230', 0)])))
        c.save()
        cam(c, 700, 520, 1.0 + 0.04 * st)
        phone(c, 640, 540, 2.3, screen='#1f8a4c')
        text(c, 'STOCKHOLM', 640, 340, 40, 'black', '#ffffff')
        c.drawCircle(640, 520, 70, P('#ffffff', 0.25))
        k = back(clamp((st - 0.4) / 0.35))
        if k > 0:
            c.save()
            c.translate(860, 300)
            c.scale(k, k)
            rrect(c, -30, -90, 470, 60, 40, P('#ffffff'))
            p = skia.Path()
            p.moveTo(20, 50)
            p.lineTo(-40, 110)
            p.lineTo(90, 55)
            c.drawPath(p, P('#ffffff'))
            text(c, "YOU'VE WON.", 220, 20, 84, 'anton', INK)
            c.restore()
        c.restore()
        g = clamp((st - 1.5) / 1.4)
        if g > 0:
            cx, cy, R = 1440, 560, 200
            c.drawCircle(cx, cy, R, P('#1d4fa8', g))
            c.drawCircle(cx, cy, R, P('#9fc4ff', g, stroke=5))
            rr = random.Random(2)
            for i in range(40):
                ang = rr.uniform(0, 6.28)
                rad_ = R * math.sqrt(rr.random()) * 0.9
                on = rr.random() < g
                c.drawCircle(cx + math.cos(ang) * rad_, cy + math.sin(ang) * rad_, 9, P(YEL if on else '#3a5fa8', g))
            text(c, 'THE WORLD FINDS OUT', cx, cy + R + 80, 58, 'anton', '#ffffff', g)
        vignette(c, 0.5)

    def E(c, t, st):   # lines 4-5: guess the average age -> 58
        vgrad(c, SKY)
        s5 = t - C.L(5)
        c.save()
        cam(c, 960, 520, 1.0 + 0.04 * st)
        if s5 < -0.05:
            text(c, 'AVERAGE AGE OF A', 960, 250, 84, 'anton', '#ffffff', eout(st / 0.4), shadow=0.5)
            text(c, 'SCIENCE NOBEL WINNER', 960, 360, 84, 'anton', '#ffffff', eout((st - 0.15) / 0.4), shadow=0.5)
            n = 20 + int((st * 23) % 60)
            big_num(c, '%d?' % n, 960, 680, 260, 0.9)
            label(c, 'GUESS', 960, 860, 64, eout((st - 0.8) / 0.3), color=INK, bg=YEL)
        else:
            text(c, 'AVERAGE AGE', 960, 260, 90, 'anton', '#ffffff', 1.0, shadow=0.5)
            big_num(c, '58', 960, 720, 420, eout(s5 / 0.2), sc=0.7 + 0.3 * back(clamp(s5 / 0.35)))
        c.restore()
        vignette(c, 0.4)

    def F(c, t, st):   # line 6: decades of failed experiments, since the plastic microscope
        lab(c)
        c.save()
        cam(c, 960, 600, 1.0 + 0.05 * st)
        for i, colr in enumerate(['#39d27a', '#ff8f3a', '#b56bff', '#2bb3c0', '#ff4f5e']):
            flask(c, 300 + i * 200, 690, 1.0, colr)
        toy_microscope(c, 1480, 690, 1.5)
        person(c, 1250, 760, 330, pose=dict(DEFAULT_POSE, larm=60, larm2=40))
        c.restore()
        for k in range(12):   # failed runs
            kk = back(clamp((st - 0.3 - k * 0.22) / 0.3))
            if kk <= 0:
                continue
            x = 220 + (k % 6) * 150
            y = 220 + (k // 6) * 150
            c.save()
            c.translate(x, y)
            c.scale(kk, kk)
            c.drawLine(-45, -45, 45, 45, P('#e0463d', stroke=18))
            c.drawLine(45, -45, -45, 45, P('#e0463d', stroke=18))
            c.restore()
        label(c, 'DECADES OF "NOPE."', 1450, 230, 64, eout((st - 1.2) / 0.4), color=YEL)
        vignette(c, 0.35)

    def G(c, t, st):   # line 7: December, Stockholm, ~1,500 watch you bow
        hall(c, st)
        c.save()
        cam(c, 960, 560, 1.06 - 0.04 * st)
        bow = ss(1.6, 2.4, st) * (1 - ss(3.4, 3.8, st))
        person(c, 1300, 640, 300, rot=-bow * 14, shadow=True)
        c.restore()
        audience(c, st)
        n = int(1500 * eio(clamp((st - 0.6) / 2.0)))
        big_num(c, '{:,}'.format(n), 620, 330, 170, eout(st / 0.3))
        text(c, 'PEOPLE WATCHING', 620, 420, 60, 'black', '#ffffff', eout((st - 0.2) / 0.3), shadow=0.5)
        vignette(c, 0.45)

    def Hm(c, t, st):  # line 8: gold medal and diploma
        hall(c, st)
        fill(c, INK, 0.45)
        k1 = back(clamp((st - 0.1) / 0.4))
        if k1 > 0:
            medal(c, 760, 600, 190 * k1, spin=max(0.0, 2.4 - st * 3.2))
        k2 = back(clamp((st - 0.7) / 0.4))
        if k2 > 0:
            diploma(c, 1260, 560, k2, rot=6)
        text(c, 'GOLD MEDAL', 760, 900, 72, 'anton', YEL, eout((st - 0.3) / 0.3), shadow=0.5)
        text(c, 'DIPLOMA', 1260, 900, 72, 'anton', '#ffffff', eout((st - 0.9) / 0.3), shadow=0.5)
        vignette(c, 0.45)

    def I(c, t, st):   # line 9: prize money tops a million dollars, if you don't have to share it
        vgrad(c, ['#0f3b2a', '#1b6a47', '#0b2a1d'])
        split = ss(2.0, 2.6, st)
        rows = int(clamp(st / 1.4) * 14)
        for side in range(3):
            if side > 0 and split <= 0:
                continue
            cx = lerp(820, [560, 940, 1320][side], split) if side == 0 else [560, 940, 1320][side]
            n = rows if side == 0 else int(rows * split)
            sc_ = lerp(1.0, 0.75, split)
            for j in range(n if side == 0 else int(14 * split)):
                y = 820 - j * 26 * sc_
                rrect(c, cx - 170 * sc_, y - 22 * sc_, cx + 170 * sc_, y, 6, P('#5fd18a'))
                rrect(c, cx - 170 * sc_, y - 22 * sc_, cx + 170 * sc_, y, 6, P('#1f7a49', stroke=3))
                c.drawRect(skia.Rect(cx - 30 * sc_, y - 22 * sc_, cx + 30 * sc_, y), P('#e9f7ee'))
            if side > 0 or split > 0:
                person(c, cx, 880, 160, alpha=split if side > 0 else 1.0, band=side == 0)
        if split < 0.5:
            big_num(c, '$1,000,000+', 820, 260, 150, eout(st / 0.3) * (1 - split * 2))
        else:
            big_num(c, 'SPLIT UP TO 3 WAYS', 820, 300, 104, (split - 0.5) * 2)
        vignette(c, 0.4)

    def J(c, t, st):   # line 10: this week, the prize turned 125
        hall(c, st)
        fill(c, INK, 0.3)
        y = int(lerp(1901, 2026, eio(clamp((st - 0.2) / 1.6))))
        text(c, '1901', 520, 360, 120, 'anton', '#ffffff', eout(st / 0.3), shadow=0.5)
        c.drawLine(700, 320, 1220, 320, P(YEL, eout(st / 0.5), stroke=10))
        text(c, str(y), 1400, 360, 120, 'anton', YEL if y >= 2026 else '#ffffff', eout(st / 0.3), shadow=0.5)
        k = back(clamp((st - 1.6) / 0.4))
        if k > 0:
            c.save()
            c.translate(960, 640)
            c.scale(k, k)
            big_num(c, '125 YEARS', 0, 60, 220)
            c.restore()
        audience(c, st, 1010)
        vignette(c, 0.45)

    def K(c, t, st):   # line 11: the plastic microscope is in your pocket
        hall(c, st)
        c.drawRect(skia.Rect(0, 0, W, H), P(shader=rad(960, 520, 700, [('#fff1c2', 0.35), ('#fff1c2', 0)])))
        c.save()
        cam(c, 980, 520, 1.25 + 0.12 * eio(clamp(st / 2.5)))
        person(c, 960, 900, 560, pose=dict(DEFAULT_POSE, larm=30, larm2=10))
        # jacket pocket with the toy microscope peeking out
        medal(c, 925, 575, 30)
        c.drawCircle(990, 580, 70, P('#fff1c2', 0.35, blur=18))
        toy_microscope(c, 992, 628, 0.3, rot=-14)
        rrect(c, 958, 620, 1022, 690, 10, P('#4a5263'))
        c.restore()
        vignette(c, 0.45)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cs), (C.cut(3), D), (C.cut(4), E), (C.cut(6), F), (C.cut(7), G),
             (C.cut(8), Hm), (C.cut(9), I), (C.cut(10), J), (C.cut(11), K)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= CLOSE =======================
def scene_close(C):
    def A(c, t, st):
        hall(c, st)
        fill(c, INK, 0.5)
        text(c, 'WORTH DECADES?', 960, 260, 120, 'anton', '#ffffff', eout(st / 0.4), shadow=0.5)
        text(c, 'NEXT: EVERY LEVEL OF A', 960, 440, 70, 'black', YEL, eout((st - 0.3) / 0.4))
        text(c, 'SCIENTIST', 960, 620, 180, 'anton', '#ffffff', eout((st - 0.4) / 0.4), shadow=0.5)
        k = back(clamp((st - 0.8) / 0.4))
        if k > 0:
            c.save()
            c.translate(960, 780)
            c.scale(k, k)
            rrect(c, -210, -54, 210, 50, 16, P('#e0463d'))
            text(c, 'SUBSCRIBE', 0, 18, 56, 'black', '#ffffff')
            c.restore()
        fill(c, '#000000', ss(C.dur - 0.6, C.dur, t))
    return lambda c, t: run_shots(c, t, [(0, A)])


BUILDERS = dict(open=scene_open, c1=scene_c1, close=scene_close)
