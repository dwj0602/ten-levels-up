"""Episode 3 - every level of a pro gamer. Props and helpers live in props.py (same folder)."""
from props import *

_cache = {}


def cached(key, fn):
    if key not in _cache:
        _cache[key] = layer(W, H, fn)
    return _cache[key]


def tline(C, i, frac):
    """time at a fraction of line i (for word-timed pops)."""
    return C.L(i) + C.ld[i] * frac


# ======================= shared backgrounds =======================
def _room(c):
    vgrad(c, ['#2a2346', '#1d1733'], x1=W, y1=820)
    c.drawRect(skia.Rect(0, 820, W, H), P(shader=lin(0, 820, 0, H, ['#3a2c25', '#241a16'])))
    c.drawLine(0, 821, W, 821, P('#4a3a33', stroke=6))
    rrect(c, 120, 170, 470, 500, 10, P('#120e22'))
    vgrad(c, ['#0b1030', '#1c2758'], x0=136, y0=186, x1=454, y1=484)
    draw_img(c, starfield(w=320, h=300, n=40, seed=8), 136, 186)
    c.drawLine(295, 186, 295, 484, P('#120e22', stroke=10))
    c.drawLine(136, 335, 454, 335, P('#120e22', stroke=10))
    rrect(c, 1500, 190, 1760, 520, 6, P('#3b2f66'))
    rrect(c, 1516, 206, 1744, 504, 4, P(shader=lin(1516, 206, 1744, 504, ['#ff4fd8', '#7a5cff'])))
    for i in range(5):
        a_ = math.radians(i * 72 - 90)
        c.drawCircle(1630 + math.cos(a_) * 60, 340 + math.sin(a_) * 60, 16, P('#ffffff', 0.8))
    rrect(c, 1540, 420, 1720, 470, 8, P('#ffffff', 0.85))


def room(c, st):
    draw_img(c, cached('room', _room), 0, 0)
    c.drawCircle(400, 235 + 10 * math.sin(st * 0.3), 26, P('#f4f1e0'))


def desk_setup(c, st, screen=None, kid=False, body=None, h=None, cx=960, base=900, mon_w=600, mon_h=330, seed=0,
               fight=0.0, headset=False, chair_col=RED, typing=1.0, arms=None, glow=1.0, pose=None, bg=True):
    if bg:
        room(c, st)
    c.drawCircle(cx, 330, 520, P(shader=rad(cx, 330, 520, [('#5f8dff', 0.22 * glow), ('#5f8dff', 0)])))
    desk_front(c, cx, 560, w=1080, floor=822)
    pc_tower(c, cx + 420, 560, 0.75, st)
    monitor(c, cx, 562, mon_w, mon_h, st, screen=screen, seed=seed, fight=fight)
    gamer_back(c, cx, base, h or (360 if kid else 330), st, kid=kid, body=body, headset=headset, chair_col=chair_col,
               typing=typing, arms=arms, pose=pose)


def flash(c, st, d=0.35, color='#ffffff'):
    if st < d:
        fill(c, color, 0.7 * (1 - st / d))


# ======================= OPEN =======================
def title_card(c, st, line2):
    arena_bg(c, st)
    c.drawRect(skia.Rect(0, 0, W, H), P(shader=rad(960, 560, 900, [('#3a1b6e', 0.6), ('#0a0518', 0)])))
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
    def A(c, t, st):   # line 0: 60,000 fans, headset makes them a whisper
        z = lerp(1.0, 1.18, eio(clamp(st / 4.5)))
        stadium(c, st, z=z, fx=960, fy=600)
        quiet = ss(tline(C, 0, 0.55), tline(C, 0, 0.8), t)
        # noise rings from the crowd, squashed by the headset
        for k in range(5):
            ph = (st * 0.9 + k * 0.2) % 1.0
            r = lerp(900, 260, ph) * lerp(1.0, 0.45, quiet)
            c.drawCircle(960, 640, r, P('#ffffff', 0.10 * (1 - quiet * 0.8) * ph, stroke=10))
        c.drawRect(skia.Rect(0, 0, W, H), P('#05030c', 0.35 * quiet))
        gamer_back(c, 960, 1260, 640, st, headset=True, typing=0.4, glow=mix(TEAL, '#ffffff', quiet))
        hx, hy, hr = head_pos(960, 1260 - 140 * 640 / 300 + 126 * 640 / 300, 640)
        if quiet > 0:
            for sx in (-1, 1):
                c.drawCircle(hx + sx * hr * 1.2, hy, hr * (0.5 + 0.9 * quiet), P(TEAL, 0.25 * quiet, blur=20))
        k = popk(st, 0.25)
        scaled(c, 960, 170, k, lambda: label_box(c, '60,000 FANS', 0, 0, 64, YEL, '#0b0f1a', accent=YEL))
        if quiet > 0.3:
            label_box(c, 'WHISPER MODE', 1460, 520, 40, '#14254f', TEAL, a=clamp((quiet - 0.3) * 3))

    def B(c, t, st):   # line 1: one more win
        arena_bg(c, st)
        c.save()
        cam(c, 960, 560, 1.0 + 0.04 * st)
        trophy(c, 960, 540, 1.3, glow=0.7 + 0.3 * math.sin(st * 4))
        c.restore()
        scoreboard(c, 960, 760, 'YOU', 'THEM', '2', '2', a=eout(st / 0.3), w=860)
        k = popk(st, 0.5)
        scaled(c, 960, 170, k, lambda: label_box(c, 'ONE WIN FROM BEST IN THE WORLD', 0, 0, 56, '#14254f', YEL))
        crowd(c, st, 1000, seed=4)

    def Cc(c, t, st):  # line 2: hands freezing, heart pounding
        vgrad(c, ['#0f1a2e', '#070b14'])
        c.save()
        dx, dy = shake(t, 4)
        cam(c, 960, 560, 1.05 + 0.04 * st, dx, dy)
        keyboard(c, 760, 600, 900, st=st)
        for sx in (-1, 1):
            hx, hy = 760 + sx * 190 + 4 * math.sin(st * 37 + sx), 590 + 3 * math.sin(st * 41)
            c.drawOval(skia.Rect(hx - 95, hy - 55, hx + 95, hy + 70), P(GRAY_L))
            for j in range(4):
                fx = hx - 66 + j * 44
                rrect(c, fx - 17, hy - 120 + abs(j - 1.5) * 12, fx + 17, hy - 10, 17, P(GRAY_L))
            rrect(c, hx - 80, hy + 50, hx + 80, hy + 200, 30, P(GRAY))
            if sx > 0:
                c.drawRect(skia.Rect(hx - 80, hy + 90, hx + 80, hy + 125), P(YEL))
        for i in range(30):
            rnd = random.Random(i)
            fx = rnd.uniform(300, 1220)
            fy = rnd.uniform(420, 780)
            c.drawCircle(fx, fy, rnd.uniform(3, 7), P('#cfefff', 0.6 * (0.5 + 0.5 * math.sin(st * 3 + i))))
        c.restore()
        hb = (st * 1.9) % 1.0
        beat = 1 + 0.18 * math.exp(-hb * 9)
        c.save()
        c.translate(1480, 470)
        c.scale(beat, beat)
        hp = skia.Path()
        hp.moveTo(0, 90)
        hp.cubicTo(-160, -20, -110, -150, 0, -70)
        hp.cubicTo(110, -150, 160, -20, 0, 90)
        c.drawPath(hp, P(RED))
        c.restore()
        ecg = skia.Path()
        for i in range(0, 700, 6):
            ph = ((i / 700) * 2 - st * 1.9) % 1.0
            y = 760 - (120 if 0.5 < ph < 0.53 else (-60 if 0.53 <= ph < 0.56 else 0))
            if i == 0:
                ecg.moveTo(1130 + i, y)
            else:
                ecg.lineTo(1130 + i, y)
        c.drawPath(ecg, P(GREEN, stroke=6))
        label_box(c, 'FREEZING HANDS', 760, 330, 52, '#14254f', '#cfefff', a=eout(st / 0.3))
        label_box(c, 'POUNDING HEART', 1480, 250, 52, '#ffffff', RED, a=eout((st - 1.1) / 0.3))

    def D(c, t, st):   # line 3: expiration date, Level 9
        vgrad(c, ['#1a1030', '#0a0518'])
        c.save()
        cam(c, 960, 520, 1.0 + 0.03 * st)
        rrect(c, 460, 220, 1460, 760, 30, P('#f4f1e8'))
        rrect(c, 460, 220, 1460, 340, 30, P('#14254f'))
        c.drawRect(skia.Rect(460, 300, 1460, 340), P('#14254f'))
        text(c, 'REFLEXES', 960, 310, 90, 'anton', '#ffffff')
        text(c, 'SPEED:', 520, 440, 56, 'black', '#14254f', align='left')
        text(c, 'ELITE', 1400, 440, 56, 'anton', GREEN, align='right')
        text(c, 'BEST BEFORE:', 520, 560, 56, 'black', '#14254f', align='left')
        q = '??' if t < tline(C, 3, 0.6) else 'LEVEL 9'
        text(c, q, 1400, 560, 70, 'anton', RED, align='right')
        for i in range(24):
            x = 540 + i * 36
            c.drawRect(skia.Rect(x, 640, x + (10 if i % 3 else 18), 720), P('#14254f'))
        c.restore()
        stamp(c, 'EXPIRES', 1480, 250, st - 1.0, size=90, color=RED, rot=12)

    def E(c, t, st):   # line 4: flashback, hand-me-down controller
        c.save()
        cam(c, 960, 560, 1.12 - 0.04 * st)
        bedroom(c, t, st, win=None)
        c.restore()
        flash(c, st)
        k = popk(st, 0.25)
        scaled(c, 960, 150, k, lambda: label_box(c, '17 YEARS EARLIER', 0, 0, 52, '#ffffff', '#0b1020', accent=YEL))

    def Ttl(c, t, st):
        title_card(c, st, 'BEING A PRO GAMER')

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), Ttl)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 1: THE HAND-ME-DOWN =======================
def bedroom(c, t, st, win=None, you_up=0.0, sis_slump=0.0, sister=True, play=1.0, tv_screen=None):
    room(c, st)
    c.drawCircle(960, 420, 620, P(shader=rad(960, 420, 620, [('#5f8dff', 0.25), ('#5f8dff', 0)])))
    rrect(c, 560, 640, 1360, 820, 10, P('#4a3428'))
    rrect(c, 560, 640, 1360, 660, 10, P('#5b4232'))
    tv(c, 960, 600, 680, 380, st, screen=tv_screen or split_race(st, win))
    if sister:
        kid_on_floor(c, 1180, 820, 330, st + 1, body=SIS, band=False, slump=sis_slump, bag='#8a5fc0', play=play)
    kid_on_floor(c, 740 if sister else 960, 820, 330, st, arms_up=you_up, bag='#3f6fd1', play=play)


