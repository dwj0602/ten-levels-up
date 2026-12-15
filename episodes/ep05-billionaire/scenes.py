"""Episode 5 - every level of a billionaire. Props and helpers live in props.py (same folder).

Story: you and your best friend Jo start with a lemonade stand. You turn down $50 million, the money runs out and Jo
walks away; you rebuild, go public, and at the top your first dollar (taped above your bed since Level 1) and Jo come
back.
"""
from props import *

_cache = {}


def cached(key, fn):
    if key not in _cache:
        _cache[key] = layer(W, H, fn)
    return _cache[key]


def tline(C, i, frac):
    """time at a fraction of line i (for word-timed pops)."""
    return C.L(i) + C.ld[i] * frac


def flash(c, st, d=0.35, color='#ffffff'):
    if 0 <= st < d:
        fill(c, color, 0.7 * (1 - st / d))


def money_counter(c, v, x, y, size, a=1.0, color=GOLD, prefix='$'):
    big_num(c, prefix + '{:,}'.format(int(v)), x, y, size, a=a, color=color)


def night_money_bg(c, st, k=1.0):
    vgrad(c, ['#0d1430', '#16204a', '#0a0f24'], [0, 0.55, 1])
    c.drawCircle(960, 560, 820, P(shader=rad(960, 560, 820, [(GOLD, 0.16 * k), (GOLD, 0)])))


def you_kid(c, x, y, h=300, st=0.0, pose=None, flip=False, shadow=True):
    person(c, x, y, h, kid=True, pose=pose, flip=flip, shadow=shadow)


def jo_kid(c, x, y, h=300, st=0.0, pose=None, flip=True, shadow=True):
    person(c, x, y, h, kid=True, body=JO, band=False, pose=pose, flip=flip, shadow=shadow)


def phone_msgs(msgs, who='JO', st=0.0, t0s=None, size=32):
    """phone screen with a header and message bubbles appearing at the given times."""
    def scr(cc):
        vgrad(cc, ['#141824', '#0d1019'], x0=-136, y0=-286, x1=136, y1=286)
        cc.drawCircle(-90, -230, 26, P(JO if who == 'JO' else GRAY))
        text(cc, who, -54, -218, 34, 'black', '#ffffff', align='left')
        cc.drawLine(-136, -190, 136, -190, P('#2a3040', stroke=2))
        yy = -160
        for i, m in enumerate(msgs):
            if t0s is None or st >= t0s[i]:
                k = clamp((st - (t0s[i] if t0s else 0)) / 0.2)
                yy += msg_bubble(cc, m, -120, yy, 240, size, a=k) + 16
    return scr


def number_ladder(c, up):
    """vertical scale: $1 billion, $100 billion (you), and far above a glowing '?' only one human has reached.
    up = 0 shows the bottom of the ladder, up = 1 has tilted up to the '?'."""
    vgrad(c, ['#05070f', '#141a33'])
    c.save()
    c.translate(0, lerp(0, 400, up))
    c.drawLine(960, -500, 960, 1100, P('#2a3358', stroke=14))
    for (yy, lab, col_) in ((800, '$1 BILLION', '#9aa6bd'), (440, '$100 BILLION', GOLD)):
        c.drawLine(900, yy, 1020, yy, P(col_, stroke=8))
        text(c, lab, 1060, yy + 18, 54, 'anton', col_, align='left')
    person_icon(c, 860, 440, 3.0, GOLD)
    text(c, 'YOU', 820, 452, 40, 'anton', GOLD, align='right')
    for k in range(6):
        yy = 380 - k * 90
        c.drawLine(940, yy, 980, yy, P('#3a4566', stroke=5))
    c.drawCircle(960, -250, 130, P(shader=rad(960, -250, 130, [('#ffffff', 0.9), ('#a8c8ff', 0.25), ('#a8c8ff', 0)])))
    big_num(c, '?', 960, -180, 220, color='#ffffff')
    text(c, 'ONLY 1 HUMAN, EVER', 1120, -235, 50, 'anton', '#cfe0ff', align='left')
    c.restore()


# ======================= OPEN =======================
def title_card(c, st, line2):
    night_money_bg(c, st)
    bill_rain(c, st, n=22, seed=9, a=0.55)
    fill(c, '#0a0f24', 0.35)
    a1 = eout(st / 0.5)
    text(c, 'YOU LIVE EVERY LEVEL OF', 960, 420 + (1 - a1) * 30, 68, 'black', '#ffffff', a1, shadow=0.4)
    size = fit(line2, 178, 1760)
    sc = lerp(1.25, 1.0, eout((st - 0.25) / 0.45))
    a2 = clamp((st - 0.25) / 0.25)
    c.save()
    c.translate(960, 610)
    c.scale(sc, sc)
    text(c, line2, 0, 0, size, 'anton', GOLD, a2, shadow=0.5, stroke=6, stroke_col=INK)
    c.restore()
    for i in range(10):
        on = st > 0.9 + i * 0.16
        x0 = 960 - 5 * 74 + i * 74
        rrect(c, x0, 690, x0 + 62, 708, 4, P(GOLD if on else '#ffffff', 1.0 if on else 0.2))
    text(c, 'LEVEL 1', 960 - 5 * 74, 750, 28, 'bold', '#9aa6bd', clamp(st - 0.8), align='left')
    text(c, 'LEVEL 10', 960 + 5 * 74 - 12, 750, 28, 'bold', '#9aa6bd', clamp(st - 0.8), align='right')


