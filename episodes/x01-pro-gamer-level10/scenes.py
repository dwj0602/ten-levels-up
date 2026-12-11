"""Extra Short x01 - Level 10 of being a pro gamer (The Game Awards named the best esports player, Dec 10 2026).

Line map for c1 (level 10, "The World Stage"):
 0 awards show last night            1 this is level 10              2 12-14 hours a day
 3 family calls it playing games      4 packed arena, lights down     5 guess how many watch
 6 almost 7 million                   7 all watching your hands       8 careers 3-4 years
 9 hands fast, not forever           10 slowing around 24            11 give up your teens?
"""
import math
import random

from engine import *
from scenekit import *

INK = '#05070d'
PURPLE = '#7a5cff'
PINK = '#ff4fd8'
TEAL = '#38c6d9'
NIGHT = ['#120a2a', '#2a0f4a', '#0a0518']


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


def arena_bg(c, st, beams=1.0):
    vgrad(c, NIGHT, [0, 0.55, 1])
    for i in range(6):
        sway = 25 * math.sin(st * 0.8 + i)
        beam(c, 160 + i * 320, -40, 90 + sway, 1100, 9, 0.12 * beams, color=[PURPLE, PINK, TEAL][i % 3])


def crowd(c, st, y0=900, a=1.0, seed=0):
    for k in range(46):
        rnd = random.Random(k + seed * 100)
        hx = rnd.uniform(-20, W + 20)
        hy = y0 + rnd.uniform(-30, 40) + 6 * math.sin(st * 6 + k)
        r = rnd.uniform(26, 40)
        c.drawCircle(hx, hy, r, P('#05030c', a))
        c.drawRect(skia.Rect(hx - r - 4, hy + 20, hx + r + 4, H), P('#05030c', a))


def screen(c, x0, y0, x1, y1, st, a=1.0):
    rrect(c, x0 - 14, y0 - 14, x1 + 14, y1 + 14, 18, P('#0b0f1a', a))
    rrect(c, x0, y0, x1, y1, 12, P(shader=lin(x0, y0, x1, y1, [TEAL, PURPLE, PINK]), a=a))
    for i in range(5):
        yy = y0 + (y1 - y0) * (0.2 + 0.15 * i)
        xx = x0 + (x1 - x0) * (0.5 + 0.35 * math.sin(st * 1.7 + i * 1.3))
        c.drawCircle(xx, yy, 10, P('#ffffff', 0.55 * a))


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


def monitor(c, x, y, w, h, st, a=1.0):
    rrect(c, x - w / 2 - 12, y - h - 12, x + w / 2 + 12, y + 12, 14, P('#1a1e29', a))
    rrect(c, x - w / 2, y - h, x + w / 2, y, 8, P(shader=lin(x - w / 2, y - h, x + w / 2, y, ['#1d6fd6', PURPLE, PINK]), a=a))
    for i in range(4):
        xx = x - w / 2 + w * (0.5 + 0.4 * math.sin(st * 2.2 + i * 1.7))
        yy = y - h + h * (0.25 + 0.17 * i)
        c.drawCircle(xx, yy, 8, P('#ffffff', 0.7 * a))
    c.drawRect(skia.Rect(x - 14, y + 12, x + 14, y + 60), P('#2a2f3d', a))
    rrect(c, x - 90, y + 56, x + 90, y + 72, 8, P('#2a2f3d', a))


# ======================= OPEN =======================
def scene_open(C):
    def A(c, t, st):
        arena_bg(c, st)
        c.save()
        cam(c, 960, 480, 1.0 + 0.03 * st)
        text(c, 'THE VERY TOP OF', 960, 330, 96, 'anton', '#ffffff', eout(st / 0.4), shadow=0.5)
        text(c, 'PRO GAMING', 960, 540, 210, 'anton', YEL, eout((st - 0.2) / 0.4), stroke=12, stroke_col=INK, shadow=0.5)
        c.restore()
        crowd(c, st, 960)
        vignette(c, 0.5)
    return lambda c, t: run_shots(c, t, [(0, A)])