def scene_bedroom(C):
    def A(c, t, st):   # lines 0-1: beat your sister; "the controller was broken"
        win_t = tline(C, 0, 0.7)
        up = ss(win_t, win_t + 0.25, t) * (1 - ss(C.L(1) + 0.3, C.L(1) + 0.55, t))
        c.save()
        cam(c, 960, 560, 1.0 + 0.025 * st)
        bedroom(c, t, st, win='P1' if t > win_t else None, you_up=up, sis_slump=ss(win_t, win_t + 0.5, t))
        c.restore()
        vignette(c, 0.45)
        if t > C.L(1):
            k = popk(t, C.L(1) + 0.05)
            speech(c, ['THE CONTROLLER', 'IS BROKEN!'], 1450, 250, 52, k=k, tail=(-1, 1))
        if win_t < t < C.L(1):
            burst(c, 740, 560, t - win_t, 200)

    def Ctl(c, t, st):  # lines 2-3: it wasn't; hand-me-down, sticky buttons, drifting stick
        vgrad(c, ['#2a2346', '#141024'])
        c.drawCircle(960, 520, 700, P(shader=rad(960, 520, 700, [('#8f7bff', 0.35), ('#8f7bff', 0)])))
        c.save()
        cam(c, 960, 520, 1.0 + 0.03 * st)
        sticky = ss(C.L(3) + 0.4, C.L(3) + 1.2, t)
        drift = ss(tline(C, 3, 0.55), tline(C, 3, 0.85), t)
        controller(c, 960, 520, 2.0, sticky=sticky, body=('#59627a', '#2a3040'),
                   lstick=(-12 * drift * (1 + 0.3 * math.sin(st * 3)), 0))
        c.restore()
        if t < C.L(3) - 0.1:
            stamp(c, 'WORKS FINE', 960, 820, st - 0.15, size=100, color=GREEN, rot=-6)
            text(c, '✓', 1340, 820, 110, 'sym', GREEN, clamp((st - 0.3) / 0.2))
        else:
            k1 = popk(t, C.L(3) + 0.1)
            scaled(c, 960, 160, k1, lambda: label_box(c, 'HAND-ME-DOWN', 0, 0, 60, '#14254f', YEL))
            if sticky > 0:
                label_box(c, 'STICKY BUTTONS', 1450, 360, 44, '#ffffff', '#6b4f12', a=sticky, accent=YEL)
            if drift > 0:
                arrow(c, 520, 700, lerp(520, 300, drift), 700, YEL, drift, 14, 44)
                label_box(c, 'DRIFTS LEFT', 520, 800, 44, '#14254f', YEL, a=drift)

    def Night(c, t, st):  # line 4: play until your thumbs ache
        c.save()
        cam(c, 960, 600, 1.06 + 0.03 * st)
        bedroom(c, t, st, sister=False, tv_screen=lambda c_, x0, y0, x1, y1: game_screen(c_, x0, y0, x1, y1, st, seed=2))
        c.restore()
        fill(c, '#05030c', 0.35)
        hrs = 21 + 4 * eio(clamp(st / 2.8))
        clock_face(c, 1630, 330, 120, hrs)
        lab = '%d PM' % (int(hrs) - 12) if hrs < 24 else '%d AM' % max(1, int(hrs) - 24)
        label_box(c, lab, 1630, 530, 48, '#ffffff', '#0b1020', accent=YEL)
        for i in range(3):
            a_ = clamp((st - 0.8 - i * 0.4) / 0.2)
            text(c, '!', 860 + i * 40, 520 - i * 12, 70, 'anton', CORAL, a_ * (0.6 + 0.4 * math.sin(st * 8 + i)))

    def Earth(c, t, st):  # lines 5-6: 3.7 billion players, almost none paid
        fill(c, '#03050c')
        draw_img(c, starfield(seed=31, n=420), 0, 0, alpha=0.8)
        draw_earth(c, 960, 600, 330, t=st, spin=0.01, light=(-0.4, -0.5), night=0.5)
        grow = eout(clamp((st - 0.2) / 2.0))
        none_k = ss(C.L(6) - 0.1, C.L(6) + 0.5, t)
        rnd = random.Random(9)
        for i in range(260):
            ang = rnd.uniform(0, 2 * math.pi)
            rr = 330 * math.sqrt(rnd.random())
            px, py = 960 + math.cos(ang) * rr, 600 + math.sin(ang) * rr
            if px > 960 + 30 * math.sin(py * 0.02):
                continue
            if rnd.random() > grow:
                continue
            paid = i % 70 == 0
            colr = mix(YEL, '#7d8596', none_k) if not paid else YEL
            c.drawCircle(px, py, 5 + (5 * none_k * (0.6 + 0.4 * math.sin(st * 6)) if paid else 0), P(colr, 0.95))
        n = 3.7 * eout(clamp(st / 1.8))
        big_num(c, '%.1f BILLION' % n, 960, 190, 130, a=1.0)
        text(c, 'PEOPLE PLAY VIDEO GAMES', 960, 250, 40, 'black', '#ffffff', clamp(st / 0.5))
        if st > 2.6 and none_k < 0.5:
            dashed_circle(c, 960, 600, 360, YEL, a=clamp((st - 2.6) / 0.3), width=5, rot=st * 10)
            label_box(c, 'ALMOST HALF THE PLANET', 1460, 840, 44, '#14254f', YEL, a=clamp((st - 2.8) / 0.3))
        if none_k > 0:
            label_box(c, 'GET PAID: ALMOST NONE', 1460, 840, 44, '#ffffff', '#3a1020', a=none_k, accent=CORAL)

    def Dinner(c, t, st):  # lines 7-8: going pro / finish your peas
        vgrad(c, ['#3b2d4f', '#2a2140'], x1=W, y1=800)
        c.drawRect(skia.Rect(0, 800, W, H), P('#3a2c25'))
        c.drawCircle(960, 160, 60, P('#ffe7a6', 0.9))
        c.drawCircle(960, 160, 240, P('#ffe7a6', 0.15, blur=40))
        c.drawLine(960, 0, 960, 100, P('#1a1428', stroke=6))
        c.save()
        cam(c, 960, 600, 1.0 + 0.03 * st)
        person(c, 560, 620, 300, kid=True, pose=POSE_REACH if t > C.L(7) + 0.2 else None)
        rrect(c, 440, 620, 680, 650, 8, P('#6b4a32'))
        c.drawRect(skia.Rect(460, 650, 484, 800), P('#5b3b20'))
        c.drawRect(skia.Rect(636, 650, 660, 800), P('#5b3b20'))
        rrect(c, 700, 600, 1500, 630, 8, P('#8a5f3f'))
        c.drawRect(skia.Rect(740, 630, 770, 800), P('#6b4a32'))
        c.drawRect(skia.Rect(1430, 630, 1460, 800), P('#6b4a32'))
        rrect(c, 1330, 690, 1470, 712, 6, P('#5b3b20'))
        c.drawRect(skia.Rect(1345, 712, 1361, 800), P('#4a3020'))
        c.drawRect(skia.Rect(1440, 712, 1456, 800), P('#4a3020'))
        c.drawRect(skia.Rect(1450, 520, 1468, 712), P('#4a3020'))
        person(c, 1380, 800, 330, body=MOM, band=False, flip=True, pose=dict(POSE_SIT, rarm=60, rarm2=90, larm=70, larm2=95))
        c.drawOval(skia.Rect(760, 580, 940, 610), P('#f4f1e8'))
        for i in range(9):
            rnd = random.Random(i + 40)
            c.drawCircle(800 + rnd.uniform(0, 100), 588 + rnd.uniform(0, 12), 9, P('#5cbf4a'))
        c.restore()
        if t > C.L(7):
            speech(c, ["I'M GOING PRO!"], 640, 220, 60, k=popk(t, C.L(7) + 0.2), tail=(-1, 1))
        if t > C.L(8):
            speech(c, ['FINISH', 'YOUR PEAS.'], 1440, 300, 56, k=popk(t, C.L(8) + 0.15), tail=(-1, 1),
                   bg='#ffe7a6')

    def Menu(c, t, st):   # line 9: a mode where every match moves a number next to your name
        vgrad(c, ['#0f1230', '#1d1446'])
        for i in range(12):
            c.drawLine(0, 120 + i * 80, W, 40 + i * 80, P('#2a2a5a', 0.4, stroke=2))
        c.save()
        cam(c, 960, 540, 1.0 + 0.04 * st)
        for i, (lab, y) in enumerate((('PLAY', 380), ('RANKED', 520), ('SETTINGS', 660))):
            on = lab == 'RANKED' and st > 0.9
            pressed = 0.94 if lab == 'RANKED' and 0.9 < st < 1.05 else 1.0
            c.save()
            c.translate(560, y)
            c.scale(pressed, pressed)
            rrect(c, -300, -55, 300, 55, 18, P(YEL if on else '#232a55'))
            text(c, lab, 0, 24, 68, 'anton', '#14254f' if on else '#ffffff')
            c.restore()
        cx = lerp(1000, 640, eout(clamp(st / 0.9)))
        cy = lerp(800, 545, eout(clamp(st / 0.9)))
        p = skia.Path()
        p.moveTo(cx, cy)
        p.lineTo(cx, cy + 56)
        p.lineTo(cx + 15, cy + 42)
        p.lineTo(cx + 36, cy + 48)
        p.close()
        c.drawPath(p, P('#ffffff'))
        c.drawPath(p, P(INK, stroke=3))
        rrect(c, 1040, 330, 1700, 720, 26, P('#0b0f1a', 0.9))
        c.drawCircle(1150, 450, 60, P(GRAY))
        text(c, TAG, 1240, 470, 70, 'anton', '#ffffff', align='left')
        pulse = 1 + 0.08 * math.sin(st * 6) * ss(1.2, 1.6, st)
        c.save()
        c.translate(1370, 640)
        c.scale(pulse, pulse)
        rrect(c, -230, -80, 230, 40, 20, P(YEL, ss(1.2, 1.6, st)))
        text(c, 'RATING: ???' if st < 1.2 else 'RATING: 1,000', 0, 4, 60, 'anton', '#14254f' if st >= 1.2 else '#ffffff')
        c.restore()
        c.restore()

    shots = [(0, A), (C.cut(2), Ctl), (C.cut(4), Night), (C.cut(5), Earth), (C.cut(7), Dinner), (C.cut(9), Menu)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 2: THE RANKED GRIND =======================
def ladder(c, x, y0, y1, st, tok, a=1.0, tiers=6):
    c.drawLine(x - 90, y0 - 40, x - 90, y1 + 40, P('#8b93a6', a, stroke=12))
    c.drawLine(x + 90, y0 - 40, x + 90, y1 + 40, P('#8b93a6', a, stroke=12))
    for i in range(tiers):
        y = lerp(y1, y0, i / (tiers - 1))
        c.drawLine(x - 90, y, x + 90, y, P('#8b93a6', a, stroke=10))
        badge(c, x + 200, y, 52, i, a)
        text(c, TIERS[i][0], x + 280, y + 16, 40, 'black', TIERS[i][1], a, align='left')
    ty = lerp(y1, y0, tok / (tiers - 1))
    c.drawCircle(x, ty - 46, 40, P(GRAY, a))
    c.drawCircle(x, ty - 46, 40, P(YEL, a, stroke=6))
    text(c, 'D', x, ty - 28, 50, 'anton', '#ffffff', a)


def scene_ranked(C):
    def A(c, t, st):   # line 0: ten straight losses
        c.save()
        cam(c, 960, 560, 1.0 + 0.02 * st)
        desk_setup(c, st, screen=result_screen('DEFEAT', CORAL), kid=True, typing=0.3)
        c.restore()
        vignette(c, 0.5)
        for i in range(10):
            t0 = 1.6 + i * 0.22
            k = popk(st, t0, 0.25)
            if k > 0:
                xmark(c, 640 + i * 70, 120, 24 * k, RED, w=10)
        if st > 1.6:
            label_box(c, 'LOSS STREAK', 1720, 140, 40, '#ffffff', '#3a1020', a=clamp((st - 1.6) / 0.3), accent=CORAL)

    def B(c, t, st):   # line 1: welcome to ranked, climb / fall
        vgrad(c, ['#0f1230', '#1d1446'])
        win_t, lose_t = tline(C, 1, 0.48), tline(C, 1, 0.82)
        tok = 1.0 + eout(clamp((t - win_t) / 0.35)) - ein(clamp((t - lose_t) / 0.3))
        ladder(c, 760, 220, 820, st, tok)
        text(c, 'RANKED', 330, 470, 150, 'anton', YEL, eout(st / 0.3), shadow=0.5)
        if t > win_t:
            label_box(c, 'WIN: CLIMB', 1500, 330, 52, '#14254f', GREEN, a=clamp((t - win_t) / 0.2))
            arrow(c, 1500, 470, 1500, 380, GREEN, clamp((t - win_t) / 0.2), 14, 40)
        if t > lose_t:
            label_box(c, 'LOSE: FALL', 1500, 700, 52, '#ffffff', RED, a=clamp((t - lose_t) / 0.2))
            arrow(c, 1500, 540, 1500, 630, RED, clamp((t - lose_t) / 0.2), 14, 40)

    def Bl(c, t, st):  # line 2: blame internet, teammates, chair
        vgrad(c, ['#1a1030', '#0a0518'])
        text(c, 'WHOSE FAULT?', 960, 190, 100, 'anton', '#ffffff', eout(st / 0.3), shadow=0.5)
        items = [('YOUR INTERNET', 420, 0.25), ('TEAMMATES', 960, 0.55), ('YOUR CHAIR', 1500, 0.85)]
        for lab, x, fr in items:
            t0 = tline(C, 2, fr) - 0.35
            k = popk(t, t0)
            if k <= 0:
                continue
            c.save()
            c.translate(x, 540)
            c.scale(k, k)
            if lab == 'YOUR INTERNET':
                for j in range(3):
                    r_ = 60 + j * 55
                    c.drawArc(skia.Rect(-r_, -r_ + 60, r_, r_ + 60), 225, 90, False, P('#8b93a6' if j else RED, stroke=18))
                c.drawCircle(0, 60, 16, P('#ffffff'))
                xmark(c, 90, -60, 26, RED, w=10)
            elif lab == 'TEAMMATES':
                for j in range(4):
                    person_icon(c, -150 + j * 100, 40, 4.0, MATES[j])
            else:
                chair_back(c, 0, 80, 1.4, RED)
            c.restore()
            label_box(c, lab, x, 800, 48, '#14254f', YEL, a=clamp(k))

    def Rp(c, t, st):  # line 3: watching replays of your mistakes
        vgrad(c, ['#0b0e18', '#141a2a'])
        x0, y0, x1, y1 = 260, 150, 1660, 760
        rrect(c, x0 - 16, y0 - 16, x1 + 16, y1 + 16, 18, P('#0b0f1a'))
        game_screen(c, x0, y0, x1, y1, 1.0 + 0.15 * math.sin(st * 2), seed=5, dim=0.25)
        rrect(c, x0 + 30, y0 + 30, x0 + 270, y0 + 100, 12, P(RED))
        text(c, 'REPLAY', x0 + 150, y0 + 88, 56, 'anton', '#ffffff')
        for j in range(2):
            p = skia.Path()
            bx = 940 + j * 60 - 30 * ((st * 2) % 1.0)
            p.moveTo(bx, 400)
            p.lineTo(bx - 60, 455)
            p.lineTo(bx, 510)
            p.close()
            c.drawPath(p, P('#ffffff', 0.85))
        n = min(3, int(max(0, st - 0.5) / 1.0) + (1 if st > 0.5 else 0))
        spots = [(620, 620), (1180, 300), (1420, 560)]
        for i in range(n):
            sx, sy = spots[i]
            k = popk(st, 0.5 + i * 1.0)
            c.drawCircle(sx, sy, 70 * k, P(RED, stroke=10))
            label_box(c, 'MISTAKE #%d' % (i + 1), sx, sy - 100, 40, '#ffffff', RED, a=clamp(k))
        if st > 2.6:
            label_box(c, 'PAINFUL', 960, 860, 54, '#14254f', YEL, a=clamp((st - 2.6) / 0.2))

    def Apm(c, t, st):  # lines 4-5: up to 10 moves a second; you manage 3, one was a sneeze
        vgrad(c, ['#0f1a2e', '#070b14'])
        if t < C.L(5) - 0.1:
            c.save()
            cam(c, 960, 640, 1.0 + 0.03 * st)
            keyboard(c, 960, 730, 1000, st=st, mash=1.0)
            c.restore()
            n = int(lerp(0, 10, eout(clamp((st - 0.6) / 1.6))))
            big_num(c, str(n), 960, 450, 250, sc=1 + 0.05 * math.sin(st * 20))
            text(c, 'MOVES EVERY SECOND', 960, 535, 56, 'black', '#ffffff', eout(st / 0.4))
            label_box(c, 'TOP PLAYERS', 960, 165, 52, '#14254f', YEL, a=eout(st / 0.3))
        else:
            s5 = t - C.L(5)
            bar_meter(c, 360, 380, 1200, 80, 1.0 * eout(clamp(s5 / 0.6)), 'TOP PLAYERS', YEL, val='10')
            yk = eout(clamp((s5 - 0.6) / 0.6))
            bar_meter(c, 360, 620, 1200, 80, 0.3 * yk, 'YOU', CORAL, val='3' if yk > 0.5 else '')
            sn = tline(C, 5, 0.72)
            if t > sn:
                speech(c, ['ACHOO!'], 900, 560, 56, k=popk(t, sn), tail=(-1, 1))

    def Sch(c, t, st):  # line 6: before school, after school, during dinner
        vgrad(c, ['#1d1446', '#0f1230'])
        panels = [('BEFORE SCHOOL', 380, 0.22), ('AFTER SCHOOL', 960, 0.5), ('DURING DINNER', 1540, 0.8)]
        for lab, x, fr in panels:
            t0 = tline(C, 6, fr) - 0.4
            k = popk(t, t0)
            if k <= 0:
                continue
            c.save()
            c.translate(x, 500)
            c.scale(k, k)
            rrect(c, -250, -230, 250, 230, 24, P('#0b0f1a'))
            c.save()
            c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(-236, -216, 236, 216), 16, 16))
            if lab == 'BEFORE SCHOOL':
                vgrad(c, ['#ffb36b', '#ffd9a0'], x0=-236, y0=-216, x1=236, y1=216)
                c.drawCircle(0, 60, 70, P('#fff1a6'))
                c.drawRect(skia.Rect(-236, 80, 236, 216), P('#3f6d4c'))
            elif lab == 'AFTER SCHOOL':
                vgrad(c, ['#7fc3ff', '#cfe9ff'], x0=-236, y0=-216, x1=236, y1=216)
                c.drawCircle(120, -120, 50, P('#fff1a6'))
                rrect(c, -160, -40, 160, 150, 6, P('#c9584a'))
                c.drawRect(skia.Rect(-236, 150, 236, 216), P('#5aa05c'))
                for j in range(3):
                    c.drawRect(skia.Rect(-120 + j * 90, 10, -70 + j * 90, 60), P('#fff4c4'))
            else:
                vgrad(c, ['#3b2d4f', '#2a2140'], x0=-236, y0=-216, x1=236, y1=216)
                c.drawOval(skia.Rect(-160, 40, 160, 120), P('#f4f1e8'))
                for j in range(9):
                    rnd = random.Random(j)
                    c.drawCircle(-80 + rnd.uniform(0, 160), 70 + rnd.uniform(-10, 20), 12, P('#5cbf4a'))
                controller(c, 0, -60, 0.45)
            c.restore()
            c.restore()
            label_box(c, lab, x, 820, 46, '#14254f', YEL, a=clamp(k))

    def Climb(c, t, st):  # line 7: bronze, silver, gold, and higher
        vgrad(c, ['#0f1230', '#1d1446'])
        frs = [0.32, 0.5, 0.66, 0.9]
        lit = 0
        for i, fr in enumerate(frs):
            if t > tline(C, 7, fr) - 0.2:
                lit = i + 1
        for i in range(5):
            x = 260 + i * 350
            y = 640 - i * 90
            on = i < lit or (i == 4 and lit == 4)
            k = popk(t, tline(C, 7, frs[min(i, 3)]) - 0.2) if on else 0
            badge(c, x, y, 110, i, a=1.0 if on else 0.25, glow=1.0 if on else 0.0)
            if on:
                text(c, TIERS[i][0], x, y + 170, 48, 'anton', TIERS[i][1], clamp(k))
        tx = lerp(260, 260 + 350 * min(4, max(0, lit - 1 + 0.0)), 1.0)
        ty = 640 - min(4, max(0, lit - 1)) * 90
        c.drawCircle(tx, ty - 170, 36, P(GRAY))
        c.drawCircle(tx, ty - 170, 36, P(YEL, stroke=6))
        text(c, 'D', tx, ty - 152, 46, 'anton', '#ffffff')

    names = ['NOVA', 'KITE', 'ORBIT', 'PIXL', 'ZENITH', 'MOSS', 'RUNE', 'VEGA', 'LUMEN', 'QUILL']

    def Lb(c, t, st):  # line 8: first page of the leaderboard
        vgrad(c, ['#0b0e18', '#141a2a'])
        rrect(c, 460, 120, 1460, 860, 26, P('#0b0f1a'))
        rrect(c, 460, 120, 1460, 220, 26, P('#232a55'))
        c.drawRect(skia.Rect(460, 190, 1460, 220), P('#232a55'))
        text(c, 'LEADERBOARD', 640, 192, 60, 'anton', '#ffffff', align='left')
        label_box(c, 'PAGE 1', 1320, 190, 40, '#14254f', YEL)
        rise = eout(clamp((st - 0.6) / 1.4))
        you_row = lerp(11.2, 8, rise)
        slot = int(math.ceil(you_row - 0.5))
        c.save()
        c.clipRect(skia.Rect(470, 228, 1450, 850))
        for r in range(1, 11):
            y = 280 + (r - 1) * 58
            c.drawLine(500, y + 18, 1420, y + 18, P('#1b2238', stroke=2))
            text(c, '#%d' % r, 520, y, 40, 'anton', '#8b93a6', align='left')
        for i, nm in enumerate(names):
            pos = i + 1
            if pos >= slot:
                pos += 1
            if pos > 10:
                continue
            text(c, nm, 640, 280 + (pos - 1) * 58, 40, 'black', '#c9d2dc', align='left')
        yy = 280 + (you_row - 1) * 58
        rrect(c, 490, yy - 44, 1430, yy + 18, 12, P(YEL))
        text(c, '#%d' % min(10, max(8, slot)), 520, yy, 40, 'anton', '#14254f', align='left')
        text(c, TAG, 640, yy, 44, 'anton', '#14254f', align='left')
        text(c, 'AGE 14', 1400, yy, 36, 'black', '#14254f', align='right')
        c.restore()

    def Msg(c, t, st):  # line 9: a fifth player for a real tournament, in person
        vgrad(c, ['#1a1030', '#0a0518'])
        c.save()
        cam(c, 960, 540, 1.0 + 0.03 * st)

        def scr(cc):
            vgrad(cc, ['#141824', '#0d1019'], x0=-136, y0=-286, x1=136, y1=286)
            text(cc, 'SQUAD CHAT', 0, -220, 34, 'black', '#ffffff')
            yy = -170
            msgs = [('need a 5th player!', 0.0), ('real tournament', 0.35), ('IN PERSON. saturday', 0.7)]
            for m, fr in msgs:
                if t > tline(C, 9, fr) - 0.2:
                    yy += msg_bubble(cc, m, -126, yy, 252, 30) + 16
            if t > tline(C, 9, 0.95):
                msg_bubble(cc, "I'M IN", 120, yy, 140, 30, me=True)

        phone(c, 960, 520, 1.25, rot=-4, screen=scr, glow=0.6 + 0.4 * math.sin(st * 5))
        c.restore()

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Bl), (C.cut(3), Rp), (C.cut(4), Apm), (C.cut(6), Sch),
             (C.cut(7), Climb), (C.cut(8), Lb), (C.cut(9), Msg)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 3: THE LAN =======================
