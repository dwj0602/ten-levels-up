"""Episode 7 - every level of doing bag at Arby's (a cautionary story; Daniel's topic, Dec 18, 2026).

Story: at 19 you work the fryer at Arby's; Marcus trains you. A guy from the night crew offers you a little bag of white
powder out back ("you'll be ferda"). You say no, then yes. Each level costs more: the crash, every weekend, the
paycheck, a write-up and a racing heart, the car, the apartment. Marcus offers his couch if you stop; you don't.
Fired, the guy from out back doesn't wake up, you sleep in a booth and by the drive-thru speaker. At Level 10 Marcus,
now shift lead, sits on the curb with curly fries and the national helpline number; the one thing you never sold is
your phone, and with 3% left you press call.
Rules for this one: show consequences, never the use itself, no how-to. No logos: the restaurant is drawn generic.
"""
from props import *

UNI = '#b8343a'         # your work shirt
MARCUS = '#3f9c86'      # Marcus, your trainer, later shift lead
TASHA = '#c98a3a'       # Tasha, the manager
HOOD = '#2b2f3a'        # the guy from out back (night crew hoodie)
MAROON = '#5a1820'
WALL = '#7a1f28'
WARM = '#ffb347'
FRYGOLD = '#f2b233'
STEEL = ['#d9dee6', '#9aa3b2', '#5d6574']
NIGHTSKY = ['#05070f', '#141a33', '#2a1b3a']
POWDER = '#f4f2ee'

NAMES = ['The Fryer', 'The First Night', 'Every Weekend', 'The Paycheck', 'The Write-Up', 'The Car', 'The Couch',
         'Fired', 'The Booth', 'The Bridge']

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


def doodle_icons(c, x, y, n, lit, cols=20, sp=56, col_on=YEL, col_off='#3a4566', k=1.0, s=2.2):
    for i in range(n):
        r_, c_ = divmod(i, cols)
        kk = clamp(k * n - i)
        if kk <= 0:
            continue
        person_icon(c, x + c_ * sp, y + r_ * sp * 1.3, s, col_on if i < lit else col_off, kk)


# ======================= people =======================
def cap(c, x, y, h, col=MAROON, kid=False, flip=False, a=1.0):
    """work visor cap on a standing person's head (x, y = feet)."""
    hx, hy, hr = head_pos(x, y, h, kid)
    d = -1 if flip else 1
    c.save()
    p = skia.Path()
    p.addArc(skia.Rect(hx - hr * 1.02, hy - hr * 1.08, hx + hr * 1.02, hy + hr * 0.9), 180, 180)
    p.close()
    c.drawPath(p, P(col, a))
    rrect(c, hx - hr * 0.2 * d if d > 0 else hx - hr * 1.6, hy - hr * 0.22, hx + hr * 1.6 if d > 0 else hx + hr * 0.2,
          hy - hr * 0.02, hr * 0.1, P(mix(col, '#000000', 0.3), a))
    c.drawCircle(hx, hy - hr * 0.62, hr * 0.16, P(WARM, a))
    c.restore()


def worker(c, x, y, h, body=UNI, pose=None, flip=False, hat=True, back=False, band=True, alpha=1.0, shadow=True):
    person(c, x, y, h, body=body, pose=pose, flip=flip, back=back, band=band, alpha=alpha, shadow=shadow)
    if hat:
        cap(c, x, y, h, flip=flip, a=alpha)


def hoodie_guy(c, x, y, h, pose=None, flip=False, alpha=1.0):
    person(c, x, y, h, body=HOOD, pose=pose, flip=flip, band=False, alpha=alpha, shadow=True)
    hx, hy, hr = head_pos(x, y, h)
    p = skia.Path()
    p.addCircle(hx, hy, hr * 1.25)
    c.drawPath(p, P(HOOD, alpha))
    c.drawCircle(hx + (-1 if flip else 1) * hr * 0.25, hy + hr * 0.1, hr * 0.85, P('#0b0d12', alpha))


def lying(c, x, y, L, body=UNI, hat_pillow=False, a=1.0, curl=0.0, breathe=0.0):
    """a person asleep on their side, head on the left; (x, y) = floor under the hips; L = body length."""
    c.save()
    c.translate(x, y)
    s = L / 300.0
    c.scale(s, s)
    bb = 1.0 + 0.03 * breathe
    if hat_pillow:
        cap_flat(c, -158, -22, 1.0)
    # legs (bent when curled)
    k = curl
    c.drawLine(40, -28, 110 + 0 * k, -28 + 40 * k, P(GRAY_D, a, stroke=24))
    c.drawLine(110, -28 + 40 * k, 150 - 50 * k, -18 + 30 * k, P(GRAY_D, a, stroke=22))
    rrect(c, -110, -62 * bb, 60, -2, 26, P(shader=lin(0, -62, 0, 0, [body, mix(body, '#000000', 0.35)])))
    c.drawCircle(-140, -40, 32, P(shader=rad(-150, -55, 56, ['#d2d8e1', GRAY, GRAY_D], [0, 0.5, 1])))
    c.drawLine(-60, -40, -10, -10, P(body, a, stroke=20))
    c.restore()


def cap_flat(c, x, y, s=1.0, col=MAROON):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawOval(skia.Rect(-60, -24, 40, 18), P(col))
    c.drawOval(skia.Rect(20, -6, 96, 14), P(mix(col, '#000000', 0.3)))
    c.drawCircle(-10, -20, 7, P(WARM))
    c.restore()


# ======================= the bag =======================
def dime_bag(c, x, y, s=1.0, a=1.0, rot=0.0, glow=0.0, fill_k=1.0):
    """a tiny zip bag with white powder in it. 120 x 150 at s=1."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    if glow > 0:
        c.drawCircle(0, 10, 150, P(shader=rad(0, 10, 150, [('#ffffff', 0.35 * glow), ('#ffffff', 0)])))
    rrect(c, -60, -70, 60, 80, 10, P('#e8eef7', 0.35 * a))
    rrect(c, -60, -70, 60, 80, 10, P('#ffffff', 0.85 * a, stroke=3))
    c.drawRect(skia.Rect(-60, -62, 60, -50), P('#c43c3c', 0.9 * a))
    c.drawLine(-54, -44, 54, -44, P('#ffffff', 0.7 * a, stroke=2))
    if fill_k > 0:
        top = lerp(76, 0, fill_k)
        p = skia.Path()
        p.moveTo(-52, 74)
        p.lineTo(-52, top + 10)
        p.quadTo(0, top - 14, 52, top + 8)
        p.lineTo(52, 74)
        p.close()
        c.drawPath(p, P(POWDER, a))
        c.drawPath(p, P('#c9ccd4', 0.5 * a, stroke=2))
        for i in range(10):
            c.drawCircle(-40 + (i * 37) % 84, top + 18 + (i * 23) % 40, 3, P('#dfe2e8', a))
    c.drawLine(-46, -30, -46, 60, P('#ffffff', 0.45 * a, stroke=6))
    c.restore()


# ======================= the restaurant (generic, no logos) =======================
def menu_board(c, x0, y0, x1, y1, st, dim=0.0):
    rrect(c, x0, y0, x1, y1, 10, P('#1a0c0f'))
    w = (x1 - x0) / 3
    items = [('ROAST BEEF', '#e0a75e'), ('CURLY FRIES', FRYGOLD), ('SHAKES', '#f2d6c4')]
    for i, (nm, col_) in enumerate(items):
        cx = x0 + w * i + w / 2
        rrect(c, x0 + w * i + 10, y0 + 10, x0 + w * (i + 1) - 10, y1 - 10, 8, P(mix('#3a1418', col_, 0.12)))
        c.drawCircle(cx, y0 + (y1 - y0) * 0.42, (y1 - y0) * 0.22, P(col_, 0.9))
        text(c, nm, cx, y1 - 24, fit(nm, 30, w - 30, 'black'), 'black', '#fff3e0')
    if dim > 0:
        rrect(c, x0, y0, x1, y1, 10, P('#000000', dim))


def restaurant_bg(c, st, night=0.0, z=1.0, fx=960, fy=540, counter=True, lights=1.0):
    """front of house: red wall, menu boards, counter. night darkens and turns off the boards."""
    c.save()
    cam(c, fx, fy, z)
    vgrad(c, [mix(WALL, '#000000', 0.2 + 0.5 * night), mix(WALL, '#000000', 0.45 + 0.4 * night)], x0=-400, x1=W + 400,
          y0=-300, y1=H + 300)
    c.drawRect(skia.Rect(-400, 610, W + 400, H + 400), P(mix('#3b2a24', '#000000', 0.5 * night)))
    for i in range(-3, 18):
        c.drawLine(i * 140, 610, i * 140 - 300, H + 300, P('#000000', 0.12, stroke=3))
    menu_board(c, 360, 120, 1560, 360, st, dim=0.75 * night)
    for i in range(4):
        x = 420 + i * 360
        c.drawCircle(x, 40, 120, P(shader=rad(x, 40, 220, [(WARM, 0.35 * lights * (1 - 0.8 * night)), (WARM, 0)])))
        c.drawLine(x, 0, x, 30, P('#2a1a1a', stroke=4))
        c.drawOval(skia.Rect(x - 40, 24, x + 40, 52), P('#2a1a1a'))
    if counter:
        rrect(c, 120, 520, 1800, 560, 8, P(mix('#c9b8a8', '#000000', 0.4 * night)))
        c.drawRect(skia.Rect(140, 556, 1780, 760), P(mix('#8f2a2f', '#000000', 0.45 * night)))
        for i in range(8):
            c.drawRect(skia.Rect(160 + i * 205, 580, 330 + i * 205, 740), P('#000000', 0.12))
        # register
        rrect(c, 1380, 430, 1560, 522, 10, P('#2a2d36'))
        rrect(c, 1400, 446, 1540, 486, 6, P('#5fd38a', 0.8 * (1 - night)))
    c.restore()


def kitchen_bg(c, st, night=0.0, z=1.0, fx=960, fy=540):
    c.save()
    cam(c, fx, fy, z)
    vgrad(c, [mix('#c9cfd6', '#000000', 0.25 + 0.5 * night), mix('#8c939e', '#000000', 0.3 + 0.5 * night)],
          x0=-400, x1=W + 400, y0=-300, y1=H + 300)
    for i in range(-4, 20):
        for j in range(0, 6):
            c.drawRect(skia.Rect(i * 120, j * 100, i * 120 + 118, j * 100 + 98), P('#ffffff', 0.05))
    c.drawRect(skia.Rect(-400, 700, W + 400, H + 400), P(mix('#4a4f59', '#000000', 0.4 * night)))
    for i in range(-3, 18):
        c.drawLine(i * 160, 700, i * 160 - 200, H + 300, P('#000000', 0.15, stroke=3))
    # hood vent
    c.drawRect(skia.Rect(200, 60, 1100, 180), P(shader=lin(0, 60, 0, 180, STEEL)))
    for i in range(10):
        c.drawLine(240 + i * 85, 150, 240 + i * 85, 175, P('#4a5163', stroke=6))
    c.restore()


def fryer(c, x, y, s=1.0, st=0.0, bubble=1.0, basket_up=0.0, burnt=0.0, timer='2:30', timer_on=True):
    """(x, y) = floor centre under the fryer."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -260, -420, 260, 0, 14, P(shader=lin(-260, 0, 260, 0, STEEL)))
    rrect(c, -230, -400, 230, -330, 8, P('#2a2d36'))
    p = skia.Path()
    p.addRect(skia.Rect(-220, -395, 220, -335))
    c.save()
    c.clipPath(p)
    vgrad(c, ['#ffcc55', '#d9891a'], x0=-220, y0=-395, x1=220, y1=-335)
    for i in range(int(26 * bubble)):
        ph = (st * (1.3 + (i % 5) * 0.2) + i * 0.37) % 1.0
        bx = -200 + (i * 53) % 400
        c.drawCircle(bx, -340 - ph * 50, 4 + (i % 3) * 2, P('#fff3c4', 0.8 * (1 - ph)))
    c.restore()
    # basket
    by = -330 - basket_up * 170
    c.drawLine(120, by - 10, 260, by - 120, P('#3a3f4a', stroke=16))
    rrect(c, -160, by - 70, 140, by + 10, 10, P('#cfd5dd', stroke=6))
    for i in range(1, 7):
        c.drawLine(-160 + i * 43, by - 70, -160 + i * 43, by + 10, P('#cfd5dd', 0.7, stroke=3))
    if basket_up > 0.05:
        fc = mix(FRYGOLD, '#4a2a10', burnt)
        for i in range(9):
            cx = -130 + i * 30
            c.drawArc(skia.Rect(cx - 20, by - 66, cx + 20, by - 26), (i * 70) % 360, 280, False, P(fc, stroke=9))
    # front + timer
    rrect(c, -200, -280, -20, -200, 10, P('#121318'))
    if timer_on:
        text(c, timer, -110, -222, 50, 'anton', '#ff4d4d' if burnt > 0.5 else '#5fd38a')
    for i in range(3):
        c.drawCircle(60 + i * 60, -240, 18, P('#2a2d36'))
    c.drawRect(skia.Rect(-240, -60, 240, -40), P('#000000', 0.15))
    c.restore()