# ======================= LEVEL 10 =======================
def scene_c1(C):
    def A(c, t, st):   # lines 0-1: awards show, level 10
        arena_bg(c, st)
        c.save()
        cam(c, 960, 700, 1.0 + 0.02 * st)
        # stage
        c.drawRect(skia.Rect(0, 700, W, H), P(shader=lin(0, 700, 0, 900, ['#24124a', '#0a0518'])))
        c.drawOval(skia.Rect(560, 660, 1360, 760), P(YEL, 0.10))
        beam(c, 960, -60, 90, 860, 11, 0.30, color='#fff4d6')
        k = pop(st, 1.6, 0.5)
        person(c, 860, 700, 360, pose=POSE_REACH if k > 0.6 else None)
        rrect(c, 960, 600, 1100, 700, 10, P('#2a2f3d'))
        rrect(c, 950, 590, 1110, 612, 8, P('#3a4152'))
        trophy(c, 1030, 556, 0.9, glow=0.6 + 0.4 * math.sin(st * 3))
        c.restore()
        if t < C.L(1) - 0.2:
            a = eout(clamp((st - 1.8) / 0.4))
            rrect(c, 560, 120, 1360, 240, 24, P('#0b0f1a', 0.85 * a))
            text(c, 'BEST ESPORTS PLAYER', 960, 202, 72, 'anton', YEL, a)
        else:
            s1 = t - C.L(1)
            big_num(c, 'LEVEL 10', 960, 210, 150, eout(s1 / 0.3), sc=0.8 + 0.2 * back(clamp(s1 / 0.4)))
            a1 = eout((s1 - 0.3) / 0.4)
            rrect(c, 620, 248, 1300, 318, 20, P('#0b0f1a', 0.8 * a1))
            text(c, 'THE TOP OF PRO GAMING', 960, 302, 56, 'black', '#ffffff', a1)
        crowd(c, st, 960)
        vignette(c, 0.5)

    def B(c, t, st):   # lines 2-3: practice 12-14 h a day, "still playing games"
        vgrad(c, ['#141a2e', '#0a0d18'])
        c.save()
        cam(c, 900, 700, 1.0 + 0.015 * st)
        # window with moving moon / sun to show the hours passing
        rrect(c, 120, 220, 480, 560, 16, P('#0b1020'))
        ph = (st * 0.5) % 1.0
        sky = mix('#3b7bd6', '#0b1230', 0.5 + 0.5 * math.sin(st * 1.2))
        rrect(c, 135, 235, 465, 545, 10, P(sky))
        c.save()
        c.clipRect(skia.Rect(135, 235, 465, 545))
        c.drawCircle(160 + ph * 290, 480 - 190 * math.sin(ph * math.pi), 32, P('#fff1a6'))
        c.restore()
        c.drawRect(skia.Rect(296, 235, 304, 545), P('#0b1020'))
        c.drawRect(skia.Rect(135, 386, 465, 394), P('#0b1020'))
        # door, ajar, light spilling in
        c.drawRect(skia.Rect(1640, 330, 1820, 900), P('#0b0e16'))
        c.drawRect(skia.Rect(1650, 340, 1700, 900), P('#ffe7a6', 0.55))
        c.drawRect(skia.Rect(1700, 340, 1810, 900), P('#2a2230'))
        # desk + monitor + player
        rrect(c, 520, 700, 1400, 730, 8, P('#3a2a20'))
        c.drawRect(skia.Rect(560, 730, 590, 900), P('#2a1e17'))
        c.drawRect(skia.Rect(1330, 730, 1360, 900), P('#2a1e17'))
        monitor(c, 1000, 600, 420, 250, st)
        rrect(c, 650, 520, 690, 760, 14, P('#e0463d'))
        rrect(c, 680, 700, 860, 730, 12, P('#e0463d'))
        c.drawRect(skia.Rect(760, 730, 776, 860), P('#2a2f3d'))
        rrect(c, 690, 856, 850, 868, 6, P('#2a2f3d'))
        person(c, 760, 860, 330, pose=POSE_SIT, back=False)
        controller(c, 860, 690, 0.32)
        c.restore()
        # clock counter
        hrs = int(lerp(0, 14, eio(clamp((st - 0.3) / 2.2))))
        a2 = 1 - ss(C.L(3) - 0.3, C.L(3), t)
        if a2 > 0:
            rrect(c, 1180, 160, 1620, 470, 26, P('#0b0f1a', 0.85 * a2))
            text(c, 'PRACTICE', 1400, 240, 56, 'black', '#ffffff', a2)
            big_num(c, '12-14' if hrs >= 12 else str(hrs), 1400, 390, 150, a2)
            text(c, 'HOURS A DAY', 1400, 450, 44, 'black', YEL, a2)
        if t > C.L(3) - 0.3:
            s3 = t - C.L(3)
            k = back(clamp((s3 + 0.1) / 0.4))
            c.save()
            c.translate(1300, 230)
            c.scale(k, k)
            rrect(c, -290, -110, 290, 110, 40, P('#ffffff'))
            p = skia.Path()
            p.moveTo(200, 90)
            p.lineTo(340, 170)
            p.lineTo(110, 105)
            c.drawPath(p, P('#ffffff'))
            text(c, '"STILL PLAYING', 0, -12, 62, 'anton', '#14254f')
            text(c, 'GAMES?"', 0, 64, 62, 'anton', '#14254f')
            c.restore()
        vignette(c, 0.45)

    def Cw(c, t, st):  # line 4: walk into a packed arena, lights go down
        dark = ss(1.6, 2.6, st)
        arena_bg(c, st, beams=1.0 - 0.6 * dark)
        c.save()
        cam(c, 960, 600, 1.0 + 0.05 * st)
        screen(c, 380, 220, 1180, 540, st, a=1.0)
        c.drawRect(skia.Rect(0, 640, W, H), P(shader=lin(0, 640, 0, 900, ['#24124a', '#0a0518'])))
        for i, x in enumerate((520, 680, 880, 1040)):
            rrect(c, x - 60, 600, x + 60, 640, 8, P('#1a1e29'))
        x = lerp(220, 860, eout(clamp(st / 2.4)))
        person(c, x, 760, 300, pose=pose_walk(st) if st < 2.4 else None)
        c.restore()
        fill(c, '#000000', 0.35 * dark)
        beam(c, 860, -60, 90, 900, 8, 0.35 * dark, color='#fff4d6')
        crowd(c, st, 950, seed=2)
        vignette(c, 0.55)

    def D(c, t, st):   # lines 5-7: guess the viewers, almost 7 million, watching your hands
        arena_bg(c, st, 0.6)
        if t < C.L(6) - 0.15:
            k = back(clamp((st - 0.2) / 0.4))
            text(c, 'HOW MANY WATCH', 960, 230, 84, 'anton', '#ffffff', eout(st / 0.4))
            text(c, 'THE BIGGEST FINAL LIVE?', 960, 320, 64, 'black', TEAL, eout((st - 0.2) / 0.4))
            big_num(c, '?', 960, 680, 320, eout(st / 0.4), sc=0.7 + 0.3 * k)
        elif t < C.L(7) - 0.15:
            s6 = t - C.L(6)
            n = int(lerp(0, 6941610, eio(clamp(s6 / 1.8))))
            text(c, 'PEAK LIVE VIEWERS', 960, 230, 70, 'black', '#ffffff', eout(s6 / 0.3))
            big_num(c, '{:,}'.format(n), 960, 520, 200, 1.0)
            if s6 > 1.9:
                text(c, 'ALMOST 7 MILLION, AT ONCE', 960, 680, 70, 'anton', YEL, eout((s6 - 1.9) / 0.3))
            for i in range(60):
                rnd = random.Random(i)
                xx, yy = rnd.uniform(80, 1840), rnd.uniform(760, 880)
                if rnd.random() < clamp(s6 / 1.8):
                    person_icon = (xx, yy)
                    c.drawCircle(xx, yy - 26, 13, P('#c9d2dc', 0.6))
                    rrect(c, xx - 17, yy - 10, xx + 17, yy + 26, 12, P('#c9d2dc', 0.6))
        else:
            s7 = t - C.L(7)
            fill(c, '#06040c', 0.6)
            beam(c, 960, -80, 90, 900, 14, 0.35, color='#fff4d6')
            c.save()
            cam(c, 960, 560, 1.0 + 0.06 * s7)
            controller(c, 960, 560, 1.5)
            # thumbs
            for sx in (-1, 1):
                c.drawOval(skia.Rect(960 + sx * 200 - 60, 470, 960 + sx * 200 + 60, 560), P('#9aa3b2'))
            c.restore()
            for i in range(14):
                ang = i / 14 * 2 * math.pi + s7 * 0.2
                ex, ey = 960 + 760 * math.cos(ang), 540 + 330 * math.sin(ang)
                if 60 < ex < 1860 and 120 < ey < 860 and not (ex < 600 and ey < 160):
                    c.drawOval(skia.Rect(ex - 26, ey - 14, ex + 26, ey + 14), P('#ffffff', 0.85))
                    c.drawCircle(ex + 6 * math.cos(ang + math.pi), ey + 4 * math.sin(ang + math.pi), 9, P('#14254f'))
        vignette(c, 0.5)

    def E(c, t, st):   # line 8: the catch, careers 3-4 years
        vgrad(c, ['#1a1030', '#0a0518'])
        text(c, "HERE'S THE CATCH", 960, 200, 100, 'anton', '#ff6b5a', eout(st / 0.3), shadow=0.5)
        x0, x1, y = 200, 1720, 560
        a = eout(clamp((st - 0.5) / 0.4))
        rrect(c, x0, y - 26, x1, y + 26, 26, P('#2a2f3d', a))
        years = 15
        for i in range(years + 1):
            xx = lerp(x0, x1, i / years)
            c.drawRect(skia.Rect(xx - 2, y + 34, xx + 2, y + 54), P('#8b93a6', a))
        k = eout(clamp((st - 1.2) / 1.2))
        seg = lerp(x0, x0 + (x1 - x0) * 4 / years, k)
        rrect(c, x0, y - 26, seg, y + 26, 26, P(YEL, a))
        text(c, 'A WHOLE CAREER', 960, 420, 60, 'black', '#ffffff', a)
        if st > 2.4:
            text(c, '3-4 YEARS', x0 + (x1 - x0) * 2 / years, y + 150, 90, 'anton', YEL, eout((st - 2.4) / 0.3))
            text(c, '...THEN WHAT?', 1350, y + 150, 64, 'black', '#c9d2dc', eout((st - 2.8) / 0.3))
        vignette(c, 0.45)

    def F(c, t, st):   # lines 9-10: hands fast, slowing down around 24
        vgrad(c, ['#0f1a2e', '#070b14'])
        if t < C.L(10) - 0.15:
            c.save()
            cam(c, 960, 520, 1.0 + 0.04 * st)
            controller(c, 960, 520, 1.6)
            c.restore()
            for i in range(8):
                ph = (st * 2.6 + i * 0.37) % 1.0
                x = 960 + 520 * math.cos(i * 0.8) * ph
                y = 520 + 300 * math.sin(i * 0.8) * ph
                c.drawLine(960 + (x - 960) * 0.6, 520 + (y - 520) * 0.6, x, y, P(YEL, 1 - ph, stroke=8))
            text(c, 'FAST.', 960, 200, 110, 'anton', '#ffffff', eout(st / 0.3), shadow=0.5)
            if st > 1.3:
                text(c, 'NOT FOREVER.', 960, 860, 90, 'anton', '#ff6b5a', eout((st - 1.3) / 0.3), shadow=0.5)
        else:
            s = t - C.L(10)
            ax0, ax1, ay0, ay1 = 300, 1660, 220, 760
            a = eout(clamp(s / 0.4))
            c.drawLine(ax0, ay1, ax1, ay1, P('#8b93a6', a, stroke=5))
            c.drawLine(ax0, ay0, ax0, ay1, P('#8b93a6', a, stroke=5))
            text(c, 'SPEED', ax0 - 30, ay0 + 10, 44, 'black', '#c9d2dc', a, align='right')
            text(c, 'AGE', ax1, ay1 + 80, 44, 'black', '#c9d2dc', a, align='right')
            for ag in (16, 24, 32, 40):
                xx = lerp(ax0, ax1, (ag - 16) / 28)
                text(c, str(ag), xx, ay1 + 64, 48, 'anton', YEL if ag == 24 else '#c9d2dc', a)
            k = eout(clamp((s - 0.4) / 2.2))
            p = skia.Path()
            for j in range(0, 101):
                u = j / 100
                if u > k:
                    break
                ag = 16 + 28 * u
                v = 0.92 - (0.0 if ag < 24 else 0.022 * (ag - 24)) - (0.10 * ((24 - ag) / 8) ** 2 if ag < 24 else 0)
                xx, yy = lerp(ax0, ax1, u), lerp(ay1, ay0, v)
                if j == 0:
                    p.moveTo(xx, yy)
                else:
                    p.lineTo(xx, yy)
            c.drawPath(p, P(YEL, a, stroke=12))
            if k > 0.3:
                xx = lerp(ax0, ax1, 8 / 28)
                c.drawLine(xx, ay0 - 10, xx, ay1, P('#ff6b5a', 0.8, stroke=4))
                pill(c, 'SLOWING STARTS ~24', xx + 30, 560, 48, bg='#2a1020', align='left', accent='#ff6b5a')
        vignette(c, 0.45)

    def G(c, t, st):   # line 11: would you give up your teens?
        arena_bg(c, st, 0.8)
        c.save()
        cam(c, 960, 600, 1.0 + 0.04 * st)
        beam(c, 960, -60, 90, 900, 9, 0.4, color='#fff4d6')
        c.drawOval(skia.Rect(760, 790, 1160, 860), P('#fff4d6', 0.15))
        person(c, 960, 830, 380)
        c.restore()
        for i, (lab, sub, col, x) in enumerate((('GO PRO', 'TRADE YOUR TEENS', YEL, 420),
                                               ('KEEP IT FUN', 'NO STAGE, NO CLOCK', TEAL, 1500))):
            k = back(clamp((st - 0.3 - i * 0.4) / 0.35))
            if k <= 0:
                continue
            c.save()
            c.translate(x, 440)
            c.scale(k, k)
            rrect(c, -300, -130, 300, 130, 26, P('#0b0f1a', 0.92))
            rrect(c, -300, -130, 300, 130, 26, P(col, stroke=6))
            text(c, lab, 0, 10, fit(lab, 100, 520), 'anton', col)
            text(c, sub, 0, 80, 40, 'black', '#ffffff')
            c.restore()
        crowd(c, st, 970, seed=3)
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(2), B), (C.cut(4), Cw), (C.cut(5), D), (C.cut(8), E), (C.cut(9), F), (C.cut(11), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= CLOSE =======================
def scene_close(C):
    def A(c, t, st):
        arena_bg(c, st)
        text(c, 'GO PRO OR KEEP IT FUN?', 960, 260, 100, 'anton', '#ffffff', eout(st / 0.4), shadow=0.5)
        text(c, 'NEXT: EVERY LEVEL OF A', 960, 440, 70, 'black', YEL, eout((st - 0.3) / 0.4))
        text(c, 'PRO GAMER', 960, 620, 180, 'anton', '#ffffff', eout((st - 0.4) / 0.4), shadow=0.5)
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