def street(c, st, speed=240):
    vgrad(c, ['#ff9e6b', '#ffcf9a', '#ffe9c9'], [0, 0.6, 1], x1=W, y1=780)
    c.drawCircle(1500, 520, 90, P('#fff1c4', 0.9))
    skyline(c, st, speed=speed * 0.4, y=780, seed=11, col='#7d5a73', win='#ffe2a0', a=0.8)
    skyline(c, st, speed=speed * 0.7, y=800, seed=4, col='#4a3a5e', win='#ffd27a')
    c.drawRect(skia.Rect(0, 800, W, H), P('#3a3644'))
    c.drawRect(skia.Rect(0, 800, W, 830), P('#8b8698'))
    for i in range(12):
        x = (i * 220 - st * speed) % (W + 220) - 110
        c.drawRect(skia.Rect(x, 900, x + 110, 912), P('#e8e2d4'))


def lan_hall(c, st, z=1.0, fx=960, fy=500, net=0.0, crowd_k=1.0):
    vgrad(c, ['#070b1b', '#111a3a'])
    c.save()
    cam(c, fx, fy, z)
    for i in range(7):
        x = 160 + i * 270
        c.drawRect(skia.Rect(x, 170, x + 200, 230), P(['#7a5cff', '#ff4fd8', '#38c6d9'][i % 3], 0.5))
    rows = [(430, 0.45), (520, 0.6), (630, 0.78), (760, 1.0)]
    hub = (960, 300)
    rrect(c, hub[0] - 70, hub[1] - 40, hub[0] + 70, hub[1] + 40, 10, P('#1d2233'))
    for j in range(6):
        c.drawCircle(hub[0] - 50 + j * 20, hub[1], 5, P(GREEN, 0.5 + 0.5 * math.sin(st * 9 + j)))
    for ri, (y, s) in enumerate(rows):
        n = int(7 / s)
        sp = 1700 / n
        for i in range(n):
            x = 960 + (i - (n - 1) / 2) * sp
            if net > 0:
                c.drawLine(x, y - 70 * s, hub[0], hub[1], P(TEAL, 0.25 * net, stroke=2))
                ph = (st * 0.8 + i * 0.13 + ri * 0.3) % 1.0
                c.drawCircle(lerp(x, hub[0], ph), lerp(y - 70 * s, hub[1], ph), 4, P(TEAL, net))
        rrect(c, 960 - 900 * (0.6 + 0.4 * s), y - 10 * s, 960 + 900 * (0.6 + 0.4 * s), y + 20 * s, 6, P('#2a2f3d'))
        for i in range(n):
            x = 960 + (i - (n - 1) / 2) * sp
            rrect(c, x - 60 * s, y - 120 * s, x + 60 * s, y - 30 * s, 6, P('#0b0f1a'))
            rrect(c, x - 54 * s, y - 114 * s, x + 54 * s, y - 36 * s, 4,
                  P(mix('#2b6fd6', PINK, ((i * 37 + ri * 11) % 7) / 7), 0.85))
        for i in range(n):
            if random.Random(i * 7 + ri).random() > crowd_k:
                continue
            x = 960 + (i - (n - 1) / 2) * sp + 10 * s
            bob = 3 * math.sin(st * 5 + i + ri)
            c.drawCircle(x, y + 40 * s + bob, 34 * s, P('#05070f'))
            c.drawRect(skia.Rect(x - 44 * s, y + 60 * s + bob, x + 44 * s, y + 160 * s), P('#05070f'))
    c.restore()


def house_icon(c, x, y, s, st, i):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -60, -60, 60, 50, 4, P('#3b4a7a'))
    roof = skia.Path()
    roof.moveTo(-75, -55)
    roof.lineTo(0, -120)
    roof.lineTo(75, -55)
    roof.close()
    c.drawPath(roof, P('#7a3b4a'))
    for wx in (-30, 30):
        g = 0.6 + 0.4 * math.sin(st * 4 + i + wx)
        rrect(c, wx - 18, -30, wx + 18, 0, 3, P(mix('#5f8dff', PINK, (i % 3) / 3), g))
    c.restore()


def scene_lan(C):
    def A(c, t, st):   # line 0: carrying your whole computer across town
        street(c, st, speed=260)
        x = 820
        person(c, x, 860, 380, pose=dict(pose_walk(st, 1.7), larm=-40, larm2=-80, rarm=40, rarm2=80))
        pc_tower(c, x + 6, 800, 0.95, st)
        for i in range(3):
            ph = (st * 1.5 + i * 0.33) % 1.0
            c.drawCircle(x + 120, 420 - ph * 40, 9, P('#9fd3ff', 1 - ph))
        k = popk(st, 1.6)
        scaled(c, 1450, 260, k, lambda: label_box(c, 'ACROSS TOWN', 0, 0, 56, '#14254f', YEL))

    def B(c, t, st):   # line 1: mom drives, you hold the monitor like a baby
        street(c, st, speed=900)
        for i in range(8):
            rnd = random.Random(i)
            y = rnd.uniform(560, 860)
            x = (rnd.uniform(0, W) - st * 1400) % (W + 300) - 150
            c.drawLine(x, y, x + 160, y, P('#ffffff', 0.5, stroke=4))

        def inside(cc):
            vgrad(cc, ['#bfe3f7', '#8fc4e0'], x0=-150, y0=-240, x1=190, y1=-160)
            person(cc, 120, -60, 220, body=MOM, band=False, pose=dict(larm=80, larm2=95, rarm=80, rarm2=95))
            person(cc, -60, -60, 210, pose=dict(larm=70, larm2=120, rarm=70, rarm2=120))
            rrect(cc, -110, -200, -10, -150, 6, P('#14171f'))
            rrect(cc, -104, -194, -16, -156, 4, P('#3a4152'))

        car(c, 960, 860, 1.5, st, inside=inside)
        for i in range(3):
            ph = (st * 0.8 + i * 0.33) % 1.0
            hx = 830 + i * 50 + 20 * math.sin(st * 3 + i)
            hy = 380 - ph * 160
            hp = skia.Path()
            hp.moveTo(hx, hy + 18)
            hp.cubicTo(hx - 30, hy - 4, hx - 18, hy - 26, hx, hy - 12)
            hp.cubicTo(hx + 18, hy - 26, hx + 30, hy - 4, hx, hy + 18)
            c.drawPath(hp, P(PINK, 1 - ph))
        k = popk(t, tline(C, 1, 0.55))
        scaled(c, 1450, 220, k, lambda: label_box(c, 'HANDLE WITH CARE', 0, 0, 50, '#ffffff', RED))

    def Hall(c, t, st):  # line 2: a hall full of players, all wired together
        net = ss(tline(C, 2, 0.6), tline(C, 2, 0.8), t)
        lan_hall(c, st, z=lerp(1.0, 1.12, eio(clamp(st / 4.8))), net=net)
        k = popk(st, 0.2)
        if net > 0:
            label_box(c, 'EVERY COMPUTER, WIRED TOGETHER', 960, 200, 52, '#14254f', TEAL, a=net)
        else:
            scaled(c, 960, 200, k, lambda: label_box(c, 'LAN TOURNAMENT', 0, 0, 60, '#14254f', YEL))

    def Hot(c, t, st):  # line 3: loud, hot, pizza and energy drinks
        vgrad(c, ['#2a1030', '#140818'])
        c.save()
        cam(c, 960, 560, 1.0 + 0.03 * st)
        rrect(c, 160, 640, 1760, 680, 8, P('#3a2f3d'))
        c.drawCircle(560, 560, 180, P('#e0a43a'))
        c.drawCircle(560, 560, 160, P('#f0c060'))
        for j in range(8):
            a_ = j * math.pi / 4
            c.drawLine(560, 560, 560 + math.cos(a_) * 160, 560 + math.sin(a_) * 160, P('#c98f2a', stroke=4))
        for j in range(10):
            rnd = random.Random(j + 3)
            c.drawCircle(560 + rnd.uniform(-110, 110), 560 + rnd.uniform(-110, 110), 18, P('#c0392b'))
        for j, colr in enumerate((TEAL, PINK, GREEN, YEL)):
            x = 1100 + j * 140
            rrect(c, x - 45, 450, x + 45, 640, 14, P(colr))
            rrect(c, x - 45, 450, x + 45, 480, 10, P('#c9d2dc'))
            rrect(c, x - 30, 520, x + 30, 580, 8, P('#ffffff', 0.5))
        c.restore()
        for i in range(6):
            p = skia.Path()
            x = 300 + i * 260
            for yy in range(0, 300, 10):
                xx = x + 14 * math.sin(yy * 0.05 + st * 6 + i)
                if yy == 0:
                    p.moveTo(xx, 400 - yy)
                else:
                    p.lineTo(xx, 400 - yy)
            c.drawPath(p, P('#ffb36b', 0.35 * ss(tline(C, 3, 0.15), tline(C, 3, 0.3), t), stroke=6))
        if t > C.L(3) - 0.1:
            slam(c, 'LOUD', 380, 260, t - C.L(3) + 0.1, 120, YEL, rot=-8)
        if t > tline(C, 3, 0.22):
            slam(c, 'HOT', 1500, 260, t - tline(C, 3, 0.22), 120, CORAL, rot=6)

    def Crowd(c, t, st):  # lines 4-5: record crowd; a small town all gaming at once
        if t < C.L(5) - 0.1:
            z = lerp(1.6, 0.9, eio(clamp(st / 3.2)))
            vgrad(c, ['#070b1b', '#111a3a'])
            c.save()
            cam(c, 960, 640, z)
            rnd = random.Random(4)
            for i in range(1100):
                x, y = rnd.uniform(-600, W + 600), rnd.uniform(380, 1000)
                g = 0.5 + 0.5 * math.sin(st * 4 + i)
                c.drawCircle(x, y, 9, P('#05070f'))
                c.drawCircle(x, y - 16, 5, P(mix('#5f8dff', PINK, (i % 5) / 5), 0.5 + 0.4 * g))
            c.restore()
            label_box(c, 'THE BIGGEST LAN EVER', 760, 200, 56, '#14254f', YEL, a=eout(st / 0.3))
        else:
            s5 = t - C.L(5)
            vgrad(c, ['#0a1030', '#1c2758'])
            draw_img(c, starfield(seed=12, n=200), 0, 0, alpha=0.6)
            c.drawRect(skia.Rect(0, 760, W, H), P('#141a2e'))
            i = 0
            for row in range(3):
                for col_ in range(9):
                    x = 180 + col_ * 195 + (row % 2) * 90
                    y = 480 + row * 140
                    k = popk(s5, 0.03 * i, 0.3)
                    scaled(c, x, y, k, lambda: house_icon(c, 0, 0, 1.0, st, i))
                    i += 1
            label_box(c, 'A WHOLE TOWN, GAMING', 960, 220, 64, '#14254f', YEL, a=eout(s5 / 0.3))

    def Br(c, t, st):  # line 6: win 3, lose the 4th in the final second
        vgrad(c, ['#0f1230', '#1d1446'])
        frs = [0.3, 0.42, 0.55, 0.75]
        for i in range(4):
            t0 = tline(C, 6, frs[i]) - 0.2
            k = popk(t, t0)
            if k <= 0:
                continue
            x = 300 + i * 440
            lost = i == 3
            c.save()
            c.translate(x, 500)
            c.scale(k, k)
            rrect(c, -180, -190, 180, 190, 24, P('#0b0f1a'))
            rrect(c, -180, -190, 180, 190, 24, P(RED if lost else GREEN, stroke=8))
            text(c, 'MATCH %d' % (i + 1), 0, -110, 44, 'black', '#ffffff')
            text(c, 'L' if lost else 'W', 0, 90, 200, 'anton', RED if lost else GREEN)
            c.restore()
            if lost:
                blink = 0.5 + 0.5 * math.sin(st * 18)
                label_box(c, '0:01', x, 260, 70, '#ffffff', RED, a=clamp(k) * (0.6 + 0.4 * blink), f='anton')

    def Prize(c, t, st):  # lines 7-8: plastic medal + gift card; never been happier
        vgrad(c, ['#1d1446', '#2a0f4a'])
        happy = t > C.L(8) - 0.1
        c.save()
        cam(c, 960, 600, 1.0 + 0.03 * st)
        person(c, 960, 900, 420, pose=dict(larm=-150, larm2=-170, rarm=150, rarm2=170) if happy else None)
        if happy:
            medal(c, 960, 640, 0.7, col='#c9d2dc')
        c.restore()
        if not happy:
            k1 = popk(st, 0.3)
            scaled(c, 500, 460, k1, lambda: medal(c, 0, 0, 1.5))
            k2 = popk(st, 1.1)
            scaled(c, 1420, 460, k2, lambda: gift_card(c, 0, 0, 1.4, rot=-6))
            label_box(c, 'PLASTIC', 500, 760, 44, '#14254f', YEL, a=clamp(k1))
            label_box(c, '$20', 1420, 760, 50, '#14254f', YEL, a=clamp(k2), f='anton')
        else:
            confetti(c, t, C.L(8) - 0.1, n=120)
            label_box(c, 'BEST DAY EVER', 960, 200, 70, '#14254f', YEL, a=clamp((t - C.L(8)) / 0.2), f='anton')

    def Board(c, t, st):  # line 9: school starts an esports team, you're captain
        vgrad(c, ['#d9cdb8', '#c7b99f'])
        for x in range(0, W, 240):
            rrect(c, x + 10, 640, x + 220, 1100, 6, P('#8a9bb0'))
        c.save()
        cam(c, 960, 480, 1.0 + 0.03 * st)
        rrect(c, 360, 120, 1560, 820, 16, P('#6b4a32'))
        rrect(c, 390, 150, 1530, 790, 8, P('#b88a5a'))
        rrect(c, 520, 200, 1400, 760, 6, P('#fbf8f0'))
        c.drawCircle(960, 215, 16, P(RED))
        text(c, 'NEW!', 960, 320, 80, 'anton', RED)
        text(c, 'ESPORTS TEAM', 960, 450, 120, 'anton', '#14254f')
        text(c, 'TRYOUTS MONDAY', 960, 540, 50, 'black', '#2b4fb0')
        k = popk(t, tline(C, 9, 0.75))
        if k > 0:
            c.save()
            c.translate(960, 660)
            c.scale(k, k)
            rrect(c, -360, -60, 360, 50, 14, P(YEL))
            text(c, 'CAPTAIN: ' + TAG, 0, 20, 64, 'anton', '#14254f')
            c.restore()
        c.restore()

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Hall), (C.cut(3), Hot), (C.cut(4), Crowd), (C.cut(6), Br),
             (C.cut(7), Prize), (C.cut(9), Board)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 4: THE SCHOLARSHIP =======================