def fry_box(c, x, y, s=1.0, a=1.0, steam=0.0, st=0.0):
    """a box of curly fries; (x, y) = bottom centre."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for i in range(14):
        cx = -60 + (i * 37) % 120
        cy = -150 - (i * 29) % 70
        c.drawArc(skia.Rect(cx - 26, cy - 26, cx + 26, cy + 26), (i * 50) % 360, 290, False, P(FRYGOLD, a, stroke=10))
    p = skia.Path()
    p.moveTo(-90, -130)
    p.lineTo(90, -130)
    p.lineTo(70, 0)
    p.lineTo(-70, 0)
    p.close()
    c.drawPath(p, P(shader=lin(-90, 0, 90, 0, ['#c43c3c', '#8f2a2f'])))
    c.drawPath(p, P('#000000', 0.2 * a, stroke=3))
    c.drawCircle(0, -66, 26, P(WARM, a))
    if steam > 0:
        for k in range(3):
            ph = (st * 0.5 + k / 3) % 1.0
            sx = -40 + k * 40 + 10 * math.sin(st * 3 + k)
            c.drawLine(sx, -190 - ph * 90, sx + 8, -230 - ph * 90, P('#ffffff', 0.4 * steam * (1 - ph), stroke=8))
    c.restore()


def back_lot(c, st, z=1.0, fx=960, fy=540, door_light=1.0, rain=0.0):
    """behind the restaurant at night: brick wall, back door under a light, dumpster."""
    c.save()
    cam(c, fx, fy, z)
    vgrad(c, NIGHTSKY, [0, 0.6, 1], x0=-400, x1=W + 400, y0=-300, y1=H + 300)
    c.drawRect(skia.Rect(-400, 120, W + 400, 760), P('#3a2622'))
    for j in range(0, 16):
        off = 40 if j % 2 else 0
        for i in range(-4, 26):
            c.drawRect(skia.Rect(i * 90 + off, 120 + j * 40, i * 90 + off + 86, 120 + j * 40 + 36), P('#4a2f29', 0.6))
    c.drawRect(skia.Rect(-400, 760, W + 400, H + 400), P('#1b1d22'))
    # door + light
    rrect(c, 840, 380, 1080, 760, 4, P('#5d6574'))
    c.drawCircle(1050, 580, 10, P('#c9cfd6'))
    c.drawCircle(960, 330, 340, P(shader=rad(960, 330, 420, [('#ffe9b0', 0.45 * door_light), ('#ffe9b0', 0)])))
    rrect(c, 920, 320, 1000, 345, 6, P('#ffe9b0', 0.9 * door_light))
    c.drawPath(_cone(960, 345, 260, 760), P('#ffe9b0', 0.12 * door_light))
    # dumpster
    rrect(c, 1300, 560, 1700, 770, 8, P('#2f5a3e'))
    c.drawRect(skia.Rect(1290, 540, 1710, 570), P('#244531'))
    c.drawRect(skia.Rect(1340, 600, 1660, 610), P('#000000', 0.2))
    c.drawCircle(1340, 770, 16, P('#111111'))
    c.drawCircle(1660, 770, 16, P('#111111'))
    if rain > 0:
        for i in range(120):
            rx = (i * 97 + st * 300) % (W + 200) - 100
            ry = (i * 61 + st * 1400) % (H + 100) - 50
            c.drawLine(rx, ry, rx - 8, ry + 36, P('#9fb6d9', 0.35 * rain, stroke=2))
    c.restore()


def _cone(x, y, w, y1):
    p = skia.Path()
    p.moveTo(x - 30, y)
    p.lineTo(x + 30, y)
    p.lineTo(x + w, y1)
    p.lineTo(x - w, y1)
    p.close()
    return p


def lot_bg(c, st, z=1.0, fx=960, fy=540, dawn=0.0, rain=0.0, empty=True):
    """parking lot at night: restaurant front glowing on the left, a lamp post, empty spaces."""
    c.save()
    cam(c, fx, fy, z)
    vgrad(c, [mix(NIGHTSKY[0], '#2a3a6a', dawn), mix(NIGHTSKY[1], '#e08a5a', dawn * 0.8), mix(NIGHTSKY[2], '#ffc98a', dawn)],
          [0, 0.6, 1], x0=-400, x1=W + 400, y0=-300, y1=H + 300)
    c.drawRect(skia.Rect(-400, 640, W + 400, H + 400), P('#22252c'))
    for i in range(-2, 12):
        x = 200 + i * 220
        c.drawLine(x, 700, x - 120, 1000, P('#e8e2c8', 0.5, stroke=6))
    # building
    c.drawRect(skia.Rect(-400, 260, 520, 660), P('#5a1820'))
    c.drawRect(skia.Rect(-400, 230, 560, 270), P('#3a0f14'))
    for i in range(3):
        rrect(c, -340 + i * 280, 360, -140 + i * 280, 600, 6, P(WARM, 0.55))
    text(c, 'OPEN 24 HRS', 180, 330, 46, 'anton', '#ffd9a0', 0.0)
    # lamp
    c.drawLine(1500, 660, 1500, 220, P('#2a2d36', stroke=14))
    c.drawLine(1500, 220, 1400, 220, P('#2a2d36', stroke=12))
    c.drawCircle(1400, 300, 260, P(shader=rad(1400, 300, 360, [('#fff0c4', 0.35), ('#fff0c4', 0)])))
    rrect(c, 1370, 214, 1430, 234, 6, P('#fff0c4'))
    if rain > 0:
        for i in range(140):
            rx = (i * 97 + st * 300) % (W + 200) - 100
            ry = (i * 61 + st * 1400) % (H + 100) - 50
            c.drawLine(rx, ry, rx - 8, ry + 36, P('#9fb6d9', 0.35 * rain, stroke=2))
    c.restore()


def drive_thru(c, st, z=1.0, fx=960, fy=540, crackle=0.0, dawn=0.0):
    """the drive-thru speaker post at night, glowing menu box, warm vent light."""
    c.save()
    cam(c, fx, fy, z)
    vgrad(c, [mix(NIGHTSKY[0], '#2a3a6a', dawn), mix(NIGHTSKY[1], '#d08a6a', dawn * 0.7), mix(NIGHTSKY[2], '#ffc98a', dawn)],
          [0, 0.6, 1], x0=-400, x1=W + 400, y0=-300, y1=H + 300)
    c.drawRect(skia.Rect(-400, 700, W + 400, H + 400), P('#202329'))
    c.drawLine(-400, 900, W + 400, 900, P('#e8d36a', 0.6, stroke=8))
    # building wall + vent
    c.drawRect(skia.Rect(1300, 200, W + 400, 720), P('#4a1419'))
    rrect(c, 1380, 520, 1560, 620, 8, P('#2a2d36'))
    for i in range(5):
        c.drawLine(1395, 540 + i * 16, 1545, 540 + i * 16, P('#5d6574', stroke=4))
    c.drawCircle(1470, 640, 180, P(shader=rad(1470, 640, 220, [(WARM, 0.25), (WARM, 0)])))
    # menu box
    rrect(c, 520, 280, 980, 640, 12, P('#1a0c0f'))
    for i in range(3):
        rrect(c, 545, 305 + i * 110, 955, 400 + i * 110, 8, P(mix('#3a1418', FRYGOLD, 0.15 + 0.05 * i)))
        c.drawCircle(610, 352 + i * 110, 32, P([FRYGOLD, '#e0a75e', '#f2d6c4'][i], 0.85))
        rrect(c, 670, 336 + i * 110, 920, 352 + i * 110, 6, P('#fff3e0', 0.6))
        rrect(c, 670, 362 + i * 110, 840, 374 + i * 110, 6, P('#fff3e0', 0.35))
    c.drawCircle(750, 460, 360, P(shader=rad(750, 460, 420, [('#ffd9a0', 0.18), ('#ffd9a0', 0)])))
    c.drawLine(750, 640, 750, 720, P('#2a2d36', stroke=30))
    # speaker
    rrect(c, 1060, 420, 1200, 720, 14, P('#2a2d36'))
    c.drawCircle(1130, 500, 46, P('#14161c'))
    for i in range(5):
        c.drawLine(1100, 480 + i * 10, 1160, 480 + i * 10, P('#3a3f4a', stroke=3))
    if crackle > 0:
        for k in range(3):
            r = 60 + ((st * 1.6 + k / 3) % 1.0) * 160
            c.drawArc(skia.Rect(1130 - r, 500 - r, 1130 + r, 500 + r), -60, 120, False,
                      P(YEL, crackle * 0.7 * (1 - (r - 60) / 160), stroke=6))
    c.restore()


def booth(c, x, y, s=1.0, sleeper=False, st=0.0, cup_=True, night=0.0):
    """a restaurant booth seen from the side; (x, y) = floor centre."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    seat = mix('#a8262f', '#000000', 0.45 * night)
    rrect(c, -380, -460, -300, -40, 18, P(seat))
    rrect(c, 300, -460, 380, -40, 18, P(seat))
    rrect(c, -380, -200, 380, -140, 14, P(mix(seat, '#000000', 0.15)))
    c.drawRect(skia.Rect(-370, -140, 370, -40), P(mix(seat, '#000000', 0.35)))
    rrect(c, -220, -330, 220, -305, 6, P(mix('#d8c8b0', '#000000', 0.35 * night)))
    c.drawRect(skia.Rect(-14, -305, 14, -200), P('#2a2d36'))
    if cup_:
        rrect(c, 90, -400, 150, -330, 8, P('#f2f2f2'))
        c.drawRect(skia.Rect(90, -380, 150, -360), P('#c43c3c'))
        c.drawLine(130, -400, 145, -440, P('#c43c3c', stroke=6))
    if sleeper:
        c.translate(0, -200)
        lying(c, 30, 0, 330, body=UNI, hat_pillow=True, curl=0.6, breathe=math.sin(st * 2.2))
    c.restore()


def break_room(c, st, z=1.0, fx=960, fy=540, dark=1.0):
    c.save()
    cam(c, fx, fy, z)
    vgrad(c, [mix('#58606e', '#000000', 0.55 * dark), mix('#3a404c', '#000000', 0.6 * dark)], x0=-400, x1=W + 400,
          y0=-300, y1=H + 300)
    c.drawRect(skia.Rect(-400, 720, W + 400, H + 400), P(mix('#6a6e76', '#000000', 0.6 * dark)))
    # lockers
    for i in range(5):
        x = 140 + i * 150
        rrect(c, x, 220, x + 140, 720, 6, P(mix('#4f6a8a', '#000000', 0.5 * dark)))
        for j in range(4):
            c.drawLine(x + 30, 250 + j * 10, x + 110, 250 + j * 10, P('#000000', 0.3, stroke=3))
        c.drawCircle(x + 120, 470, 6, P('#c9cfd6'))
    # walk-in cooler door
    rrect(c, 1240, 180, 1640, 720, 10, P(shader=lin(1240, 0, 1640, 0, [mix(s_, '#000000', 0.5 * dark) for s_ in STEEL])))
    rrect(c, 1580, 420, 1610, 520, 6, P('#2a2d36'))
    text(c, 'WALK-IN', 1440, 260, 44, 'black', mix('#ffffff', '#000000', 0.5 * dark))
    # strip light under the cooler door
    c.drawRect(skia.Rect(1240, 712, 1640, 722), P('#bfe8ff', 0.5))
    c.restore()


def office_bg(c, st, z=1.0, fx=960, fy=540):
    c.save()
    cam(c, fx, fy, z)
    vgrad(c, ['#5a5f6c', '#3a3e48'], x0=-400, x1=W + 400, y0=-300, y1=H + 300)
    c.drawRect(skia.Rect(-400, 740, W + 400, H + 400), P('#2f3138'))
    rrect(c, 1300, 140, 1700, 420, 8, P('#e9edf3'))
    for j in range(7):
        for i in range(5):
            rrect(c, 1320 + i * 76, 170 + j * 34, 1388 + i * 76, 196 + j * 34, 3,
                  P(['#c43c3c', '#2b6fd6', '#5fd38a', '#e9edf3'][(i + j * 2) % 4], 0.7))
    text(c, 'SCHEDULE', 1500, 132, 34, 'black', '#e9edf3')
    c.restore()


def paper(c, x, y, s=1.0, rot=0.0, a=1.0, title='WRITE-UP', lines=(), checks=0.0):
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    rrect(c, -220, -290, 220, 290, 8, P('#000000', 0.3 * a, blur=10))
    rrect(c, -220, -290, 220, 290, 8, P('#fbfaf5', a))
    text(c, title, 0, -220, 54, 'anton', '#c43c3c', a)
    c.drawLine(-180, -196, 180, -196, P('#c43c3c', a, stroke=4))
    for i, ln in enumerate(lines):
        k = clamp(checks * len(lines) - i)
        if k <= 0:
            continue
        text(c, ln, -170, -130 + i * 74, 40, 'bold', '#14254f', a * k, align='left')
    for j in range(len(lines), 6):
        rrect(c, -170, -150 + j * 74, 150, -138 + j * 74, 5, P('#c9cfd6', a))
    c.drawLine(-170, 240, 20, 240, P('#14254f', a, stroke=3))
    text(c, 'SIGNATURE', -170, 270, 22, 'bold', '#9aa3b2', a, align='left')
    c.restore()


def note_on_door(c, x, y, s=1.0, a=1.0, txt=('YOU HAVE', 'TILL SUNDAY.')):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.rotate(-3)
    rrect(c, -200, -150, 200, 150, 4, P('#fff6a8', a))
    c.drawRect(skia.Rect(-60, -170, 60, -136), P('#e9e2c8', 0.8 * a))
    for i, ln in enumerate(txt):
        text(c, ln, 0, -30 + i * 80, 64, 'anton', '#14254f', a)
    c.restore()


def door_front(c, st, z=1.0, fx=960, fy=540, note=0.0):
    c.save()
    cam(c, fx, fy, z)
    vgrad(c, ['#2a2d3a', '#1a1c26'], x0=-400, x1=W + 400, y0=-300, y1=H + 300)
    c.drawRect(skia.Rect(-400, 860, W + 400, H + 400), P('#3a2e28'))
    rrect(c, 640, 80, 1280, 880, 6, P('#6a4a36'))
    rrect(c, 690, 140, 1230, 480, 6, P('#5a3e2c'))
    rrect(c, 690, 520, 1230, 840, 6, P('#5a3e2c'))
    c.drawCircle(1200, 520, 18, P('#d9c27a'))
    text(c, '4B', 960, 120 + 40, 40, 'black', '#d9c27a')
    c.drawCircle(960, 0, 600, P(shader=rad(960, 0, 700, [('#ffe9b0', 0.22), ('#ffe9b0', 0)])))
    if note > 0:
        note_on_door(c, 960, 330, 0.9 * back(clamp(note)), a=clamp(note * 3))
    c.restore()