def scene_open(C):
    def A(c, t, st):   # line 0: your phone buzzes, $100 billion
        penthouse_bg(c, st)
        fill(c, '#05070f', 0.35)
        buzz = shake(t, 9 * (1 - ss(0.1, 0.9, st)))
        v = lerp(0, 100e9, eio(clamp((t - tline(C, 0, 0.35)) / 1.6)))

        def scr(cc):
            vgrad(cc, ['#0f1a2e', '#070b14'], x0=-136, y0=-286, x1=136, y1=286)
            text(cc, 'NET WORTH', 0, -150, 38, 'black', '#9aa6bd')
            s_ = '$' + '{:,}'.format(int(v))
            text(cc, s_, 0, -70, fit(s_, 40, 250, 'anton'), 'anton', GOLD)
            growth_chart(cc, -100, 10, 100, 170, clamp(st / 2.5), col=GREEN, a=0.9)
        c.save()
        cam(c, 960, 520, lerp(1.0, 1.12, eio(clamp(st / 3.2))))
        phone(c, 960 + buzz[0], 520 + buzz[1], 1.25, rot=-4, screen=scr, glow=0.8)
        c.restore()
        if st < 1.0:
            for k in range(3):
                r = 300 + ((st * 2 + k / 3) % 1.0) * 200
                c.drawArc(skia.Rect(960 - r, 520 - r, 960 + r, 520 + r), -40, 80, False, P(GOLD, 0.4 * (1 - st), stroke=8))
                c.drawArc(skia.Rect(960 - r, 520 - r, 960 + r, 520 + r), 140, 80, False, P(GOLD, 0.4 * (1 - st), stroke=8))
        k = popk(t, tline(C, 0, 0.8))
        scaled(c, 960, 860, k, lambda: label_box(c, '$100 BILLION', 0, 0, 84, '#14254f', GOLD, f='anton'))

    def B(c, t, st):   # line 1: not a billionaire, a hundred billionaires
        night_money_bg(c, st)
        c.save()
        cam(c, 960, 520, 1.0 + 0.04 * st)
        for i in range(100):
            r_, c_ = divmod(i, 20)
            x = 390 + c_ * 60
            y = 300 + r_ * 92
            kk = popk(st, 0.1 + i * 0.012, 0.25)
            if kk > 0:
                c.save()
                c.translate(x, y)
                c.scale(kk, kk)
                person_icon(c, 0, 0, 2.2, GOLD)
                c.restore()
        c.restore()
        text(c, 'NOT A BILLIONAIRE.', 960, 190, 70, 'anton', '#ffffff', eout(st / 0.3), stroke=5, stroke_col=INK)
        if t > tline(C, 1, 0.45):
            slam(c, '100 BILLIONAIRES', 960, 840, t - tline(C, 1, 0.45), 104, GOLD)

    def Cc(c, t, st):  # line 2: forty years ago, lemonade, fifty cents
        c.save()
        cam(c, 900, 620, 1.12 - 0.05 * eio(clamp(st / 3.3)))
        park_bg(c, st, goal=False)
        lemonade_stand(c, 1000, 620, 0.9, st, sign='50 CENTS')
        you_kid(c, 700, 860, 300, pose=dict(rarm=130 + 15 * math.sin(st * 5), rarm2=150))
        c.restore()
        flash(c, st)
        k = popk(st, 0.25)
        scaled(c, 960, 170, k, lambda: label_box(c, '40 YEARS EARLIER', 0, 0, 56, '#ffffff', '#0b1020', accent=GOLD))

    def D(c, t, st):   # line 3: first dollar still taped to your desk
        vgrad(c, ['#1d1a26', '#0d0b12'])
        c.drawCircle(960, 480, 620, P(shader=rad(960, 480, 620, [(GOLD, 0.18), (GOLD, 0)])))
        c.save()
        cam(c, 960, 470, lerp(1.0, 1.25, eio(clamp(st / 2.6))))
        rrect(c, 360, 640, 1560, 700, 8, P('#5b3f2c'))
        c.drawRect(skia.Rect(360, 700, 1560, 1080), P('#3a2a20'))
        rrect(c, 470, 180, 1450, 620, 12, P('#2a2433'))
        dollar_bill(c, 960, 400, 1.35, rot=-3, tape=True, glow=0.6 + 0.2 * math.sin(st * 3))
        c.restore()
        k = popk(st, 0.6)
        scaled(c, 960, 840, k, lambda: label_box(c, 'YOUR FIRST DOLLAR', 0, 0, 56, '#14254f', GOLD))

    def E(c, t, st):   # lines 4-5: a number only one human has reached; level 10 reveals it
        number_ladder(c, eio(clamp((st - 0.3) / 2.4)))
        if t > C.L(5) - 0.1:
            k = popk(t, C.L(5) - 0.05)
            scaled(c, 960, 600, k, lambda: label_box(c, 'LEVEL 10 REVEALS IT', 0, 0, 64, '#14254f', GOLD, f='anton'))

    def Ttl(c, t, st):
        title_card(c, st, 'BEING A BILLIONAIRE')

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(6), Ttl)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 1: THE LEMONADE STAND =======================
def scene_lemonade(C):
    def A(c, t, st):   # line 0: losing money
        c.save()
        cam(c, 960, 600, 1.0 + 0.04 * st)
        park_bg(c, st)
        lemonade_stand(c, 1060, 600, 1.0, st)
        you_kid(c, 640, 900, 300, pose=dict(larm=20, larm2=40, rarm=-20, rarm2=-40))
        c.restore()
        if st > 1.3:
            stamp(c, 'LOSING MONEY', 960, 230, st - 1.3, size=96, color=RED, rot=-6)

    def B(c, t, st):   # line 1: 50 cents a cup, the lemons cost more
        vgrad(c, ['#fff3c4', '#ffd98a'])
        c.save()
        cam(c, 960, 520, 1.0 + 0.03 * st)
        cup(c, 560, 640, 3.2)
        for i in range(4):
            x = 1250 + (i % 2) * 190
            y = 480 + (i // 2) * 160
            c.drawOval(skia.Rect(x - 95, y - 70, x + 95, y + 70), P(LEMON))
            c.drawOval(skia.Rect(x - 95, y - 70, x + 95, y + 70), P('#d9b400', stroke=6))
            c.drawCircle(x + 92, y, 10, P('#d9b400'))
        c.restore()
        a1 = popk(st, 0.2)
        scaled(c, 560, 830, a1, lambda: label_box(c, 'SELL: 50 CENTS', 0, 0, 60, '#ffffff', GREEN, f='anton'))
        a2 = popk(t, C.L(1) + C.ld[1] * 0.45)
        scaled(c, 1340, 830, a2, lambda: label_box(c, 'COST: MORE', 0, 0, 60, '#ffffff', RED, f='anton'))
        if a2 > 0:
            arrow(c, 1600, 330, 1600, 470, RED, clamp(a2), 16, 50)

    def Cbox(c, t, st):  # line 2: Jo holds the sign, you hold the cash box, empty
        c.save()
        cam(c, 960, 620, 1.04 + 0.03 * st)
        park_bg(c, st)
        lemonade_stand(c, 960, 640, 0.85, st, cups=2)
        jo_kid(c, 1460, 900, 300, pose=dict(larm=-150, larm2=-170, rarm=150, rarm2=170))
        c.save()
        c.translate(1460, 470 + 6 * math.sin(st * 4))
        c.rotate(4 * math.sin(st * 2))
        c.drawLine(0, 30, 0, 230, P('#8a5f3f', stroke=14))
        rrect(c, -170, -90, 170, 50, 10, P('#fbf8f0'))
        text(c, 'LEMONADE!', 0, -2, 56, 'anton', '#c9873a')
        c.restore()
        you_kid(c, 520, 900, 300, pose=dict(larm=-25, larm2=-60, rarm=25, rarm2=60))
        cash_box(c, 520, 800, 0.62, open_k=ss(C.L(2) + 1.8, C.L(2) + 2.3, t))
        c.restore()
        if t > tline(C, 2, 0.15):
            label_box(c, 'JO', 1460, 330, 46, '#14254f', JO, a=clamp((t - tline(C, 2, 0.15)) / 0.2))
        if t > tline(C, 2, 0.82):
            stamp(c, 'EMPTY', 520, 420, t - tline(C, 2, 0.82), size=90, color=RED, rot=-8)

    def Move(c, t, st):  # line 3: powder, ice, move the table to the soccer field
        mv = eio(clamp((st - 1.2) / 2.2))
        park_bg(c, st)
        for i in range(5):
            rx = (st * 260 + i * 380) % 2200 - 140
            person(c, rx, 700, 130, kid=True, body=['#e0463d', BLUE, '#f0a04b', PURPLE, '#2bb35a'][i], band=False,
                   pose=pose_run(st + i * 0.3))
        c.drawCircle(1500 + 200 * math.sin(st * 1.7), 690 - abs(math.sin(st * 3.4)) * 60, 16, P('#ffffff'))
        sx = lerp(520, 1140, mv)
        lemonade_stand(c, sx, 700, 0.62, st)
        if 0.02 < mv < 0.98:
            for k in range(4):
                c.drawLine(sx - 260 - k * 40, 640 + k * 30, sx - 330 - k * 60, 640 + k * 30, P('#ffffff', 0.6, stroke=6))
        pitcher(c, sx - 80, 598, 0.5)
        you_kid(c, sx - 270, 900, 260, pose=pose_walk(st * mv + 0.01, amp=mv * 1.5) if 0 < mv < 1 else None)
        items = [('POWDER', 0.2), ('+ ICE', 0.9), ('+ SOCCER FIELD', 1.9)]
        for i, (lab, t0) in enumerate(items):
            k = popk(st, t0)
            scaled(c, 560 + i * 410, 210, k, lambda lab=lab: label_box(c, lab, 0, 0, 52, '#14254f', LEMON, f='anton'))

    def Sunset(c, t, st):  # line 4: 40 cups by sunset, sticky to the elbows
        c.save()
        cam(c, 960, 640, 1.0 + 0.03 * st)
        park_bg(c, st, dusk=0.85)
        lemonade_stand(c, 1150, 640, 0.85, st, cups=0)
        k_up = ss(tline(C, 4, 0.55), tline(C, 4, 0.75), t)
        you_kid(c, 640, 900, 320, pose=dict(larm=lerp(10, -150, k_up), larm2=lerp(4, -170, k_up),
                                            rarm=lerp(-8, 150, k_up), rarm2=lerp(-2, 170, k_up)))
        c.restore()
        n = int(lerp(0, 40, eout(clamp(st / 2.0))))
        big_num(c, '%d CUPS' % n, 1150, 250, 120, color=LEMON)
        for i in range(n):
            x = 800 + (i % 20) * 36
            y = 360 + (i // 20) * 52
            cup(c, x, y, 0.42)
        if k_up > 0.5:
            label_box(c, 'STICKY UP TO THE ELBOWS', 640, 300, 44, '#14254f', LEMON, a=clamp((k_up - 0.5) * 3))
            for i in range(8):
                ph = (st * 1.3 + i * 0.17) % 1.0
                c.drawCircle(560 + i * 22, 470 + ph * 120, 7, P(LEMON, 0.8 * (1 - ph)))

    def Tape(c, t, st):  # line 5: tape the first dollar above your bed (fact card on this line)
        c.save()
        cam(c, 1060, 380, lerp(1.0, 1.15, eio(clamp(st / 2.4))))
        kid_bedroom(c, st, night=0.3, dollar=False)
        k = eout(clamp((st - 0.3) / 0.6))
        dollar_bill(c, lerp(900, 1060, k), lerp(560, 300, k), 0.8, rot=lerp(25, -4, k), tape=st > 1.0,
                    glow=0.5 * ss(1.0, 1.4, st))
        you_kid(c, 860, 900, 330, pose=dict(POSE_REACH, rarm=lerp(60, 150, k), rarm2=lerp(80, 165, k)))
        c.restore()
        k2 = popk(st, 1.1)
        scaled(c, 760, 220, k2, lambda: label_box(c, 'FIRST DOLLAR OF PROFIT', 0, 0, 46, '#14254f', GOLD))

    def Math(c, t, st):  # line 6: then you do the math on a billion
        night_money_bg(c, st, 0.6)
        n = 1e9 * eout(clamp(st / 1.2))
        money_counter(c, n, 960, 500, 170)
        text(c, 'ONE BILLION DOLLARS', 960, 640, 60, 'black', '#ffffff', eout(st / 0.4))
        for i in range(3):
            cup(c, 780 + i * 180, 860, 1.0)
        text(c, '=', 960 + 300, 840, 80, 'anton', '#ffffff', clamp(st / 0.4))
        text(c, '?', 960 + 400, 850, 110, 'anton', GOLD, clamp((st - 0.4) / 0.3))

    def Clock(c, t, st):  # lines 7-8: one cup a second, day and night... 31 years
        day = 0.5 + 0.5 * math.cos(st * 2.4)
        top = mix('#0b1030', '#7fc3ff', day)
        vgrad(c, [top, mix('#1c2758', '#cfe9ff', day)], x1=W, y1=760)
        ang = st * 2.4 + math.pi / 2
        c.drawCircle(960 + 760 * math.cos(ang + math.pi), 760 + 520 * math.sin(ang + math.pi), 70, P('#fff3b0'))
        c.drawCircle(960 + 760 * math.cos(ang), 760 + 520 * math.sin(ang), 50, P('#f4f1e0'))
        c.drawRect(skia.Rect(0, 700, W, H), P(mix('#203a24', '#5aa05c', day)))
        lemonade_stand(c, 560, 640, 0.6, st, cups=0)
        for i in range(6):
            ph = (st * 1.0 + i / 6) % 1.0
            cup(c, 800 + ph * 1100, 690 - math.sin(ph * math.pi) * 160, 0.8, a=1 - ph)
        yrs = int(lerp(0, 31, ein(clamp((t - C.L(7)) / (C.L(8) + 0.3 - C.L(7))))))
        if t < C.L(8):
            label_box(c, '1 CUP EVERY SECOND', 1240, 230, 56, '#14254f', LEMON, a=eout(st / 0.3), f='anton')
            label_box(c, 'DAY AND NIGHT', 1240, 330, 46, '#ffffff', '#0b1020', a=clamp((st - 1.2) / 0.3))
            big_num(c, '%d YEARS' % yrs, 1240, 520, 110, color='#ffffff')
        else:
            slam(c, '31 YEARS', 1240, 480, t - C.L(8) + 0.05, 200, GOLD)
            text(c, 'TO SELL $1 BILLION', 1240, 600, 54, 'black', '#ffffff', clamp((t - C.L(8)) / 0.3))

    def Table(c, t, st):  # line 9: Jo shrugs, then we need a bigger table
        c.save()
        cam(c, 960, 620, 1.04 + 0.04 * st)
        park_bg(c, st, dusk=0.4)
        lemonade_stand(c, 600, 640, 0.75, st, cups=2)
        shrug = ss(0.2, 0.5, st)
        jo_kid(c, 1300, 900, 330, pose=dict(larm=lerp(10, 60, shrug), larm2=lerp(4, -60, shrug),
                                            rarm=lerp(-8, -60, shrug), rarm2=lerp(-2, 60, shrug)))
        you_kid(c, 960, 900, 320, flip=False)
        c.restore()
        if t > tline(C, 9, 0.25):
            speech(c, ['THEN WE NEED', 'A BIGGER TABLE.'], 1420, 300, 56, k=popk(t, tline(C, 9, 0.25)), tail=(-1, 1))

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cbox), (C.cut(3), Move), (C.cut(4), Sunset), (C.cut(5), Tape),
             (C.cut(6), Math), (C.cut(7), Clock), (C.cut(9), Table)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 2: THE BIKE GARAGE =======================
BIKE_COLS = ['#e0463d', BLUE, '#2bb35a', '#f0a04b', PURPLE, '#38c6d9', '#c9a04f', '#ff79c6']


def scene_bikes(C):
    def A(c, t, st):   # line 0: garage full of broken bikes
        pan = lerp(0, -260, eio(clamp(st / 3.2)))
        garage_bg(c, st)
        c.save()
        c.translate(pan, 0)
        for i in range(7):
            bike(c, 260 + i * 300, 880 - (i % 2) * 40, 0.85, col=BIKE_COLS[i], broken=1.0)
        person(c, 1250, 900, 300, kid=True, pose=dict(larm=20, larm2=60, rarm=-20, rarm2=-60), shadow=True)
        c.restore()
        k = popk(st, 0.9)
        scaled(c, 960, 200, k, lambda: label_box(c, 'BROKEN BIKES', 0, 0, 64, '#14254f', LEMON, f='anton'))

    def B(c, t, st):   # line 1: yard sales, $10 each, now they have to sell
        vgrad(c, SKY, x1=W, y1=640)
        c.drawRect(skia.Rect(0, 640, W, H), P('#b9b1a0'))
        c.drawRect(skia.Rect(0, 600, W, 640), P('#5aa05c'))
        rrect(c, 150, 380, 750, 640, 6, P('#e9e2c4'))
        c.drawRect(skia.Rect(120, 340, 780, 390), P('#a33a2c'))
        rrect(c, 360, 470, 540, 640, 4, P('#8a5f3f'))
        c.drawLine(820, 640, 820, 470, P('#8a5f3f', stroke=10))
        rrect(c, 700, 380, 940, 480, 8, P('#fbf8f0'))
        text(c, 'YARD SALE', 820, 448, 48, 'anton', RED)
        c.save()
        cam(c, 1300, 700, 1.0 + 0.03 * st)
        for i in range(3):
            x = 1060 + i * 320
            k = popk(st, 0.2 + i * 0.4)
            bike(c, x, 900, 0.72, col=BIKE_COLS[i + 2], broken=1.0)
            if k > 0:
                scaled(c, x, 680, k, lambda: label_box(c, '$10', 0, 0, 56, '#ffffff', RED, f='anton'))
        c.restore()
        if t > tline(C, 1, 0.6):
            label_box(c, 'NOW THEY HAVE TO SELL', 960, 210, 60, '#14254f', LEMON, a=clamp((t - tline(C, 1, 0.6)) / 0.2), f='anton')

    def Squeak(c, t, st):  # line 2: squeaks like a haunted door
        vgrad(c, ['#2a2346', '#141024'])
        c.save()
        cam(c, 760, 600, 1.0 + 0.05 * st)
        bike(c, 760, 860, 1.6, col='#e0463d', broken=1.0, spin=st * 0.8)
        c.restore()
        for k in range(4):
            ph = (st * 1.6 + k / 4) % 1.0
            r = 80 + ph * 260
            c.drawArc(skia.Rect(1000 - r, 520 - r, 1000 + r, 520 + r), -50, 100, False, P('#ffffff', 0.5 * (1 - ph), stroke=8))
        slam(c, 'SQUEEEAK', 1360, 300, st - 0.2, 110, '#cfefff', rot=-6)
        dx = 1500
        rrect(c, dx - 120, 430, dx + 120, 860, 8, P('#3a2a20'))
        c.save()
        c.translate(dx - 120, 430)
        sk = skia.Matrix()
        open_k = 0.25 + 0.15 * math.sin(st * 2)
        c.scale(1 - open_k, 1)
        rrect(c, 0, 0, 240, 430, 6, P('#6b4a32'))
        c.drawCircle(200, 230, 12, P(GOLD))
        c.restore()
        label_box(c, 'HAUNTED DOOR', dx, 930 - 40, 40, '#ffffff', '#3a1020', a=clamp((st - 0.8) / 0.3))

    def Fix(c, t, st):  # line 3: Jo fixes chains from videos, you take good photos
        garage_bg(c, st)
        c.drawLine(960, 140, 960, 900, P('#2e2724', stroke=10))
        # left: Jo + bike + tablet
        bike(c, 470, 860, 0.85, col=BIKE_COLS[1], broken=1 - ss(0.5, 2.2, st), spin=st * 3)
        jo_kid(c, 250, 900, 320, flip=False, pose=dict(rarm=-70 + 20 * math.sin(st * 8), rarm2=-100))
        rrect(c, 640, 330, 900, 500, 14, P('#14171f'))
        rrect(c, 652, 342, 888, 488, 8, P('#2a3358'))
        tri = skia.Path()
        tri.addPoly([(745, 380), (745, 450), (800, 415)], True)
        c.drawPath(tri, P('#ffffff', 0.9))
        label_box(c, 'JO: VIDEOS', 470, 220, 46, '#14254f', JO, a=eout(st / 0.3))
        # right: you photographing a shiny bike
        bike(c, 1470, 860, 0.85, col=BIKE_COLS[3])
        you_kid(c, 1150, 900, 320, pose=dict(rarm=-95, rarm2=-95, larm=-80, larm2=-90))
        rrect(c, 1215, 590, 1290, 640, 8, P('#14171f'))
        flash_t = (st - 1.6) % 1.4
        if st > 1.6 and flash_t < 0.25:
            c.drawCircle(1250, 610, 90 * (1 - flash_t / 0.25) + 20, P('#ffffff', 0.85 * (1 - flash_t / 0.25)))
        label_box(c, 'YOU: PHOTOS', 1450, 220, 46, '#14254f', LEMON, a=clamp((t - tline(C, 3, 0.55)) / 0.3))

    def Sale(c, t, st):  # line 4: first sale, $90 for a bike that cost $10
        vgrad(c, ['#1c2244', '#0d1124'])
        sold = clamp((t - tline(C, 4, 0.25)) / 0.4)
        c.save()
        cam(c, 760, 520, 1.0 + 0.03 * st)
        phone(c, 760, 520, 1.25, rot=-3, screen=lambda cc: app_screen(cc, st, sold=sold if t > tline(C, 4, 0.25) else 0))
        c.restore()
        k1 = popk(st, 0.5)
        scaled(c, 1400, 420, k1, lambda: big_num(c, '$90', 0, 0, 220, color=GREEN))
        k2 = popk(t, tline(C, 4, 0.7))
        scaled(c, 1400, 600, k2, lambda: label_box(c, 'IT COST YOU $10', 0, 0, 52, '#ffffff', '#0b1020', accent=RED))

    def Wage(c, t, st):  # line 5: $80 profit, eleven hours at the federal minimum wage
        vgrad(c, ['#1c2244', '#0d1124'])
        text(c, '$90 - $10 =', 760, 330, 110, 'anton', '#ffffff', eout(st / 0.3))
        slam(c, '$80', 1300, 340, st - 0.4, 170, GREEN)
        k = clamp((t - tline(C, 5, 0.45)) / 0.3)
        if k > 0:
            clock_face(c, 560, 640, 120, 9 + 11 * eio(clamp((t - tline(C, 5, 0.45)) / 1.5)), a=k)
            text(c, '= 11 HOURS', 1100, 640, 110, 'anton', LEMON, k)
            text(c, 'AT THE FEDERAL MINIMUM WAGE ($7.25)', 1100, 720, 40, 'black', '#ffffff', k)

    def Count(c, t, st):  # line 6: count the money three times
        vgrad(c, ['#3a2c25', '#241a16'])
        c.save()
        cam(c, 960, 560, 1.06 + 0.03 * st)
        for i in range(5):
            ph = clamp((st * 2.6 - i * 0.35) % 2.0)
            rot = lerp(-30, 30, i / 4) + 8 * math.sin(st * 6 + i)
            dollar_bill(c, 960 + (i - 2) * 30, 560 + (i - 2) * 6, 1.25, rot=rot)
        for sx in (-1, 1):
            c.drawOval(skia.Rect(960 + sx * 330 - 90, 620, 960 + sx * 330 + 90, 740), P(GRAY_L))
        c.restore()
        n = min(3, 1 + int(st / 0.75))
        big_num(c, 'COUNT #%d' % n, 960, 260, 110, color=LEMON)

    def Summer(c, t, st):  # line 7: sixty bikes by summer; mom parks on the street
        vgrad(c, SKY, x1=W, y1=640)
        c.drawRect(skia.Rect(0, 640, W, H), P('#8d8a86'))
        c.drawRect(skia.Rect(0, 600, W, 640), P('#5aa05c'))
        rrect(c, 160, 220, 1180, 640, 6, P('#e9e2c4'))
        tri = skia.Path()
        tri.addPoly([(120, 240), (670, 80), (1220, 240)], True)
        c.drawPath(tri, P('#a33a2c'))
        rrect(c, 380, 330, 960, 640, 4, P('#3e3632'))
        for i in range(8):
            bike(c, 440 + (i % 4) * 140, 520 + (i // 4) * 120, 0.42, col=BIKE_COLS[i])
        car(c, 1560, 960, 0.8, st=0, col='#d08a68')
        person(c, 1250, 960, 300, body=MOM, band=False, flip=True, pose=dict(larm=40, larm2=120, rarm=-40, rarm2=-120))
        n = int(lerp(0, 60, eout(clamp(st / 2.0))))
        big_num(c, '%d BIKES SOLD' % n, 960, 160, 90, color=LEMON)
        if t > tline(C, 7, 0.55):
            label_box(c, 'MOM PARKS ON THE STREET', 1400, 470, 44, '#ffffff', '#0b1020', a=clamp((t - tline(C, 7, 0.55)) / 0.2), accent=MOM)

    def Hours(c, t, st):  # line 8: every sale eats hours
        vgrad(c, ['#2a2346', '#141024'])
        items = ['PHOTOS', 'MESSAGES', 'HAGGLING', 'NO-SHOWS']
        cols_ = [BLUE, TEAL, GOLD, RED]
        for i, lab in enumerate(items):
            t0 = tline(C, 8, 0.25 + i * 0.17)
            k = popk(t, t0)
            scaled(c, 330 + i * 420, 450, k, lambda i=i, lab=lab: (
                rrect(c, -170, -150, 170, 150, 26, P(cols_[i], 0.9)),
                text(c, lab, 0, 100, fit(lab, 50, 300, 'anton'), 'anton', '#ffffff'),
                text(c, str(i + 1), 0, 10, 120, 'anton', '#ffffff', 0.35)))
        clock_face(c, 960, 800, 70, st * 3)
        text(c, 'EVERY. SINGLE. SALE.', 960, 210, 64, 'anton', '#ffffff', eout(st / 0.3))

    def Mess(c, t, st):  # line 9: selling online is a total mess... why not you?
        vgrad(c, ['#141024', '#2a2346'])
        rnd = random.Random(3)
        msgs = ['is it still available?', 'will you take $5?', 'can you deliver?', 'hello??', 'is it still available?',
                'I can pay next week', 'does it have a bell?', 'no-show, sorry']
        for i, m in enumerate(msgs):
            if st > 0.15 * i:
                x = rnd.uniform(120, 1300) if i % 3 else rnd.uniform(560, 1780)
                y = 170 + i * 86 + rnd.uniform(-20, 20)
                msg_bubble(c, m, x, y, 420, 30, me=i % 3 == 0, a=clamp((st - 0.15 * i) / 0.2) * (1 - ss(C.L(9) + 2.4, C.L(9) + 2.8, t)))
        if t > tline(C, 9, 0.62):
            k = popk(t, tline(C, 9, 0.62))
            c.drawCircle(960, 470, 230 * k, P(LEMON, 0.25, blur=40))
            scaled(c, 960, 470, k, lambda: (c.drawCircle(0, -40, 120, P(LEMON)), rrect(c, -50, 70, 50, 130, 12, P('#9aa3b2'))))
            slam(c, 'WHY NOT YOU?', 960, 820, t - tline(C, 9, 0.75), 120, LEMON)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Squeak), (C.cut(3), Fix), (C.cut(4), Sale), (C.cut(5), Wage),
             (C.cut(6), Count), (C.cut(7), Summer), (C.cut(8), Hours), (C.cut(9), Mess)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 3: THE DORM ROOM =======================
def scene_dorm(C):
    def A(c, t, st):   # line 0: nineteen, code at 3 a.m.
        c.save()
        cam(c, 960, 520, 1.0 + 0.04 * st)
        dorm_bg(c, st)
        desk_front(c, 960, 560, w=1100, floor=822)
        laptop(c, 960, 560, 520, screen=code_screen(st, 2))
        gamer_back(c, 960, 960, 360, st, chair_col='#3b2f66', typing=1.0, glow=None)
        c.restore()
        clock_text(c, '3:00 AM', 1560, 680, 80, a=eout(st / 0.4))

    def Demo(c, t, st):  # line 1: snap a photo of anything, for sale in ten seconds
        vgrad(c, ['#1c2244', '#0d1124'])
        snap = tline(C, 1, 0.3)
        sold = clamp((t - tline(C, 1, 0.75)) / 0.4)
        c.save()
        cam(c, 760, 520, 1.0 + 0.03 * st)
        phone(c, 760, 520, 1.25, screen=lambda cc: app_screen(cc, st, item='lamp', price='$15', sold=sold if sold > 0 else 0))
        c.restore()
        flash(c, t - snap, 0.3)
        secs = max(0, 10 - int(clamp((t - snap) / max(0.1, C.E(1) - snap)) * 10)) if t > snap else 10
        big_num(c, '0:%02d' % secs, 1380, 430, 200, color=LEMON)
        text(c, 'PHOTO TO FOR SALE', 1380, 520, 44, 'black', '#ffffff', eout(st / 0.3))

    def Zero(c, t, st):  # line 2: nobody downloads it
        vgrad(c, ['#141024', '#0b0a18'])
        rrect(c, 460, 280, 1460, 700, 30, P('#0b1020', 0.9))
        app_logo(c, 640, 490, 1.4)
        text(c, 'YOUR APP', 760, 440, 70, 'anton', '#ffffff', align='left')
        text(c, 'DOWNLOADS:', 760, 540, 56, 'black', '#9aa6bd', align='left')
        big_num(c, '0', 1260, 560, 150, color=RED, sc=1 + 0.06 * math.sin(st * 6))
        rx = (st * 300) % 2400 - 200
        c.save()
        c.translate(rx, 850)
        c.rotate(st * 200)
        c.drawCircle(0, 0, 50, P('#a88a62', stroke=8))
        c.drawCircle(0, 0, 26, P('#a88a62', stroke=6))
        c.restore()

    def Users(c, t, st):  # line 3: fifty users, forty-two are relatives
        vgrad(c, ['#1c2244', '#0d1124'])
        rel = t > tline(C, 3, 0.45)
        for i in range(50):
            r_, c_ = divmod(i, 10)
            x, y = 520 + c_ * 98, 300 + r_ * 110
            k = popk(st, 0.05 + i * 0.02, 0.2)
            colr = (MOM if (rel and i < 42) else '#7fd0ff')
            if k > 0:
                c.save()
                c.translate(x, y)
                c.scale(k, k)
                person_icon(c, 0, 0, 2.6, colr)
                c.restore()
        text(c, '50 USERS', 960, 210, 80, 'anton', '#ffffff', eout(st / 0.3))
        if rel:
            k2 = popk(t, tline(C, 3, 0.5))
            scaled(c, 1600, 500, k2, lambda: label_box(c, '42 = FAMILY', 0, 0, 56, '#ffffff', '#5a2a12', accent=MOM, f='anton'))
            for (lab, i) in (('MOM', 0), ('GRANDMA', 13), ('UNCLE', 27)):
                r_, c_ = divmod(i, 10)
                label_box(c, lab, 520 + c_ * 98, 300 + r_ * 110 - 60, 26, '#ffffff', '#5a2a12',
                          a=clamp((t - tline(C, 3, 0.6)) / 0.2))

    def Age(c, t, st):  # lines 4-6: young for this; average founder 45; early or wrong
        vgrad(c, ['#141a33', '#0b0f1a'])
        base = 760
        hy = eout(clamp(st / 0.6))
        k45 = clamp((t - tline(C, 5, 0.6)) / 0.5)
        for (x, age, col_, lab, kk) in ((640, 19, '#7fd0ff', 'YOU', hy), (1280, 45, GOLD, 'AVERAGE FOUNDER*', eout(k45))):
            if kk <= 0:
                continue
            h = age * 9 * kk
            rrect(c, x - 130, base - h, x + 130, base, 16, P(col_))
            text(c, str(int(round(age * kk))), x, base - h - 30, 110, 'anton', col_)
            text(c, lab, x, base + 60, 44, 'black', '#ffffff')
        if k45 > 0:
            text(c, '*OF THE FASTEST-GROWING STARTUPS', 1280, 860, 30, 'bold', '#9aa6bd', k45)
        if t < C.L(5):
            label_box(c, 'REALLY YOUNG', 640, 230, 56, '#14254f', '#7fd0ff', a=clamp((st - 0.6) / 0.3), f='anton')
        if t > C.L(6) - 0.1:
            k = popk(t, C.L(6))
            scaled(c, 960, 190, k, lambda: label_box(c, 'EARLY... OR WRONG?', 0, 0, 72, '#14254f', LEMON, f='anton'))

    def Viral(c, t, st):  # line 7: one video takes off overnight
        day = ss(0.5, 2.4, st)
        vgrad(c, [mix('#0b1030', '#ffb38a', day), mix('#1c2758', '#ffe9c9', day)])
        def scr(cc):
            vgrad(cc, ['#141824', '#0d1019'], x0=-136, y0=-286, x1=136, y1=286)
            rrect(cc, -120, -230, 120, -30, 16, P('#2a3358'))
            tri = skia.Path()
            tri.addPoly([(-25, -165), (-25, -95), (35, -130)], True)
            cc.drawPath(tri, P('#ffffff'))
            v = int(lerp(120, 2400000, ein(clamp(st / 2.4))))
            text(cc, '{:,}'.format(v), 0, 40, fit('{:,}'.format(v), 56, 240), 'anton', LEMON)
            text(cc, 'VIEWS', 0, 90, 34, 'black', '#ffffff')
        phone(c, 760, 520, 1.25, rot=3, screen=scr, glow=day)
        arrow(c, 1300, 800, 1300, lerp(800, 260, eout(clamp(st / 1.6))), GREEN, 1.0, 26, 80)
        label_box(c, 'OVERNIGHT', 1500, 880 - 40, 56, '#14254f', LEMON, a=clamp((st - 0.6) / 0.3), f='anton')

    def Servers(c, t, st):  # line 8: ten thousand sign-ups, servers melt
        vgrad(c, ['#1a0d12', '#0b0a18'])
        n = int(lerp(0, 10000, eout(clamp(st / 1.6))))
        big_num(c, '{:,}'.format(n), 640, 360, 170, color=LEMON)
        text(c, 'SIGN-UPS BY BREAKFAST', 640, 450, 50, 'black', '#ffffff', eout(st / 0.3))
        hot = ss(tline(C, 8, 0.55) - C.L(8), tline(C, 8, 0.9) - C.L(8), st)
        dx, dy = shake(t, 6 * hot)
        server_rack(c, 1380 + dx, 900 + dy, 1.0, st, hot=hot)
        if hot > 0.3:
            stamp(c, 'MELTING', 1380, 250, st - 1.9, size=90, color=RED, rot=8)
            fill(c, RED, 0.12 * hot * (0.5 + 0.5 * math.sin(st * 12)))

    def Money(c, t, st):  # line 9: you need money, real money, from strangers
        vgrad(c, ['#2a3346', '#1a2030'])
        c.save()
        cam(c, 960, 560, 1.0 + 0.04 * st)
        c.drawRect(skia.Rect(0, 760, W, H), P('#232836'))
        for i in range(5):
            x = 280 + i * 340
            rrect(c, x - 110, 280, x + 110, 760, 6, P('#5b3f2c'))
            c.drawCircle(x + 80, 540, 12, P(GOLD))
            rrect(c, x - 80, 320, x + 80, 380, 6, P('#d8d2c4'))
            text(c, 'INVESTOR', x, 362, 32, 'black', '#14254f')
        person(c, 960, 900, 330, back=True, pose=pose_walk(st, amp=0.6))
        c.restore()
        if t > tline(C, 9, 0.35):
            label_box(c, 'REAL MONEY', 960, 200, 64, '#14254f', GREEN, a=clamp((t - tline(C, 9, 0.35)) / 0.2), f='anton')
        if t > tline(C, 9, 0.7):
            slam(c, 'FROM STRANGERS', 960, 980 - 120, t - tline(C, 9, 0.7), 80, '#ffffff')

    shots = [(0, A), (C.cut(1), Demo), (C.cut(2), Zero), (C.cut(3), Users), (C.cut(4), Age), (C.cut(7), Viral),
             (C.cut(8), Servers), (C.cut(9), Money)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 4: THE PITCH =======================
def investors(c, st, y=760, who=(0, 1, 2), phone_on=-1, nod=None):
    xs = [560, 960, 1360]
    for j, i in enumerate(who):
        x = xs[j]
        seated(c, x, y, 330, body=SUITS[i], pose=dict(larm=30, larm2=60, rarm=-30, rarm2=-60), suit_tie=True)
        if j == phone_on:
            c.drawCircle(x, y - 60, 70, P(TEAL, 0.22, blur=18))
            rrect(c, x - 30, y - 62, x + 30, y - 6, 8, P('#0d0f15'))
            rrect(c, x - 24, y - 56, x + 24, y - 12, 5, P(TEAL, 0.8))


def scene_pitch(C):
    def A(c, t, st):   # line 0: ten minutes to ask strangers for two million
        boardroom_bg(c, st, screen=slide_screen(st))
        person(c, 600, 900, 380, pose=dict(rarm=-120, rarm2=-110))
        tie(c, 600, 900, 380)
        table_front(c, 860)
        secs = max(0, 600 - int(st * 10))
        clock_text(c, '%d:%02d' % (secs // 60, secs % 60), 1080, 720, 90, a=eout(st / 0.3))
        k = popk(st, 1.4)
        scaled(c, 1500, 715, k, lambda: label_box(c, 'ASK: $2,000,000', 0, 0, 60, '#14254f', GOLD, f='anton'))

    def Hands(c, t, st):  # line 1: slides perfect, hands not
        vgrad(c, ['#2a3346', '#1a2030'])
        c.save()
        cam(c, 960, 540, 1.05 + 0.03 * st)
        slide_screen(st + 2)(c, 300, 140, 1300, 640)
        c.drawRect(skia.Rect(300, 140, 1300, 640), P('#0b0f1a', stroke=16))
        c.restore()
        label_box(c, 'SLIDES: PERFECT', 800, 220 - 10, 48, '#ffffff', GREEN, a=eout(st / 0.3), f='anton')
        hx, hy = 1500 + 7 * math.sin(st * 41), 620 + 6 * math.sin(st * 37)
        rrect(c, hx - 26, hy - 190, hx + 26, hy - 40, 14, P('#14171f'))
        c.drawCircle(hx, hy - 160, 12, P(RED))
        rrect(c, hx - 95, hy + 40, hx + 95, hy + 330, 40, P(GRAY))
        c.drawRect(skia.Rect(hx - 95, hy + 90, hx + 95, hy + 125), P(YEL))
        rrect(c, hx - 110, hy - 70, hx + 100, hy + 90, 50, P(GRAY_L))
        for j in range(4):
            fy = hy - 60 + j * 38
            rrect(c, hx - 150, fy, hx - 40, fy + 34, 17, P(mix(GRAY_L, '#ffffff', 0.15)))
            c.drawLine(hx - 140, fy + 34, hx - 50, fy + 34, P(GRAY, 0.6, stroke=3))
        rrect(c, hx - 60, hy - 96, hx + 20, hy - 58, 19, P(mix(GRAY_L, '#ffffff', 0.1)))
        for k in range(3):
            c.drawArc(skia.Rect(hx - 210 - k * 30, hy - 150 - k * 30, hx + 190 + k * 30, hy + 150 + k * 30), 150, 50, False,
                      P('#ffffff', 0.5, stroke=5))
            c.drawArc(skia.Rect(hx - 210 - k * 30, hy - 150 - k * 30, hx + 190 + k * 30, hy + 150 + k * 30), -20, 50, False,
                      P('#ffffff', 0.5, stroke=5))
        if t > tline(C, 1, 0.55):
            label_box(c, 'HANDS: NOT', 1500, 330, 48, '#ffffff', RED, a=clamp((t - tline(C, 1, 0.55)) / 0.2), f='anton')

    def No(c, t, st):  # line 2: investor one says no, investor two checks her phone
        boardroom_bg(c, st, screen=slide_screen(st + 1))
        investors(c, st, phone_on=1 if t > tline(C, 2, 0.45) else -1)
        table_front(c, 760)
        if t > tline(C, 2, 0.12):
            speech(c, ['NO.'], 560, 280, 90, k=popk(t, tline(C, 2, 0.12)), tail=(0, 1))
        if t > tline(C, 2, 0.5):
            label_box(c, 'ON HER PHONE', 960, 300, 48, '#ffffff', '#0b1020', a=clamp((t - tline(C, 2, 0.5)) / 0.2), accent=TEAL)

    def Forty(c, t, st):  # line 3: forty meetings, forty people said no
        vgrad(c, ['#1a2030', '#0f131d'])
        for i in range(40):
            r_, c_ = divmod(i, 10)
            x, y = 330 + c_ * 140, 330 + r_ * 140
            k = popk(st, i * 0.05, 0.2)
            if k <= 0:
                continue
            c.save()
            c.translate(x, y)
            c.scale(k, k)
            rrect(c, -55, -55, 55, 55, 10, P('#fbf8f0'))
            rrect(c, -55, -55, 55, -25, 10, P(BLUE))
            text(c, str(i + 1), 0, 40, 50, 'anton', '#14254f')
            c.restore()
            if st > i * 0.05 + 0.4:
                xmark(c, x, y, 40, RED, clamp((st - i * 0.05 - 0.4) / 0.15), 12)
        text(c, '40 MEETINGS. 40 NOs.', 960, 220, 80, 'anton', '#ffffff', eout(st / 0.3))

    def Guess(c, t, st):  # lines 4-6: guess how many companies per one funded; 10? 20?; try 100
        vgrad(c, ['#0d1430', '#16204a'])
        text(c, 'FOR EVERY 1 COMPANY THEY FUND,', 960, 200, 64, 'anton', '#ffffff', eout(st / 0.3))
        text(c, 'HOW MANY DO INVESTORS LOOK AT?', 960, 290, 64, 'anton', LEMON, eout((st - 0.2) / 0.3))
        if t < C.L(5) - 0.05:
            big_num(c, '?', 960, 690, 300, sc=0.85 + 0.15 * math.sin(st * 4))
        elif t < C.L(6) - 0.05:
            for i, g in enumerate(('10?', '20?')):
                k = popk(t, C.L(5) + i * 0.4)
                scaled(c, 700 + i * 520, 640, k, lambda g=g: big_num(c, g, 0, 0, 220, color='#9aa6bd'))
        else:
            for i in range(100):
                r_, c_ = divmod(i, 20)
                x, y = 430 + c_ * 56, 450 + r_ * 70
                k = popk(t, C.L(6) + i * 0.008, 0.2)
                if k > 0:
                    rrect(c, x - 20 * k, y - 26 * k, x + 20 * k, y + 26 * k, 4, P(GOLD if i == 57 else '#5a6a8a'))
            slam(c, 'ABOUT 100', 960, 920 - 40, t - C.L(6), 120, GOLD)

    def Ninety(c, t, st):  # line 7: every no means you haven't found your one yet
        vgrad(c, ['#0d1430', '#16204a'])
        for i in range(100):
            r_, c_ = divmod(i, 20)
            x, y = 430 + c_ * 56, 330 + r_ * 70
            gone = i < 40 and st > i * 0.02
            colr = '#2a3358' if gone else ('#5a6a8a' if i != 57 else GOLD)
            rrect(c, x - 20, y - 26, x + 20, y + 26, 4, P(colr))
            if gone:
                xmark(c, x, y, 14, RED, 0.8, 5)
        k = 0.5 + 0.5 * math.sin(st * 5)
        c.drawCircle(430 + 17 * 56, 330 + 2 * 70, 46, P(GOLD, 0.5 * k, blur=14))
        label_box(c, 'YOUR ONE IS IN HERE', 960, 800, 60, '#14254f', GOLD, a=clamp((st - 0.8) / 0.3), f='anton')

    def Q(c, t, st):  # line 8: meeting 41, who's actually using this?
        boardroom_bg(c, st, screen=slide_screen(st))
        seated(c, 1300, 760, 360, body='#7a4f8a', pose=dict(larm=40, larm2=90, rarm=-30, rarm2=-60), suit_tie=False)
        table_front(c, 760)
        label_box(c, 'MEETING 41', 420, 230, 56, '#14254f', GOLD, a=eout(st / 0.3), f='anton')
        if t > tline(C, 8, 0.35):
            speech(c, ["WHO'S ACTUALLY", 'USING THIS?'], 1300, 260, 56, k=popk(t, tline(C, 8, 0.35)), tail=(0, 1))

    def Users(c, t, st):  # line 9: show her 10,000 users; she asks for the paperwork
        boardroom_bg(c, st)
        c.save()
        cam(c, 960, 520, 1.0 + 0.03 * st)
        growth_chart(c, 260, 230, 1000, 620, clamp(st / 1.4), col=GREEN)
        c.restore()
        big_num(c, '10,000 USERS', 630, 200, 70, color=GREEN, a=clamp((st - 0.6) / 0.3))
        if t > tline(C, 9, 0.55):
            k = eout(clamp((t - tline(C, 9, 0.55)) / 0.5))
            letter(c, lerp(1700, 1400, k), 520, 0.75, a=k, rot=6, lines=('INVESTMENT', 'AGREEMENT'), head='PAPERWORK')
        table_front(c, 760)

    def Bank(c, t, st):  # line 10: $2 million lands, then the scary part starts
        scary = ss(tline(C, 10, 0.55) - C.L(10), tline(C, 10, 0.8) - C.L(10), st)
        vgrad(c, [mix('#0d1430', '#2a0a12', scary), mix('#16204a', '#12060a', scary)])
        v = lerp(0, 2e6, eout(clamp(st / 1.3)))

        def scr(cc):
            vgrad(cc, ['#f4f6fa', '#e6ebf3'], x0=-136, y0=-286, x1=136, y1=286)
            c_ = cc
            c_.drawRect(skia.Rect(-136, -286, 136, -200), P(GREEN))
            text(c_, 'COMPANY ACCOUNT', 0, -232, 30, 'black', '#ffffff')
            s_ = '$' + '{:,}'.format(int(v))
            text(c_, s_, 0, -100, fit(s_, 50, 250, 'anton'), 'anton', '#14254f')
            text(c_, 'BALANCE', 0, -50, 28, 'black', '#5a6375')
        phone(c, 760, 520, 1.25, screen=scr)
        if scary > 0:
            label_box(c, 'THE SCARY PART', 1380, 400, 70, '#ffffff', '#3a0a12', a=scary, accent=RED, f='anton')
            drain = 1 - 0.25 * eio(clamp((st - 2.6) / 1.4))
            rrect(c, 1080, 560, 1680, 640, 40, P('#2a3040', scary))
            rrect(c, 1080, 560, 1080 + 600 * drain, 640, 40, P(GREEN, scary))
            text(c, 'MONEY LEFT', 1080, 530, 40, 'black', '#ffffff', scary, align='left')
            text(c, 'EVERY DAY, IT GOES DOWN', 1380, 710, 40, 'black', '#ff9d9d', scary)

    shots = [(0, A), (C.cut(1), Hands), (C.cut(2), No), (C.cut(3), Forty), (C.cut(4), Guess), (C.cut(7), Ninety),
             (C.cut(8), Q), (C.cut(9), Users), (C.cut(10), Bank)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 5: THE FIRST TEAM =======================
TEAM_COLS = ['#6fb7a8', '#c9a04f', '#8fa0e0', '#d68fb0', '#b8a58a', '#7fd0ff', '#e08a6a', '#9ad07a', '#c08ad6',
             '#7aa8c9', '#d6b07a', '#8ac9a8']


def team_room(c, st, n=12, gone=None, night=0.0, a=1.0):
    office_bg(c, st, night=night)
    rows = [(760, 0.62), (930, 0.78)]
    i = 0
    for (y, s) in rows:
        for j in range(6):
            x = 230 + j * 290 + (60 if y == 760 else 0)
            who = TEAM_COLS[i % len(TEAM_COLS)]
            if gone and i in gone:
                who = None
            office_desk(c, x, y, s, st, who=who, screen_col=BLUE if who else '#2a3040')
            i += 1


def scene_team(C):
    def A(c, t, st):   # line 0: twelve people's rent depends on you
        c.save()
        cam(c, 960, 600, 1.0 + 0.03 * st)
        team_room(c, st)
        c.restore()
        for i in range(12):
            r_, c_ = divmod(i, 6)
            x = 230 + c_ * 290 + (60 if r_ == 0 else 0)
            y = 760 - 260 * 0.62 - 60 if r_ == 0 else 930 - 260 * 0.78 - 60
            k = popk(st, 0.4 + i * 0.1)
            if k > 0:
                c.save()
                c.translate(x, y - 90)
                c.scale(k, k)
                hp = skia.Path()
                hp.addPoly([(-34, 0), (0, -30), (34, 0)], True)
                c.drawPath(hp, P(GOLD))
                c.drawRect(skia.Rect(-26, 0, 26, 34), P(GOLD))
                c.drawRect(skia.Rect(-8, 12, 8, 34), P('#5a3a10'))
                c.restore()
        label_box(c, '12 PEOPLE. 12 RENTS.', 960, 180, 64, '#14254f', GOLD, a=clamp((st - 1.6) / 0.3), f='anton')

    def Payday(c, t, st):  # line 1: payday every two weeks, it never forgets
        vgrad(c, ['#e9edf3', '#c9d4e2'])
        days = int(st * 9)
        for i in range(14):
            r_, c_ = divmod(i, 7)
            x, y = 400 + c_ * 186, 400 + r_ * 200
            on = i <= days % 15
            pay = i == 13
            rrect(c, x - 80, y - 80, x + 80, y + 80, 14, P(RED if pay else ('#ffffff' if on else '#dfe4ea')))
            text(c, str(i + 1), x, y + 30, 80, 'anton', '#ffffff' if pay else '#14254f')
            if pay:
                text(c, 'PAYDAY', x, y - 40, 30, 'black', '#ffffff')
        text(c, 'EVERY 2 WEEKS', 960, 200, 80, 'anton', '#14254f', eout(st / 0.3))
        if t > tline(C, 1, 0.6):
            stamp(c, 'NEVER FORGETS', 1580 - 100, 860, t - tline(C, 1, 0.6), size=70, color=RED, rot=-6)

    def Sleep(c, t, st):  # line 2: sleep under your desk next to instant noodles
        office_bg(c, st, night=1.0)
        fill(c, '#05070f', 0.3)
        c.save()
        cam(c, 960, 760, 1.05 + 0.03 * st)
        rrect(c, 300, 560, 1620, 590, 6, P('#e9edf3'))
        c.drawRect(skia.Rect(330, 590, 360, 900), P('#9aa3b2'))
        c.drawRect(skia.Rect(1560, 590, 1590, 900), P('#9aa3b2'))
        rrect(c, 820, 380, 1100, 560, 8, P('#14171f'))
        rrect(c, 830, 390, 1090, 550, 4, P('#2a3358'))
        rrect(c, 520, 800, 1300, 900, 40, P('#3b5fa0'))
        person(c, 600, 860, 300, rot=-90, pose=dict(larm=10, larm2=10, rarm=-10, rarm2=-10))
        rrect(c, 700, 790, 1280, 880, 40, P('#4a72b8'))
        rrect(c, 1380, 780, 1520, 900, 8, P('#e0463d'))
        rrect(c, 1380, 780, 1520, 820, 8, P('#fbf8f0'))
        text(c, 'NOODLES', 1450, 860, 30, 'anton', '#ffffff')
        c.restore()
        for i in range(3):
            ph = (st * 0.6 + i / 3) % 1.0
            text(c, 'Z', 520 + ph * 120 + i * 10, 700 - ph * 200, 50 + ph * 40, 'anton', '#ffffff', 1 - ph)

    def Ping(c, t, st):  # line 3: Jo buys a ping-pong table, for the team
        office_bg(c, st)
        c.save()
        cam(c, 960, 640, 1.02 + 0.03 * st)
        rrect(c, 520, 640, 1400, 700, 8, P('#2b7a4b'))
        c.drawLine(960, 600, 960, 700, P('#ffffff', stroke=6))
        c.drawRect(skia.Rect(540, 700, 570, 880), P('#3a4152'))
        c.drawRect(skia.Rect(1350, 700, 1380, 880), P('#3a4152'))
        u = (st * 0.9) % 2.0
        q = u if u < 1 else 2 - u
        bx = lerp(560, 1360, q)
        by = 600 - math.sin(q * math.pi * 2 % math.pi) * 120 - 20
        c.drawCircle(bx, by, 14, P('#ffffff'))
        person(c, 400, 900, 340, pose=dict(rarm=-80 + 40 * math.sin(st * 6), rarm2=-100))
        person(c, 1520, 900, 340, body=JO, band=False, flip=True, pose=dict(rarm=-80 + 40 * math.sin(st * 6 + 3), rarm2=-100))
        c.restore()
        label_box(c, '"FOR THE TEAM"', 960, 220, 60, '#14254f', JO, a=clamp((t - tline(C, 3, 0.45)) / 0.3), f='anton')

    def Closed(c, t, st):  # line 4: about one in five close in the first year
        vgrad(c, ['#1a2030', '#0f131d'])
        for i in range(5):
            x = 330 + i * 315
            dead = i == 3 and st > 1.4
            k = popk(st, 0.1 + i * 0.12)
            if k <= 0:
                continue
            c.save()
            c.translate(x, 620)
            c.scale(k, k)
            rrect(c, -130, -200, 130, 160, 10, P('#3a4152' if dead else '#e9edf3'))
            c.drawRect(skia.Rect(-150, -240, 150, -190), P('#5a6375' if dead else [RED, BLUE, GREEN, GOLD, PURPLE][i]))
            for sx in (-1, 1):
                rrect(c, sx * 70 - 45, -150, sx * 70 + 45, -50, 6, P('#1b2238' if dead else '#9fd3ff'))
            rrect(c, -40, 10, 40, 160, 6, P('#5b3f2c'))
            c.restore()
            if dead:
                stamp(c, 'CLOSED', x, 620, st - 1.4, size=60, color=RED, rot=-10)
        label_box(c, '1 IN 5 NEW BUSINESSES', 960, 200, 64, '#ffffff', '#0b1020', a=eout(st / 0.3), f='anton')
        label_box(c, 'CLOSE IN THEIR FIRST YEAR', 960, 290, 48, '#14254f', LEMON, a=clamp((st - 0.4) / 0.3))

    def Years(c, t, st):  # line 5: year two, then year three
        vgrad(c, ['#0d1430', '#16204a'])
        for i in range(3):
            x = 520 + i * 440
            on = st > 0.1 + i * 0.55
            calendar_page(c, x, 560, 1.0, 'YEAR', str(i + 1), a=1.0 if on else 0.3, col=GREEN if on else '#5a6375')
            if on:
                checkmark(c, x + 110, 380, 50, GREEN, clamp((st - 0.1 - i * 0.55) / 0.2), 16)

    def Million(c, t, st):  # line 6: a million users, then two million (fact card on this line)
        vgrad(c, ['#0d1430', '#16204a'])
        k = clamp(st / 2.4)
        growth_chart(c, 160, 300, 1000, 820, 0.4 + 0.6 * k, col=GREEN)
        n = 1e6 if t < tline(C, 6, 0.55) else lerp(1e6, 2e6, eout(clamp((t - tline(C, 6, 0.55)) / 0.6)))
        big_num(c, '{:,}'.format(int(n)), 1440, 560, 130, color=GREEN)
        text(c, 'USERS', 1440, 660, 70, 'anton', '#ffffff')

    def Warn(c, t, st):  # line 7: enjoy it; at level 7 you almost lose everything
        warn = ss(tline(C, 7, 0.3) - C.L(7), tline(C, 7, 0.5) - C.L(7), st)
        vgrad(c, [mix('#0d1430', '#3a0a12', warn), mix('#16204a', '#12060a', warn)])
        if warn < 0.5:
            confetti(c, t, C.L(7) - 0.2, n=70, a=1 - warn * 2)
            text(c, 'ENJOY IT.', 960, 520, 150, 'anton', GREEN, 1 - warn * 2)
        else:
            dx, dy = shake(t, 5)
            c.save()
            c.translate(dx, dy)
            tri = skia.Path()
            tri.addPoly([(960, 200), (1180, 600), (740, 600)], True)
            c.drawPath(tri, P(RED))
            text(c, '!', 960, 560, 260, 'anton', '#ffffff')
            c.restore()
            label_box(c, 'LEVEL 7: YOU ALMOST LOSE EVERYTHING', 960, 760, 60, '#ffffff', '#3a0a12', a=clamp((warn - 0.5) * 3),
                      accent=RED, f='anton')

    def Call(c, t, st):  # line 8: a giant company calls, they want to buy you
        office_bg(c, st)
        fill(c, '#0b1020', 0.55)
        buzz = shake(t, 8 * (0.5 + 0.5 * math.sin(st * 9)) * (1 - ss(2.5, 3.0, st)))

        def scr(cc):
            vgrad(cc, ['#1f3b2a', '#0d1019'], x0=-136, y0=-286, x1=136, y1=286)
            text(cc, 'INCOMING CALL', 0, -180, 30, 'black', '#9aa6bd')
            cc.drawCircle(0, -60, 70, P('#5a6375'))
            text(cc, 'GIANT', 0, 70, 50, 'anton', '#ffffff')
            text(cc, 'COMPANY', 0, 125, 50, 'anton', '#ffffff')
            cc.drawCircle(-70, 220, 40, P(RED))
            cc.drawCircle(70, 220, 40, P(GREEN))
        phone(c, 960 + buzz[0], 520 + buzz[1], 1.25, screen=scr, glow=0.8)
        if t > tline(C, 8, 0.6):
            speech(c, ['WE WANT TO', 'BUY YOU.'], 1480, 300, 64, k=popk(t, tline(C, 8, 0.6)), tail=(-1, 1))

    shots = [(0, A), (C.cut(1), Payday), (C.cut(2), Sleep), (C.cut(3), Ping), (C.cut(4), Closed), (C.cut(5), Years),
             (C.cut(6), Million), (C.cut(7), Warn), (C.cut(8), Call)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 6: THE OFFER =======================
def scene_offer(C):
    def A(c, t, st):   # line 0: fifty million dollars for your company
        boardroom_bg(c, st)
        table_front(c, 760)
        k = eout(clamp(st / 0.7))
        big_check(c, lerp(2300, 960, k), 470, 1.05, '$50,000,000', rot=lerp(12, -2, k))
        if st > 1.2:
            burst(c, 1180, 440, st - 1.2, 300, color=GOLD)

    def Share(c, t, st):  # line 1: your share about twenty million, cash
        night_money_bg(c, st)
        cx, cy, r = 600, 540, 260
        c.drawCircle(cx, cy, r, P('#2a3358'))
        sweep = 144 * eout(clamp(st / 0.8))
        c.drawArc(skia.Rect(cx - r, cy - r, cx + r, cy + r), -90, sweep, True, P(GOLD))
        text(c, 'YOUR SHARE', cx, cy + r + 80, 50, 'black', '#ffffff', eout(st / 0.3))
        n = min(9, int(st * 5))
        for i in range(n):
            cash_stack(c, 1220 + (i % 3) * 240, 800 - (i // 3) * 120, 0.9, n=4)
        big_num(c, '$20,000,000', 1460, 250, 110, color=GREEN, a=clamp((st - 0.4) / 0.3))
        if t > tline(C, 1, 0.75):
            slam(c, 'CASH.', 1460, 400, t - tline(C, 1, 0.75), 100, '#ffffff')

    def Boats(c, t, st):  # line 2: Jo is already looking at boats
        vgrad(c, ['#7fc3ff', '#cfe9ff'])
        c.drawRect(skia.Rect(0, 640, W, H), P('#2b6fd6'))
        for i in range(6):
            c.drawLine(0, 680 + i * 60, W, 680 + i * 60 + 10 * math.sin(st * 2 + i), P('#7fc3ff', 0.4, stroke=4))
        boat(c, 1300, 650, 1.2, st=st)
        person(c, 560, 900, 360, body=JO, band=False, pose=dict(rarm=110, rarm2=150, larm=-20, larm2=-40))
        rrect(c, 655, 480, 715, 570, 8, P('#14171f'))
        rrect(c, 662, 490, 708, 560, 5, P('#7fc3ff'))
        for i in range(3):
            ph = (st * 0.9 + i / 3) % 1.0
            hx, hy = 700 + ph * 160, 420 - ph * 200
            hp = skia.Path()
            hp.moveTo(hx, hy + 18)
            hp.cubicTo(hx - 40, hy - 10, hx - 20, hy - 40, hx, hy - 18)
            hp.cubicTo(hx + 20, hy - 40, hx + 40, hy - 10, hx, hy + 18)
            c.drawPath(hp, P(RED, 1 - ph))
        label_box(c, 'JO', 560, 380 - 40, 46, '#14254f', JO, a=eout(st / 0.3))

    def Dream(c, t, st):  # line 3: you think it could be worth a billion
        night_money_bg(c, st)
        base = 860
        k = eout(clamp(st / 1.6))
        money_bar(c, 600, base, 260, 60, GREEN, '$50M OFFER', '$50M')
        h = lerp(60, 600, k)
        rrect(c, 1320 - 130, base - h, 1320 + 130, base, 14, P(GOLD, 0.35))
        rrect(c, 1320 - 130, base - h, 1320 + 130, base, 14, P(GOLD, 1.0, stroke=6))
        text(c, '$1 BILLION?', 1320, base - h - 30, 80, 'anton', GOLD)
        text(c, 'ONE DAY', 1320, base + 58, 40, 'black', '#ffffff')

    def Odds(c, t, st):  # lines 4-5: one in about fifteen hundred; lottery odds
        vgrad(c, ['#0b0f1a', '#141a33'])
        n = int(1500 * eout(clamp(st / 1.6)))
        for i in range(n):
            r_, c_ = divmod(i, 60)
            x, y = 330 + c_ * 21, 260 + r_ * 21
            win = i == 1033
            if win:
                continue
            c.drawCircle(x, y, 7, P('#3a4566'))
        if st > 1.6:
            r_, c_ = divmod(1033, 60)
            x, y = 330 + c_ * 21, 260 + r_ * 21
            pulse = 0.5 + 0.5 * math.sin(st * 6)
            c.drawCircle(x, y, 30 + 10 * pulse, P(GOLD, 0.4, blur=10))
            c.drawCircle(x, y, 11, P(GOLD))
        label_box(c, '1 IN ABOUT 1,500 REACHED $1 BILLION', 960, 200, 52, '#ffffff', '#0b1020', a=eout(st / 0.3), accent=GOLD)
        if t > C.L(5) - 0.1:
            k = popk(t, C.L(5) - 0.05)
            scaled(c, 960, 860, k, lambda: label_box(c, 'LOTTERY ODDS', 0, 0, 80, '#14254f', GOLD, f='anton'))

    def Choice(c, t, st):  # lines 6-7: would you sell? you say no
        night_money_bg(c, st)
        said = t > C.L(7) - 0.05
        text(c, 'WOULD YOU SELL?', 960, 200, 110, 'anton', '#ffffff', eout(st / 0.3), stroke=6, stroke_col=INK)
        door_card(c, 560, 560, 'SELL', '$20 MILLION, CASH', GREEN, k=popk(st, 0.1), a=0.4 if said else 1.0)
        door_card(c, 1360, 560, 'HOLD ON', 'MAYBE $1 BILLION?', GOLD, k=popk(st, 0.3),
                  glow=ss(C.L(7), C.L(7) + 0.4, t) * (0.6 + 0.4 * math.sin(st * 6)))
        if said:
            stamp(c, 'NO', 560, 600, t - C.L(7) + 0.05, size=200, color=RED, rot=-12)

    def Fire(c, t, st):  # line 8: Jo stares like you set $20 million on fire
        vgrad(c, ['#2a1410', '#120806'])
        burn = clamp((st - 0.3) / 2.8)
        yb = lerp(370, 640, burn)
        c.save()
        c.clipRect(skia.Rect(0, yb, W, H))
        big_check(c, 1240, 520, 0.85, '$20,000,000', rot=-4)
        c.restore()
        c.drawRect(skia.Rect(880, yb - 6, 1600, yb + 8), P('#2a1a10'))
        for i in range(7):
            draw_flame(c, 900 + i * 110, yb + 8, 80, -150 - 50 * math.sin(st * 5 + i * 1.3), st, seed=i + 2)
        c.drawCircle(1240, yb - 60, 420, P('#ff8a1f', 0.12, blur=60))
        person(c, 460, 920, 420, body=JO, band=False, pose=dict(larm=15, larm2=10, rarm=-15, rarm2=-10))
        label_box(c, 'JO', 460, 340, 46, '#14254f', JO, a=eout(st / 0.3))
        if st > 1.2:
            speech(c, ['...'], 640, 380, 70, k=popk(st, 1.2), tail=(-1, 1))

    def Crash(c, t, st):  # line 9: three months later, the market crashes
        vgrad(c, ['#1a0d12', '#0b0a18'])
        dx, dy = shake(t, 10 * ss(0.6, 0.8, st))
        c.save()
        c.translate(dx, dy)
        stock_chart(c, 240, 300, 1680, 820, clamp(st / 1.6), down=True)
        c.restore()
        label_box(c, '3 MONTHS LATER', 960, 190, 60, '#ffffff', '#0b1020', a=eout(st / 0.3), accent=RED, f='anton')
        if st > 1.0:
            slam(c, 'CRASH', 1300, 560, st - 1.0, 180, RED)

    shots = [(0, A), (C.cut(1), Share), (C.cut(2), Boats), (C.cut(3), Dream), (C.cut(4), Odds), (C.cut(6), Choice),
             (C.cut(8), Fire), (C.cut(9), Crash)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 7: THE CRASH =======================
def scene_crash(C):
    def A(c, t, st):   # line 0: ninety days of money left
        vgrad(c, ['#2a0a12', '#12060a'])
        d = 90
        calendar_page(c, 700, 540, 1.4, 'DAYS LEFT', str(d), col=RED, rot=-3)
        lvl = 1 - 0.3 * eio(clamp(st / 2.0))
        rrect(c, 1240, 300, 1480, 820, 20, P('#2a3040'))
        rrect(c, 1256, 316 + (488 * (1 - lvl)), 1464, 804, 14, P(GREEN))
        text(c, 'CASH', 1360, 880, 50, 'black', '#ffffff')

    def Calls(c, t, st):  # line 1: the market crashed, investors stopped calling back
        vgrad(c, ['#1a0d12', '#0b0a18'])
        stock_chart(c, 980, 300, 1760, 760, 1.0, down=True, a=0.6)

        def scr(cc):
            vgrad(cc, ['#141824', '#0d1019'], x0=-136, y0=-286, x1=136, y1=286)
            text(cc, 'RECENT CALLS', 0, -220, 30, 'black', '#9aa6bd')
            for i in range(5):
                if st > 0.2 + i * 0.35:
                    yy = -150 + i * 80
                    text(cc, 'INVESTOR %d' % (i + 1), -110, yy, 28, 'black', '#ffffff', align='left')
                    text(cc, 'NO ANSWER', -110, yy + 32, 24, 'bold', RED, align='left')
        phone(c, 560, 520, 1.2, screen=scr)
        label_box(c, 'MARKET CRASH', 1370, 220, 56, '#ffffff', '#3a0a12', accent=RED, a=eout(st / 0.3), f='anton')

    def Gone(c, t, st):  # line 2: the $50 million offer? gone
        vgrad(c, ['#1a2030', '#0f131d'])
        g = clamp((t - tline(C, 2, 0.7)) / 0.8)
        if g < 1:
            big_check(c, 960, 520, 1.0, '$50,000,000', a=1 - g)
        if g > 0:
            particles(c, st * (1 + g), 80, 9, (500, 300, 1420, 760), color='#eef6ea', a=0.7 * (1 - g * 0.6), vx=120, vy=-80)
            slam(c, 'GONE.', 960, 560, t - tline(C, 2, 0.7), 220, RED)

    def Layoff(c, t, st):  # line 3: you let half your team go, one by one, in a tiny glass room
        n_gone = int(clamp((st - 0.4) / 2.6) * 6.99)
        gone = [1, 3, 5, 6, 8, 10][:n_gone]
        team_room(c, st, gone=gone, night=0.35)
        rrect(c, 1540, 180, 1880, 640, 10, P('#cfe9ff', 0.25))
        rrect(c, 1540, 180, 1880, 640, 10, P('#ffffff', 0.6, stroke=6))
        text(c, 'GLASS ROOM', 1710, 230, 30, 'black', '#14254f')
        label_box(c, 'HALF THE TEAM', 760, 200, 60, '#ffffff', '#3a0a12', a=eout(st / 0.3), accent=RED, f='anton')

    def Jo(c, t, st):  # line 4: Jo packs a box, "I told you to sell."
        office_bg(c, st, night=0.4)
        walk = ss(0.3, 3.0, st)
        x = lerp(1100, 1500, walk)
        person(c, x, 920, 420, body=JO, band=False, flip=True, pose=dict(pose_walk(st * 0.8, amp=0.6 * (1 if walk < 1 else 0)),
                                                                        larm=-60, larm2=-100, rarm=60, rarm2=100))
        cardboard_box(c, x, 760, 0.8)
        person(c, 520, 920, 400, pose=dict(larm=8, larm2=4, rarm=-8, rarm2=-2))
        if t > tline(C, 4, 0.5):
            speech(c, ['I TOLD YOU', 'TO SELL.'], x - 20, 280, 64, k=popk(t, tline(C, 4, 0.5)), tail=(0, 1))

    def Bed(c, t, st):  # lines 5-7: childhood bedroom; first dollar still taped; stare, keep building
        push = ss(C.L(6) - C.L(5), C.L(6) - C.L(5) + 1.6, st)
        c.save()
        cam(c, 1060, 300, lerp(1.0, 1.55, eio(push)))
        kid_bedroom(c, st, night=0.85, dollar=True, glow=0.4 * push)
        person(c, 620, 700, 340, pose=dict(POSE_SIT, larm=40, larm2=90, rarm=60, rarm2=100))
        laptop(c, 900, 640, 200, screen=code_screen(st, 4), glow=0.8)
        c.restore()
        if t < C.L(6):
            label_box(c, 'BACK HOME', 760, 200, 56, '#ffffff', '#0b1020', accent=GOLD, a=eout(st / 0.3), f='anton')
        if t > C.L(7):
            d = int(lerp(1, 88, clamp((t - C.L(7)) / C.ld[7])))
            label_box(c, 'DAY %d' % d, 760, 880 - 40, 60, '#14254f', GOLD, f='anton')

    def Email(c, t, st):  # lines 8-9: day 89, an email; "we want your app in every one of our stores"
        vgrad(c, ['#0d1430', '#16204a'])
        if t < C.L(9) - 0.1:
            calendar_page(c, 560, 540, 1.2, 'DAY', '89', col=RED, rot=-4)
            k = eout(clamp((st - 0.8) / 0.5))
            c.save()
            c.translate(lerp(1900, 1250, k), 520)
            rrect(c, -330, -120, 330, 120, 26, P('#f4f6fa'))
            c.drawCircle(-250, 0, 50, P(BLUE))
            text(c, '@', -250, 20, 60, 'black', '#ffffff')
            text(c, 'NEW EMAIL', -170, -20, 44, 'anton', '#14254f', align='left')
            text(c, 'FROM: A HUGE COMPANY', -170, 40, 32, 'black', '#5a6375', align='left')
            c.restore()
        else:
            k = popk(t, C.L(9) - 0.05)
            scaled(c, 960, 520, k, lambda: email_card(c, 0, 0, 1.25, 'HUGE COMPANY', 'Re: your app',
                                                     'We want your app in every one of our stores.'))
            burst(c, 960, 520, t - C.L(9) - 0.3, 520, color=GOLD)

    shots = [(0, A), (C.cut(1), Calls), (C.cut(2), Gone), (C.cut(3), Layoff), (C.cut(4), Jo), (C.cut(5), Bed),
             (C.cut(8), Email)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 8: THE UNICORN =======================
def scene_unicorn(C):
    def A(c, t, st):   # line 0: worth one billion dollars
        night_money_bg(c, st)
        v = lerp(0, 1e9, eio(clamp(st / 1.8)))
        money_counter(c, v, 960, 560, 170)
        text(c, 'COMPANY VALUE', 960, 380, 60, 'black', '#ffffff', eout(st / 0.3))
        confetti(c, t, 1.2 + 1.8, n=120)

    def Deal(c, t, st):  # line 1: that email turned into the biggest deal
        vgrad(c, ['#2a3346', '#1a2030'])
        c.save()
        cam(c, 960, 560, 1.0 + 0.04 * st)
        rrect(c, 560, 160, 1360, 900, 10, P('#fbf8f0'))
        text(c, 'AGREEMENT', 960, 260, 80, 'anton', '#14254f')
        for i in range(7):
            rrect(c, 640, 330 + i * 56, 1280 - (i % 3) * 120, 350 + i * 56, 6, P('#d7d2c4'))
        c.drawLine(640, 800, 1280, 800, P('#14254f', stroke=4))
        k = clamp((st - 0.6) / 1.4)
        p = skia.Path()
        pts = [(700, 790), (760, 730), (800, 800), (860, 720), (900, 790), (980, 740), (1040, 790), (1120, 750), (1200, 780)]
        n = max(1, int(k * (len(pts) - 1)))
        p.moveTo(*pts[0])
        for q in pts[1:n + 1]:
            p.lineTo(*q)
        if k > 0:
            c.drawPath(p, P('#14254f', stroke=7))
        c.restore()
        label_box(c, 'BIGGEST DEAL YET', 960, 980 - 100, 60, '#14254f', GOLD, a=clamp((st - 1.6) / 0.3), f='anton')

    def Uni(c, t, st):  # line 2: investors have a word: unicorn
        vgrad(c, ['#2a1a4a', '#120a2a'])
        c.drawCircle(960, 560, 520, P(shader=rad(960, 560, 520, [('#ff79c6', 0.25), ('#ff79c6', 0)])))
        horn = ss(tline(C, 2, 0.6) - C.L(2), tline(C, 2, 0.85) - C.L(2), st)
        c.save()
        cam(c, 960, 560, 1.0 + 0.04 * st)
        unicorn(c, 860, 860, 1.5, horn=horn)
        c.restore()
        if horn > 0.5:
            slam(c, 'UNICORN', 960, 220, st - (tline(C, 2, 0.75) - C.L(2)), 150, '#ff79c6')
            text(c, 'A STARTUP WORTH $1 BILLION+', 960, 300, 44, 'black', '#ffffff', clamp((horn - 0.5) * 3))
            for i in range(8):
                ang = st * 2 + i * 0.8
                c.drawCircle(1160 + 120 * math.cos(ang), 300 + 80 * math.sin(ang), 6, P('#ffffff', 0.8))

    def Few(c, t, st):  # line 3: coined in 2013, only 39
        vgrad(c, ['#2a1a4a', '#120a2a'])
        n = int(lerp(0, 39, eout(clamp((t - tline(C, 3, 0.55)) / 0.9))))
        text(c, '2013', 960, 230, 120, 'anton', '#ffffff', eout(st / 0.3))
        text(c, 'AN INVESTOR COINS THE WORD', 960, 300, 44, 'black', '#cfc2f0', clamp((st - 0.3) / 0.3))
        for i in range(n):
            r_, c_ = divmod(i, 13)
            x, y = 420 + c_ * 90, 460 + r_ * 110
            unicorn(c, x - 20, y + 40, 0.22, horn=1)
        if n >= 39:
            label_box(c, 'ONLY 39', 960, 880 - 20, 70, '#14254f', '#ff79c6', f='anton', a=clamp((t - tline(C, 3, 0.85)) / 0.2))

    def Horse(c, t, st):  # line 4: as rare as a horse with a horn
        vgrad(c, ['#7fc3ff', '#cfe9ff'], x1=W, y1=760)
        c.drawRect(skia.Rect(0, 760, W, H), P('#5aa05c'))
        unicorn(c, 860, 900, 1.3, horn=0.6 + 0.4 * eout(clamp(st / 0.6)))
        for i in range(5):
            ang = st * 3 + i * 1.25
            c.drawCircle(1200 + 60 * math.cos(ang), 300 + 40 * math.sin(ang), 10, P(GOLD, 0.9))
        label_box(c, 'RARE', 1460, 520, 90, '#14254f', GOLD, a=clamp((st - 0.4) / 0.2), f='anton')

    def Paper(c, t, st):  # line 5: on paper you own a quarter (fact card on this line)
        vgrad(c, ['#e9e2c4', '#cfc4a4'])
        cx, cy, r = 760, 480, 270
        c.drawCircle(cx, cy, r, P('#d7d2c4'))
        c.drawCircle(cx, cy, r, P('#8a7a5a', stroke=6))
        sweep = 90 * eout(clamp(st / 0.6))
        c.drawArc(skia.Rect(cx - r, cy - r, cx + r, cy + r), -90, sweep, True, P(GOLD))
        text(c, '25% = $250 MILLION', cx, cy + r + 80, 56, 'anton', '#14254f', clamp((st - 0.4) / 0.3))
        if t > tline(C, 5, 0.65):
            stamp(c, 'ON PAPER', 1400, 560, t - tline(C, 5, 0.65), size=100, color='#14254f', rot=-10)

    def Real(c, t, st):  # line 6: used car, cereal for dinner
        vgrad(c, ['#1a2030', '#0f131d'])
        c.drawRect(skia.Rect(0, 820, W, H), P('#2a2f3d'))
        car(c, 660 + 30 * math.sin(st * 0.8), 860, 0.95, st=st, col='#8a7f70')
        c.drawCircle(400, 620, 16, P('#a0522d'))
        c.drawCircle(820, 700, 12, P('#a0522d'))
        cereal_bowl(c, 1440, 720, 1.4)
        label_box(c, 'IN REAL LIFE', 960, 200, 64, '#14254f', LEMON, a=eout(st / 0.3), f='anton')
        label_box(c, 'USED CAR', 660, 560, 44, '#ffffff', '#0b1020', a=clamp((st - 0.5) / 0.3))
        label_box(c, 'DINNER', 1440, 540, 44, '#ffffff', '#0b1020', a=clamp((t - tline(C, 6, 0.6)) / 0.3))

    def Text(c, t, st):  # lines 7-8: Jo texts for the first time in four years
        office_bg(c, st, night=1.0)
        fill(c, '#05070f', 0.45)
        buzz = shake(t, 7 * (1 - ss(0.2, 0.9, st)))
        t0 = C.L(8) - C.L(7)
        phone(c, 960 + buzz[0], 520 + buzz[1], 1.3, rot=-3, glow=1.0,
              screen=phone_msgs(['okay.', 'maybe you were right.'], st=st, t0s=[t0 + 0.4, t0 + 1.0], size=34))
        if t < C.L(8):
            label_box(c, 'FIRST TIME IN 4 YEARS', 1500, 300, 44, '#14254f', JO, a=clamp((st - 1.0) / 0.3))

    def Public(c, t, st):  # line 9: bankers say: public
        boardroom_bg(c, st, screen=slide_screen(st + 3))
        investors(c, st, who=(4, 0, 3))
        table_front(c, 760)
        if t > tline(C, 9, 0.75):
            speech(c, ['PUBLIC.'], 960, 260, 100, k=popk(t, tline(C, 9, 0.75)), tail=(0, 1), bg=GOLD)
        else:
            label_box(c, 'YOUR BANKERS', 480, 205, 56, '#ffffff', '#0b1020', a=eout(st / 0.3), accent=GOLD)

    shots = [(0, A), (C.cut(1), Deal), (C.cut(2), Uni), (C.cut(3), Few), (C.cut(4), Horse), (C.cut(5), Paper),
             (C.cut(6), Real), (C.cut(7), Text), (C.cut(9), Public)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 9: THE BELL =======================
def scene_bell(C):
    def A(c, t, st):   # line 0: tomorrow, anyone can buy a piece of your company
        vgrad(c, ['#03050c', '#0d1430'])
        draw_img(c, starfield(seed=31, n=300), 0, 0, alpha=0.6)
        draw_earth(c, 960, 620, 300, t=st, spin=0.02, light=(-0.4, -0.5), night=0.5)
        for i in range(16):
            ang = i / 16 * 2 * math.pi + st * 0.15
            x, y = 960 + 440 * math.cos(ang), 600 + 300 * math.sin(ang)
            k = popk(st, 0.1 + i * 0.08, 0.25)
            if k > 0 and not (x < 560 and y < 200):
                person_icon(c, x, y, 2.4 * k, '#7fd0ff')
                arrow(c, x, y, lerp(x, 960, 0.3), lerp(y, 600, 0.3), GOLD, 0.6 * k, 4, 16)
        k = popk(st, 0.6)
        scaled(c, 960, 620, k, lambda: app_logo(c, 0, 0, 1.4))
        label_box(c, 'ANYONE CAN BUY A PIECE', 960, 170, 56, '#14254f', GOLD, a=clamp((st - 1.0) / 0.3), f='anton')

    def B(c, t, st):   # line 1: going public starts with a bell
        exchange_bg(c, st)
        c.save()
        cam(c, 960, 560, 1.0 + 0.05 * st)
        bell(c, 960, 380, 0.9, swing=4 * math.sin(st * 1.5), glow=0.6)
        c.restore()
        ticker_band(c, 980 - 120, st, [('YOU', '+0.0%', True), ('MKT', '+0.3%', True), ('TECH', '-0.2%', False)])
        label_box(c, 'GOING PUBLIC', 960, 200, 70, '#14254f', GOLD, a=eout(st / 0.3), f='anton')

    def Suit(c, t, st):  # line 2: haven't slept, suit itches, mom in the front row
        exchange_bg(c, st, beams=0.5)
        c.drawRect(skia.Rect(0, 700, W, H), P('#141a33'))
        itch = math.sin(st * 14) * 18 if 1.0 < st < 2.4 else 0
        person(c, 700, 900, 460, pose=dict(rarm=-160 + itch, rarm2=-200, larm=10, larm2=4))
        tie(c, 700, 900, 460)
        if 1.0 < st < 2.4:
            for k in range(3):
                c.drawLine(780 + k * 26, 520, 800 + k * 26, 500, P('#ffffff', 0.7, stroke=4))
            label_box(c, 'ITCHY', 900, 460, 40, '#ffffff', '#0b1020', a=1.0)
        if st < 1.0:
            label_box(c, 'NO SLEEP', 700, 260, 48, '#ffffff', '#0b1020', accent=GOLD, a=eout(st / 0.3))
        mk = clamp((t - tline(C, 2, 0.6)) / 0.4)
        if mk > 0:
            person(c, 1400, 960, 360, body=MOM, band=False, flip=True, pose=dict(larm=-150, larm2=-170, rarm=150, rarm2=170), alpha=mk)
            c.save()
            c.translate(1400, 400 + 6 * math.sin(st * 5))
            c.rotate(3 * math.sin(st * 3))
            rrect(c, -200, -80, 200, 80, 10, P('#fbf8f0', mk))
            text(c, 'GO, HONEY!', 0, 24, 64, 'anton', RED, mk)
            c.restore()

    def Ring(c, t, st):  # line 3: 9:30, ring the bell, price starts moving
        exchange_bg(c, st, beams=1.5)
        ring_t = tline(C, 3, 0.45)
        sw = 18 * math.sin((t - ring_t) * 14) * math.exp(-(t - ring_t) * 1.5) if t > ring_t else 0
        bell(c, 960, 300, 0.75, swing=sw, glow=1.0 if t > ring_t else 0.3)
        if t > ring_t:
            for k in range(3):
                ph = ((t - ring_t) * 1.2 + k / 3) % 1.0
                r = 200 + ph * 500
                c.drawCircle(960, 480, r, P(GOLD, 0.35 * (1 - ph), stroke=10))
            confetti(c, t, ring_t, n=120)
        clock_text(c, '9:30 AM', 380, 280, 90, a=eout(st / 0.3))
        ticker_band(c, 980 - 120, st, [('YOU', '+%.1f%%' % (40 * eout(clamp((t - ring_t) / 6))) if t > ring_t else '+0.0%', True),
                                       ('MKT', '+0.3%', True), ('TECH', '-0.2%', False)])

    def Avg(c, t, st):  # lines 4-5: average first-day jump 19%; yours jumps 40
        vgrad(c, ['#0d1430', '#16204a'])
        base = 820
        k1 = eout(clamp((st - 0.3) / 0.8))
        h1 = 19 * 11 * k1
        rrect(c, 520, base - h1, 820, base, 16, P('#7fd0ff'))
        text(c, '+%d%%' % round(19 * k1), 670, base - h1 - 30, 100, 'anton', '#7fd0ff')
        text(c, 'AVERAGE NEW STOCK, DAY 1', 670, base + 60, 40, 'black', '#ffffff')
        if t > C.L(5) - 0.1:
            k2 = eout(clamp((t - C.L(5) + 0.1) / 0.6))
            h2 = 40 * 11 * k2
            rrect(c, 1100, base - h2, 1400, base, 16, P(GOLD))
            text(c, '+%d%%' % round(40 * k2), 1250, base - h2 - 30, 110, 'anton', GOLD)
            text(c, 'YOURS', 1250, base + 60, 40, 'black', '#ffffff')
        text(c, 'FIRST-DAY JUMP', 960, 170, 70, 'anton', '#ffffff', eout(st / 0.3))

    def Lunch(c, t, st):  # lines 6-7: by lunch, more than a billion; billionaire, haven't had lunch
        night_money_bg(c, st)
        v = lerp(0.6e9, 1.08e9, eio(clamp(st / 2.4)))
        clock_face(c, 380, 300, 110, 11 + 1.2 * eio(clamp(st / 2.4)))
        money_counter(c, v, 1080, 330, 130, color=GOLD if v >= 1e9 else '#ffffff')
        text(c, 'YOUR SHARES', 1080, 190, 50, 'black', '#9aa6bd', eout(st / 0.3))
        if v >= 1e9:
            confetti(c, t, C.L(6) + 2.0, n=60)
        if t > C.L(7) - 0.1:
            k = popk(t, C.L(7))
            scaled(c, 960, 640, k, lambda: label_box(c, 'OFFICIALLY A BILLIONAIRE', 0, 0, 80, '#14254f', GOLD, f='anton'))
            c.drawOval(skia.Rect(860, 740, 1060, 790), P('#f4f6fa', clamp((t - C.L(7) - 0.8) / 0.3)))
            label_box(c, 'LUNCH: NOT YET', 960, 860, 40, '#ffffff', '#0b1020', a=clamp((t - tline(C, 7, 0.6)) / 0.3))

    def Msgs(c, t, st):  # lines 8-9: 200 messages, one from Jo: still have our first dollar?
        exchange_bg(c, st, beams=0.4)
        fill(c, '#05070f', 0.5)
        t0 = C.L(9) - C.L(8)
        if t < C.L(8) + 1.6:
            def scr(cc):
                vgrad(cc, ['#141824', '#0d1019'], x0=-136, y0=-286, x1=136, y1=286)
                n = int(lerp(1, 200, eout(clamp(st / 1.2))))
                for i in range(7):
                    rrect(cc, -120, -250 + i * 72, 120, -194 + i * 72, 12, P('#2a3040'))
                    cc.drawCircle(-90, -222 + i * 72, 18, P(JO if i == 3 else '#5a6375'))
                    rrect(cc, -60, -232 + i * 72, 90 - (i % 3) * 30, -214 + i * 72, 5, P('#9aa6bd'))
                cc.drawCircle(110, -270, 40, P(RED))
                text(cc, str(n), 110, -256, 36, 'anton', '#ffffff')
            phone(c, 960, 520, 1.3, screen=scr, glow=0.6)
        else:
            phone(c, 960, 520, 1.3, glow=1.0, screen=phone_msgs(['still have our first dollar?'], st=st, t0s=[t0 + 0.25], size=34))

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Suit), (C.cut(3), Ring), (C.cut(4), Avg), (C.cut(6), Lunch),
             (C.cut(8), Msgs)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 10: THE TOP =======================
def scene_top(C):
    def A(c, t, st):   # line 0: 48, one of the richest people alive
        c.save()
        cam(c, 960, 560, 1.0 + 0.04 * st)
        penthouse_bg(c, st, dusk=0.6)
        person(c, 960, 980, 440, back=True)
        c.restore()
        label_box(c, 'AGE 48', 960, 200, 64, '#14254f', GOLD, a=clamp((st - 0.6) / 0.3), f='anton')

    def B(c, t, st):   # line 1: your fortune, $100 billion
        night_money_bg(c, st)
        bill_rain(c, st, n=18, seed=2, a=0.35)
        v = lerp(1e9, 100e9, eio(clamp(st / 1.6)))
        money_counter(c, v, 960, 580, 116)
        text(c, 'YOUR FORTUNE', 960, 400, 60, 'black', '#ffffff', eout(st / 0.3))

    def Ice(c, t, st):  # lines 2-3: more than twice Iceland's yearly economy; sorry, Iceland (fact card on line 2)
        vgrad(c, ['#0d1430', '#16204a'])
        base = 800
        k = eout(clamp(st / 0.8))
        money_bar(c, 620, base, 300, 560 * k, GOLD, 'YOUR FORTUNE', '$100B')
        k2 = eout(clamp((st - 0.6) / 0.8))
        sad = ss(C.L(3), C.L(3) + 0.5, t)
        money_bar(c, 1220, base, 300, 216 * k2 * (1 - 0.06 * sad), '#7fd0ff', "ICELAND'S ECONOMY, 1 YEAR", '$39B')
        if sad > 0:
            label_box(c, 'SORRY, ICELAND.', 1220, 380, 56, '#14254f', '#7fd0ff', a=sad, f='anton')

    def Loop(c, t, st):  # line 4: that number only one human has ever reached?
        number_ladder(c, eio(clamp(st / 2.0)))

    def Trillion(c, t, st):  # line 5: a trillion dollars, first time ever this year
        vgrad(c, ['#1a1430', '#05070f'])
        c.drawCircle(960, 500, 600, P(shader=rad(960, 500, 600, [('#ffffff', 0.18), ('#ffffff', 0)])))
        slam(c, '$1,000,000,000,000', 960, 520, st - 0.1, 150, '#ffffff')
        text(c, 'ONE TRILLION DOLLARS', 960, 640, 60, 'black', GOLD, clamp((st - 0.6) / 0.3))
        if t > tline(C, 5, 0.45):
            label_box(c, '2026: ONE PERSON CROSSED IT. FIRST TIME EVER.', 960, 820, 48, '#14254f', GOLD,
                      a=clamp((t - tline(C, 5, 0.45)) / 0.3))

    def Glass(c, t, st):  # lines 6-8: how long a trillion lasts at $1M a day; longer; about 2,700 years
        vgrad(c, ['#0d1430', '#16204a'])
        frac = clamp((t - C.L(6)) / (C.L(8) + 1.4 - C.L(6)))
        hourglass(c, 520, 560, 1.15, frac, st)
        text(c, 'SPEND $1 MILLION', 1220, 260, 70, 'anton', '#ffffff', eout(st / 0.3))
        text(c, 'EVERY SINGLE DAY', 1220, 340, 56, 'black', GOLD, clamp((st - 0.3) / 0.3))
        if t < C.L(7) - 0.05:
            big_num(c, '? YEARS', 1220, 620, 160, sc=0.9 + 0.1 * math.sin(st * 4))
        elif t < C.L(8) - 0.05:
            slam(c, 'LONGER.', 1220, 620, t - C.L(7) + 0.05, 170, GOLD)
        else:
            yrs = int(lerp(100, 2700, eout(clamp((t - C.L(8)) / 1.0))))
            big_num(c, '{:,} YEARS'.format(yrs), 1220, 620, 150, color=GOLD)
            text(c, 'BEFORE IT RUNS OUT', 1220, 720, 50, 'black', '#ffffff', clamp((t - C.L(8) - 0.5) / 0.3))

    def Photo(c, t, st):  # line 9: answer Jo with a photo of your first dollar
        c.save()
        cam(c, 960, 500, 1.0 + 0.03 * st)
        penthouse_bg(c, st, dusk=1.0)
        rrect(c, 260, 720, 1660, 780, 8, P('#5b3f2c'))
        dollar_bill(c, 1300, 640, 0.8, rot=-3, tape=True, glow=0.4)
        c.restore()
        snap = tline(C, 9, 0.45)

        def scr(cc):
            vgrad(cc, ['#141824', '#0d1019'], x0=-136, y0=-286, x1=136, y1=286)
            text(cc, 'JO', 0, -230, 36, 'black', '#ffffff')
            if t > snap:
                rrect(cc, -10, -150, 126, 0, 16, P('#3a2a20'))
                dollar_bill(cc, 58, -75, 0.36, rot=-3, tape=True)
                text(cc, 'still here.', 120, 40, 28, 'bold', '#ffffff', align='right')
        phone(c, 620, 520, 1.15, rot=-4, screen=scr)
        flash(c, t - snap, 0.3)

    def Reply(c, t, st):  # line 10: Jo replies: told you we needed a bigger table
        vgrad(c, ['#7fc3ff', '#ffe9c9'], x1=W, y1=800)
        c.drawRect(skia.Rect(0, 800, W, H), P('#5aa05c'))
        lemonade_stand(c, 1380, 620, 1.25 + 0.05 * st, st, sign='BIGGER TABLE', cups=5)
        phone(c, 560, 540, 1.15, rot=3, glow=0.8,
              screen=phone_msgs(['told you we needed a bigger table.'], st=st, t0s=[0.3], size=32))

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Ice), (C.cut(4), Loop), (C.cut(5), Trillion), (C.cut(6), Glass),
             (C.cut(9), Photo), (C.cut(10), Reply)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= CLOSE =======================
NAMES = ['The Lemonade Stand', 'The Bike Garage', 'The Dorm Room', 'The Pitch', 'The First Team', 'The Offer',
         'The Crash', 'The Unicorn', 'The Bell', 'The Top']


def scene_close(C):
    def A(c, t, st):
        night_money_bg(c, st, 0.6)
        text(c, 'WHICH LEVEL WOULD YOU STOP AT?', 960, 170, 84, 'anton', '#ffffff', eout(st / 0.4), shadow=0.5)
        cyc = int(st * 3) % 10
        ref = (5, 9) if t < C.L(1) + 0.3 else (cyc,)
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
            rrect(c, -160, -110, 160, 110, 20, P(GOLD if on else '#16213f'))
            text(c, str(i + 1), 0, 10, 110, 'anton', '#14254f' if on else GOLD)
            text(c, nm.upper(), 0, 80, fit(nm.upper(), 26, 290, 'black'), 'black', '#14254f' if on else '#ffffff')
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
            text(c, 'COMMENT YOUR LEVEL', 0, 14, 48, 'black', '#14254f')
            c.restore()

    def B(c, t, st):   # next time: lucid dreamer
        vgrad(c, ['#0b1030', '#1c1446'])
        draw_img(c, starfield(seed=44, n=260), 0, 0, alpha=0.7)
        c.drawCircle(1700, 170, 70, P('#f4f1e0'))
        c.drawCircle(1730, 150, 62, P('#1a1444'))
        # bed with a sleeper
        rrect(c, 1080, 720, 1840, 820, 16, P('#4a3a6a'))
        rrect(c, 1080, 660, 1840, 740, 30, P('#7d96c8'))
        person(c, 1180, 690, 300, rot=90, pose=dict(larm=10, larm2=10, rarm=-10, rarm2=-10))
        rrect(c, 1300, 640, 1820, 730, 36, P('#9fb3e0'))
        rrect(c, 1060, 600, 1100, 820, 10, P('#3a2a4a'))
        thought(c, 1450, 400, 560, 230, k=eout(clamp((st - 0.3) / 0.5)))
        if st > 0.6:
            text(c, '8 - 6 = ?', 1450, 400, 80, 'anton', '#14254f', clamp((st - 0.6) / 0.3))
            for sx in (-1, 1):
                ex = 1450 + sx * 70 + 26 * math.sin(st * 6)
                c.drawOval(skia.Rect(ex - 30, 430, ex + 30, 466), P('#ffffff'))
                c.drawOval(skia.Rect(ex - 30, 430, ex + 30, 466), P('#14254f', stroke=4))
                c.drawCircle(ex + 14 * math.sin(st * 6), 448, 11, P('#14254f'))
        text(c, 'NEXT TIME', 560, 330, 60, 'black', '#9fb3e0', eout(st / 0.4))
        text(c, 'EVERY LEVEL OF A', 560, 430, 80, 'anton', '#ffffff', eout(st / 0.5))
        text(c, 'LUCID DREAMER', 560, 590, 140, 'anton', GOLD, eout((st - 0.15) / 0.5), stroke=10, stroke_col=INK)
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


BUILDERS = dict(open=scene_open, lemonade=scene_lemonade, bikes=scene_bikes, dorm=scene_dorm, pitch=scene_pitch,
                team=scene_team, offer=scene_offer, crash=scene_crash, unicorn=scene_unicorn, bell=scene_bell,
                top=scene_top, close=scene_close)