def kitchen(c, st):
    vgrad(c, ['#f3e3c8', '#e6cfab'], x1=W, y1=700)
    c.drawRect(skia.Rect(0, 700, W, H), P(shader=lin(0, 700, 0, H, ['#9a6a44', '#7a5034'])))
    for x in range(0, W, 140):
        c.drawLine(x, 700, x - 200, H, P('#8a5f3f', 0.5, stroke=3))


def scene_scholarship(C):
    def A(c, t, st):   # line 0: a college will pay you to play video games
        kitchen(c, st)
        fly = eout(clamp((st - 0.1) / 0.6))
        op = ss(1.4, 1.9, st)
        ex = lerp(2300, 960, fly)
        envelope(c, ex, 660, 1.2, open_k=op, rot=lerp(20, -3, fly))
        rise = eout(clamp((st - 1.9) / 0.6))
        if rise > 0:
            letter(c, 960, lerp(700, 420, rise), 0.9 * lerp(0.6, 1.0, rise), a=clamp(rise * 2))
        if st > 2.4:
            stamp(c, 'PAID TO PLAY', 1500, 260, st - 2.4, 90, GREEN, rot=10)

    def B(c, t, st):   # line 1: read it three times
        kitchen(c, st)
        c.save()
        cam(c, 900, 480, 1.0 + 0.03 * st)
        letter(c, 900, 470, 1.15)
        c.restore()
        reads = 3
        dur = C.ld[1]
        for i in range(reads):
            u = (st - i * dur / reads) / (dur / reads)
            if 0 <= u < 1:
                y = lerp(260, 800, u)
                c.drawRect(skia.Rect(560, y - 24, 1240, y + 24), P(YEL, 0.35))
        n = min(3, int(st / (dur / reads)) + 1)
        label_box(c, 'TIMES READ', 1560, 340, 46, '#14254f', YEL)
        big_num(c, str(n), 1560, 600, 220, sc=0.9 + 0.1 * back(clamp((st - (n - 1) * dur / reads) / 0.3)))

    def Fin(c, t, st):  # line 2: state finals, somebody noticed
        arena_bg(c, st, 0.7)
        rrect(c, 600, 90, 1320, 200, 16, P('#2b4fb0'))
        text(c, 'STATE FINALS', 960, 178, 90, 'anton', '#ffffff')
        c.save()
        cam(c, 960, 520, 1.0 + 0.02 * st)
        big_screen(c, 560, 230, 1360, 470, st, seed=6)
        booth_row(c, 960, 860, st, n=5, sp=200, s=0.6, you=2, body_cols=MATES)
        c.restore()
        crowd(c, st, 960, seed=7, col='#0a0616')
        nt = tline(C, 2, 0.6)
        sx = 1600
        person(c, sx, 1010, 360, body=COACH, band=False, flip=True, pose=dict(rarm=40, rarm2=120, larm=10))
        rrect(c, sx - 80, 770, sx - 10, 860, 6, P('#f4f1e8'))
        if t > nt:
            k = popk(t, nt)
            scaled(c, sx, 600, k, lambda: label_box(c, '!', 0, 0, 90, '#14254f', YEL, f='anton'))
            label_box(c, 'COLLEGE SCOUT', sx - 120, 520, 40, '#ffffff', '#0b1020', a=clamp(k), accent=YEL)

    def Uni(c, t, st):  # line 3: 2014, the first esports scholarships, like any other sport
        c.save()
        cam(c, 960, 600, 1.0 + 0.02 * st)
        campus(c, st)
        sway = 6 * math.sin(st * 1.5)
        rrect(c, 640, 400 + sway * 0.2, 1280, 520, 8, P(PURPLE))
        text(c, 'VARSITY ESPORTS', 960, 488, 70, 'anton', '#ffffff')
        c.restore()
        k = popk(st, 0.3)
        scaled(c, 360, 230, k, lambda: label_box(c, '2014', 0, 0, 110, '#14254f', YEL, f='anton'))
        if st > 0.9:
            stamp(c, 'FIRST', 620, 250, st - 0.9, 70, RED, rot=-10)
        ts = tline(C, 3, 0.72)
        if t > ts:
            s_ = t - ts
            rrect(c, 260, 600, 1660, 860, 24, P('#0b0f1a', 0.85 * clamp(s_ / 0.2)))
            icons = ['ball', 'hoop', 'pad']
            for i, kind in enumerate(icons):
                x = 480 + i * 480
                kk = popk(s_, i * 0.15)
                if kk <= 0:
                    continue
                c.save()
                c.translate(x, 730)
                c.scale(kk, kk)
                if kind == 'ball':
                    c.drawOval(skia.Rect(-90, -55, 90, 55), P('#8a4b2a'))
                    c.drawLine(-40, 0, 40, 0, P('#ffffff', stroke=6))
                    for j in range(4):
                        c.drawLine(-24 + j * 16, -12, -24 + j * 16, 12, P('#ffffff', stroke=5))
                elif kind == 'hoop':
                    c.drawCircle(0, 0, 70, P('#e07a2a'))
                    c.drawLine(-70, 0, 70, 0, P('#4a2a10', stroke=5))
                    c.drawLine(0, -70, 0, 70, P('#4a2a10', stroke=5))
                else:
                    controller(c, 0, 0, 0.42)
                c.restore()
                if i < 2:
                    text(c, '=', x + 240, 760, 110, 'anton', YEL, clamp(kk))

    def Gp(c, t, st):  # line 4: grandpa thinks it's a prank
        kitchen(c, st)
        c.save()
        cam(c, 900, 600, 1.0 + 0.03 * st)
        person(c, 860, 930, 440, body=GRANDPA, band=False, pose=dict(rarm=150, rarm2=150, larm=-20, larm2=-10))
        c.drawLine(786, 750, 770, 930, P('#5b3b20', stroke=12))
        c.drawArc(skia.Rect(766, 726, 814, 774), 180, 180, False, P('#5b3b20', stroke=12))
        letter(c, 990, 380, 0.42, rot=8)
        c.restore()
        speech(c, ['IS THIS', 'A PRANK?'], 1450, 300, 64, k=popk(st, 0.3), tail=(-1, 1))

    def Pen(c, t, st):  # line 5: hundreds of colleges have teams
        vgrad(c, ['#0f1230', '#1d1446'])
        cols = [RED, BLUE, GREEN, PURPLE, '#e07a2a', TEAL, PINK, '#c9a04f']
        i = 0
        for r_ in range(5):
            for c_ in range(9):
                x = 170 + c_ * 200
                y = 330 + r_ * 115
                k = popk(st, 0.2 + 0.035 * i, 0.3)
                if k > 0:
                    pennant(c, x, y, 0.75 * k, cols[(i * 3 + r_) % len(cols)], word=chr(65 + (i * 7) % 26))
                i += 1
        label_box(c, 'HUNDREDS OF COLLEGE TEAMS', 960, 190, 64, '#14254f', YEL, a=eout(st / 0.3))

    def Jer(c, t, st):  # line 6: gamer tag on the back
        vgrad(c, ['#1a1030', '#0a0518'])
        beam(c, 960, -80, 90, 1100, 14, 0.35)
        k = eout(clamp(st / 0.5))
        c.save()
        c.translate(960, lerp(640, 520, k))
        c.rotate(lerp(-8, 0, k) + 1.5 * math.sin(st * 2))
        jersey(c, 0, 0, 1.15)
        c.restore()

    def Par(c, t, st):  # line 7: parents stop asking about a real job. Almost.
        kitchen(c, st)
        c.save()
        cam(c, 960, 600, 1.0 + 0.02 * st)
        rrect(c, 520, 600, 1400, 630, 8, P('#6b4a32'))
        for sx_ in (600, 1320):
            rrect(c, sx_ - 80, 700, sx_ + 80, 722, 6, P('#5b3b20'))
            c.drawRect(skia.Rect(sx_ - 66, 722, sx_ - 50, 830), P('#4a3020'))
            c.drawRect(skia.Rect(sx_ + 50, 722, sx_ + 66, 830), P('#4a3020'))
        person(c, 640, 830, 360, body=MOM, band=False, pose=dict(POSE_SIT, rarm=50, rarm2=90))
        person(c, 1280, 830, 380, body='#7f8fb0', band=False, flip=True, pose=dict(POSE_SIT, rarm=50, rarm2=90))
        c.restore()
        almost = tline(C, 7, 0.82)
        if t < almost:
            speech(c, ['GET A REAL JOB?'], 960, 260, 64, k=popk(st, 0.1), tail=(-1, 1))
            strike(c, 640, 250, 1280, clamp((st - 0.9) / 0.4), RED, 16)
        else:
            speech(c, ['...real job?'], 1280, 330, 40, k=popk(t, almost), tail=(1, 1), f='black')

    def Ph(c, t, st):  # lines 8-9: a pro team messages you: tryout
        vgrad(c, ['#1a1030', '#0a0518'])
        rrect(c, 1180, 200, 1740, 700, 20, P('#f4f1e8'))
        rrect(c, 1180, 200, 1740, 300, 20, P(RED))
        c.drawRect(skia.Rect(1180, 270, 1740, 300), P(RED))
        text(c, 'SIGNING DAY', 1460, 278, 60, 'anton', '#ffffff')
        text(c, '7', 1460, 560, 220, 'anton', '#14254f')
        text(c, 'DAYS', 1460, 640, 50, 'black', '#14254f')
        buzz = shake(t, 6 * (1 - ss(0.0, 0.8, st)))

        def scr(cc):
            vgrad(cc, ['#141824', '#0d1019'], x0=-136, y0=-286, x1=136, y1=286)
            text(cc, '12:41', 0, -170, 80, 'black', '#ffffff')
            if st > 0.4:
                kk = clamp((st - 0.4) / 0.2)
                rrect(cc, -124, -100, 124, 60, 20, P('#e9edf3', kk))
                text(cc, 'PRO TEAM', -100, -56, 30, 'black', RED, kk, align='left')
                text(cc, 'Tryout?', -100, -14, 34, 'black', '#14254f', kk, align='left')
                text(cc, 'This week.', -100, 30, 34, 'black', '#14254f', kk, align='left')
        phone(c, 640 + buzz[0], 520 + buzz[1], 1.2, rot=-5, screen=scr, glow=1.0)
        if t > C.L(9):
            label_box(c, 'TRYOUT THIS WEEK', 1460, 800, 60, '#14254f', YEL, a=clamp((t - C.L(9)) / 0.2), f='anton')

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Fin), (C.cut(3), Uni), (C.cut(4), Gp), (C.cut(5), Pen),
             (C.cut(6), Jer), (C.cut(7), Par), (C.cut(8), Ph)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 5: THE TRYOUT =======================
def practice_room(c, st, glow_you=0.0, coach=True):
    vgrad(c, ['#161b2e', '#0d1120'], x1=W, y1=820)
    c.drawRect(skia.Rect(0, 820, W, H), P('#1a1d26'))
    for i in range(4):
        rrect(c, 200 + i * 420, 120, 480 + i * 420, 260, 8, P(['#7a5cff', '#ff4fd8', '#38c6d9', '#ffc933'][i], 0.25))
    if coach:
        person(c, 1640, 830, 400, body=COACH, band=False, pose=dict(rarm=30, rarm2=110, larm=-10))
        rrect(c, 1560, 560, 1630, 650, 6, P('#f4f1e8'))
    if glow_you > 0:
        beam(c, 960, -60, 90, 1000, 9, 0.3 * glow_you)
    booth_row(c, 900, 900, st, n=5, sp=300, s=0.75, you=2, body_cols=MATES)