def bedroom_night(c, st, z=1.0, fx=960, fy=540, phone_glow=0.0):
    c.save()
    cam(c, fx, fy, z)
    vgrad(c, ['#0b0f1e', '#151b30'], x0=-400, x1=W + 400, y0=-300, y1=H + 300)
    c.drawRect(skia.Rect(-400, 760, W + 400, H + 400), P('#1b1e28'))
    rrect(c, 1380, 160, 1720, 420, 6, P('#1e2a48'))
    c.drawLine(1550, 160, 1550, 420, P('#0b0f1e', stroke=8))
    c.drawCircle(1640, 230, 26, P('#e9edf3', 0.8))
    # mattress on the floor
    rrect(c, 260, 660, 1240, 780, 20, P('#cfd5dd'))
    rrect(c, 260, 720, 1240, 790, 20, P('#9aa3b2'))
    rrect(c, 300, 620, 520, 690, 30, P('#e9edf3'))
    if phone_glow > 0:
        c.drawCircle(560, 600, 320, P(shader=rad(560, 600, 340, [('#9fd0ff', 0.3 * phone_glow), ('#9fd0ff', 0)])))
    c.restore()


def heart(c, x, y, s=1.0, beat=0.0, col='#e0463d', a=1.0):
    k = 1.0 + 0.14 * beat
    c.save()
    c.translate(x, y)
    c.scale(s * k, s * k)
    p = skia.Path()
    p.moveTo(0, 60)
    p.cubicTo(-120, -20, -70, -110, 0, -50)
    p.cubicTo(70, -110, 120, -20, 0, 60)
    p.close()
    c.drawPath(p, P(col, a))
    c.drawOval(skia.Rect(-60, -60, -20, -30), P('#ffffff', 0.35 * a))
    c.restore()


def beat_k(st, bpm):
    ph = (st * bpm / 60.0) % 1.0
    return math.exp(-ph * 9)


def ecg(c, x0, y0, x1, y1, st, bpm, col='#ff4d4d', a=1.0):
    p = skia.Path()
    n = 200
    per = 60.0 / bpm
    for i in range(n + 1):
        u = i / n
        tt = st - (1 - u) * 3.0
        ph = (tt % per) / per
        v = 0.0
        if 0.1 < ph < 0.14:
            v = -0.25
        elif 0.14 < ph < 0.18:
            v = 1.0
        elif 0.18 < ph < 0.22:
            v = -0.45
        x = lerp(x0, x1, u)
        y = (y0 + y1) / 2 - v * (y1 - y0) / 2
        if i == 0:
            p.moveTo(x, y)
        else:
            p.lineTo(x, y)
    c.drawPath(p, P(col, a, stroke=5))


def bus_stop(c, st, rain=1.0, z=1.0, fx=960, fy=540, bus_x=None):
    c.save()
    cam(c, fx, fy, z)
    vgrad(c, ['#2a3346', '#4a5468'], x0=-400, x1=W + 400, y0=-300, y1=H + 300)
    skyline(c, st, y=620, col='#1f2a3c', win='#ffd27a', a=0.9)
    c.drawRect(skia.Rect(-400, 700, W + 400, H + 400), P('#2a2d33'))
    c.drawLine(-400, 760, W + 400, 760, P('#9aa3b2', 0.4, stroke=4))
    # shelter
    c.drawRect(skia.Rect(1220, 360, 1700, 380), P('#3a4152'))
    c.drawLine(1240, 380, 1240, 760, P('#3a4152', stroke=12))
    c.drawLine(1680, 380, 1680, 760, P('#3a4152', stroke=12))
    rrect(c, 1250, 400, 1670, 700, 4, P('#bfe3f7', 0.15))
    rrect(c, 1700, 260, 1760, 320, 8, P('#2b6fd6'))
    text(c, 'BUS', 1730, 302, 26, 'black', '#ffffff')
    if bus_x is not None:
        rrect(c, bus_x - 360, 420, bus_x + 360, 740, 30, P('#2b6fd6'))
        for i in range(6):
            rrect(c, bus_x - 330 + i * 115, 450, bus_x - 240 + i * 115, 560, 8, P('#bfe3f7', 0.8))
        for wx in (-220, 220):
            c.drawCircle(bus_x + wx, 742, 46, P('#111111'))
    for i in range(160):
        rx = (i * 97 + st * 260) % (W + 200) - 100
        ry = (i * 61 + st * 1400) % (H + 100) - 50
        c.drawLine(rx, ry, rx - 8, ry + 36, P('#bcd0ee', 0.35 * rain, stroke=2))
    c.restore()


def sneaker(c, x, y, s=1.0, a=1.0, col='#e0463d'):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-150, 30)
    p.lineTo(-150, -40)
    p.cubicTo(-140, -80, -90, -90, -40, -70)
    p.lineTo(40, -30)
    p.cubicTo(100, -20, 150, -10, 160, 20)
    p.lineTo(160, 30)
    p.close()
    c.drawPath(p, P(col, a))
    c.drawRect(skia.Rect(-155, 20, 165, 48), P('#f4f4f4', a))
    for i in range(4):
        c.drawLine(-60 + i * 22, -62 + i * 10, -30 + i * 22, -50 + i * 10, P('#ffffff', a, stroke=5))
    c.drawPath(_swoosh(), P('#ffffff', 0.0))
    c.restore()


def _swoosh():
    return skia.Path()


def console(c, x, y, s=1.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -70, -220, 70, 0, 18, P('#f2f4f8', a))
    rrect(c, -30, -220, 30, 0, 10, P('#1b1f2b', a))
    c.drawCircle(0, -60, 8, P('#38c6d9', a))
    c.restore()
    controller(c, x + 170 * s, y - 40 * s, 0.7 * s, a=a)


def speaker_box(c, x, y, s=1.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -80, -220, 80, 0, 16, P('#2a2d36', a))
    c.drawCircle(0, -150, 44, P('#14161c', a))
    c.drawCircle(0, -150, 16, P('#5d6574', a))
    c.drawCircle(0, -60, 30, P('#14161c', a))
    c.restore()