def scene_tryout(C):
    def A(c, t, st):   # line 0: two weeks to make a pro team
        vgrad(c, ['#0f1230', '#1d1446'])
        k = eout(clamp(st / 0.4))
        text(c, 'TRIAL', 960, 200, 90, 'anton', YEL, k)
        day = int(clamp((st - 0.6) / 2.6) * 14)
        for i in range(14):
            r_, c_ = divmod(i, 7)
            x = 410 + c_ * 182
            y = 380 + r_ * 200
            on = i < day
            rrect(c, x - 76, y - 76, x + 76, y + 76, 16, P(YEL if on else '#1b2238'))
            text(c, str(i + 1), x, y + 26, 70, 'anton', '#14254f' if on else '#8b93a6')
        label_box(c, '14 DAYS', 960, 820, 60, '#ffffff', '#0b1020', accent=YEL, f='anton')

    def B(c, t, st):   # line 1: practice with them, eat with them, they watch everything
        c.save()
        cam(c, 900, 600, 1.0 + 0.02 * st)
        practice_room(c, st, glow_you=1.0)
        c.restore()
        e_t, w_t = tline(C, 1, 0.55), tline(C, 1, 0.8)
        if t > e_t:
            label_box(c, 'TEAM DINNER', 1460, 200, 50, '#14254f', YEL, a=clamp((t - e_t) / 0.2))
        if t > w_t:
            for i in range(6):
                ang = i / 6 * math.pi * 1.6 + math.pi * 1.2
                ex, ey = 900 + 330 * math.cos(ang), 560 + 220 * math.sin(ang)
                kk = popk(t, w_t + i * 0.06)
                c.drawOval(skia.Rect(ex - 40 * kk, ey - 22 * kk, ex + 40 * kk, ey + 22 * kk), P('#ffffff'))
                c.drawCircle(ex + 8 * math.cos(st * 2), ey, 13 * kk, P('#14254f'))

    def Vod(c, t, st):  # line 2: every mistake paused, rewound, discussed out loud
        vgrad(c, ['#0b0e18', '#141a2a'])
        x0, y0, x1, y1 = 300, 120, 1620, 700
        rrect(c, x0 - 16, y0 - 16, x1 + 16, y1 + 16, 18, P('#0b0f1a'))
        rew = clamp((st - 1.0) / 0.8)
        game_screen(c, x0, y0, x1, y1, 3.0 - rew * 1.2, seed=7, dim=0.2)
        if st < 1.0:
            c.drawRect(skia.Rect(920, 330, 950, 470), P('#ffffff'))
            c.drawRect(skia.Rect(980, 330, 1010, 470), P('#ffffff'))
            label_box(c, 'PAUSED', 960, 560, 50, '#ffffff', '#0b1020')
        else:
            for j in range(2):
                p = skia.Path()
                bx = 990 + j * 70
                p.moveTo(bx, 330)
                p.lineTo(bx - 70, 400)
                p.lineTo(bx, 470)
                p.close()
                c.drawPath(p, P('#ffffff', 0.9))
        c.drawCircle(820, 520, 80, P(RED, stroke=10))
        bubbles = [('WHY THERE?', 420, 820, 0.6), ('TOO LATE!', 960, 840, 0.75), ('AGAIN.', 1500, 820, 0.9)]
        for s, x, y, fr in bubbles:
            kk = popk(t, tline(C, 2, fr) - 0.3)
            speech(c, [s], x, y - 60, 48, k=kk, tail=(0, -1))

    def Age(c, t, st):  # lines 3-4: minimum age 18; you turned 18 last month
        if t < C.L(4) - 0.1:
            arena_bg(c, st, 0.6)
            c.save()
            cam(c, 960, 560, 1.0 + 0.03 * st)
            rrect(c, 640, 330, 1280, 880, 10, P('#0b0f1a'))
            c.drawRect(skia.Rect(670, 360, 1250, 880), P(shader=lin(670, 360, 1250, 880, ['#fff4d6', '#ffb36b'])))
            rrect(c, 560, 180, 1360, 310, 16, P(RED))
            text(c, 'MINIMUM AGE: 18', 960, 275, 84, 'anton', '#ffffff')
            c.restore()
            label_box(c, 'ONE TOP LEAGUE', 960, 60 + 50, 40, '#14254f', YEL, a=eout(st / 0.3))
        else:
            s4 = t - C.L(4)
            vgrad(c, ['#2a1030', '#140818'])
            c.save()
            cam(c, 960, 560, 1.0 + 0.03 * s4)
            rrect(c, 560, 500, 1360, 760, 30, P('#f4d6e6'))
            rrect(c, 560, 500, 1360, 560, 30, P('#ffffff'))
            for j in range(9):
                c.drawCircle(600 + j * 90, 560, 24, P(PINK))
            rrect(c, 520, 750, 1400, 790, 10, P('#c9d2dc'))
            text(c, '18', 960, 720, 150, 'anton', PURPLE)
            for j in range(9):
                x = 660 + j * 75
                c.drawRect(skia.Rect(x - 7, 420, x + 7, 500), P([TEAL, YEL, PINK][j % 3]))
                fl = 1 + 0.2 * math.sin(st * 14 + j)
                c.drawOval(skia.Rect(x - 10, 420 - 34 * fl, x + 10, 422), P('#ffc04d'))
            c.restore()
            if s4 > 1.3:
                stamp(c, 'PERFECT TIMING', 960, 240, s4 - 1.3, 90, GREEN, rot=-6)

    def Riv(c, t, st):  # line 5: the other player is faster
        vgrad(c, ['#0f1230', '#1d1446'])
        for x, col_, lab, frac in ((560, RIVAL, 'THE OTHER GUY', 0.92), (1360, None, 'YOU', 0.7)):
            person(c, x, 760, 400, body=col_, band=col_ is None)
            kk = eout(clamp(st / 1.0))
            rrect(c, x - 260, 800, x + 260, 850, 25, P('#1b2238'))
            rrect(c, x - 260, 800, x - 260 + 520 * frac * kk, 850, 25, P(YEL if col_ else CORAL))
            label_box(c, lab, x, 200, 52, '#14254f' if col_ else '#ffffff', YEL if col_ else '#0b1020')
        text(c, 'SPEED', 960, 838, 40, 'black', '#ffffff')
        text(c, 'VS', 960, 480, 120, 'anton', '#ffffff', 0.6)

    def Talk(c, t, st):  # lines 6-7: you never stop talking; teams win with their mouths too
        vgrad(c, ['#1a1030', '#0a0518'])
        c.save()
        cam(c, 760, 620, 1.0 + 0.02 * st)
        person(c, 640, 960, 500)
        headset_on(c, 640, 960, 500)
        hx, hy, hr = head_pos(640, 960, 500)
        c.drawLine(hx + hr * 1.2, hy + hr * 0.2, hx + hr * 0.6, hy + hr * 1.1, P('#1b1f2b', stroke=8))
        c.drawCircle(hx + hr * 0.55, hy + hr * 1.15, 10, P(TEAL))
        c.restore()
        calls = [('ENEMY LEFT!', 1250, 220, 0.3), ('TIMER: 30!', 1500, 400, 0.55), ('PLAN B, GO!', 1260, 580, 0.8)]
        for s, x, y, fr in calls:
            kk = popk(t, tline(C, 6, fr) - 0.35)
            speech(c, [s], x, y, 56, k=kk, tail=(-1, 1), bg='#ffffff')
        if t > C.L(7) - 0.1:
            s7 = t - C.L(7)
            bar_meter(c, 1000, 800, 700, 50, eout(clamp(s7 / 1.2)), 'TEAMWORK', GREEN)

    def Room(c, t, st):  # lines 8-9: the small room; you got the spot
        vgrad(c, ['#2a2f3d', '#1a1d26'], x1=W, y1=800)
        c.drawRect(skia.Rect(0, 800, W, H), P('#14161c'))
        rrect(c, 1500, 260, 1760, 800, 6, P('#3a2f2a'))
        c.drawCircle(1530, 540, 12, P('#c9a04f'))
        c.drawCircle(960, 120, 40, P('#fff4d6', 0.9))
        c.drawCircle(960, 120, 200, P('#fff4d6', 0.12, blur=30))
        c.save()
        cam(c, 960, 600, 1.0 + 0.04 * st)
        rrect(c, 640, 600, 1280, 630, 6, P('#6b4a32'))
        c.drawRect(skia.Rect(680, 630, 700, 800), P('#5b3b20'))
        c.drawRect(skia.Rect(1220, 630, 1240, 800), P('#5b3b20'))
        for sx_, d_ in ((560, -1), (1360, 1)):
            rrect(c, sx_ - 70, 690, sx_ + 70, 712, 6, P('#3a3f52'))
            c.drawRect(skia.Rect(sx_ - 60, 712, sx_ - 46, 800), P('#2a2f3d'))
            c.drawRect(skia.Rect(sx_ + 46, 712, sx_ + 60, 800), P('#2a2f3d'))
            c.drawRect(skia.Rect(sx_ + d_ * 70 - 8, 520, sx_ + d_ * 70 + 8, 712), P('#2a2f3d'))
        person(c, 560, 800, 340, pose=dict(POSE_SIT, rarm=60, rarm2=90, larm=60, larm2=90))
        person(c, 1360, 800, 360, body=COACH, band=False, flip=True, pose=dict(POSE_SIT, rarm=60, rarm2=90, larm=60, larm2=90))
        rrect(c, 860, 570, 1060, 600, 4, P('#fbf8f0'))
        c.restore()
        if t > C.L(9) - 0.1:
            s9 = t - C.L(9)
            stamp(c, 'SIGNED', 960, 330, s9, 130, GREEN, rot=-8)
            confetti(c, t, C.L(9))

    def Far(c, t, st):  # line 10: the team is on the other side of the world
        fill(c, '#03050c')
        draw_img(c, starfield(seed=44, n=400), 0, 0, alpha=0.8)
        u = eout(clamp((st - 0.4) / 1.6))
        p0, p1 = globe_route(c, st, 960, 540, 340, u=u, plane=False)
        label_box(c, 'YOU', p0[0] - 40, p0[1] - 50, 40, '#14254f', '#ffffff')
        if u >= 1:
            label_box(c, 'THE TEAM', p1[0] + 60, p1[1] - 60, 40, '#14254f', YEL)
        k = popk(st, 0.2)
        scaled(c, 960, 140, k, lambda: label_box(c, 'ONE CATCH', 0, 0, 64, '#ffffff', RED, f='anton'))

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Vod), (C.cut(3), Age), (C.cut(5), Riv), (C.cut(6), Talk),
             (C.cut(8), Room), (C.cut(10), Far)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 6: THE TEAM HOUSE =======================