def wristwatch(c, x, y, s=1.0, a=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    rrect(c, -34, -150, 34, 150, 14, P('#7a5a3a', a))
    c.drawCircle(0, 0, 70, P('#d9c27a', a))
    c.drawCircle(0, 0, 58, P('#f4f1e8', a))
    for i in range(12):
        ang = i * math.pi / 6
        c.drawLine(48 * math.cos(ang), 48 * math.sin(ang), 54 * math.cos(ang), 54 * math.sin(ang), P('#1d2233', a, stroke=3))
    c.drawLine(0, 0, 0, -38, P('#1d2233', a, stroke=5))
    c.drawLine(0, 0, 26, 10, P('#1d2233', a, stroke=4))
    c.restore()


def price_tag(c, x, y, s, label, sold=0.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.rotate(-6)
    rrect(c, -110, -42, 110, 42, 10, P('#ffffff', a))
    text(c, label, 0, 16, 46, 'anton', '#14254f', a)
    c.restore()
    if sold > 0:
        stamp(c, 'SOLD', x, y + 4, sold, 64, '#e0463d', rot=-12)


def battery(c, x, y, s, pct, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -60, -26, 56, 26, 8, P('#ffffff', a, stroke=5))
    rrect(c, 58, -10, 68, 10, 3, P('#ffffff', a))
    w = max(4, 108 * pct / 100.0)
    rrect(c, -54, -20, -54 + w, 20, 5, P('#e0463d' if pct < 20 else '#5fd38a', a))
    c.restore()


# ======================= phone screens =======================
def scr_bg(cc, cols=('#141824', '#0d1019')):
    vgrad(cc, list(cols), x0=-136, y0=-286, x1=136, y1=286)


def bank_screen(bal, sub='CHECKING', col='#e0463d', day='WED'):
    def scr(cc):
        scr_bg(cc, ('#f4f6fa', '#e6ebf3'))
        cc.drawRect(skia.Rect(-136, -286, 136, -200), P('#14254f'))
        text(cc, 'BANK', 0, -222, 38, 'anton', '#ffffff')
        text(cc, sub, 0, -140, 26, 'black', '#5d6574')
        text(cc, bal, 0, -60, fit(bal, 84, 240), 'anton', col)
        text(cc, 'TODAY: ' + day, 0, 10, 26, 'black', '#5d6574')
        rrect(cc, -110, 60, 110, 120, 14, P('#14254f'))
        text(cc, 'PAYDAY: FRI', 0, 100, 28, 'black', '#ffffff')
    return scr


def chat_screen(msgs, who='GROUP CHAT', st=0.0, t0s=None, size=28, col=MARCUS):
    def scr(cc):
        scr_bg(cc)
        cc.drawCircle(-96, -230, 24, P(col))
        text(cc, who, -62, -218, 30, 'black', '#ffffff', align='left')
        cc.drawLine(-136, -190, 136, -190, P('#2a3040', stroke=2))
        yy = -170
        for i, (m, me) in enumerate(msgs):
            if t0s is None or st >= t0s[i]:
                k = clamp((st - (t0s[i] if t0s else 0)) / 0.2)
                yy += msg_bubble(cc, m, 124 if me else -124, yy, 248, size, me=me, a=k) + 12
    return scr


def search_screen(q, st=0.0):
    def scr(cc):
        scr_bg(cc, ('#f4f6fa', '#e6ebf3'))
        rrect(cc, -120, -250, 120, -196, 26, P('#ffffff'))
        rrect(cc, -120, -250, 120, -196, 26, P('#9aa3b2', stroke=2))
        n = int(clamp(st / 1.2) * len(q))
        lines = wrap(q[:n] + ('|' if int(st * 3) % 2 else ''), 26, 200, 'bold')
        for i, ln in enumerate(lines[:2]):
            text(cc, ln, -100, -216 + i * 30, 26, 'bold', '#14254f', align='left')
        for j in range(5):
            rrect(cc, -116, -150 + j * 80, 116, -136 + j * 80, 5, P('#2b6fd6', 0.5))
            rrect(cc, -116, -124 + j * 80, 80, -114 + j * 80, 5, P('#9aa3b2', 0.5))
        text(cc, '4:02 AM', 0, 262, 26, 'black', '#5d6574')
    return scr


def dial_screen(st, pct=4, digits='1-800-662-4357', call=0.0):
    def scr(cc):
        scr_bg(cc, ('#0f1a2e', '#070b14'))
        battery(cc, 70, -250, 0.6, pct)
        text(cc, '%d%%' % pct, -30, -240, 30, 'black', '#e0463d' if pct < 20 else '#ffffff')
        text(cc, digits, 0, -140, fit(digits, 40, 250, 'anton'), 'anton', '#ffffff')
        text(cc, 'NATIONAL HELPLINE', 0, -96, 22, 'black', '#9fd0ff')
        for r_ in range(4):
            for c_ in range(3):
                cc.drawCircle(-80 + c_ * 80, -30 + r_ * 64, 26, P('#ffffff', 0.12))
        g = 1.0 + 0.08 * math.sin(st * 6) * (1 - call)
        cc.drawCircle(0, 230, 40 * g, P('#2bd67b'))
        p = skia.Path()
        p.addRRect(skia.RRect.MakeRectXY(skia.Rect(-16, 214, 16, 246), 8, 8))
        cc.drawPath(p, P('#ffffff'))
        if call > 0:
            text(cc, 'CALLING...', 0, 150, 34, 'black', '#2bd67b', clamp(call * 3))
    return scr


def roast_beef(c, x, y, s=1.0, a=1.0):
    """a roast beef sandwich in plain paper, side view; (x, y) = bottom centre."""
    if s <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawOval(skia.Rect(-110, -30, 110, 6), P('#d9a35e', a))
    for i in range(4):
        c.drawArc(skia.Rect(-120 + i * 8, -60 + i * 4, 120 - i * 8, -10 + i * 4), 180, 180, False, P('#a6503e', a, stroke=10))
    p = skia.Path()
    p.addArc(skia.Rect(-110, -110, 110, -10), 180, 180)
    p.close()
    c.drawPath(p, P('#e0a75e', a))
    for i in range(6):
        c.drawCircle(-60 + i * 24, -86 + (i % 2) * 8, 3, P('#f7e3b5', a))
    c.restore()


# ======================= numbers =======================
def bar_chart(c, x0, y0, rows, k, hi=0, a=1.0, w=900, maxv=20.0):
    for i, (nm, v) in enumerate(rows):
        y = y0 + i * 96
        kk = clamp(k * len(rows) - i)
        text(c, nm, x0 - 24, y + 42, 40, 'black', YEL if i == hi else '#ffffff', a * clamp(kk * 2), align='right')
        rrect(c, x0, y, x0 + w, y + 60, 12, P('#ffffff', 0.08 * a))
        if v is None:
            continue
        ww = w * (v / maxv) * eout(kk)
        rrect(c, x0, y, x0 + max(ww, 14), y + 60, 12, P(YEL if i == hi else '#6b7a99', a))


def counter_text(v, k, fmt='{:,}'):
    return fmt.format(int(v * eout(clamp(k))))


# ======================= title card =======================
def title_card(c, st):
    restaurant_bg(c, st, night=0.85, z=1.15)
    fill(c, '#0a0306', 0.45)
    a1 = eout(st / 0.5)
    text(c, 'YOU LIVE EVERY LEVEL OF', 960, 400 + (1 - a1) * 30, 68, 'black', '#ffffff', a1, shadow=0.4)
    line2 = "DOING BAG AT ARBY'S"
    size = fit(line2, 170, 1760)
    sc = lerp(1.25, 1.0, eout((st - 0.25) / 0.45))
    a2 = clamp((st - 0.25) / 0.25)
    c.save()
    c.translate(960, 590)
    c.scale(sc, sc)
    text(c, line2, 0, 0, size, 'anton', FRYGOLD, a2, shadow=0.5, stroke=6, stroke_col=INK)
    c.restore()
    for i in range(10):
        on = st > 0.9 + i * 0.16
        x0 = 960 - 5 * 74 + i * 74
        rrect(c, x0, 670, x0 + 62, 688, 4, P('#e0463d' if on else '#ffffff', 1.0 if on else 0.2))
    text(c, 'LEVEL 1', 960 - 5 * 74, 730, 28, 'bold', '#e9c9c0', clamp(st - 0.8), align='left')
    text(c, 'LEVEL 10', 960 + 5 * 74 - 12, 730, 28, 'bold', '#e9c9c0', clamp(st - 0.8), align='right')


# ======================= cast shortcuts =======================
def you(c, x, y, h, pose=None, flip=False, hat=True, body=UNI, alpha=1.0):
    worker(c, x, y, h, body=body, pose=pose, flip=flip, hat=hat, alpha=alpha)


def marcus(c, x, y, h, pose=None, flip=False, alpha=1.0, lead=False):
    worker(c, x, y, h, body=MARCUS, pose=pose, flip=flip, band=False, alpha=alpha)
    if lead:
        hx, hy, hr = head_pos(x, y, h)
        rrect(c, x - h * 0.06, hy + hr * 2.4, x + h * 0.1, hy + hr * 2.9, 4, P(YEL, alpha))


def tasha(c, x, y, h, pose=None, flip=False, alpha=1.0):
    person(c, x, y, h, body=TASHA, pose=pose, flip=flip, band=False, alpha=alpha, shadow=True)


def shaky(c, x, y, k=1.0, n=3):
    for i in range(n):
        c.drawLine(x - 30 + i * 20, y - 14, x - 22 + i * 20, y + 14, P('#ffffff', 0.6 * k, stroke=4))


def item_card(c, x, y, k, draw, label, sold=0.0):
    if k <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    rrect(c, -170, -200, 170, 150, 22, P('#ffffff', 0.08))
    draw(c)
    c.restore()
    price_tag(c, x, y + 110 * k, 0.8 * k, label, sold=sold)


def door_glow(c, x0, y0, x1, y1, a=1.0):
    rrect(c, x0, y0, x1, y1, 4, P('#ffe9b0', 0.85 * a))
    c.drawPath(_cone((x0 + x1) / 2, y1, (x1 - x0), y1 + 200), P('#ffe9b0', 0.15 * a))


# ======================= OPEN =======================
def scene_open(C):
    def A(c, t, st):   # 3 a.m., asleep in a booth
        z = lerp(1.0, 1.3, eio(clamp(st / 7)))
        restaurant_bg(c, st, night=0.9, z=z, fx=960, fy=620, counter=False)
        c.save()
        cam(c, 960, 620, z)
        booth(c, 960, 860, 1.25, sleeper=True, st=st, night=0.7)
        c.restore()
        zzz(c, 880, 420, st)
        k = popk(st, 0.3)
        scaled(c, 1500, 210, k, lambda: label_box(c, '3:00 AM', 0, 0, 72, '#ffffff', MAROON))
        if t > C.L(1):
            k2 = popk(t, C.L(1) + 0.2)
            arrow(c, 560, 380, 700, 520, YEL, k2)
            scaled(c, 480, 340, k2, lambda: label_box(c, 'WORK HAT', 0, 0, 48, INK, YEL))

    def B(c, t, st):   # car, shoes, apartment: gone
        vgrad(c, ['#1a0b10', '#2a1218'])
        ts = [tline(C, 2, f) for f in (0.0, 0.3, 0.62)]
        draws = [lambda cc: car(cc, 0, 40, 0.75, 0, '#b9c0cc'),
                 lambda cc: sneaker(cc, 0, 0, 0.9),
                 lambda cc: (rrect(cc, -110, -150, 110, 40, 6, P('#6a4a36')), rrect(cc, -40, -60, 40, 40, 4, P('#3a2a20')),
                             cc.drawPath(_roof(), P('#8f2a2f')))]
        names = ['CAR', 'SHOES', 'APARTMENT']
        for i in range(3):
            k = popk(t, ts[i])
            x = 420 + i * 540
            if k <= 0:
                continue
            c.save()
            c.translate(x, 470)
            c.scale(k, k)
            rrect(c, -220, -240, 220, 200, 26, P('#ffffff', 0.07))
            draws[i](c)
            text(c, names[i], 0, 170, 56, 'anton', '#ffffff')
            c.restore()
            g = clamp((t - ts[i] - 0.45) / 0.25)
            if g > 0:
                stamp(c, 'GONE', x, 450, g, 96, '#e0463d', rot=-12)
        if t > C.L(3):
            k = popk(t, C.L(3))
            fill(c, '#000000', 0.55 * k)
            dime_bag(c, 960, 480, 1.6 * k, glow=0.6 * k)
            for i in range(6):
                u = clamp((t - C.L(3) - i * 0.25) / 0.7)
                if 0 < u < 1:
                    dollar_bill(c, lerp(200 + i * 300, 960, eio(u)), lerp(900, 480, eio(u)), 0.5 * (1 - u), rot=i * 30)

    def Cc(c, t, st):  # except one thing
        fill(c, '#07090f')
        k = popk(st, 0.1)
        c.save()
        c.translate(960, 470)
        c.scale(k, k)
        rrect(c, -170, -300, 170, 300, 40, P('#1b1f2b'))
        rrect(c, -150, -280, 150, 280, 30, P('#0b0d12'))
        text(c, '?', 0, 60, 300, 'anton', YEL, 0.5 + 0.5 * math.sin(st * 4))
        c.restore()
        text(c, 'EXCEPT ONE THING', 960, 160, 76, 'anton', '#ffffff', clamp(st / 0.4))

    def D(c, t, st):   # 2 years earlier, at the fryer
        kitchen_bg(c, st, z=lerp(1.15, 1.0, eout(clamp(st / 2))))
        fryer(c, 1160, 820, 1.0, st)
        you(c, 760, 840, 440, pose=POSE_REACH, flip=False)
        k = popk(st, 0.2)
        scaled(c, 960, 160, k, lambda: label_box(c, '2 YEARS EARLIER', 0, 0, 64, INK, YEL))
        if t > C.L(6):
            k2 = popk(t, tline(C, 6, 0.55))
            dime_bag(c, 470, 330, 0.8 * k2, glow=0.4, rot=-10)
            scaled(c, 470, 520, k2, lambda: label_box(c, '"FERDA"', 0, 0, 52, '#ffffff', MAROON))

    def E(c, t, st):
        title_card(c, st)

    shots = [(0, A), (C.cut(2), B), (C.cut(4), Cc), (C.cut(5), D), (C.cut(7), E)]
    return lambda c, t: run_shots(c, t, shots)


def _roof():
    p = skia.Path()
    p.moveTo(-140, -150)
    p.lineTo(0, -240)
    p.lineTo(140, -150)
    p.close()
    return p


# ======================= LEVEL 1: THE FRYER =======================
def scene_fryer(C):
    def A(c, t, st):   # out back: the offer
        back_lot(c, st, z=lerp(1.0, 1.15, eio(clamp(st / 4))), fx=960, fy=600)
        you(c, 700, 800, 430, flip=False)
        hoodie_guy(c, 1180, 800, 440, pose=POSE_REACH, flip=True)
        dime_bag(c, 1010, 430, 0.75, glow=0.5 + 0.2 * math.sin(st * 3), rot=8)

    def B(c, t, st):   # rewind 6 hours, Marcus
        kitchen_bg(c, st)
        fryer(c, 1300, 830, 0.95, st)
        you(c, 820, 840, 430)
        if st < 1.2:
            for i in range(14):
                y = (i * 77 + st * 900) % H
                c.drawLine(0, y, W, y + 20, P('#ffffff', 0.12 * (1 - st / 1.2), stroke=3))
            text(c, '<< REWIND 6 HOURS', 960, 200, 80, 'anton', '#ffffff', 1 - clamp((st - 0.9) / 0.3))
        if t > C.L(2):
            u = eout(clamp((t - C.L(2)) / 0.9))
            marcus(c, lerp(-200, 470, u), 840, 450, pose=pose_walk(st) if u < 1 else None)
            k = popk(t, C.L(2) + 0.6)
            scaled(c, 470, 220, k, lambda: label_box(c, 'MARCUS', 0, 0, 60, '#ffffff', MARCUS))
            scaled(c, 470, 300, popk(t, tline(C, 2, 0.6)), lambda: label_box(c, '3 YEARS. NEVER LATE.', 0, 0, 38, INK, YEL))

    def Cc(c, t, st):  # curly fry timer, burned basket
        kitchen_bg(c, st, z=1.35, fx=960, fy=600)
        u = clamp((t - tline(C, 3, 0.35)) / 0.8)
        burnt = clamp((t - tline(C, 3, 0.55)) / 0.6)
        secs = max(0, 150 - int(st * 30))
        fryer(c, 960, 900, 1.35, st, basket_up=u, burnt=burnt, timer='%d:%02d' % (secs // 60, secs % 60))
        if burnt > 0:
            for i in range(8):
                ph = (st * 0.7 + i / 8) % 1.0
                c.drawCircle(900 + i * 20 + 20 * math.sin(st + i), 300 - ph * 260, 30 + ph * 40, P('#3a3a3a', 0.35 * burnt * (1 - ph)))
            xmark(c, 1500, 260, 60, a=burnt)

    def D(c, t, st):   # closing shift
        restaurant_bg(c, st, night=0.6, z=lerp(1.0, 1.1, eio(clamp(st / 3))))
        you(c, 900 + 40 * math.sin(st * 1.5), 860, 420, pose=pose_walk(st, 0.8, 0.5))
        c.drawLine(1010, 860, 1110, 600, P('#c9a46a', stroke=10))
        c.drawOval(skia.Rect(1060, 840, 1180, 880), P('#d9d4c0'))
        for k_ in range(3):
            ph = (st * 0.8 + k_ / 3) % 1
            x = 860 + k_ * 40
            c.drawArc(skia.Rect(x - 20, 380 - ph * 120, x + 20, 420 - ph * 120), 200, 140, False, P('#b7d77a', 0.7 * (1 - ph), stroke=5))
        clock_face(c, 1580, 230, 90, 11.0 + st * 0.05)
        text(c, 'CLOSING', 1580, 370, 44, 'anton', '#ffffff')

    def E(c, t, st):   # the guy, the bag, the line, the no
        back_lot(c, st, z=1.1, fx=960, fy=560)
        you(c, 640, 820, 430)
        hoodie_guy(c, 1240, 820, 440, pose=POSE_REACH, flip=True)
        dime_bag(c, 1060, 440, 0.8, glow=0.5, rot=6)
        k = popk(t, C.L(6))
        scaled(c, 1260, 190, k, lambda: speech(c, ['JUST A DIME BAG.', "YOU'LL BE FERDA."], 0, 0, 50, tail=(0, 1)))
        if t > C.L(7):
            k2 = popk(t, C.L(7))
            scaled(c, 600, 200, k2, lambda: speech(c, 'NO.', 0, 0, 70, tail=(0, 1)))
            door_glow(c, 860, 380, 940, 760, 1.0)
            marcus(c, 900, 760, 330, alpha=clamp((t - C.L(7) - 0.3) / 0.4))
            k3 = popk(t, C.L(7) + 0.9)
            scaled(c, 900, 330, k3, lambda: label_box(c, 'MARCUS', 0, 0, 40, '#ffffff', MARCUS))

    def F(c, t, st):   # Friday, no Marcus; yes
        if t < C.L(9) - 0.1:
            vgrad(c, ['#1a0b10', '#2a1218'])
            calendar_page(c, 640, 480, 1.1 * popk(st, 0.1), 'FRIDAY', 'DOUBLE')
            k = popk(st, 0.5)
            c.save()
            c.translate(1300, 480)
            c.scale(k, k)
            rrect(c, -260, -220, 260, 220, 26, P('#ffffff', 0.08))
            person_icon(c, 0, -40, 6, MARCUS, 0.35)
            text(c, 'MARCUS: OFF', 0, 170, 56, 'anton', '#ffffff')
            c.restore()
            strike(c, 1100, 440, 1500, clamp((st - 1.0) / 0.4))
        else:
            s2 = t - C.L(9)
            back_lot(c, st, z=lerp(1.1, 1.3, eio(clamp(s2 / 2.5))), fx=980, fy=520, door_light=0.6)
            you(c, 760, 820, 430, pose=POSE_REACH)
            hoodie_guy(c, 1220, 820, 440, pose=POSE_REACH, flip=True)
            dime_bag(c, lerp(1060, 960, eio(clamp(s2 / 0.8))), 440, 0.8, glow=0.6, rot=4)
            k = popk(s2, 0.3)
            scaled(c, 620, 200, k, lambda: speech(c, 'OK.', 0, 0, 70, tail=(0, 1), bg=YEL))

    shots = [(0, A), (C.cut(1), B), (C.cut(3), Cc), (C.cut(4), D), (C.cut(5), E), (C.cut(8), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 2: THE FIRST NIGHT =======================
def scene_ferda(C):
    def A(c, t, st):   # racing
        lot_bg(c, st, z=lerp(1.0, 1.12, eio(clamp(st / 3))))
        sx, sy = shake(st, 6)
        you(c, 960 + sx, 820 + sy, 440, pose=pose_run(st, 3.0), hat=False)
        bpm = int(lerp(80, 150, clamp(st / 2.5)))
        heart(c, 1520, 260, 0.9, beat_k(st, bpm))
        text(c, '%d BPM' % bpm, 1520, 400, 52, 'anton', '#ff6b6b')
        if t > C.L(1):
            k = popk(t, tline(C, 1, 0.5))
            scaled(c, 520, 220, k, lambda: speech(c, ['AND ANOTHER THING AND', 'ANOTHER THING AND'], 0, 0, 40, tail=(1, 1)))

    def B(c, t, st):   # group chat, nobody answers
        vgrad(c, ['#0b0f1e', '#1a1030'])
        msgs = [('ok so hear me out', True), ('i figured out my whole life tonight', True),
                ('like EVERYTHING. step 1 is', True), ('step 2 is', True), ('guys??', True)]
        t0s = [0.2, 0.7, 1.2, 1.7, 3.2]
        phone(c, 960, 470, 1.25, rot=-3, screen=chat_screen(msgs, 'THE BOYS', st, t0s, 24, col=BLUE), glow=0.6)
        if st > 2.4:
            text(c, 'READ 2:14 AM', 1440, 700, 40, 'black', '#9aa6bd', clamp((st - 2.4) / 0.3))
            text(c, 'NO REPLIES', 1440, 760, 56, 'anton', '#ff6b6b', clamp((st - 2.8) / 0.3))

    def Cc(c, t, st):  # smartest guy in the (empty) lot
        z = 1.35 if t < C.L(4) else lerp(1.35, 0.85, eio(clamp((t - C.L(4)) / 1.2)))
        lot_bg(c, st, z=z, fx=960, fy=640)
        c.save()
        cam(c, 960, 640, z)
        you(c, 960, 820, 420, pose=dict(larm=-150, larm2=-160, rarm=150, rarm2=160), hat=False)
        c.restore()
        k = popk(st, 0.2)
        scaled(c, 960, 140, k, lambda: label_box(c, 'SMARTEST GUY IN THE LOT', 0, 0, 56, INK, YEL))
        if t > C.L(4):
            k2 = popk(t, C.L(4) + 0.8)
            scaled(c, 1460, 300, k2, lambda: label_box(c, 'NOBODY HERE', 0, 0, 56, '#ffffff', MAROON))

    def D(c, t, st):   # it fades fast: 15 to 30 minutes
        vgrad(c, ['#0b0f1e', '#151b30'])
        drop = clamp((st - 0.3) / 1.6)
        bar_meter(c, 360, 300, 1200, 70, 1 - eio(drop) * 0.9, 'THE FEELING', col=lerp_col(drop))
        if t > C.L(6) - 0.2:
            k = popk(t, C.L(6))
            clock_face(c, 620, 620, 150 * k, 12 + clamp((t - C.L(6)) / 2.5) * 0.5, a=k)
            c.drawArc(skia.Rect(470, 470, 770, 770), -90, 360 * 0.5 * clamp((t - C.L(6)) / 2.5), True, P('#ff6b6b', 0.45 * k))
            big_num(c, '15-30 MIN', 1240, 680, 150, a=k)

    def E(c, t, st):   # crash: awake till sunrise; then Saturday ghost; then want it back
        if t < C.L(8) - 0.1:
            bedroom_night(c, st, z=1.05)
            lying(c, 760, 700, 380, body='#5d6574', curl=0.0)
            for i in range(2):
                c.drawCircle(612 + i * 26, 640, 7, P('#ffffff'))
            dawn = clamp(st / 4)
            rrect(c, 1380, 160, 1720, 420, 6, P(lerp_col2('#1e2a48', '#ffb36b', dawn)))
            clock_face(c, 1100, 270, 80, 2 + dawn * 4)
            text(c, 'WIRED. EMPTY. AWAKE.', 960, 140, 60, 'anton', '#ffffff', clamp(st / 0.5))
        else:
            s2 = t - C.L(8)
            restaurant_bg(c, st, night=0.0, z=1.05)
            marcus(c, 1350, 860, 420, flip=True)
            you(c, 820, 860, 420, alpha=0.45 + 0.1 * math.sin(st * 3))
            scaled(c, 820, 230, popk(s2, 0.3), lambda: label_box(c, 'SATURDAY SHIFT', 0, 0, 48, INK, YEL))
            if t > C.L(9):
                k = popk(t, C.L(9) + 0.2)
                c.save()
                c.translate(560, 560)
                c.scale(k, k)
                c.drawCircle(0, 0, 120, P('#ffffff', 0.9))
                c.drawCircle(140, -40, 24, P('#ffffff', 0.9))
                c.drawCircle(190, -62, 14, P('#ffffff', 0.9))
                dime_bag(c, 0, 0, 0.8)
                c.restore()

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Cc), (C.cut(5), D), (C.cut(7), E)]
    return lambda c, t: run_shots(c, t, shots)


def lerp_col(k):
    return lerp_col2('#5fd38a', '#e0463d', k)


def lerp_col2(a_, b_, k):
    return mix(a_, b_, clamp(k))


# ======================= LEVEL 3: EVERY WEEKEND =======================
def scene_weekends(C):
    def Pl(c, t, st):  # the plug pulls up at close
        drive_thru(c, st, z=lerp(1.0, 1.1, eio(clamp(st / 4))), fx=900, fy=700)
        u = eout(clamp((st - 0.3) / 1.8))
        car(c, lerp(-500, 520, u), 860, 1.1, st if u < 1 else 0, '#1b1f2b')
        if u > 0.6:
            for k_ in range(2):
                c.drawCircle(lerp(-500, 520, u) + 300, 800, 70, P(shader=rad(lerp(-500, 520, u) + 300, 800, 120, [('#fff3c4', 0.5), ('#fff3c4', 0)])))
        k = popk(st, 1.4)
        scaled(c, 520, 320, k, lambda: label_box(c, 'THE PLUG', 0, 0, 64, '#ffffff', MAROON))
        k2 = popk(st, 2.2)
        scaled(c, 1500, 200, k2, lambda: label_box(c, 'EVERY FRIDAY. CLOSE.', 0, 0, 48, INK, YEL))

    def A(c, t, st):   # fri / sat / sun
        vgrad(c, ['#1a0b10', '#2a1218'])
        days = ['FRI', 'SAT', 'SUN']
        for i, d in enumerate(days):
            k = popk(st, 0.2 + i * 0.35)
            calendar_page(c, 480 + i * 480, 470, 0.95 * k, d, 'CLOSE' if i < 2 else 'LATE', rot=(i - 1) * 3)
            g = clamp((st - 0.6 - i * 0.35) / 0.3)
            if g > 0:
                dime_bag(c, 600 + i * 480, 640, 0.45 * back(g), rot=12)
        if t > C.L(2) + C.ld[2] * 0.4:
            ring = math.sin(st * 40) * 6
            c.save()
            c.translate(1440 + ring, 260)
            clock_face(c, 0, 0, 70, 11.5)
            c.restore()

    def B(c, t, st):   # food service excuse + guess
        restaurant_bg(c, st, night=0.1, z=1.05)
        you(c, 700, 860, 430)
        k = popk(st, 0.3)
        scaled(c, 700, 200, k, lambda: speech(c, ['EVERYBODY IN FOOD', 'SERVICE DOES IT.'], 0, 0, 52, tail=(0, 1)))
        if t > C.L(4):
            k2 = popk(t, C.L(4) + 0.2)
            scaled(c, 1380, 340, k2, lambda: label_box(c, 'GUESS THE INDUSTRY', 0, 0, 56, INK, YEL))
            icons = ['OFFICES', 'BUILDING', 'RESTAURANTS', 'HOSPITALS']
            for i, nm in enumerate(icons):
                kk = popk(t, C.L(4) + 0.5 + i * 0.2)
                scaled(c, 1100 + (i % 2) * 560, 520 + (i // 2) * 120, kk,
                       lambda nm=nm: pill(c, nm + '?', 0, 0, 38))

    def Cc(c, t, st):  # restaurants and hotels: about 1 in 5
        vgrad(c, ['#0b1020', '#1a1030'])
        k = popk(st, 0.1)
        scaled(c, 960, 170, k, lambda: label_box(c, 'RESTAURANTS + HOTELS', 0, 0, 72, INK, YEL))
        doodle_icons(c, 560, 420, 5, 1 if t > C.L(6) else 0, cols=5, sp=200, s=7, k=clamp(st / 0.8))
        if t > C.L(7) - 0.1:
            slam(c, '19%', 1500, 620, t - C.L(7) + 0.1, 220, YEL)
        if t > C.L(6):
            text(c, 'USED AN ILLEGAL DRUG IN THE PAST MONTH', 960, 820, 42, 'black', '#ffffff', clamp((t - C.L(6)) / 0.4))

    def D(c, t, st):   # 4 out of 5 didn't; Marcus is one
        vgrad(c, ['#0b1020', '#0f2a28'])
        doodle_icons(c, 560, 420, 5, 4, cols=5, sp=200, s=7, col_on=TEAL, col_off='#5a2a30')
        text(c, "4 OUT OF 5 DIDN'T", 960, 200, 100, 'anton', TEAL, clamp(st / 0.4))
        k = popk(st, 0.9)
        c.drawCircle(560, 380, 110 * k, P(YEL, 0.9 * k, stroke=8))
        scaled(c, 560, 640, k, lambda: label_box(c, 'MARCUS', 0, 0, 48, '#ffffff', MARCUS))

    def E(c, t, st):   # Marcus asks about your eyes
        restaurant_bg(c, st, night=0.2, z=lerp(1.1, 1.2, eio(clamp(st / 4))), fx=960, fy=640)
        marcus(c, 1260, 860, 440, flip=True)
        you(c, 720, 860, 440)
        k = popk(st, 0.3)
        scaled(c, 1260, 190, k, lambda: speech(c, ['WHY DO YOUR EYES', 'LOOK LIKE THAT?'], 0, 0, 46, tail=(0, 1)))
        k2 = popk(st, 2.0)
        scaled(c, 640, 250, k2, lambda: speech(c, "I'M TIRED.", 0, 0, 52, tail=(0, 1)))

    def F(c, t, st):   # bank app on Wednesday
        vgrad(c, ['#1a0b10', '#2a1218'])
        phone(c, 960, 470, 1.25, rot=3, screen=bank_screen('$3.17'), glow=0.4)
        k = popk(st, 1.2)
        scaled(c, 1480, 300, k, lambda: label_box(c, '2 DAYS TO PAYDAY', 0, 0, 48, '#ffffff', MAROON))

    shots = [(0, A), (C.cut(1), Pl), (C.cut(2), A), (C.cut(3), B), (C.cut(5), Cc), (C.cut(8), D), (C.cut(9), E), (C.cut(10), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 4: THE PAYCHECK =======================
def scene_paycheck(C):
    def A(c, t, st):   # the paycheck goes into the bag
        vgrad(c, ['#1a0b10', '#2a1218'])
        u = clamp((st - 0.6) / 1.2)
        c.save()
        c.translate(lerp(620, 1250, eio(u)), lerp(470, 520, eio(u)))
        c.scale(lerp(1.0, 0.2, eio(u)), lerp(1.0, 0.2, eio(u)))
        rrect(c, -300, -150, 300, 150, 12, P('#f4f6ea'))
        text(c, 'PAYCHECK', -270, -90, 50, 'anton', '#14254f', align='left')
        text(c, '$486.20', 270, 70, 80, 'anton', '#2a8a4a', align='right')
        c.restore()
        dime_bag(c, 1300, 520, 1.2, glow=0.4 + 0.4 * u)

    def B(c, t, st):   # Friday lands, Sunday gone; bills
        vgrad(c, ['#1a0b10', '#2a1218'])
        if t < C.L(2) - 0.1:
            calendar_page(c, 560, 470, 0.95 * popk(st, 0.1), 'FRIDAY', '$486')
            k = popk(st, 1.1)
            calendar_page(c, 1360, 470, 0.95 * k, 'SUNDAY', '$0', col='#5d6574')
            arrow(c, 820, 470, 1100, 470, YEL, k)
        else:
            rows = [('RENT', 'DUE'), ('PHONE BILL', 'LATE'), ('GAS', 'EMPTY')]
            for i, (nm, st_) in enumerate(rows):
                kk = popk(t, tline(C, 2, i * 0.3))
                if kk <= 0:
                    continue
                y = 300 + i * 180
                rrect(c, 460, y - 70, 1460, y + 70, 20, P('#ffffff', 0.08 * kk))
                text(c, nm, 520, y + 22, 72, 'anton', '#ffffff', kk, align='left')
                text(c, st_, 1400, y + 22, 72, 'anton', '#ff6b6b', kk, align='right')

    def Cc(c, t, st):  # $40 from Marcus
        restaurant_bg(c, st, night=0.3, z=1.1, fx=960, fy=640)
        marcus(c, 1240, 860, 440, flip=True, pose=POSE_REACH)
        you(c, 700, 860, 440, pose=POSE_REACH)
        u = clamp((st - 0.6) / 0.8)
        dollar_bill(c, lerp(1080, 880, eio(u)), 430, 0.7, rot=-8)
        k = popk(st, 0.4)
        scaled(c, 960, 170, k, lambda: label_box(c, '$40 FROM MARCUS', 0, 0, 64, INK, YEL))
        if st > 2.4:
            scaled(c, 1260, 300, popk(st, 2.4), lambda: speech(c, '...', 0, 0, 60, tail=(0, 1)))

    def D(c, t, st):   # the sneakers
        vgrad(c, ['#0b1020', '#1b1430'])
        k = popk(st, 0.1)
        if t < C.L(5) - 0.1:
            sneaker(c, 960, 520, 1.9 * k)
            scaled(c, 960, 200, popk(st, 0.5), lambda: label_box(c, 'YOUR FAVORITE SNEAKERS', 0, 0, 56, INK, YEL))
        elif t < C.L(6) - 0.1:
            s2 = t - C.L(5)
            for i in range(9):
                person_icon(c, 260 + i * 150, 560, 5.5, '#6b7a99' if i != 6 else YEL, popk(s2, i * 0.06))
            clock_face(c, 1560, 250, 90, 8 + clamp(s2 / 2) * 4)
            text(c, '4 HOURS IN LINE', 760, 240, 80, 'anton', '#ffffff', clamp(s2 / 0.4))
        else:
            s2 = t - C.L(6)
            sneaker(c, 760, 520, 1.5)
            price_tag(c, 1320, 420, 1.3, '1/3 PRICE', sold=clamp((s2 - 0.8) / 0.3))
            kid = popk(s2, 1.4)
            person(c, 1560, 850, 330 * kid, kid=True, body='#4f6a8a', shadow=True)

    def E(c, t, st):   # same amount stops feeling the same
        vgrad(c, ['#0b1020', '#151b30'])
        n = 1 if t < C.L(8) else 3
        for i in range(n):
            dime_bag(c, 960 - (n - 1) * 130 + i * 260, 420, 1.1 * popk(st if i == 0 else t - C.L(8), 0.1 + i * 0.15))
        bar_meter(c, 460, 700, 1000, 60, lerp(0.9, 0.35, eio(clamp((st - 0.6) / 2))) if t < C.L(8) else 0.5, '', col=YEL)
        text(c, 'SAME AMOUNT' if t < C.L(8) else 'MORE, JUST FOR NORMAL', 960, 660, 50, 'black', '#ffffff')
        text(c, 'NORMAL', 960, 830, 40, 'black', '#9aa6bd')

    def S(c, t, st):   # you lose the bag and tear the store apart
        kitchen_bg(c, st, z=1.05)
        fryer(c, 1500, 830, 0.7, st, timer_on=False)
        rrect(c, 120, 300, 420, 800, 10, P(shader=lin(120, 0, 420, 0, STEEL)))
        text(c, 'WALK-IN', 270, 360, 40, 'black', '#3a4152')
        rrect(c, 980, 640, 1160, 830, 12, P('#3a4152'))
        c.drawRect(skia.Rect(970, 620, 1170, 650), P('#2a2d36'))
        x = [520, 800, 1300, 900][min(3, int(st / 1.2))]
        you(c, x, 850, 400, pose=dict(larm=40, larm2=90, rarm=-40, rarm2=-90, lleg=20, lleg2=60, rleg=-10, rleg2=40), hat=False)
        for i, (lab, lx, ly) in enumerate([('WALK-IN?', 270, 230), ('FRYER?', 1500, 330), ('TRASH?', 1070, 560)]):
            k = popk(st, 0.4 + i * 0.9)
            scaled(c, lx, ly, k, lambda lab=lab: label_box(c, lab, 0, 0, 44, INK, YEL))
            if st > 1.0 + i * 0.9:
                xmark(c, lx + 130, ly - 30, 26, a=clamp((st - 1.0 - i * 0.9) / 0.2))
        sx, sy = shake(st, 3)
        text(c, 'WHERE IS IT', 960 + sx, 160 + sy, 90, 'anton', '#ff6b6b', clamp(st / 0.3))

    def F(c, t, st):   # manager's office
        restaurant_bg(c, st, night=0.0, z=lerp(1.0, 1.25, eio(clamp(st / 3))), fx=1500, fy=500)
        rrect(c, 1440, 240, 1740, 560, 6, P('#5a4a3a'))
        text(c, 'MANAGER', 1590, 300, 40, 'black', '#ffffff')
        rrect(c, 1450, 250, 1730, 560, 6, P('#ffe9b0', 0.1))
        k = popk(st, 0.6)
        scaled(c, 1100, 220, k, lambda: speech(c, 'GOT A MINUTE?', 0, 0, 56, tail=(1, 1)))

    shots = [(0, A), (C.cut(1), B), (C.cut(3), Cc), (C.cut(4), D), (C.cut(7), E), (C.cut(9), S), (C.cut(10), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 5: THE WRITE-UP =======================
def scene_writeup(C):
    def A(c, t, st):   # Tasha slides a paper
        office_bg(c, st, z=lerp(1.0, 1.1, eio(clamp(st / 4))))
        seated(c, 520, 600, 460, body=TASHA)
        seated(c, 1260, 600, 460, body=UNI, flip=True)
        cap(c, 1260, 600 + 460 * 0.42, 460, flip=True)
        desk_front(c, 890, 600, w=1300)
        u = clamp((t - C.L(1) - 0.3) / 0.9)
        c.save()
        c.translate(lerp(640, 1010, eio(u)), 590)
        c.scale(1, 0.25)
        rrect(c, -150, -200, 150, 200, 6, P('#fbfaf5'))
        c.restore()
        k = popk(t, C.L(1))
        scaled(c, 520, 170, k, lambda: label_box(c, 'TASHA, MANAGER', 0, 0, 50, '#ffffff', TASHA))

    def B(c, t, st):   # the write-up
        office_bg(c, st, z=1.3)
        fill(c, '#000000', 0.4)
        k = popk(st, 0.1)
        paper(c, 820, 470, 0.95 * k, rot=-2, lines=['LATE: 4 TIMES', 'NO-SHOW: 2', 'DRAWER: -$20'],
              checks=clamp((st - 0.4) / 2.2))
        if t > C.L(3):
            k2 = popk(t, C.L(3) + 0.2)
            scaled(c, 1430, 360, k2, lambda: label_box(c, "DON'T REMEMBER", 0, 0, 56, INK, YEL))
            text(c, '?', 1430, 640, 220 * k2, 'anton', '#ffffff', k2)

    def Cc(c, t, st):  # heart won't slow
        bedroom_night(c, st, z=1.0)
        lying(c, 760, 700, 380, body='#5d6574')
        for i in range(2):
            c.drawCircle(612 + i * 26, 640, 7, P('#ffffff'))
        heart(c, 1300, 330, 1.0, beat_k(st, 140))
        ecg(c, 1050, 520, 1700, 640, st, 140)
        if t > C.L(5):
            n = int((t - C.L(5)) * 140 / 60) + 1
            text(c, str(n), 1300, 760, 90, 'anton', '#ff6b6b')

    def D(c, t, st):   # heart attacks and strokes
        vgrad(c, ['#1a0b10', '#2a1218'])
        k1 = popk(st, 0.2)
        heart(c, 620, 420, 1.6 * k1, beat_k(st, 150))
        scaled(c, 620, 700, k1, lambda: label_box(c, 'HEART ATTACK', 0, 0, 60, '#ffffff', '#e0463d'))
        k2 = popk(st, 0.9)
        c.save()
        c.translate(1300, 420)
        c.scale(k2, k2)
        c.drawOval(skia.Rect(-180, -130, 180, 130), P('#e9a3b5'))
        for i in range(6):
            c.drawArc(skia.Rect(-150 + i * 40, -100, -60 + i * 40, 40), 180, 180, False, P('#c9798d', stroke=8))
        c.drawLine(-20, -60, 40, 40, P(YEL, stroke=14))
        c.drawLine(40, 40, 0, 50, P(YEL, stroke=14))
        c.restore()
        scaled(c, 1300, 700, k2, lambda: label_box(c, 'STROKE', 0, 0, 60, '#ffffff', '#e0463d'))
        text(c, 'EVEN IN YOUNG PEOPLE', 960, 160, 64, 'anton', '#ffffff', clamp((st - 1.5) / 0.4))

    def E(c, t, st):   # googling chest pain at 4 a.m.
        bedroom_night(c, st, phone_glow=1.0)
        phone(c, 960, 470, 1.25, rot=-4, screen=search_screen('chest pain at 21 is it normal', st), glow=0.8)

    def F(c, t, st):   # rehook level 7 / level 10; then "last bag"
        if t < C.L(9) - 0.1:
            vgrad(c, ['#0b1020', '#1a1030'])
            for i, (lv, nm, col) in enumerate([(7, 'KEYS GONE', '#e0463d'), (10, '???', YEL)]):
                k = popk(st, 0.2 + i * 0.9 * (C.ld[8] / 3))
                c.save()
                c.translate(620 + i * 680, 470)
                c.scale(k, k)
                rrect(c, -260, -220, 260, 220, 26, P('#1d1540'))
                text(c, 'LEVEL %d' % lv, 0, -60, 90, 'anton', col)
                text(c, nm, 0, 90, 80, 'anton', '#ffffff')
                c.restore()
        else:
            s2 = t - C.L(9)
            bedroom_night(c, st)
            fill(c, '#ffb36b', 0.12)
            dime_bag(c, 960, 460, 1.5, glow=0.4)
            k = popk(s2, 0.3)
            scaled(c, 960, 160, k, lambda: label_box(c, 'THE LAST ONE. (SURE.)', 0, 0, 60, INK, YEL))

    shots = [(0, A), (C.cut(2), B), (C.cut(4), Cc), (C.cut(6), D), (C.cut(7), E), (C.cut(8), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 6: THE CAR =======================
def scene_car(C):
    def A(c, t, st):   # the car, and it wasn't the last bag
        lot_bg(c, st, z=1.0, dawn=0.3)
        car(c, 960, 800, 1.6, 0, '#b9c0cc')
        k = popk(st, 0.3)
        scaled(c, 960, 200, k, lambda: label_box(c, 'FOR SALE', 0, 0, 80, '#ffffff', '#e0463d'))
        if t > C.L(1):
            k2 = popk(t, C.L(1))
            scaled(c, 1480, 380, k2, lambda: label_box(c, 'NOT THE LAST BAG', 0, 0, 48, INK, YEL))

    def B(c, t, st):   # console, TV, speaker
        vgrad(c, ['#1a0b10', '#2a1218'])
        draws = [lambda cc: console(cc, -60, 40, 0.9),
                 lambda cc: tv(cc, 0, 0, 280, 170, st),
                 lambda cc: speaker_box(cc, 0, 60, 0.9)]
        labels = ['CONSOLE', 'TV', "MOM'S SPEAKER"]
        for i in range(3):
            t0 = tline(C, 2, i * 0.3)
            item_card(c, 420 + i * 540, 430, popk(t, t0), draws[i], labels[i], sold=clamp((t - t0 - 0.6) / 0.3))

    def Cc(c, t, st):  # the hatchback, the dent, cash on the hood
        lot_bg(c, st, z=1.15, fx=960, fy=700, dawn=0.4)
        c.save()
        cam(c, 960, 700, 1.15)
        car(c, 900, 800, 1.5, 0, '#b9c0cc')
        c.drawArc(skia.Rect(1080, 640, 1150, 700), 200, 140, False, P('#6a7180', stroke=6))
        c.restore()
        k = popk(st, 0.5)
        scaled(c, 1350, 380, k, lambda: label_box(c, 'THE DENT: "DENNIS"', 0, 0, 44, INK, YEL))
        if t > C.L(4):
            s2 = t - C.L(4)
            person(c, 1560, 860, 420, body='#4a5163', pose=POSE_REACH, flip=True, shadow=True)
            for i in range(int(clamp(s2 / 2) * 8)):
                dollar_bill(c, 760 + i * 28, 600 - i * 4, 0.45, rot=-6 + i * 3)
            scaled(c, 960, 170, popk(s2, 1.4), lambda: label_box(c, 'HALF WHAT IT\'S WORTH', 0, 0, 56, '#ffffff', MAROON))
        if t > C.L(5):
            checkmark(c, 520, 300, 60, a=clamp((t - C.L(5)) / 0.3))
            text(c, 'YES', 520, 420, 60, 'anton', GREEN, clamp((t - C.L(5)) / 0.3))

    def D(c, t, st):   # two buses in the rain
        bx = lerp(2400, 760, eout(clamp((st - 1.2) / 1.6)))
        bus_stop(c, st, rain=1.0, bus_x=bx)
        you(c, 1460, 760, 380, hat=True)
        k = popk(st, 0.3)
        scaled(c, 520, 200, k, lambda: label_box(c, '2 BUSES. 1 HOUR.', 0, 0, 64, INK, YEL))

    def E(c, t, st):   # cash lasts 9 days
        vgrad(c, ['#0b1020', '#151b30'])
        day = min(9, int(st / 0.32) + 1)
        for i in range(9):
            on = i < day
            x = 300 + i * 165
            rrect(c, x, 360, x + 140, 520, 14, P('#ffffff' if on else '#2a3048', 0.9 if on else 0.6))
            text(c, str(i + 1), x + 70, 470, 70, 'anton', '#14254f' if on else '#5d6574')
        cash_stack(c, 960, 760, 1.0, n=max(0, 9 - day))
        text(c, 'DAY %d' % day, 960, 250, 110, 'anton', YEL if day < 9 else '#ff6b6b')

    def F(c, t, st):   # roommate, then the note
        if t < C.L(9) - 0.1:
            vgrad(c, ['#2a2d3a', '#1a1c26'])
            c.drawRect(skia.Rect(0, 820, W, H), P('#3a2e28'))
            fridge(c, 1260, 820, 1.0, open_k=0.0, st=st)
            person(c, 760, 840, 440, body='#4f6a8a', back=True, shadow=True)
            k = popk(st, 0.4)
            scaled(c, 760, 200, k, lambda: speech(c, '...', 0, 0, 60, tail=(0, 1)))
            k2 = popk(t, tline(C, 8, 0.45))
            for i in range(5):
                roast_beef(c, 1500, 760 - i * 70, 0.9 * popk(t, tline(C, 8, 0.45) + i * 0.15))
            scaled(c, 1260, 200, k2, lambda: label_box(c, 'BREAKFAST. LUNCH. DINNER.', 0, 0, 48, INK, YEL))
        else:
            door_front(c, st, z=lerp(1.0, 1.15, eio(clamp((t - C.L(9)) / 3))), note=clamp((t - C.L(9) - 0.8) / 0.4))

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Cc), (C.cut(6), D), (C.cut(7), E), (C.cut(8), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 7: THE COUCH =======================
def scene_couch(C):
    def A(c, t, st):   # the note
        door_front(c, st, z=lerp(1.15, 1.35, eio(clamp(st / 5))), fy=380, note=1.0)

    def B(c, t, st):   # one backpack
        lot_bg(c, st, z=1.0, rain=0.8)
        x = lerp(300, 1300, clamp(st / 5))
        you(c, x, 820, 420, pose=pose_walk(st), hat=True)
        rrect(c, x - 90, 820 - 330, x - 20, 820 - 180, 18, P('#3a4152'))
        k = popk(st, 0.4)
        scaled(c, 960, 180, k, lambda: label_box(c, 'EVERYTHING ELSE: SOLD', 0, 0, 60, '#ffffff', '#e0463d'))

    def Cc(c, t, st):  # break room floor, cooler hum
        break_room(c, st, z=lerp(1.0, 1.15, eio(clamp(st / 5))), fx=960, fy=700)
        lying(c, 720, 800, 360, body=UNI, curl=0.5, breathe=math.sin(st * 2))
        zzz(c, 620, 600, st, a=0.8)
        if t > C.L(4):
            a = clamp((t - C.L(4)) / 0.5)
            for k_ in range(3):
                r = 60 + ((st * 0.9 + k_ / 3) % 1.0) * 200
                c.drawArc(skia.Rect(1440 - r, 450 - r, 1440 + r, 450 + r), 150, 60, False, P('#bfe8ff', 0.5 * a * (1 - (r - 60) / 200), stroke=6))
            text(c, 'HMMMMMM', 1440, 160, 60, 'anton', '#bfe8ff', a)

    def D(c, t, st):   # 5 a.m., Marcus finds you; the offer
        break_room(c, st, z=1.05, dark=lerp(1.0, 0.3, clamp(st / 0.6)))
        lying(c, 720, 800, 360, body=UNI, curl=0.5)
        marcus(c, 1180, 840, 450, flip=True)
        clock_face(c, 1580, 200, 70, 5.0)
        if t > C.L(6):
            k = popk(t, C.L(6) + 0.3)
            scaled(c, 1160, 170, k, lambda: speech(c, ['MY COUCH IS YOURS.', 'IF YOU STOP.'], 0, 0, 52, tail=(0, 1), bg=YEL))

    def E(c, t, st):   # the deal
        vgrad(c, ['#0f2a28', '#0b1020'])
        rows = ['A COUCH', 'A SHOWER', 'ONE RULE: STOP']
        for i, r in enumerate(rows):
            kk = popk(st, 0.2 + i * 0.5)
            if kk <= 0:
                continue
            y = 280 + i * 150
            checkmark(c, 520, y, 40, a=kk)
            text(c, r, 600, y + 26, 84, 'anton', '#ffffff', kk, align='left')
        if t > tline(C, 7, 0.6):
            k = popk(t, tline(C, 7, 0.6))
            scaled(c, 960, 790, k, lambda: label_box(c, 'WOULD YOU TAKE IT?', 0, 0, 64, INK, YEL))

    def F(c, t, st):   # you want to; then the text
        if t < C.L(9) - 0.1:
            break_room(c, st, dark=0.3, z=1.2, fx=900, fy=600)
            you(c, 820, 840, 440, hat=False)
            marcus(c, 1180, 840, 450, flip=True)
            heart(c, 820, 300, 0.6, beat_k(st, 80), col='#ff9a9a')
        else:
            s2 = t - C.L(9)
            vgrad(c, ['#0b0f1e', '#1a1030'])
            phone(c, 960, 470, 1.25, rot=2, screen=chat_screen([('u up?', True)], 'OUT BACK', s2, [0.8], 30, col=HOOD), glow=0.6)
            k = popk(s2, 0.2)
            scaled(c, 1480, 300, k, lambda: label_box(c, '"I\'LL THINK ABOUT IT"', 0, 0, 40, '#ffffff', MARCUS))

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Cc), (C.cut(5), D), (C.cut(7), E), (C.cut(8), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 8: FIRED =======================
def scene_fired(C):
    def A(c, t, st):   # Tasha finds you; finds the bag
        break_room(c, st, dark=0.2, z=1.05)
        lying(c, 720, 800, 360, body=UNI, curl=0.5)
        tasha(c, 1180, 840, 450, flip=True)
        if t > tline(C, 1, 0.5):
            k = popk(t, tline(C, 1, 0.5))
            dime_bag(c, 960, 770, 0.55 * k, glow=0.6)
            arrow(c, 1090, 560, 990, 700, YEL, k)
        g = clamp((st - 1.2) / 0.3)
        if g > 0:
            stamp(c, 'FIRED', 960, 230, g, 150, '#e0463d', rot=-8)

    def B(c, t, st):   # name tag; shaking hands
        office_bg(c, st, z=1.3, fx=960, fy=560)
        fill(c, '#000000', 0.3)
        u = clamp((st - 0.5) / 0.9)
        c.save()
        c.translate(lerp(820, 1260, eio(u)), lerp(470, 380, eio(u)))
        c.rotate(-6)
        rrect(c, -200, -70, 200, 70, 14, P('#f4f4f4'))
        rrect(c, -200, -70, 200, -30, 14, P('#c43c3c'))
        text(c, 'TEAM MEMBER', 0, 30, 46, 'anton', '#14254f')
        c.restore()
        shaky(c, 640, 680, 1.0)
        shaky(c, 760, 700, 1.0)
        text(c, 'HANDS SHAKING', 700, 800, 44, 'black', '#ffffff', clamp((st - 1.0) / 0.3))

    def Cc(c, t, st):  # sell the last of it; grandpa's watch
        vgrad(c, ['#1a0b10', '#2a1218'])
        if t < C.L(4) - 0.1:
            draws = [lambda cc: (rrect(cc, -110, -170, 110, 60, 30, P('#2f3a52')), cc.drawLine(0, -170, 0, 60, P('#1b2233', stroke=6))),
                     lambda cc: (cc.drawArc(skia.Rect(-100, -160, 100, 40), 180, 180, False, P('#2a2d36', stroke=18)),
                                 rrect(cc, -120, -70, -70, 30, 14, P('#2a2d36')), rrect(cc, 70, -70, 120, 30, 14, P('#2a2d36')))]
            scaled(c, 960, 170, popk(st, 0.1), lambda: label_box(c, 'THE LAST OF IT', 0, 0, 64, '#ffffff', MAROON))
            for i, nm in enumerate(['JACKET', 'HEADPHONES']):
                t0 = tline(C, 3, 0.15 + i * 0.3)
                item_card(c, 640 + i * 640, 430, popk(t, t0), draws[i], nm, sold=clamp((t - t0 - 0.6) / 0.3))
        else:
            s2 = t - C.L(4)
            wristwatch(c, 960, 430, 1.6 * popk(s2, 0.1), rot=-0.2)
            scaled(c, 960, 160, popk(s2, 0.4), lambda: label_box(c, "GRANDPA'S WATCH", 0, 0, 64, INK, YEL))
            g = clamp((s2 - 1.2) / 0.3)
            if g > 0:
                stamp(c, 'SOLD', 1300, 560, g, 110, '#e0463d', rot=-12)

    def D(c, t, st):   # he stops answering; he didn't wake up
        if t < C.L(6) - 0.1:
            vgrad(c, ['#0b0f1e', '#151b30'])
            msgs = [('you there?', True), ('bro', True), ('???', True)]
            phone(c, 960, 470, 1.25, screen=chat_screen(msgs, 'OUT BACK', st, [0.3, 1.0, 1.8], 30, col=HOOD), glow=0.5)
            text(c, 'NO ANSWER', 1460, 700, 60, 'anton', '#9aa6bd', clamp((st - 2.2) / 0.4))
            text(c, '2 DAYS LATER', 460, 700, 56, 'anton', '#ffffff', clamp((st - 3.2) / 0.4))
        else:
            fill(c, '#000000')
            s2 = t - C.L(6)
            text(c, "HE DIDN'T WAKE UP.", 960, 500, 110, 'anton', '#ffffff', clamp(s2 / 0.8))

    def E(c, t, st):   # often not just what people think: opioids like fentanyl
        vgrad(c, ['#0b1020', '#1a1030'])
        if t < C.L(8) - 0.1:
            dime_bag(c, 760, 470, 1.6 * popk(st, 0.1))
            k = popk(st, 1.0)
            c.drawCircle(820, 560, 90 * k, P('#e0463d', 0.9 * k, stroke=8))
            scaled(c, 1340, 360, k, lambda: label_box(c, 'NOT JUST WHAT', 0, 0, 56, '#ffffff', MAROON))
            scaled(c, 1340, 450, popk(st, 1.4), lambda: label_box(c, 'PEOPLE THINK', 0, 0, 56, '#ffffff', MAROON))
            scaled(c, 1340, 600, popk(st, 2.6), lambda: label_box(c, '+ OPIOIDS LIKE FENTANYL', 0, 0, 48, INK, YEL))
        else:
            s2 = t - C.L(8)
            doodle_icons(c, 560, 420, 5, 4, cols=5, sp=200, s=7, col_on='#e0463d', col_off='#3a4566', k=clamp(s2 / 0.8))
            text(c, 'ALMOST 4 IN 5', 960, 220, 110, 'anton', '#ff6b6b', clamp(s2 / 0.4))
            text(c, 'COCAINE OVERDOSE DEATHS THAT ALSO INVOLVED AN OPIOID (2021)', 960, 800, 34, 'black', '#ffffff', clamp((s2 - 0.6) / 0.4))

    def F(c, t, st):   # scared, broke, nowhere to sleep
        lot_bg(c, st, z=lerp(1.0, 0.85, eio(clamp(st / 4))), rain=0.6)
        you(c, 960, 820, 400, hat=False, pose=dict(larm=8, larm2=4, rarm=-8, rarm2=-4))
        rrect(c, 900, 820 - 320, 960, 820 - 200, 14, P('#3a4152'))
        for i, (lab, x) in enumerate([('$0', 520), ('NOWHERE TO SLEEP', 1460)]):
            k = popk(st, 0.4 + i * 0.6)
            scaled(c, x, 220, k, lambda lab=lab: label_box(c, lab, 0, 0, 56, '#ffffff', MAROON))

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Cc), (C.cut(5), D), (C.cut(7), E), (C.cut(9), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 9: THE BOOTH =======================
def scene_booth(C):
    def A(c, t, st):   # a customer with one soda cup
        restaurant_bg(c, st, night=0.15, z=lerp(1.0, 1.15, eio(clamp(st / 5))), fx=960, fy=640, counter=False)
        booth(c, 960, 860, 1.25, cup_=True)
        person(c, 860, 760, 360, body='#4a5163', pose=POSE_SIT, shadow=False)
        k = popk(t, C.L(1))
        scaled(c, 1450, 220, k, lambda: label_box(c, 'CUSTOMER, NOT CREW', 0, 0, 48, INK, YEL))

    def B(c, t, st):   # 6 hours of refills; hat pillow
        if t < C.L(3) - 0.1:
            vgrad(c, ['#1a0b10', '#2a1218'])
            rrect(c, 820, 300, 1100, 720, 30, P('#f2f2f2'))
            c.drawRect(skia.Rect(820, 420, 1100, 500), P('#c43c3c'))
            c.drawLine(1020, 300, 1080, 160, P('#c43c3c', stroke=16))
            n = min(14, int(st * 3))
            text(c, 'REFILL #%d' % n, 960, 830, 70, 'anton', YEL)
            clock_face(c, 1520, 330, 110, 2 + clamp(st / 3) * 6)
            text(c, '6 HOURS', 1520, 520, 60, 'anton', '#ffffff')
        else:
            restaurant_bg(c, st, night=0.5, z=1.4, fx=960, fy=640, counter=False)
            c.save()
            cam(c, 960, 640, 1.4)
            booth(c, 960, 860, 1.25, sleeper=True, st=st, night=0.4)
            c.restore()
            zzz(c, 760, 420, st)

    def Cc(c, t, st):  # by the drive-thru speaker
        drive_thru(c, st, z=lerp(1.0, 1.12, eio(clamp(st / 4))), fx=1300, fy=700)
        lying(c, 1370, 760, 300, body='#4a5163', curl=0.8, breathe=math.sin(st * 2))
        k = popk(st, 0.6)
        scaled(c, 520, 200, k, lambda: label_box(c, "IT'S WARM HERE", 0, 0, 52, INK, YEL))

    def D(c, t, st):   # guess how many: 31,700
        vgrad(c, ['#0b1020', '#1a1030'])
        if t < C.L(6) - 0.1:
            text(c, 'GUESS', 960, 300, 150, 'anton', YEL, clamp(st / 0.3))
            text(c, 'U.S. DEATHS FROM OVERDOSES', 960, 480, 60, 'anton', '#ffffff', clamp((st - 0.4) / 0.3))
            text(c, 'INVOLVING COCAINE, IN ONE YEAR', 960, 560, 60, 'anton', '#ffffff', clamp((st - 0.6) / 0.3))
        else:
            s2 = t - C.L(6)
            big_num(c, counter_text(31700, s2 / 1.4), 960, 470, 260)
            text(c, 'IN 2023', 960, 650, 80, 'anton', '#ffffff', clamp((s2 - 1.0) / 0.3))

    def E(c, t, st):   # more than twice six years earlier
        vgrad(c, ['#0b1020', '#1a1030'])
        k = clamp(st / 1.2)
        for i, (yr, v) in enumerate([('2017', 15050), ('2023', 31700)]):
            x = 700 + i * 520
            h = 480 * v / 31700 * eout(clamp(k * 2 - i * 0.6))
            rrect(c, x - 130, 780 - h, x + 130, 780, 14, P('#6b7a99' if i == 0 else '#e0463d'))
            text(c, yr, x, 850, 56, 'anton', '#ffffff')
            text(c, '{:,}'.format(v), x, 760 - h, 56, 'anton', '#ffffff', clamp(k * 2 - i * 0.6))
        text(c, 'MORE THAN 2X', 1520, 300, 80, 'anton', YEL, clamp((st - 1.2) / 0.3))

    def F(c, t, st):   # thinking; the speaker says your name
        drive_thru(c, st, z=1.0 if t > C.L(9) else 1.25, fx=1130, fy=560)
        lying(c, 1370, 760, 300, body='#4a5163', curl=0.8)
        if t < C.L(9):
            for i in range(2):
                k = popk(st, 0.3 + i * 0.8)
                c.save()
                c.translate(620 + i * 420, 300)
                c.scale(k, k)
                c.drawCircle(0, 0, 130, P('#ffffff', 0.9))
                if i == 0:
                    hoodie_guy(c, 0, 110, 200)
                else:
                    heart(c, 0, 0, 0.8, beat_k(st, 140))
                c.restore()
        else:
            s2 = t - C.L(9)
            u = eout(clamp((s2 - 0.8) / 1.6))
            car(c, lerp(-600, 640, u), 900, 1.0, s2 if u < 1 else 0, '#1b1f2b')
            k = popk(s2, 2.2)
            scaled(c, 640, 300, k, lambda: label_box(c, 'THE PLUG', 0, 0, 64, '#ffffff', MAROON))

    shots = [(0, A), (C.cut(2), B), (C.cut(4), Cc), (C.cut(5), D), (C.cut(7), E), (C.cut(8), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= LEVEL 10: THE BRIDGE =======================
def bridge_bg(c, st, z=1.0, fx=960, fy=540, dawn=0.0):
    """under a highway bridge by a river: the arch, a concrete bank, water."""
    c.save()
    cam(c, fx, fy, z)
    vgrad(c, [mix('#1a2a4a', '#ffb36b', dawn * 0.5), mix('#3a2a5a', '#ffd59a', dawn * 0.6), mix('#e08a5a', '#ffe2b0', dawn)],
          [0, 0.7, 1], x0=-400, x1=W + 400, y0=-300, y1=H + 300)
    skyline(c, st, y=560, col='#24203a', win='#ffd27a', a=0.8)
    c.drawRect(skia.Rect(-400, 560, W + 400, H + 400), P('#2a4a6a'))
    for i in range(30):
        x = (i * 137 + st * 30) % (W + 400) - 200
        c.drawLine(x, 600 + (i * 37) % 120, x + 60, 600 + (i * 37) % 120, P('#9fc4e8', 0.3, stroke=3))
    p = skia.Path()
    p.moveTo(-400, -300)
    p.lineTo(W + 400, -300)
    p.lineTo(W + 400, 140)
    p.lineTo(1500, 140)
    p.quadTo(960, -40, 420, 140)
    p.lineTo(-400, 140)
    p.close()
    c.drawPath(p, P('#3a3f4a'))
    c.drawRect(skia.Rect(-400, 120, 420, 760), P('#4a4f59'))
    c.drawRect(skia.Rect(1500, 120, W + 400, 760), P('#4a4f59'))
    p2 = skia.Path()
    p2.moveTo(-400, 760)
    p2.lineTo(W + 400, 760)
    p2.lineTo(W + 400, H + 400)
    p2.lineTo(-400, H + 400)
    p2.close()
    c.drawPath(p2, P('#5d6574'))
    c.drawLine(-400, 760, W + 400, 760, P('#7a8292', stroke=6))
    c.restore()


def camp(c, x, y, s=1.0, st=0.0):
    """a cardboard box, a blanket and a camp chair; (x, y) = ground centre."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -260, -170, 40, 0, 6, P('#b08a5a'))
    c.drawLine(-260, -170, -110, -120, P('#8a6a42', stroke=4))
    c.drawLine(40, -170, -110, -120, P('#8a6a42', stroke=4))
    rrect(c, 80, -60, 300, 0, 20, P('#5d6fb3'))
    c.drawCircle(-300, -20, 26, P(WARM, 0.8 + 0.2 * math.sin(st * 9)))
    c.restore()


def storybook(c, s, x, y, size, a=1.0):
    text(c, s, x, y, size, 'anton', '#fff3e0', a, stroke=6, stroke_col='#5a3a1a', shadow=0.4)
    for i in range(14):
        ang = i * math.pi / 7
        twinkle = 0.5 + 0.5 * math.sin(i * 2.1 + y)
        c.drawCircle(x + math.cos(ang) * size * 3.2, y - size * 0.35 + math.sin(ang) * size * 0.9, 5, P(YEL, a * twinkle))


def scene_call(C):
    def A(c, t, st):   # the worst plan of your life
        drive_thru(c, st, z=lerp(1.0, 1.15, eio(clamp(st / 4))), fx=900, fy=640)
        you(c, 720, 860, 420, hat=False, body='#4a5163')
        k = popk(st, 1.2)
        c.drawCircle(720, 290, 60 * k, P(YEL, 0.9 * k))
        c.drawRect(skia.Rect(700, 340, 740, 370), P('#c9cfd6', k))
        scaled(c, 1300, 200, popk(st, 1.8), lambda: label_box(c, 'WORST PLAN EVER', 0, 0, 64, '#ffffff', '#e0463d'))

    def B(c, t, st):   # you rob your plug
        drive_thru(c, st, z=1.0)
        car(c, 760, 900, 1.0, 0, '#1b1f2b')
        fill(c, '#000000', 0.35)
        slam(c, 'ROB YOUR PLUG', 960, 470, st, 170, '#ff6b6b')

    def Cc(c, t, st):  # grab the bag and run
        drive_thru(c, st, z=1.05, fx=900, fy=700)
        car(c, 700, 900, 1.0, 0, '#1b1f2b')
        u = clamp((st - 1.0) / 2.5)
        x = lerp(1000, 2200, ein(u))
        you(c, x, 880, 400, pose=pose_run(st, 2.8), hat=False, body='#4a5163')
        for i in range(5):
            c.drawLine(x - 160 - i * 30, 600 + i * 40, x - 260 - i * 30, 600 + i * 40, P('#ffffff', 0.4 * (u > 0), stroke=5))
        dime_bag(c, x + 60, 560, 0.5, glow=0.4)

    def D(c, t, st):   # unlimited bag; quit Arby's for good
        vgrad(c, ['#1a0b10', '#2a1218'])
        if t < tline(C, 3, 0.4):
            n = int(clamp(st / 1.2) * 15)
            for i in range(n):
                dime_bag(c, 260 + (i % 5) * 350, 300 + (i // 5) * 210, 0.6, rot=(i * 13) % 20 - 10)
            text(c, 'UNLIMITED BAG', 960, 160, 100, 'anton', YEL, clamp(st / 0.3), stroke=6, stroke_col=INK)
        else:
            s2 = t - tline(C, 3, 0.4)
            u = clamp(s2 / 0.8)
            cap_flat(c, lerp(760, 1500, eout(u)), lerp(560, 300, eout(u)) + 200 * u * u, 2.0)
            text(c, "QUIT ARBY'S", 760, 300, 110, 'anton', '#ffffff', clamp(s2 / 0.3))
            k = popk(s2, 0.9)
            scaled(c, 760, 520, k, lambda: label_box(c, 'NO MORE BOOTH', 0, 0, 52, INK, YEL))
            scaled(c, 760, 620, popk(s2, 1.4), lambda: label_box(c, 'NO MORE SODA CUP', 0, 0, 52, INK, YEL))

    def E(c, t, st):   # a nice spot under a bridge; happily ever after; the end
        dawn = clamp(st / 8)
        z = lerp(1.15, 1.0, eio(clamp(st / 3)))
        bridge_bg(c, st, z=z, dawn=dawn)
        c.save()
        cam(c, 960, 540, z)
        camp(c, 900, 760, 1.0, st)
        person(c, 1160, 760, 360, body='#4a5163', pose=POSE_SIT, shadow=False)
        c.restore()
        if t < C.L(5):
            scaled(c, 420, 230, popk(st, 0.6), lambda: label_box(c, 'RIVER VIEW', 0, 0, 52, INK, YEL))
            scaled(c, 960, 230, popk(t, tline(C, 4, 0.55)), lambda: label_box(c, 'NO RENT', 0, 0, 52, INK, YEL))
            scaled(c, 1500, 230, popk(t, tline(C, 4, 0.8)), lambda: label_box(c, 'NO MANAGER', 0, 0, 52, INK, YEL))
            scaled(c, 1500, 330, popk(t, tline(C, 4, 0.3)), lambda: label_box(c, "ARBY'S NEXT DOOR", 0, 0, 46, '#ffffff', '#c43c3c'))
        elif t < C.L(6):
            s2 = t - C.L(5)
            fill(c, '#0a0306', 0.55 * clamp(s2 / 0.3))
            dime_bag(c, 620, 500, 1.1 * popk(s2, 0.1), glow=0.3)
            text(c, '=', 960, 560, 160, 'anton', '#ffffff', clamp((s2 - 0.5) / 0.3))
            for i in range(4):
                roast_beef(c, 1300, 640 - i * 90, 1.1 * popk(s2, 0.8 + i * 0.25))
            scaled(c, 960, 200, popk(s2, 0.4), lambda: label_box(c, 'DAILY SPECIAL', 0, 0, 64, INK, YEL))
        elif t < C.L(7):
            storybook(c, 'HAPPILY EVER AFTER', 960, 260, 110, clamp((t - C.L(6)) / 0.6))
        else:
            fill(c, '#000000', 0.5 * clamp((t - C.L(7)) / 0.5))
            storybook(c, 'THE END', 960, 470, 180, clamp((t - C.L(7)) / 0.5))

    def F(c, t, st):   # the one thing you never sold: your phone
        vgrad(c, ['#0b1020', '#151b30'])
        k = popk(st, 0.2)
        phone(c, 960, 470, 1.3 * k, rot=-3, screen=lambda cc: (scr_bg(cc), battery(cc, 0, -40, 1.6, 4),
                                                              text(cc, '4%', 0, 100, 90, 'anton', '#ff6b6b')), glow=0.6)
        scaled(c, 960, 120, popk(st, 0.6), lambda: label_box(c, 'THE ONE THING YOU NEVER SOLD', 0, 0, 54, INK, YEL))

    def G(c, t, st):   # the number
        vgrad(c, ['#0b1020', '#151b30'])
        n = int(clamp((st - 0.3) / 2.2) * 14)
        call = clamp((st - 3.2) / 0.3)
        phone(c, 560, 470, 1.15, rot=-2, screen=dial_screen(st, 4, '1-800-662-4357'[:n] or ' ', call=call), glow=0.6)
        k = popk(st, 0.4)
        scaled(c, 1300, 420, k, lambda: big_num(c, '1-800-662-HELP', 0, 0, 96))
        text(c, '(4357)', 1300, 540, 70, 'anton', '#ffffff', k)

    def H(c, t, st):   # free, confidential, 24/7, no name
        vgrad(c, ['#0f2a28', '#0b1020'])
        rows = ['FREE', 'CONFIDENTIAL', 'OPEN 24/7', 'NO NAME NEEDED']
        for i, r in enumerate(rows):
            kk = popk(st, 0.2 + i * 0.55)
            if kk <= 0:
                continue
            y = 230 + i * 150
            checkmark(c, 560, y, 40, a=kk)
            text(c, r, 640, y + 26, 84, 'anton', '#ffffff', kk, align='left')

    def I(c, t, st):   # 22 million
        vgrad(c, ['#0f2a28', '#0b1020'])
        doodle_icons(c, 300, 360, 60, 60, cols=20, sp=66, col_on=TEAL, s=2.6, k=clamp(st / 2.0))
        big_num(c, counter_text(22, st / 1.6, '{} MILLION'), 960, 230, 140, color=TEAL)
        text(c, 'AMERICAN ADULTS GOT PAST A SERIOUS DRUG', 960, 700, 46, 'black', '#ffffff', clamp((st - 0.8) / 0.4))
        text(c, 'OR ALCOHOL PROBLEM', 960, 760, 46, 'black', '#ffffff', clamp((st - 0.8) / 0.4))

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(8), F), (C.cut(9), G),
             (C.cut(10), H), (C.cut(11), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= CLOSE =======================
def scene_close(C):
    def A(c, t, st):
        restaurant_bg(c, st, night=0.85)
        fill(c, '#0a0306', 0.5)
        text(c, 'WHICH LEVEL WOULD YOU STOP AT?', 960, 170, 84, 'anton', '#ffffff', eout(st / 0.4), shadow=0.5)
        cyc = int(st * 3) % 10
        ref = (0, 6) if t < C.L(1) + 0.3 else (cyc,)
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
            rrect(c, -160, -110, 160, 110, 20, P(FRYGOLD if on else '#2a1218'))
            text(c, str(i + 1), 0, 10, 110, 'anton', INK if on else FRYGOLD)
            text(c, nm.upper(), 0, 80, fit(nm.upper(), 26, 290, 'black'), 'black', INK if on else '#ffffff')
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
            text(c, 'COMMENT YOUR LEVEL', 0, 14, 48, 'black', INK)
            c.restore()

    def B(c, t, st):   # next time: scientist (a call from Stockholm before sunrise)
        vgrad(c, ['#0b1030', '#3a2a5a', '#e08a5a'], [0, 0.7, 1])
        rrect(c, 1080, 720, 1840, 820, 16, P('#4a3a6a'))
        phone(c, 1460, 470, 0.85, rot=-8 + 4 * math.sin(st * 30),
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
        if t > C.L(4):
            kb = popk(t, C.L(4) + 0.6)
            scaled(c, 560, 862, kb, lambda: label_box(c, 'FOR A FREE BAG', 0, 0, 46, INK, YEL))
            dime_bag(c, 900, 760, 0.6 * kb, glow=0.4)
        fade = ss(C.dur - 0.9, C.dur, t)
        fill(c, '#000000', fade)

    shots = [(0, A), (C.cut(2), B)]
    return lambda c, t: run_shots(c, t, shots)


BUILDERS = dict(open=scene_open, fryer=scene_fryer, ferda=scene_ferda, weekends=scene_weekends, paycheck=scene_paycheck,
                writeup=scene_writeup, car=scene_car, couch=scene_couch, fired=scene_fired, booth=scene_booth,
                call=scene_call, close=scene_close)