def scene_house(C):
    def A(c, t, st):   # line 0: a team across the world wants you
        fill(c, '#03050c')
        draw_img(c, starfield(seed=44, n=400), 0, 0, alpha=0.8)
        u = eout(clamp((st - 0.3) / 2.2))
        p0, p1 = globe_route(c, st + 2.0, 960, 560, 340, u=u, plane=True)
        label_box(c, 'HOME', p0[0] - 40, p0[1] - 50, 40, '#14254f', '#ffffff')
        if u > 0.95:
            label_box(c, 'YOUR NEW TEAM', p1[0] + 40, p1[1] - 60, 40, '#14254f', YEL)

    def Give(c, t, st):  # line 1: giving up the scholarship, friends, mom's cooking
        vgrad(c, ['#1a1030', '#0a0518'])
        text(c, 'GOING MEANS GIVING UP', 960, 190, 80, 'anton', '#ffffff', eout(st / 0.3))
        items = [('SCHOLARSHIP', 420, 0.18), ('FRIENDS', 960, 0.62), ("MOM'S COOKING", 1500, 0.92)]
        for lab, x, fr in items:
            t0 = tline(C, 1, fr) - 0.45
            k = popk(t, t0)
            if k <= 0:
                continue
            c.save()
            c.translate(x, 520)
            c.scale(k, k)
            rrect(c, -230, -200, 230, 200, 24, P('#0b0f1a'))
            if lab == 'SCHOLARSHIP':
                letter(c, 0, 0, 0.45)
            elif lab == 'FRIENDS':
                for j in range(3):
                    person_icon(c, -110 + j * 110, 20, 5.0, MATES[j])
            else:
                rrect(c, -110, -20, 110, 90, 20, P('#9aa3b2'))
                c.drawLine(-150, -10, -110, -10, P('#9aa3b2', stroke=16))
                c.drawLine(110, -10, 150, -10, P('#9aa3b2', stroke=16))
                for j in range(3):
                    p = skia.Path()
                    x0 = -50 + j * 50
                    p.moveTo(x0, -40)
                    for yy in range(0, 120, 10):
                        p.lineTo(x0 + 12 * math.sin(yy * 0.08 + st * 5 + j), -40 - yy)
                    c.drawPath(p, P('#ffffff', 0.6, stroke=6))
            c.restore()
            label_box(c, lab, x, 820, 46, '#14254f', YEL, a=clamp(k))
            xk = clamp((t - t0 - 0.5) / 0.25)
            if xk > 0:
                xmark(c, x, 520, 140 * xk, RED, w=18)

    def Choice(c, t, st):  # lines 2-3: would you go? you go.
        arena_bg(c, st, 0.5)
        go = t > C.L(3) - 0.1
        c.save()
        cam(c, 960, 600, 1.0 + 0.03 * st)
        beam(c, 960, -60, 90, 900, 9, 0.4, color='#fff4d6')
        c.drawOval(skia.Rect(780, 800, 1140, 860), P('#fff4d6', 0.15))
        person(c, 960, 840, 380, pose=dict(rarm=-40, rarm2=-60) if go else None)
        c.restore()
        text(c, 'WOULD YOU GO?', 960, 170, 110, 'anton', '#ffffff', eout(st / 0.3), shadow=0.5)
        for i, (lab, sub, col_, x) in enumerate((('GO', 'PRO TEAM, ACROSS THE WORLD', YEL, 430),
                                                ('STAY', 'SCHOLARSHIP, HOME', TEAL, 1490))):
            k = back(clamp((st - 0.2 - i * 0.25) / 0.35))
            if k <= 0:
                continue
            dim = 0.35 if (go and lab == 'STAY') else 1.0
            gl = (0.6 + 0.4 * math.sin(st * 8)) if (go and lab == 'GO') else 0.0
            c.save()
            c.translate(x, 470)
            c.scale(k * (1.08 if gl else 1.0), k * (1.08 if gl else 1.0))
            if gl:
                rrect(c, -330, -170, 330, 170, 30, P(YEL, 0.5 * gl, blur=24))
            rrect(c, -300, -150, 300, 150, 26, P('#0b0f1a', 0.92 * dim))
            rrect(c, -300, -150, 300, 150, 26, P(col_, dim, stroke=6))
            text(c, lab, 0, 30, 140, 'anton', col_, dim)
            text(c, sub, 0, 110, fit(sub, 34, 540, 'black'), 'black', '#ffffff', dim)
            c.restore()

    def Hs(c, t, st):  # line 4: the team house
        vgrad(c, ['#2a2346', '#1d1733'], x1=W, y1=820)
        c.drawRect(skia.Rect(0, 820, W, H), P('#3a2c25'))
        c.save()
        cam(c, 960, 560, 1.0 + 0.03 * st)
        bunk(c, 260, 820, 0.95)
        fridge(c, 1690, 820, 0.95, st=st)
        for i in range(5):
            x = 560 + i * 200
            rrect(c, x - 90, 400, x + 90, 520, 8, P('#0b0f1a'))
            game_screen(c, x - 82, 408, x + 82, 512, st + i, seed=i)
        rrect(c, 440, 560, 1480, 584, 6, P('#3a2a20'))
        for i in range(5):
            x = 560 + i * 200
            gamer_back(c, x, 880, 270, st + i, body=None if i == 2 else MATES[i % 4], band=i == 2, headset=True)
        person(c, 1500, 880, 400, body=COACH, band=False, pose=dict(rarm=30, rarm2=100))
        c.restore()
        labs = [('5 PLAYERS', 960, 300, 0.25), ('COACH', 1500, 300, 0.5), ('1 VERY TIRED FRIDGE', 1500, 880 - 40, 0.8)]
        for s, x, y, fr in labs:
            kk = popk(t, tline(C, 4, fr) - 0.3)
            scaled(c, x, y, kk, lambda: label_box(c, s, 0, 0, 44, '#14254f', YEL))

    def Hrs(c, t, st):  # lines 5-6: 12-14 hours, 6 days a week; about 2 full-time jobs
        vgrad(c, ['#0f1230', '#1d1446'])
        if t < C.L(6) - 0.1:
            spin = 12 * eio(clamp(st / 2.5)) + 2 * ss(2.0, 3.0, st)
            clock_face(c, 480, 430, 200, 9 + spin)
            hrs = int(lerp(0, 14, eio(clamp(st / 2.4))))
            big_num(c, '12-14' if hrs >= 12 else str(hrs), 1260, 400, 200)
            text(c, 'HOURS A DAY', 1260, 480, 60, 'black', '#ffffff')
            week_strip(c, 960, 760, clamp((st - 1.6) / 1.4))
        else:
            s6 = t - C.L(6)
            for i in range(2):
                kk = popk(s6, 0.1 + i * 0.25)
                x = 660 + i * 600
                c.save()
                c.translate(x, 500)
                c.scale(kk, kk)
                rrect(c, -200, -110, 200, 150, 24, P('#6b4a32'))
                rrect(c, -70, -170, 70, -110, 18, P('#6b4a32', stroke=18))
                c.drawRect(skia.Rect(-200, -10, 200, 10), P('#4a3020'))
                text(c, 'FULL-TIME JOB', 0, 90, 40, 'black', '#ffffff')
                c.restore()
            text(c, '+', 960, 540, 140, 'anton', YEL, clamp(s6 / 0.3))
            label_box(c, 'ABOUT 2 FULL-TIME JOBS', 960, 830, 60, '#14254f', YEL, a=clamp((s6 - 0.4) / 0.3), f='anton')

    def Wr(c, t, st):  # lines 7-8: physical therapist checks your wrists; they kind of are glass
        vgrad(c, ['#e6eef5', '#c9d6e2'])
        c.save()
        cam(c, 760, 560, 1.0 + 0.03 * st)
        arm = skia.Path()
        arm.moveTo(-100, 980)
        arm.lineTo(760, 600)
        arm.lineTo(820, 700)
        arm.lineTo(-40, 1100)
        arm.close()
        c.drawPath(arm, P(shader=lin(0, 600, 0, 1100, [GRAY_L, GRAY])))
        c.drawCircle(860, 600, 120, P(GRAY_L))
        for j in range(4):
            fx = 880 + j * 46
            rrect(c, fx - 22, 420 + j * 8, fx + 22, 600, 22, P(GRAY_L))
        rrect(c, 700, 470, 760, 620, 26, P(GRAY_L))
        band = skia.Path()
        band.moveTo(600, 668)
        band.lineTo(680, 632)
        band.lineTo(720, 715)
        band.lineTo(640, 752)
        band.close()
        c.drawPath(band, P(YEL))
        for (hx, hy) in ((560, 560), (560, 820)):
            c.drawOval(skia.Rect(hx - 130, hy - 60, hx + 130, hy + 60), P('#7fb3e0'))
        c.restore()
        glass = t > C.L(8) - 0.1
        if glass:
            s8 = t - C.L(8)
            sh = (s8 * 1.2) % 1.6
            p = skia.Path()
            p.moveTo(380 + sh * 600, 380)
            p.lineTo(460 + sh * 600, 380)
            p.lineTo(300 + sh * 600, 900)
            p.lineTo(220 + sh * 600, 900)
            p.close()
            c.drawPath(p, P('#ffffff', 0.5))
            stamp(c, 'FRAGILE', 1180, 820, s8, 110, RED, rot=-8)
        k = popk(st, 0.3)
        scaled(c, 560, 220, k, lambda: label_box(c, 'PHYSICAL THERAPIST', 0, 0, 46, '#ffffff', '#2b4fb0'))

    def Car(c, t, st):  # line 9: most careers are over in 3-4 years
        vgrad(c, ['#1a1030', '#0a0518'])
        career_bar(c, st, years_show=4, total=15)
        if st > 1.7:
            text(c, '3-4 YEARS', 200 + 1520 * 2 / 15, 710, 90, 'anton', YEL, eout((st - 1.7) / 0.3))

    def Door(c, t, st):  # line 10: next week, a real stage
        vgrad(c, ['#05030c', '#120a2a'])
        op = eout(clamp((st - 0.3) / 1.2))
        c.drawRect(skia.Rect(700, 200, 1220, 900), P('#0b0f1a'))
        c.drawRect(skia.Rect(960 - 250 * op, 210, 960 + 250 * op, 900), P(shader=lin(0, 210, 0, 900, ['#fff4d6', '#ffb36b'])))
        beam(c, 960, 880, -90, 900, 30, 0.35 * op, color='#fff4d6')
        rrect(c, 690, 200, 960 - 250 * op, 900, 4, P('#2a2f3d'))
        rrect(c, 960 + 250 * op, 200, 1230, 900, 4, P('#2a2f3d'))
        x = lerp(560, 900, eout(clamp(st / 2.8)))
        person(c, x, 900, 400, back=True, pose=pose_walk(st) if st < 2.8 else None, alpha=1.0)
        k = popk(st, 0.8)
        scaled(c, 960, 140, k, lambda: label_box(c, 'NEXT WEEK: THE STAGE', 0, 0, 60, '#14254f', YEL, f='anton'))

    shots = [(0, A), (C.cut(1), Give), (C.cut(2), Choice), (C.cut(4), Hs), (C.cut(5), Hrs), (C.cut(7), Wr),
             (C.cut(9), Car), (C.cut(10), Door)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 7: THE STAGE =======================
def stage_view(c, st, z=1.0, fx=960, fy=600, shake_amp=0.0, beams=1.0):
    arena_bg(c, st, beams)
    c.save()
    cam(c, fx, fy, z)
    big_screen(c, 460, 110, 1460, 450, st, seed=3)
    c.drawRect(skia.Rect(0, 760, W, 800), P('#1a0f33'))
    booth_row(c, 960, 860, st, n=5, sp=260, s=0.72, you=2, body_cols=MATES, shake_amp=shake_amp)
    c.restore()


def scene_stage(C):
    def A(c, t, st):   # line 0: first match on stage, hands shaking
        stage_view(c, st, z=lerp(1.0, 1.25, eio(clamp(st / 4.4))), fx=960, fy=700, shake_amp=6)
        crowd(c, st, 960, seed=8, glow=True)
        if st > 1.6:
            label_box(c, 'SHAKING', 1180, 560, 48, '#ffffff', RED, a=clamp((st - 1.6) / 0.2))

    def Cold(c, t, st):  # line 1: the arena is freezing; sit on your hands
        vgrad(c, ['#0f2a46', '#081626'])
        particles(c, t, 80, 5, (0, 0, W, H), '#e6f7ff', a=0.6, rmin=2, rmax=5, vx=20, vy=60)
        c.save()
        cam(c, 960, 600, 1.0 + 0.03 * st)
        rrect(c, 740, 600, 1000, 640, 10, P('#2a2f3d'))
        c.drawRect(skia.Rect(860, 640, 880, 820), P('#1d212c'))
        rrect(c, 980, 330, 1020, 630, 14, P(RED))
        jig = 3 * math.sin(st * 30)
        person(c, 860 + jig, 790, 380, flip=True, pose=dict(POSE_SIT, larm=25, larm2=60, rarm=30, rarm2=65))
        c.restore()
        thermometer_x, ty0, ty1 = 1450, 200, 760
        rrect(c, thermometer_x - 34, ty0, thermometer_x + 34, ty1, 34, P('#e9edf3'))
        lvl = lerp(0.6, 0.12, eout(clamp(st / 1.5)))
        rrect(c, thermometer_x - 18, lerp(ty1 - 20, ty0 + 20, lvl), thermometer_x + 18, ty1 - 10, 18, P(TEAL))
        c.drawCircle(thermometer_x, ty1 + 20, 60, P(TEAL))
        label_box(c, 'FREEZING', 1450, 160, 56, '#14254f', '#cfefff', a=eout(st / 0.3), f='anton')
        if st > 1.4:
            label_box(c, 'SIT ON YOUR HANDS', 640, 220, 48, '#14254f', YEL, a=clamp((st - 1.4) / 0.2))

    def Floor(c, t, st):  # line 2: headset blocks the crowd, but you feel them through the floor
        vgrad(c, ['#120a2a', '#0a0518'])
        c.drawRect(skia.Rect(0, 640, W, 680), P('#3a2f5a'))
        for k in range(4):
            ph = (st * 1.2 + k * 0.25) % 1.0
            y = lerp(900, 640, ph)
            p = skia.Path()
            for x in range(0, W + 20, 20):
                yy = y + 14 * math.sin(x * 0.02 + st * 8 + k)
                if x == 0:
                    p.moveTo(x, yy)
                else:
                    p.lineTo(x, yy)
            c.drawPath(p, P(PINK, 0.5 * (1 - ph), stroke=6))
        crowd(c, st, 860, seed=9, col='#1d1035', bounce=2.5)
        vib = 3 * math.sin(st * 50) * ss(1.2, 1.6, st)
        c.save()
        c.translate(vib, 0)
        gamer_back(c, 960, 680, 380, st, headset=True, glow=mix(TEAL, '#ffffff', 0.5 + 0.5 * math.sin(st * 5)))
        c.restore()
        label_box(c, 'HEADSET: CROWD BLOCKED', 960, 150, 48, '#14254f', TEAL, a=eout(st / 0.3))
        if st > 1.4:
            label_box(c, 'FLOOR: SHAKING', 1500, 560, 48, '#ffffff', PINK, a=clamp((st - 1.4) / 0.2))

    def Ages(c, t, st):  # lines 3-4: most pros are 18 to 20; homework due Monday
        arena_bg(c, st, 0.7)
        ages = [18, 19, 20, 19, 18, 20, 18, 19, 20, 19]
        for i in range(10):
            x = 150 + i * 180
            col_ = None if i == 2 else (MATES[i % 4] if i < 5 else RIVAL)
            person(c, x, 840, 330, body=col_, band=i == 2)
            k = popk(st, 0.2 + i * 0.08)
            scaled(c, x, 400, k, lambda: label_box(c, str(ages[i]), 0, 0, 56, '#14254f', YEL, f='anton'))
        text(c, 'MOST PROS: 18 TO 20', 960, 190, 90, 'anton', '#ffffff', eout(st / 0.3), shadow=0.5)
        if t > C.L(4):
            s4 = t - C.L(4)
            k = popk(s4, 0.3)
            c.save()
            c.translate(1260, 560)
            c.rotate(-6)
            c.scale(k, k)
            rrect(c, -200, -110, 200, 110, 6, P('#fff38a'))
            text(c, 'HOMEWORK', 0, -20, 56, 'anton', '#14254f')
            text(c, 'DUE MONDAY', 0, 50, 44, 'black', RED)
            c.restore()

    def Mash(c, t, st):  # lines 5-6: panic, press everything; it works, nobody needs to know
        vgrad(c, ['#1a1030', '#0a0518'])
        if t < C.L(6) - 0.1:
            dx, dy = shake(t, 8)
            c.save()
            cam(c, 960, 600, 1.05, dx, dy)
            keyboard(c, 960, 640, 1300, st=st, mash=1.0)
            c.restore()
            slam(c, 'PANIC!', 960, 300, st - 0.3, 170, CORAL, rot=-4)
        else:
            s6 = t - C.L(6)
            x0, y0, x1, y1 = 260, 120, 1660, 760
            rrect(c, x0 - 16, y0 - 16, x1 + 16, y1 + 16, 18, P('#0b0f1a'))
            game_screen(c, x0, y0, x1, y1, st, seed=8, fight=1.0 - ss(0.4, 1.0, s6))
            if s6 < 0.9:
                burst(c, 960, 440, s6, 320, color=YEL)
            text(c, 'IT WORKED?!', 960, 300, 120, 'anton', GREEN, clamp(s6 / 0.2), stroke=8, stroke_col=INK)
            if s6 > 1.0:
                stamp(c, 'TOP SECRET', 1300, 640, s6 - 1.0, 100, RED, rot=-10)

    def Trend(c, t, st):  # line 7: your name trends for one glorious afternoon
        vgrad(c, ['#ffb36b', '#ffd9a0'])
        sun = eio(clamp(st / 3.2))
        c.drawCircle(lerp(200, 1720, sun), 300 - 160 * math.sin(math.pi * sun), 70, P('#fff1c4'))

        def scr(cc):
            vgrad(cc, ['#141824', '#0d1019'], x0=-136, y0=-286, x1=136, y1=286)
            text(cc, 'TRENDING', 0, -210, 40, 'anton', '#ffffff')
            for j, nm in enumerate((TAG, 'pizza recipe', 'cat video', 'weather')):
                yy = -140 + j * 90
                on = j == 0
                rrect(cc, -120, yy - 40, 120, yy + 30, 14, P(YEL if on else '#232a40'))
                text(cc, '#%d %s' % (j + 1, nm), -100, yy + 8, 34 if on else 28, 'black',
                     '#14254f' if on else '#c9d2dc', align='left')
        phone(c, 960, 520, 1.2, screen=scr, glow=0.8)

    def Com(c, t, st):  # line 8: rookie mistake, reading the comments
        vgrad(c, ['#1a1030', '#0a0518'])

        def scr(cc):
            vgrad(cc, ['#141824', '#0d1019'], x0=-136, y0=-286, x1=136, y1=286)
            text(cc, 'COMMENTS', 0, -220, 36, 'black', '#ffffff')
            for j in range(5):
                yy = -170 + j * 92
                kk = clamp((st - 0.2 - j * 0.2) / 0.2)
                rrect(cc, -124, yy, 124, yy + 74, 16, P('#232a40', kk))
                good = j % 2 == 0
                cx_, cy_ = -90, yy + 37
                if good:
                    hp = skia.Path()
                    hp.moveTo(cx_, cy_ + 16)
                    hp.cubicTo(cx_ - 26, cy_ - 2, cx_ - 16, cy_ - 22, cx_, cy_ - 10)
                    hp.cubicTo(cx_ + 16, cy_ - 22, cx_ + 26, cy_ - 2, cx_, cy_ + 16)
                    cc.drawPath(hp, P(PINK, kk))
                else:
                    cc.drawCircle(cx_, cy_, 20, P(CORAL, kk))
                    cc.drawArc(skia.Rect(cx_ - 10, cy_ + 2, cx_ + 10, cy_ + 16), 200, 140, False, P(INK, kk, stroke=4))
                for q in range(2):
                    rrect(cc, -50, yy + 18 + q * 24, 100 - q * 40, yy + 30 + q * 24, 5, P('#8b93a6', kk))
        phone(c, 960, 520, 1.2, screen=scr)
        if st > 1.4:
            stamp(c, 'ROOKIE MISTAKE', 1420, 780, st - 1.4, 80, RED, rot=-8)

    def Qual(c, t, st):  # line 9: qualifies for the world championship
        vgrad(c, ['#0f1230', '#1d1446'])
        rrect(c, 460, 140, 1460, 720, 26, P('#0b0f1a'))
        text(c, 'STANDINGS', 960, 220, 70, 'anton', '#ffffff')
        rrect(c, 500, 260, 1420, 450, 12, P(GREEN, 0.18))
        text(c, 'QUALIFY', 1400, 300, 30, 'black', GREEN, align='right')
        rise = eout(clamp((st - 0.6) / 1.6))
        teams = ['TITANS', 'VOLT', 'HALO', 'EMBER']
        you_pos = lerp(5, 2, rise)
        for i, nm in enumerate(teams):
            pos = i + 1 if i + 1 < you_pos else i + 2
            y = 320 + (pos - 1) * 90
            text(c, '%d. %s' % (pos, nm), 540, y + 20, 48, 'black', '#c9d2dc', align='left')
        y = 320 + (you_pos - 1) * 90
        rrect(c, 510, y - 30, 1410, y + 40, 12, P(YEL))
        text(c, '%d. YOUR TEAM' % int(round(you_pos)), 540, y + 22, 52, 'anton', '#14254f', align='left')
        if st > 2.4:
            stamp(c, 'WORLD CHAMPIONSHIP', 960, 820, st - 2.4, 74, GREEN, rot=-4)

    shots = [(0, A), (C.cut(1), Cold), (C.cut(2), Floor), (C.cut(3), Ages), (C.cut(5), Mash), (C.cut(7), Trend),
             (C.cut(8), Com), (C.cut(9), Qual)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 8: GOING GLOBAL =======================
def scene_worlds(C):
    def A(c, t, st):   # line 0: first world championship, far from home
        vgrad(c, ['#0f2a46', '#2b4f7a'], x1=W, y1=700)
        c.drawRect(skia.Rect(0, 700, W, H), P('#2a2f3d'))
        for x in range(0, W, 320):
            c.drawRect(skia.Rect(x, 120, x + 12, 700), P('#1a1d26'))
        pk = eio(clamp(st / 3.5))
        c.save()
        c.translate(lerp(300, 1500, pk), lerp(560, 260, pk))
        c.rotate(-14)
        c.scale(-1, 1)
        jet(c, 0, 0, 0.9)
        c.restore()
        rrect(c, 1040, 420, 1820, 680, 12, P('#0b0f1a'))
        text(c, 'ARRIVALS', 1430, 480, 44, 'black', YEL)
        rows = [('LANDED', 'WORLD CHAMPIONSHIP'), ('ON TIME', 'HOME: FAR, FAR AWAY')]
        for i, (a_, b_) in enumerate(rows):
            kk = clamp((st - 0.4 - i * 0.4) / 0.3)
            text(c, b_, 1080, 560 + i * 70, 40, 'anton', '#ffffff', kk, align='left')
            text(c, a_, 1790, 560 + i * 70, 34, 'black', GREEN, kk, align='right')
        person(c, lerp(300, 620, eout(clamp(st / 3.0))), 900, 380, pose=pose_walk(st) if st < 3.0 else None)
        rrect(c, lerp(300, 620, eout(clamp(st / 3.0))) + 50, 760, lerp(300, 620, eout(clamp(st / 3.0))) + 140, 890, 12, P(RED))

    def Teams(c, t, st):  # line 1: teams from every corner of the planet, one trophy
        fill(c, '#03050c')
        draw_img(c, starfield(seed=17, n=400), 0, 0, alpha=0.7)
        draw_earth(c, 820, 560, 300, t=st, spin=0.01, night=0.5)
        trophy(c, 820, 640, 1.3, glow=0.8 + 0.2 * math.sin(st * 4))
        cols = [RED, BLUE, GREEN, PURPLE, '#e07a2a', TEAL, PINK, YEL]
        for i in range(8):
            ang = i / 8 * 2 * math.pi + 0.3
            u = eout(clamp((st - 0.2 - i * 0.1) / 1.4))
            r = lerp(760, 390, u)
            x, y = 820 + math.cos(ang) * r, 560 + math.sin(ang) * r * 0.8
            if x > 1260 and y < 340:
                y = 340 + (y - 340) * 0.2
            y = min(y, 820)
            badge(c, x, y, 50, i % 6, glow=0.5)
        label_box(c, 'TEAMS FROM ALL OVER THE WORLD', 820, 940 - 70, 50, '#14254f', YEL, a=eout(st / 0.4))

    def Mk(c, t, st):  # line 2: jet lag, asleep in the makeup chair
        vgrad(c, ['#3a2f45', '#241c30'])
        rrect(c, 300, 140, 1100, 640, 14, P('#e9e2d4'))
        rrect(c, 330, 170, 1070, 610, 8, P('#5b6a85'))
        for j in range(8):
            c.drawCircle(320 + j * 110, 140, 22, P('#fff4c4'))
        c.save()
        cam(c, 700, 600, 1.0 + 0.03 * st)
        rrect(c, 540, 560, 860, 620, 18, P(RED))
        rrect(c, 820, 380, 870, 620, 18, P(RED))
        c.drawRect(skia.Rect(690, 620, 710, 840), P('#1d212c'))
        nod = 6 * math.sin(st * 1.2)
        person(c, 700, 800, 380, flip=True, pose=dict(POSE_SIT, rarm=10, rarm2=20, larm=10, larm2=20), rot=nod - 4)
        bx = 520 + 20 * math.sin(st * 6)
        c.drawLine(bx - 40, 330, bx + 40, 250, P('#6b4a32', stroke=12))
        c.drawCircle(bx - 46, 336, 18, P('#f0c0a0'))
        c.restore()
        for i in range(3):
            ph = (st * 0.6 + i * 0.33) % 1.0
            text(c, 'Z', 820 + ph * 160, 300 - ph * 180, 50 + 40 * ph, 'anton', '#ffffff', 1 - ph)
        for i, (lab, h_) in enumerate((('HOME', 3.0), ('HERE', 14.0))):
            x = 1360 + i * 300
            clock_face(c, x, 380, 110, h_)
            label_box(c, lab, x, 600, 44, '#14254f', YEL)
            text(c, '3 AM' if i == 0 else '2 PM', x, 690, 56, 'anton', '#ffffff')

    def Pool(c, t, st):  # line 3: biggest single-tournament prize pool, over $40 million
        vgrad(c, ['#0f2a1e', '#06140d'])
        for i in range(60):
            rnd = random.Random(i)
            x = rnd.uniform(60, 1860)
            y = (rnd.uniform(0, 900) + st * rnd.uniform(200, 380)) % 940 - 40
            c.drawCircle(x, y, 18, P(YEL, 0.8 * (1 - ss(780, 880, y))))
            c.drawCircle(x, y, 12, P('#e0b000', 0.8 * (1 - ss(780, 880, y))))
        v = int(40018195 * eout(clamp((st - 0.3) / 2.4)))
        rrect(c, 260, 330, 1660, 610, 30, P('#0b0f1a', 0.85))
        big_num(c, '${:,}'.format(v), 960, 530, 180)
        label_box(c, 'BIGGEST PRIZE POOL, ONE TOURNAMENT', 960, 220, 50, '#14254f', YEL, a=eout(st / 0.3))

    def Fans(c, t, st):  # line 4: most of it came from fans buying in-game items
        vgrad(c, ['#0f1230', '#1d1446'])
        fillk = eout(clamp(st / 3.2))
        jx, jy = 960, 560
        rrect(c, jx - 200, jy - 220, jx + 200, jy + 260, 60, P('#cfe9ff', 0.2))
        rrect(c, jx - 186, jy + 246 - 440 * fillk, jx + 186, jy + 246, 50, P(YEL, 0.9))
        rrect(c, jx - 200, jy - 220, jx + 200, jy + 260, 60, P('#e8f4ff', 0.8, stroke=8))
        rrect(c, jx - 150, jy - 270, jx + 150, jy - 220, 12, P('#8b93a6'))
        label_box(c, 'PRIZE POOL', jx, jy + 40, 50, '#14254f', '#ffffff', f='anton')
        for i in range(16):
            side = -1 if i % 2 else 1
            px = jx + side * (420 + (i // 2) * 70)
            py = 820 - (i // 2 % 2) * 30
            person_icon(c, px, py, 3.2, mix('#c9d2dc', TEAL, (i % 4) / 4))
            ph = (st * 0.9 + i * 0.13) % 1.0
            cx = lerp(px, jx, ph)
            cy = lerp(py - 60, jy - 240, ph) - 200 * math.sin(math.pi * ph)
            c.drawCircle(cx, cy, 14, P(YEL, 1 - ph * 0.3))
        label_box(c, 'FANS BUYING IN-GAME ITEMS', 960, 160, 50, '#14254f', YEL, a=eout(st / 0.3))

    def Pie(c, t, st):  # lines 5-6: winners took home $18 million. For one tournament.
        vgrad(c, ['#0f2a1e', '#06140d'])
        cx, cy, r = 600, 520, 280
        c.drawCircle(cx, cy, r, P('#2a3b33'))
        sw = 360 * 0.455 * eout(clamp((st - 0.2) / 1.0))
        c.drawArc(skia.Rect(cx - r, cy - r, cx + r, cy + r), -90, sw, True, P(YEL))
        c.drawCircle(cx, cy, r, P('#0b0f1a', stroke=6))
        big_num(c, '$18 MILLION', 1340, 430, 140, a=eout((st - 0.4) / 0.3))
        text(c, 'TO THE WINNING TEAM', 1340, 510, 50, 'black', '#ffffff', eout((st - 0.6) / 0.3))
        if t > C.L(6) - 0.1:
            slam(c, 'ONE TOURNAMENT', 1340, 740, t - C.L(6) + 0.1, 110, YEL, rot=-3)

    def Lost(c, t, st):  # line 7: quarterfinals, lose 3-2
        vgrad(c, ['#1a1030', '#0a0518'])
        text(c, 'QUARTERFINAL', 960, 200, 90, 'anton', '#ffffff', eout(st / 0.3))
        sc_ = min(2, int(st / 0.6))
        them = min(3, int(max(0, st - 0.3) / 0.6))
        scoreboard(c, 960, 520, 'YOUR TEAM', 'THEM', str(sc_), str(them), w=1100)
        if t > tline(C, 7, 0.7):
            stamp(c, 'ELIMINATED', 960, 800, t - tline(C, 7, 0.7), 110, RED, rot=-5)

    def Empty(c, t, st):  # line 8: you sit in the booth after the lights come up
        vgrad(c, ['#3a3f52', '#22252f'])
        for i in range(5):
            c.drawCircle(680 + i * 280, 90, 40, P('#ffffff', 0.9))
            c.drawCircle(680 + i * 280, 90, 160, P('#ffffff', 0.12, blur=30))
        for r_ in range(5):
            for i in range(24):
                x = 40 + i * 80 + (r_ % 2) * 40
                y = 700 + r_ * 70
                rrect(c, x, y, x + 60, y + 40, 6, P('#4a5163'))
        c.save()
        cam(c, 960, 560, 1.0 + 0.04 * st)
        rrect(c, 560, 260, 1360, 640, 16, P('#1d212c'))
        rrect(c, 580, 280, 1340, 620, 10, P('#2a2f3d'))
        gamer_back(c, 960, 760, 400, st, headset=False, typing=0.0,
                   pose=dict(larm=-10, larm2=-5, rarm=10, rarm2=5, lleg=0, lleg2=0, rleg=0, rleg2=0))
        c.restore()
        particles(c, t, 50, 7, (0, 0, W, 700), '#ffffff', a=0.3, rmin=1, rmax=3, vx=6, vy=-4)

    def Time(c, t, st):  # line 9: one opponent you can't practice against: time
        vgrad(c, ['#120a2a', '#05030c'])
        hourglass(c, 960, 500, 1.15, clamp(0.2 + st / 5), st)
        tt = tline(C, 9, 0.82)
        if t > tt:
            slam(c, 'TIME.', 960, 820, t - tt, 140, YEL)
        else:
            label_box(c, 'THE ONE OPPONENT', 960, 160, 56, '#ffffff', '#0b1020', a=eout(st / 0.3), accent=YEL)

    shots = [(0, A), (C.cut(1), Teams), (C.cut(2), Mk), (C.cut(3), Pool), (C.cut(4), Fans), (C.cut(5), Pie),
             (C.cut(7), Lost), (C.cut(8), Empty), (C.cut(9), Time)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 9: THE CLOCK =======================
def speed_graph(c, s, a=1.0, mark=True):
    ax0, ax1, ay0, ay1 = 300, 1660, 220, 760
    c.drawLine(ax0, ay1, ax1, ay1, P('#8b93a6', a, stroke=5))
    c.drawLine(ax0, ay0, ax0, ay1, P('#8b93a6', a, stroke=5))
    text(c, 'SPEED', ax0 - 30, ay0 + 10, 44, 'black', '#c9d2dc', a, align='right')
    text(c, 'AGE', ax1, ay1 + 80, 44, 'black', '#c9d2dc', a, align='right')
    for ag in (16, 24, 32, 40):
        xx = lerp(ax0, ax1, (ag - 16) / 28)
        text(c, str(ag), xx, ay1 + 64, 48, 'anton', YEL if ag == 24 else '#c9d2dc', a)
    k = eout(clamp((s - 0.2) / 1.6))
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
    if mark and k > 0.3:
        xx = lerp(ax0, ax1, 8 / 28)
        c.drawLine(xx, ay0 - 10, xx, ay1, P(CORAL, 0.8, stroke=4))
        pill(c, 'SLOWING STARTS ~24', xx + 30, 560, 48, bg='#2a1020', align='left', accent=CORAL)
        yy = lerp(ay1, ay0, 0.92)
        c.drawCircle(xx, yy, 22, P('#ffffff'))
        c.drawCircle(xx, yy, 22, P(INK, stroke=5))
        label_box(c, 'YOU', xx, yy - 50, 40, '#14254f', YEL)


def scene_clock(C):
    def A(c, t, st):   # line 0: 24, beaten by a 17-year-old
        arena_bg(c, st, 0.6)
        scoreboard(c, 960, 210, 'ROOKIE, 17', 'YOU, 24', '1', '0', w=1100, lcol=RIVAL, rcol=BLUE)
        win = st > 1.4
        person(c, 600, 880, 420, body=RIVAL, band=False, pose=dict(larm=-150, larm2=-170, rarm=150, rarm2=170) if win else None)
        person(c, 1320, 900 if win else 880, 420, pose=dict(larm=8, rarm=-8), rot=6 if win else 0)
        if win:
            burst(c, 600, 420, st - 1.4, 220)

    def Rock(c, t, st):  # line 1: basically a grandparent
        vgrad(c, ['#3b2d4f', '#2a2140'], x1=W, y1=820)
        c.drawRect(skia.Rect(0, 820, W, H), P('#3a2c25'))
        ang = 5 * math.sin(st * 2.2)
        c.save()
        c.translate(960, 820)
        c.rotate(ang)
        rocking_chair(c, 0, 0, 1.0, 0)
        person(c, 30, -20, 360, flip=True, pose=dict(POSE_SIT, rarm=60, rarm2=100, larm=60, larm2=100))
        headset_on(c, 30, -20, 360)
        c.restore()
        k = popk(st, 0.4)
        scaled(c, 960, 160, k, lambda: label_box(c, 'IN PRO YEARS: ANCIENT', 0, 0, 60, '#14254f', YEL, f='anton'))
        if st > 1.2:
            label_box(c, 'VETERAN', 1450, 420, 52, '#ffffff', PURPLE, a=clamp((st - 1.2) / 0.2))

    def Guess(c, t, st):  # lines 2-3: guess when reflexes start slowing; younger
        vgrad(c, ['#1a1030', '#0a0518'])
        text(c, 'REMEMBER THE EXPIRATION DATE?', 960, 200, 64, 'anton', '#ffffff', eout(st / 0.3))
        text(c, 'WHEN DO REFLEXES START SLOWING?', 960, 285, 56, 'black', TEAL, eout((st - 0.8) / 0.3))
        yt = C.L(3) - 0.05
        opts = [('40?', 480), ('35?', 960), ('30?', 1440)]
        for i, (s, x) in enumerate(opts):
            k = popk(st, 1.6 + i * 0.3)
            if k <= 0:
                continue
            c.save()
            c.translate(x, 560)
            c.scale(k, k)
            rrect(c, -180, -150, 180, 150, 26, P('#0b0f1a'))
            rrect(c, -180, -150, 180, 150, 26, P('#8b93a6', stroke=5))
            text(c, s, 0, 55, 160, 'anton', '#ffffff')
            c.restore()
            if t > yt:
                xmark(c, x, 560, 120 * clamp((t - yt) / 0.15 - i * 0.3), RED, w=16)
        if t > yt:
            slam(c, 'YOUNGER.', 960, 850, t - yt, 140, YEL)

    def Gr(c, t, st):  # line 4: 24, right about now
        vgrad(c, ['#0f1a2e', '#070b14'])
        speed_graph(c, st)
        big_num(c, '24', 1500, 330, 200, a=eout((st - 0.2) / 0.3), sc=0.9 + 0.1 * back(clamp(st / 0.4)))

    def Late(c, t, st):  # line 5: a split second late, in every fight
        vgrad(c, ['#120a2a', '#05030c'])
        x0, x1 = 300, 1500
        for row, (lab, col_, delay) in enumerate((('ENEMY', RED, 0.0), ('YOU', YEL, 0.18))):
            y = 380 + row * 260
            c.drawLine(x0, y, x1 + 120, y, P('#2a2f3d', stroke=40))
            text(c, lab, x0 - 30, y + 18, 56, 'anton', col_, align='right')
            for rep in range(2):
                ph = clamp((st - rep * 1.3 - 0.2 - delay) / 0.8)
                if 0 < ph < 1 or (rep == int(st / 1.3) and ph >= 1):
                    xx = lerp(x0, x1, eout(ph))
                    c.drawCircle(xx, y, 30, P(col_))
        c.drawLine(x1, 300, x1, 720, P('#ffffff', stroke=8))
        text(c, 'HIT', x1, 270, 50, 'anton', '#ffffff')
        if st > 1.1:
            label_box(c, 'A SPLIT SECOND LATE', 960, 840, 60, '#ffffff', RED, a=clamp((st - 1.1) / 0.2), f='anton')

    def Study(c, t, st):  # line 6: scientists studied thousands of players
        vgrad(c, ['#070b1b', '#111a3a'])
        cols, rows, sp = 120, 28, 12.4
        x0 = 960 - (cols - 1) * sp / 2 - 120
        y0 = 360
        wave = st * 1.1
        pth = skia.Path()
        for k in range(cols * rows):
            r_, c_ = divmod(k, cols)
            if (r_ + c_) / (rows + cols) > wave:
                continue
            pth.addCircle(x0 + c_ * sp, y0 + r_ * sp, 3.6)
        c.drawPath(pth, P('#c9d4ee', 0.85))
        label_box(c, 'PLAYERS STUDIED', 760, 250, 56, '#14254f', YEL, a=eout(st / 0.3))

    def Path_(c, t, st):  # line 7: older players win with simpler plans, fewer wasted moves
        vgrad(c, ['#0f1230', '#1d1446'])
        for row, (lab, col_, messy) in enumerate((('YOUNGER: MORE MOVES', CORAL, True), ('OLDER: SIMPLER PLAN', GREEN, False))):
            y = 360 + row * 330
            text(c, lab, 260, y - 110, 52, 'anton', col_, align='left')
            k = eout(clamp((st - 0.3 - row * 0.4) / 1.6))
            p = skia.Path()
            n = 80
            for j in range(n + 1):
                u = j / n
                if u > k:
                    break
                xx = lerp(260, 1500, u)
                yy = y + (70 * math.sin(u * 40) * (1 - u * 0.3) if messy else -60 * math.sin(math.pi * u))
                if j == 0:
                    p.moveTo(xx, yy)
                else:
                    p.lineTo(xx, yy)
            c.drawPath(p, P(col_, stroke=10))
            if messy:
                for j in range(14):
                    u = j / 14
                    if u <= k:
                        c.drawCircle(lerp(260, 1500, u), y + 70 * math.sin(u * 40) * (1 - u * 0.3), 9, P('#ffffff'))
            else:
                for u in (0.0, 0.5):
                    if u <= k:
                        c.drawCircle(lerp(260, 1500, u), y - 60 * math.sin(math.pi * u), 9, P('#ffffff'))
            c.drawCircle(1600, y, 40, P(YEL, 0.3 + 0.7 * (k >= 1)))
            c.drawCircle(1600, y, 40, P(YEL, stroke=6))

    def Smart(c, t, st):  # line 8: stop playing faster, start playing smarter
        vgrad(c, ['#1a1030', '#0a0518'])
        text(c, 'FASTER', 960, 380, 180, 'anton', '#8b93a6', eout(st / 0.3))
        strike(c, 640, 320, 1280, clamp((st - 0.6) / 0.3), RED, 20)
        ts = tline(C, 8, 0.55)
        if t > ts:
            slam(c, 'SMARTER', 960, 700, t - ts, 200, YEL, rot=-3)

    def Final(c, t, st):  # line 9: last shot, your team made the world final
        vgrad(c, ['#0f1230', '#1d1446'])
        k = eout(clamp(st / 1.6))
        boxes = [(300, 260, 'QUARTERFINAL'), (300, 700, 'QUARTERFINAL'), (840, 480, 'SEMIFINAL'), (1420, 480, 'WORLD FINAL')]
        for i, (x, y, lab) in enumerate(boxes):
            last = lab == 'WORLD FINAL'
            on = k > i * 0.25
            rrect(c, x - 230, y - 70, x + 230, y + 70, 16, P(YEL if (on and last) else '#0b0f1a'))
            rrect(c, x - 230, y - 70, x + 230, y + 70, 16, P(YEL if (on and i != 1) else '#3a4152', stroke=5))
            text(c, lab, x, y - 14, 34, 'black', '#14254f' if (on and last) else '#c9d2dc')
            nm = 'TITANS' if i == 1 else 'YOUR TEAM'
            text(c, nm if on else '?', x, y + 40, 50, 'anton', '#14254f' if (on and last) else (('#8b93a6' if i == 1 else '#ffffff') if on else '#5a6377'))
        c.drawLine(530, 260, 610, 480, P(YEL if k > 0.25 else '#3a4152', stroke=8))
        c.drawLine(530, 700, 610, 480, P('#3a4152', stroke=8))
        c.drawLine(1070, 480, 1190, 480, P(YEL if k > 0.6 else '#3a4152', stroke=8))
        if st > 1.8:
            label_box(c, 'LAST SHOT?', 1420, 760, 64, '#ffffff', RED, a=clamp((st - 1.8) / 0.2), f='anton')

    shots = [(0, A), (C.cut(1), Rock), (C.cut(2), Guess), (C.cut(4), Gr), (C.cut(5), Late), (C.cut(6), Study),
             (C.cut(7), Path_), (C.cut(8), Smart), (C.cut(9), Final)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 10: THE WORLD FINAL =======================
def scene_final(C):
    def A(c, t, st):   # line 0: the world final, 60,000 seats, one trophy
        stadium(c, st, z=lerp(1.0, 1.22, eio(clamp(st / 3.5))), fx=960, fy=560)
        k = popk(st, 1.7)
        scaled(c, 960, 160, k, lambda: label_box(c, '60,000 SEATS', 0, 0, 70, '#14254f', YEL, f='anton'))
        if st > 2.6:
            label_box(c, 'ONE TROPHY', 960, 820, 60, '#ffffff', '#0b1020', a=clamp((st - 2.6) / 0.2), accent=YEL, f='anton')

    def Mom(c, t, st):  # line 1: every seat full, your mom made a sign
        arena_bg(c, st, 0.8)
        c.save()
        cam(c, 760, 600, 1.0 + 0.03 * st)
        crowd(c, st, 470, seed=21, col='#3a2466', n=40)
        crowd(c, st, 610, seed=22, col='#24163f', n=40, glow=True)
        mx = 800
        person(c, mx, 1000, 420, body=MOM, band=False, pose=dict(larm=-160, larm2=-178, rarm=160, rarm2=178))
        c.save()
        c.translate(mx, 390 + 8 * math.sin(st * 5))
        c.rotate(3 * math.sin(st * 3))
        rrect(c, -260, -110, 260, 110, 10, P('#fbf8f0'))
        text(c, "THAT'S MY KID!", 0, 30, 70, 'anton', RED)
        c.restore()
        crowd(c, st, 800, seed=23, col='#120a24', n=36)
        c.restore()
        k = popk(st, 0.3)
        scaled(c, 520, 200, k, lambda: label_box(c, 'SOLD OUT', 0, 0, 60, '#ffffff', RED, f='anton'))

    def Guess(c, t, st):  # lines 2-3: guess how many are watching online; higher
        vgrad(c, ['#120a2a', '#2a0f4a'])
        text(c, 'HOW MANY ARE WATCHING', 960, 210, 90, 'anton', '#ffffff', eout(st / 0.3))
        text(c, 'ONLINE, AT HOME?', 960, 300, 64, 'black', TEAL, eout((st - 0.2) / 0.3))
        hk = t > C.L(3) - 0.05
        if not hk:
            big_num(c, '?', 960, 690, 330, sc=0.85 + 0.15 * math.sin(st * 4))
        if hk:
            slam(c, 'HIGHER.', 960, 680, t - C.L(3) + 0.05, 200, YEL)
            arrow(c, 1500, 820, 1500, 440, YEL, clamp((t - C.L(3)) / 0.2), 18, 60)

    def Count(c, t, st):  # line 4: almost 7 million, not even counting China
        vgrad(c, ['#120a2a', '#2a0f4a'])
        v = int(lerp(0, 6941610, eio(clamp(st / 2.0))))
        text(c, 'PEAK VIEWERS, ONE FINAL', 960, 210, 60, 'black', '#ffffff', eout(st / 0.3))
        big_num(c, '{:,}'.format(v), 960, 470, 220)
        for i in range(70):
            rnd = random.Random(i)
            xx, yy = rnd.uniform(80, 1840), rnd.uniform(580, 860)
            if rnd.random() < clamp(st / 2.0):
                rrect(c, xx - 26, yy - 18, xx + 26, yy + 18, 4, P('#0b0f1a'))
                rrect(c, xx - 22, yy - 14, xx + 22, yy + 14, 3, P(mix(BLUE, PINK, rnd.random()), 0.9))
        if st > 2.2:
            label_box(c, 'NOT EVEN COUNTING CHINA', 960, 640, 50, '#14254f', YEL, a=clamp((st - 2.2) / 0.2))

    def Eyes(c, t, st):  # line 5: all of them watching your hands
        vgrad(c, ['#0f1a2e', '#070b14'])
        beam(c, 960, -80, 90, 900, 14, 0.35, color='#fff4d6')
        c.save()
        cam(c, 960, 520, 1.0 + 0.06 * st)
        controller(c, 960, 520, 1.5)
        for sx in (-1, 1):
            c.drawOval(skia.Rect(960 + sx * 200 - 60, 430, 960 + sx * 200 + 60, 520), P(GRAY_L))
        c.restore()
        for i in range(14):
            ang = i / 14 * 2 * math.pi + st * 0.2
            ex, ey = 960 + 760 * math.cos(ang), 500 + 330 * math.sin(ang)
            if 60 < ex < 1860 and 160 < ey < 860 and not (ex < 600 and ey < 200):
                kk = popk(st, 0.05 * i)
                c.drawOval(skia.Rect(ex - 30 * kk, ey - 16 * kk, ex + 30 * kk, ey + 16 * kk), P('#ffffff', 0.9))
                c.drawCircle(ex + 8 * math.cos(ang + math.pi), ey + 5 * math.sin(ang + math.pi), 10 * kk, P('#14254f'))

    def Sc(c, t, st):  # line 6: two wins each, one game left
        arena_bg(c, st, 1.0)
        scoreboard(c, 960, 480, 'YOUR TEAM', 'THEM', '2', '2', w=1200, tag='WORLD FINAL')
        k = popk(st, 0.9)
        scaled(c, 960, 760, k, lambda: label_box(c, 'GAME 5: WINNER TAKES ALL', 0, 0, 60, '#14254f', YEL, f='anton'))
        crowd(c, st, 1000, seed=11, glow=True)

    def Meters(c, t, st):  # line 7: hands slower than at 19, plan better
        vgrad(c, ['#0f1230', '#1d1446'])
        hk = eout(clamp((st - 0.2) / 0.8))
        bar_meter(c, 360, 380, 1200, 80, lerp(0.9, 0.72, hk), 'HAND SPEED (VS AGE 19)', CORAL)
        pk = eout(clamp((st - 1.3) / 0.8))
        bar_meter(c, 360, 640, 1200, 80, lerp(0.55, 1.0, pk), 'GAME PLAN', GREEN)
        if hk > 0.5:
            arrow(c, 1640, 360, 1640, 470, CORAL, 1.0, 14, 40)
        if pk > 0.5:
            arrow(c, 1640, 740, 1640, 630, GREEN, 1.0, 14, 40)

    def Fight(c, t, st):  # line 8: final fight, this time you don't press every button
        vgrad(c, ['#0b0e18', '#141a2a'])
        x0, y0, x1, y1 = 260, 110, 1660, 560
        rrect(c, x0 - 16, y0 - 16, x1 + 16, y1 + 16, 18, P('#0b0f1a'))
        press = tline(C, 8, 0.75)
        game_screen(c, x0, y0, x1, y1, st, seed=9, fight=1.0 if t > press else 0.4)
        keyboard(c, 960, 760, 1000, st=st, mash=0.0)
        if t > press:
            kx, ky = 960 - 500 + 20 + 7 * (960 / 14) + 30, 760
            c.drawCircle(kx, ky, 60, P(YEL, 0.5, blur=20))
            rrect(c, kx - 30, ky - 30, kx + 30, ky + 30, 8, P(YEL))
            label_box(c, 'ONE PRESS', kx, ky + 120 - 10, 48, '#14254f', YEL)

    def Win(c, t, st):  # line 9: you win (champions, trophy lift)
        arena_bg(c, st, 1.4)
        beam(c, 960, -60, 90, 1000, 12, 0.5, color='#fff4d6')
        c.save()
        cam(c, 960, 600, 1.0 + 0.03 * st)
        lift = eout(clamp((st - 0.05) / 0.35))
        for i, x in enumerate((760, 960, 1160)):
            person(c, x, 900, 400, body=None if i == 1 else MATES[i], band=i == 1,
                   pose=dict(larm=-150 + (i - 1) * 10, larm2=-170, rarm=150 + (i - 1) * 10, rarm2=170))
        trophy(c, 960, lerp(620, 500, lift), 1.2, glow=1.0)
        c.restore()
        confetti(c, t, C.L(9) - 0.1, n=140)
        slam(c, 'WORLD CHAMPIONS', 960, 205, st - 0.55, 130, YEL)

    def Txt(c, t, st):  # line 10: your big sister: okay, the controller wasn't broken
        arena_bg(c, st, 1.0)
        confetti(c, t, C.L(9) - 0.1, n=140, a=0.6)
        fill(c, '#05030c', 0.45)
        buzz = shake(t, 7 * (1 - ss(0.2, 0.9, st)))

        def scr(cc):
            vgrad(cc, ['#141824', '#0d1019'], x0=-136, y0=-286, x1=136, y1=286)
            text(cc, 'BIG SISTER', 0, -220, 34, 'black', '#ffffff')
            yy = -170
            if st > 0.8:
                yy += msg_bubble(cc, 'ok.', -120, yy, 120, 32) + 16
            if st > 1.6:
                msg_bubble(cc, "the controller wasn't broken.", -120, yy, 240, 30)
        phone(c, 960 + buzz[0], 520 + buzz[1], 1.3, rot=-3, screen=scr, glow=1.0)

    shots = [(0, A), (C.cut(1), Mom), (C.cut(2), Guess), (C.cut(4), Count), (C.cut(5), Eyes), (C.cut(6), Sc),
             (C.cut(7), Meters), (C.cut(8), Fight), (C.cut(9), Win), (C.cut(10), Txt)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= CLOSE =======================
NAMES = ['The Hand-Me-Down', 'The Ranked Grind', 'The LAN', 'The Scholarship', 'The Tryout', 'The Team House',
         'The Stage', 'Going Global', 'The Clock', 'The World Final']


def lemonade_stand(c, x, y, s=1.0, st=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -260, -40, 260, 220, 10, P('#f0c060'))
    c.drawRect(skia.Rect(-280, -60, 280, -30), P('#c9873a'))
    for i in range(7):
        c.drawRect(skia.Rect(-280 + i * 80, -260, -240 + i * 80, -180), P(YEL if i % 2 else '#ffffff'))
    c.drawRect(skia.Rect(-280, -260, 280, -250), P('#c9873a'))
    c.drawRect(skia.Rect(-270, -250, -250, -40), P('#c9873a'))
    c.drawRect(skia.Rect(250, -250, 270, -40), P('#c9873a'))
    text(c, 'LEMONADE', 0, 110, 70, 'anton', '#8a4b10')
    for i in range(3):
        cx = -120 + i * 120
        rrect(c, cx - 30, -130, cx + 30, -60, 6, P('#fff1a6'))
        rrect(c, cx - 30, -130, cx + 30, -60, 6, P('#ffffff', stroke=4))
    c.restore()


def scene_close(C):
    def A(c, t, st):
        arena_bg(c, st, 0.6)
        text(c, 'WHICH LEVEL WOULD YOU STOP AT?', 960, 170, 84, 'anton', '#ffffff', eout(st / 0.4), shadow=0.5)
        cyc = int(st * 3) % 10
        ref = (5, 3) if t < C.L(1) + 0.3 else (cyc,)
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
            rrect(c, -160, -110, 160, 110, 20, P(YEL if on else '#16213f'))
            text(c, str(i + 1), 0, 10, 110, 'anton', '#14254f' if on else YEL)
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

    def B(c, t, st):
        vgrad(c, ['#7fc3ff', '#ffe9c9'], x1=W, y1=800)
        c.drawRect(skia.Rect(0, 800, W, H), P('#5aa05c'))
        skyline(c, st, speed=0, y=800, seed=21, col='#c9a04f', win='#fff4c4', a=0.55)
        c.drawCircle(1700, 180, 80, P('#fff1c4'))
        lemonade_stand(c, 1500, 640, 0.95, st)
        person(c, 1190, 880, 330, kid=True, pose=dict(rarm=130 + 20 * math.sin(st * 6), rarm2=150), shadow=True)
        text(c, 'NEXT TIME', 640, 360, 60, 'black', '#2b4fb0', eout(st / 0.4))
        text(c, 'EVERY LEVEL OF A', 640, 460, 80, 'anton', '#14254f', eout(st / 0.5))
        text(c, 'BILLIONAIRE', 640, 620, 170, 'anton', '#ffffff', eout((st - 0.15) / 0.5), stroke=12, stroke_col='#14254f')
        k = back((st - 0.8) / 0.4)
        if k > 0:
            c.save()
            c.translate(640, 780)
            c.scale(k, k)
            rrect(c, -190, -50, 190, 50, 14, P(RED))
            text(c, 'SUBSCRIBE', 0, 18, 52, 'black', '#ffffff')
            c.restore()
        fade = ss(C.dur - 0.9, C.dur, t)
        fill(c, '#000000', fade)

    shots = [(0, A), (C.cut(2), B)]
    return lambda c, t: run_shots(c, t, shots)


BUILDERS = dict(open=scene_open, bedroom=scene_bedroom, ranked=scene_ranked, lan=scene_lan,
                scholarship=scene_scholarship, tryout=scene_tryout, house=scene_house, stage=scene_stage,
                worlds=scene_worlds, clock=scene_clock, final=scene_final, close=scene_close)
