"""Episode 4 - you test every clue of the 'Palm Beach Pete is Epstein' theory.
Faceless figures only: no likeness of any real person. Nothing graphic: the jail is shown as a corridor and a door."""
from engine import *
from scenekit import *

INK = '#05070d'
RED = '#e0463d'
GREEN = '#2bd67b'
TEAL = '#38c6d9'
PAPER = '#f3ecd9'
NAVY = '#24345e'
CORK = '#a8794d'

_cache = {}


def cached(key, fn):
    if key not in _cache:
        _cache[key] = layer(W, H, fn)
    return _cache[key]


def fit(s, size, maxw, f='black'):
    while size > 14 and tw(s, size, f) > maxw:
        size -= 2
    return size


def flash(c, st, d=0.3, color='#ffffff'):
    if st < d:
        fill(c, color, 0.6 * (1 - st / d))


def big(c, s, y, size, color='#ffffff', a=1.0, x=W / 2, f='anton'):
    text(c, s, x, y, fit(s, size, 1600, f), f, color, a, stroke=10, stroke_col=INK)


# ======================= backgrounds =======================
def _desk(c):
    vgrad(c, ['#1a2235', '#0d1220'])
    c.drawRect(skia.Rect(0, 640, W, H), P(shader=lin(0, 640, 0, H, ['#4a3324', '#2a1c14'])))
    c.drawLine(0, 641, W, 641, P('#5e4330', stroke=5))
    for i in range(9):
        y = 680 + i * 46
        c.drawLine(0, y, W, y + 8, P('#3a281c', 0.5, stroke=2))


def desk(c, st, lamp=1.0):
    draw_img(c, cached('desk', _desk), 0, 0)
    c.drawCircle(1500, 320, 700, P(shader=rad(1500, 320, 700, [('#ffcf7a', 0.20 * lamp), ('#ffcf7a', 0)])))


def _cork(c):
    vgrad(c, ['#b98a5a', '#8e6339'])
    for i in range(900):
        x = (i * 397) % W
        y = (i * 631) % H
        c.drawCircle(x, y, 2 + (i % 3), P('#6f4a2a', 0.25))
    c.drawRect(skia.Rect(0, 0, W, 34), P('#5a3a22'))
    c.drawRect(skia.Rect(0, H - 34, W, H), P('#5a3a22'))


def cork(c):
    draw_img(c, cached('cork', _cork), 0, 0)
    vignette(c, 0.5)


def pin(c, x, y, color=RED):
    c.drawCircle(x + 3, y + 4, 11, P('#000000', 0.3, blur=3))
    c.drawCircle(x, y, 11, P(shader=rad(x - 4, y - 4, 14, ['#ffffff', color])))


def card(c, x, y, w, h, title, body=None, a=1.0, rot=0.0, color=PAPER, tcol=INK):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    if a < 1:
        c.saveLayerAlpha(None, int(255 * clamp(a)))
    rrect(c, -w / 2 + 8, -h / 2 + 10, w / 2 + 8, h / 2 + 10, 8, P('#000000', 0.35, blur=8))
    rrect(c, -w / 2, -h / 2, w / 2, h / 2, 8, P(color))
    text(c, title, 0, -h / 2 + 62, fit(title, 50, w - 40), 'black', tcol)
    if body:
        for i, ln in enumerate(body):
            text(c, ln, 0, -h / 2 + 120 + i * 46, fit(ln, 34, w - 40, 'bold'), 'bold', '#3a3a3a')
    if a < 1:
        c.restore()
    c.restore()
    pin(c, x, y - h / 2 + 18)


def notebook(c, x, y, s, entries, st, a=1.0, title='CASE NOTES'):
    """entries: list of (label, verdict, color, t_appear) in shot time."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -330, -260, 340, 270, 14, P('#000000', 0.35 * a, blur=12))
    rrect(c, -340, -270, 330, 260, 14, P(PAPER, a))
    for i in range(10):
        c.drawLine(-300, -170 + i * 44, 300, -170 + i * 44, P('#9fb6d8', 0.6 * a, stroke=2))
    c.drawLine(-250, -270, -250, 260, P('#e07b7b', 0.7 * a, stroke=3))
    for i in range(6):
        c.drawCircle(-318, -220 + i * 88, 10, P('#1a2235', a))
    text(c, title, 30, -200, 44, 'anton', NAVY, a)
    for i, (lab, ver, colr, t0) in enumerate(entries):
        k = clamp((st - t0) / 0.4)
        if k <= 0:
            continue
        yy = -130 + i * 44
        text(c, lab, -230, yy, 30, 'bold', '#2a2a2a', a * k, align='left')
        if ver:
            text(c, ver, 300, yy, 30, 'black', colr, a * k, align='right')
    c.restore()


def pen(c, x, y, st, writing=True):
    dx = 18 * math.sin(st * 9) if writing else 0
    c.save()
    c.translate(x + dx, y)
    c.rotate(35)
    rrect(c, -10, -170, 10, 0, 6, P('#1c3f8a'))
    p = skia.Path()
    p.moveTo(-10, 0)
    p.lineTo(10, 0)
    p.lineTo(0, 30)
    p.close()
    c.drawPath(p, P('#d8c9a0'))
    c.restore()


def rating(c, s, x, y, st, t0, color):
    k = pop(st, t0)
    if k <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    pill(c, s, 0, 0, 46, bg=color, fg='#ffffff')
    c.restore()


# ======================= highway / car =======================
def _sky(c):
    vgrad(c, ['#4a6fd1', '#f6a76b', '#ffd59a'], pos=[0, 0.7, 1], y1=520)
    c.drawCircle(1500, 470, 110, P('#fff1c4', 0.9))
    c.drawRect(skia.Rect(0, 520, W, H), P('#3f6b3a'))


def palm(c, x, y, s, sway=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-12, 0)
    p.quadTo(10 + sway * 10, -160, 20 + sway * 20, -320)
    p.lineTo(34 + sway * 20, -320)
    p.quadTo(26 + sway * 10, -160, 12, 0)
    p.close()
    c.drawPath(p, P('#7a5a3a'))
    for k in range(6):
        ang = -160 + k * 32 + sway * 8
        q = skia.Path()
        bx, by = 27 + sway * 20, -320
        ex, ey = bx + math.cos(math.radians(ang)) * 150, by + math.sin(math.radians(ang)) * 70 + 40
        q.moveTo(bx, by)
        q.quadTo((bx + ex) / 2, by - 50, ex, ey)
        c.drawPath(q, P('#2e7d3a', stroke=22))
    c.restore()


def highway(c, st, speed=1.0, sign=True):
    draw_img(c, cached('sky', _sky), 0, 0)
    for i in range(7):
        x = ((i * 330 - st * 260 * speed) % 2300) - 200
        palm(c, x, 540, 0.9, math.sin(st * 1.3 + i))
    road = skia.Path()
    road.moveTo(0, 600)
    road.lineTo(W, 600)
    road.lineTo(W, H)
    road.lineTo(0, H)
    road.close()
    c.drawPath(road, P('#3b3f48'))
    c.drawLine(0, 604, W, 604, P('#d9d9d9', stroke=6))
    for i in range(12):
        x = ((i * 220 - st * 900 * speed) % 2640) - 300
        rrect(c, x, 760, x + 120, 772, 4, P('#f2d24b'))
    if sign:
        sx = 1450 - (st * 120 * speed) % 2600
        rrect(c, sx, 250, sx + 300, 400, 12, P('#1f7a3d'))
        rrect(c, sx + 8, 258, sx + 292, 392, 8, P('#ffffff', stroke=4))
        text(c, 'I-95', sx + 150, 345, 80, 'anton', '#ffffff')
        c.drawRect(skia.Rect(sx + 140, 400, sx + 160, 600), P('#8a8f98'))


def convertible(c, x, y, s, st, driver=True, color='#d9e3ee'):
    c.save()
    c.translate(x, y + 3 * math.sin(st * 14))
    c.scale(s, s)
    if driver:
        c.save()
        c.translate(40, -150)
        c.scale(0.9, 0.9)
        rrect(c, -46, -40, 46, 90, 24, P('#203a72'))           # navy polo
        c.drawCircle(0, -78, 40, P(shader=rad(-14, -96, 66, ['#d2d8e1', '#9aa3b2', '#6e7685'])))
        c.drawCircle(0, -98, 30, P('#eef0f4'))                  # white hair
        p = skia.Path()                                         # white cap, worn backwards
        p.addArc(skia.Rect(-42, -126, 42, -70), 180, 180)
        c.drawPath(p, P('#f6f6f6'))
        rrect(c, -70, -100, -30, -88, 5, P('#f6f6f6'))
        c.restore()
    body = skia.Path()
    body.moveTo(-260, -40)
    body.quadTo(-250, -110, -150, -112)
    body.lineTo(-20, -112)
    body.lineTo(60, -150)
    body.lineTo(90, -150)
    body.lineTo(130, -112)
    body.lineTo(220, -108)
    body.quadTo(275, -100, 280, -40)
    body.lineTo(270, 0)
    body.lineTo(-255, 0)
    body.close()
    c.drawPath(body, P(shader=lin(0, -150, 0, 0, ['#ffffff', color, '#8f9aa8'])))
    c.drawLine(60, -150, 30, -112, P('#5d6b7a', stroke=6))
    for wx in (-160, 170):
        c.drawCircle(wx, 0, 52, P('#1a1c22'))
        c.drawCircle(wx, 0, 24, P('#b8c0cc'))
        a = st * 20
        c.drawLine(wx + math.cos(a) * 20, math.sin(a) * 20, wx - math.cos(a) * 20, -math.sin(a) * 20, P('#6c7480', stroke=5))
    rrect(c, 250, -80, 285, -58, 6, P('#ffe7a1'))
    c.restore()


def phone(c, x, y, h, st, inner, a=1.0):
    w = h * 0.5
    c.save()
    c.translate(x, y)
    if a < 1:
        c.saveLayerAlpha(None, int(255 * clamp(a)))
    rrect(c, -w / 2 + 10, -h / 2 + 14, w / 2 + 10, h / 2 + 14, 44, P('#000000', 0.4, blur=14))
    rrect(c, -w / 2, -h / 2, w / 2, h / 2, 44, P('#0d0f14'))
    c.save()
    rp = skia.RRect.MakeRectXY(skia.Rect(-w / 2 + 16, -h / 2 + 16, w / 2 - 16, h / 2 - 16), 32, 32)
    c.clipRRect(rp, doAntiAlias=True)
    c.translate(-w / 2 + 16, -h / 2 + 16)
    inner(c, w - 32, h - 32)
    c.restore()
    if a < 1:
        c.restore()
    c.restore()


def mini_clip(st):
    def f(c, w, h):
        c.save()
        sc = h / H
        c.scale(sc, sc)
        c.translate(-(W - w / sc) / 2, 0)
        highway(c, st, sign=False)
        convertible(c, 960, 820, 1.05, st)
        c.restore()
        fill(c, '#000000', 0.12)
        text(c, 'Epstein out here in South Florida', w / 2, 120, fit('Epstein out here in South Florida', 30, w - 40, 'bold'), 'bold', '#ffffff', stroke=6, stroke_col=INK)
        for i, ic in enumerate(['LIKE', 'SHARE', 'SAVE']):
            c.drawCircle(w - 50, h * 0.55 + i * 110, 30, P('#ffffff', 0.85))
    return f


def counter_text(v):
    if v >= 1e6:
        return '%.1fM' % (v / 1e6)
    if v >= 1e3:
        return '%dK' % (v // 1000)
    return str(int(v))


# ======================= faces / people =======================
def mystery_head(c, x, y, s, q=True, a=1.0, hair='#eef0f4'):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if a < 1:
        c.saveLayerAlpha(None, int(255 * clamp(a)))
    rrect(c, -120, 120, 120, 340, 60, P('#33405e'))
    c.drawCircle(0, 0, 130, P(shader=rad(-40, -50, 190, ['#d2d8e1', '#9aa3b2', '#6e7685'])))
    p = skia.Path()
    p.addArc(skia.Rect(-128, -132, 128, 60), 190, 160)
    c.drawPath(p, P(hair, stroke=40))
    if q:
        text(c, '?', 0, 60, 170, 'anton', '#ffffff', 0.9)
    if a < 1:
        c.restore()
    c.restore()


def party_room(c, st):
    vgrad(c, ['#2b1840', '#140b22'])
    for i in range(14):
        x = 140 + i * 130
        c.drawCircle(x, 120 + 30 * math.sin(i), 18, P(['#ffd166', '#ff6b9a', '#6bd4ff'][i % 3], 0.6 + 0.4 * math.sin(st * 3 + i)))
    c.drawRect(skia.Rect(0, 780, W, H), P('#3a2440'))


def jail(c, st, rec=False, glow=1.0):
    vgrad(c, ['#3d434c', '#272b31'])
    c.drawRect(skia.Rect(0, 760, W, H), P(shader=lin(0, 760, 0, H, ['#55595f', '#383b40'])))
    for i in range(4):
        x = 180 + i * 440
        rrect(c, x, 300, x + 260, 760, 6, P('#5a626d'))
        rrect(c, x + 20, 320, x + 240, 760, 4, P('#4a515b'))
        rrect(c, x + 95, 380, x + 165, 430, 4, P('#1b1e23'))
        c.drawCircle(x + 210, 560, 12, P('#9aa3b2'))
        text(c, 'CELL', x + 130, 280, 30, 'black', '#aab3bf')
    for i in range(3):
        x = 380 + i * 580
        c.drawRect(skia.Rect(x - 70, 60, x + 70, 80), P('#f2f4f7', 0.7 * glow))
        c.drawCircle(x, 120, 300, P(shader=rad(x, 120, 300, [('#fff6d0', 0.08 * glow), ('#fff6d0', 0)])))


def camera(c, x, y, s, st, recording):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRect(skia.Rect(-10, -80, 10, 0), P('#8a8f98'))
    rrect(c, -90, -10, 90, 60, 14, P('#d9dde3'))
    c.drawCircle(80, 25, 26, P('#1b1e23'))
    c.drawCircle(80, 25, 12, P('#3a6fd6', 0.8))
    on = recording or (int(st * 2) % 2 == 0)
    col_ = '#e0463d' if recording else '#7a7f88'
    c.drawCircle(-60, 25, 12, P(col_, 1.0 if on else 0.4))
    c.restore()


def clock(c, x, y, r, hh, mm, a=1.0):
    c.drawCircle(x, y, r, P('#f7f7f2', a))
    c.drawCircle(x, y, r, P('#22252b', a, stroke=10))
    for i in range(12):
        an = math.radians(i * 30)
        c.drawLine(x + math.sin(an) * r * 0.8, y - math.cos(an) * r * 0.8, x + math.sin(an) * r * 0.92,
                   y - math.cos(an) * r * 0.92, P('#22252b', a, stroke=6))
    ah = math.radians((hh % 12 + mm / 60) * 30)
    am = math.radians(mm * 6)
    c.drawLine(x, y, x + math.sin(ah) * r * 0.5, y - math.cos(ah) * r * 0.5, P('#22252b', a, stroke=12))
    c.drawLine(x, y, x + math.sin(am) * r * 0.78, y - math.cos(am) * r * 0.78, P('#22252b', a, stroke=8))
    c.drawCircle(x, y, 10, P(RED, a))


def clipboard(c, x, y, s, st, stamp_t=None):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -170, -230, 170, 230, 12, P('#9a6b3e'))
    rrect(c, -150, -200, 150, 215, 6, P('#ffffff'))
    rrect(c, -60, -250, 60, -200, 8, P('#b8bec8'))
    text(c, 'ROUNDS', 0, -150, 36, 'black', NAVY)
    for i in range(6):
        yy = -100 + i * 50
        text(c, ['10:30', '11:00', '11:30', '12:00', '12:30', '1:00'][i], -120, yy, 26, 'bold', '#333333', align='left')
        text(c, 'DONE', 110, yy, 26, 'bold', '#2b8a4b', align='right')
    c.restore()
    if stamp_t is not None:
        stamp(c, 'FAKED', x, y + 10 * s, st - stamp_t, size=int(100 * s), color=RED, rot=-12)


def timeline_bar(c, st, gap_fill=0.0, play=0.0):
    x0, x1, y = 260, 1660, 520
    rrect(c, x0, y - 22, x1, y + 22, 22, P('#1b2233'))
    gx0, gx1 = 1180, 1260
    rrect(c, x0, y - 22, gx0, y + 22, 22, P(TEAL))
    rrect(c, gx1, y - 22, x1, y + 22, 22, P(TEAL))
    if gap_fill > 0:
        rrect(c, gx0, y - 22, gx0 + (gx1 - gx0) * gap_fill, y + 22, 6, P(GREEN))
    else:
        rrect(c, gx0, y - 22, gx1, y + 22, 6, P(RED, 0.5 + 0.5 * math.sin(st * 6)))
    text(c, '11:58 PM', gx0 - 10, y + 90, 34, 'bold', '#ffffff', align='right')
    text(c, '11:59 PM', gx1 + 10, y + 90, 34, 'bold', '#ffffff', align='left')
    px = lerp(x0, x1, clamp(play))
    c.drawCircle(px, y, 30, P('#ffffff'))


def doctor(c, x, y, h, st, flip=False):
    person(c, x, y, h, body='#f4f6fa', flip=flip, pose=dict(rarm=20 + 6 * math.sin(st * 2), rarm2=60), shadow=True)


def speech(c, x, y, s, a=1.0, color='#ffffff', tcol=INK):
    w = tw(s, 44, 'black') + 60
    rrect(c, x - w / 2, y - 60, x + w / 2, y + 20, 24, P(color, a))
    p = skia.Path()
    p.moveTo(x - 20, y + 18)
    p.lineTo(x, y + 50)
    p.lineTo(x + 20, y + 18)
    c.drawPath(p, P(color, a))
    text(c, s, x, y - 6, 44, 'black', tcol, a)


def tv(c, x, y, w, h, st, inner):
    rrect(c, x - w / 2 - 30, y - h / 2 - 30, x + w / 2 + 30, y + h / 2 + 30, 24, P('#15171c'))
    c.save()
    c.clipRect(skia.Rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2))
    c.translate(x - w / 2, y - h / 2)
    inner(c, w, h)
    c.restore()
    for i in range(0, int(h), 6):
        c.drawLine(x - w / 2, y - h / 2 + i, x + w / 2, y - h / 2 + i, P('#000000', 0.06))
    c.drawRect(skia.Rect(x - 80, y + h / 2 + 30, x + 80, y + h / 2 + 70), P('#15171c'))


# ======================= OPEN =======================
def scene_open(C):
    def A(c, t, st):
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.12, st / 6))
        highway(c, st)
        convertible(c, 960, 860, 1.25, st)
        c.restore()
        v = 10.2e6 * eout(clamp(st / 4.5))
        pill(c, counter_text(v) + ' VIEWS', 1500, 200, 56, bg='#e0463d', fg='#ffffff')

    def B(c, t, st):
        vgrad(c, ['#0f1424', '#06080f'])
        cm = ['Epstein is alive', 'no way thats him', 'its HIM', 'say this is AI', 'he looks exactly like', 'ok but who is he really']
        for i, s_ in enumerate(cm):
            k = pop(st, 0.15 + i * 0.2)
            if k <= 0:
                continue
            c.save()
            c.translate(560 + (i % 2) * 760, 190 + i * 140)
            c.scale(k, k)
            rrect(c, -330, -50, 330, 40, 22, P('#1d2438'))
            c.drawCircle(-290, -5, 24, P('#56607a'))
            text(c, s_, -250, 8, 36, 'bold', '#ffffff', align='left')
            c.restore()

    def C_(c, t, st):
        desk(c, st)
        notebook(c, 960, 420, 1.0, [], st, title='THE CASE')
        pen(c, 1180, 470, st)
        k = pop(st, 0.2)
        if k > 0:
            big(c, 'YOU', 760, int(110 * k), YEL)

    def D(c, t, st):
        cork(c)
        for i in range(9):
            x = 260 + (i % 5) * 350 + (i // 5) * 175
            y = 300 + (i // 5) * 330
            k = pop(st, 0.1 + i * 0.1)
            if k > 0:
                card(c, x, y, 260, 200, 'CLUE %d' % (i + 1), None, a=k, rot=(i % 3 - 1) * 3)
        if st > 1.6:
            stamp(c, '1 VERDICT', 960, 840, st - 1.6, size=90, color=RED, rot=-4)

    def E(c, t, st):
        def inner(c2, w, h):
            vgrad(c2, ['#2b1840', '#140b22'], x1=w, y1=h)
            text(c2, '2011', w / 2, h / 2 + 50, 200, 'anton', '#ffffff', 0.85)
        vgrad(c, ['#10131c', '#05070d'])
        tv(c, 960, 430, 900, 500, st, inner)
        text(c, 'LEVEL 10', 960, 820, 64, 'anton', YEL, eout(st / 0.4))

    def F(c, t, st):
        desk(c, st, 0.6)
        big(c, 'EVERY LEVEL OF THE', 330, 90, '#ffffff', eout(st / 0.3))
        big(c, 'PALM BEACH PETE', 500, 170, YEL, eout((st - 0.2) / 0.3))
        big(c, 'THEORY', 650, 120, '#ffffff', eout((st - 0.4) / 0.3))
        if st > 1.4:
            text(c, 'Spoiler: Peter Simel is not Jeffrey Epstein. Epstein died in 2019.', 960, 790, 34, 'bold', '#d7dce6', clamp((st - 1.4) / 0.4))
        fade = ss(C.dur - 0.5, C.dur, t)
        fill(c, '#000000', fade * 0.8)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), C_), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= L1 THE CLIP =======================
def scene_clip(C):
    def A(c, t, st):
        c.save()
        cam(c, 960, 700, lerp(1.0, 1.1, st / 8))
        highway(c, st)
        convertible(c, lerp(600, 1100, clamp(st / 8)), 860, 1.3, st)
        c.restore()
        if st > 2.0:
            pill(c, 'MARCH 2026', 960, 150, 50, bg=NAVY)

    def B(c, t, st):
        desk(c, st)
        phone(c, 960, 470, 760, st, mini_clip(st))
        v = 10.2e6 * eout(clamp(st / 4.0))
        pill(c, counter_text(v) + ' VIEWS', 1460, 420, 56, bg=RED)
        pill(c, 'Epstein is alive!', 470, 360, 44, bg='#ffffff', fg=INK)

    def Cz(c, t, st):
        vgrad(c, ['#0f1424', '#06080f'])
        c.save()
        cam(c, 960, 420, lerp(1.0, 1.6, eio(clamp(st / 3))))
        mystery_head(c, 960, 420, 1.4, q=False)
        c.restore()
        for i, (lab, x, y) in enumerate([('EARS?', 560, 330), ('JAW?', 1360, 560), ('EYEBROWS?', 1350, 260)]):
            k = pop(st, 0.3 + i * 0.5)
            if k > 0:
                c.drawCircle(x, y, 60 * k, P(YEL, stroke=6))
                text(c, lab, x, y - 80, 40, 'black', YEL, k)

    def D(c, t, st):
        desk(c, st)
        notebook(c, 960, 430, 1.05, [('Who is really driving?', '', INK, 0.3)], st, title='THE CASE')
        pen(c, 1200, 470, st)

    shots = [(0, A), (C.cut(3), B), (C.cut(5), Cz), (C.cut(6), D)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= L2 THE FACE =======================
def scene_face(C):
    def A(c, t, st):
        vgrad(c, ['#141a2c', '#07090f'])
        mystery_head(c, 640, 380, 1.1, q=True)
        mystery_head(c, 1280, 380, 1.1, q=True)
        k = pop(st, 0.6)
        if k > 0:
            big(c, '=?', 470, int(150 * k), YEL)

    def B(c, t, st):
        vgrad(c, ['#1b2a4a', '#0a0f1c'])
        for i in range(5):
            x = 260 + i * 350
            k = pop(st, 0.15 + i * 0.15)
            if k <= 0:
                continue
            mystery_head(c, x, 360, 0.55 * k, q=False, hair=['#eef0f4', '#4a3426', '#d9b36b', '#2a2a2a', '#a14a2a'][i])
            mystery_head(c, x, 640, 0.55 * k, q=False, hair=['#eef0f4', '#4a3426', '#d9b36b', '#2a2a2a', '#a14a2a'][i])
            text(c, '=', x, 560, 60, 'anton', YEL, k)
        text(c, 'LOOKALIKES GO VIRAL EVERY YEAR', 960, 160, 54, 'anton', '#ffffff', eout(st / 0.4))

    def Cq(c, t, st):
        party_room(c, st)
        person(c, 960, 860, 420, body='#203a72', shadow=True, pose=dict(rarm=110 + 10 * math.sin(st * 3), rarm2=140))
        speech(c, 960, 300, '"I just happened to have similar looks"', eout(st / 0.3))

    def D(c, t, st):
        desk(c, st)
        notebook(c, 960, 430, 1.05, [('Who is really driving?', '', INK, -1), ('Clue 1: the face', 'WEAK', RED, 0.2)], st)
        pen(c, 1200, 470, st)
        rating(c, 'A FACE IS NOT PROOF', 960, 830, st, 0.5, NAVY)

    shots = [(0, A), (C.cut(2), B), (C.cut(4), Cq), (C.cut(6), D)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= L3 THE NAME =======================
def scene_name(C):
    def A(c, t, st):
        cork(c)
        card(c, 960, 430, 760, 420, 'PALM BEACH PETE', ['the internet\'s nickname'], a=eout(st / 0.3))

    def B(c, t, st):
        cork(c)
        card(c, 700, 440, 640, 480, 'PETER SIMEL', ['real name', 'in his seventies', 'retired from New York', 'commercial real estate'], rot=-2)
        k = pop(st, 0.8)
        if k > 0:
            c.save()
            c.translate(1380, 480)
            c.scale(k, k)
            skyline_y = 120
            for i in range(6):
                hgt = [260, 340, 200, 400, 280, 220][i]
                rrect(c, -230 + i * 78, skyline_y - hgt, -170 + i * 78, skyline_y, 4, P('#2a3a5c'))
                for j in range(int(hgt / 50)):
                    c.drawRect(skia.Rect(-220 + i * 78, skyline_y - hgt + 20 + j * 50, -180 + i * 78, skyline_y - hgt + 36 + j * 50), P('#ffe7a1', 0.7))
            text(c, 'NEW YORK', 0, 200, 44, 'black', '#ffffff')
            c.restore()

    def Cq(c, t, st):
        desk(c, st)

        def inner(c2, w, h):
            vgrad(c2, ['#ffffff', '#eef1f6'], x1=w, y1=h)
            c2.drawCircle(w / 2, 150, 70, P('#9aa3b2'))
            text(c2, '@not.epstein', w / 2, 290, fit('@not.epstein', 40, w - 30), 'black', INK)
            for i in range(9):
                rrect(c2, 10 + (i % 3) * (w - 20) / 3 + 4, 360 + (i // 3) * 120, 10 + (i % 3 + 1) * (w - 20) / 3 - 4, 470 + (i // 3) * 120, 6, P(['#cfd8e8', '#e8d6cf', '#d6e8cf'][i % 3]))
        phone(c, 960, 470, 760, st, inner)
        k = pop(st, 1.2)
        if k > 0:
            text(c, 'HA', 1400, 360, int(120 * k), 'anton', YEL)

    def D(c, t, st):
        cork(c)
        k = clamp(st / 1.2)
        for i in range(5):
            x0 = 300 + i * 300
            card(c, x0, 420 + (i % 2) * 120, 240, 180, ['SCHOOL', 'JOBS', 'TV', 'PHOTOS', 'TENNIS'][i], None, a=clamp(k * 5 - i), rot=(i % 3 - 1) * 4)
        c.drawLine(300, 420, 1500, 540, P(RED, 0.8 * k, stroke=5))
        rating(c, 'A REAL NAME = A PAPER TRAIL', 960, 820, st, 0.6, NAVY)

    shots = [(0, A), (C.cut(2), B), (C.cut(4), Cq), (C.cut(6), D)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= L4 THE ISLAND TOWN =======================
def mansion(c, x, y, s, a=1.0, ghost=False):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    pp = P('#f4ead6', a) if not ghost else P('#ffffff', 0.5 * a, stroke=4)
    c.drawRect(skia.Rect(-300, -220, 300, 0), pp)
    roof = skia.Path()
    roof.moveTo(-340, -220)
    roof.lineTo(0, -330)
    roof.lineTo(340, -220)
    roof.close()
    c.drawPath(roof, P('#c9714a', a) if not ghost else P('#ffffff', 0.5 * a, stroke=4))
    if not ghost:
        for i in range(5):
            rrect(c, -250 + i * 110, -170, -190 + i * 110, -90, 4, P('#6fa6c9', a))
        rrect(c, -40, -100, 40, 0, 4, P('#7a5a3a', a))
    c.restore()


def scene_house(C):
    def A(c, t, st):
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.08, st / 6))
        draw_img(c, cached('sky', _sky), 0, 0)
        for i in range(6):
            palm(c, 120 + i * 340, 640, 1.0, math.sin(st + i))
        c.drawRect(skia.Rect(0, 640, W, H), P('#d9c9a0'))
        c.restore()
        big(c, 'PALM BEACH', 300, 150, '#ffffff', eout(st / 0.4))

    def B(c, t, st):
        draw_img(c, cached('sky', _sky), 0, 0)
        c.drawRect(skia.Rect(0, 640, W, H), P('#6b9a5a'))
        palm(c, 380, 660, 1.1, math.sin(st))
        palm(c, 1560, 660, 1.1, math.sin(st + 1))
        mansion(c, 960, 660, 1.2)
        k = pop(st, 0.8)
        if k > 0:
            pill(c, 'BOUGHT IN 1990', 960, 230, int(52 * k) + 1, bg=NAVY)

    def Cq(c, t, st):
        vgrad(c, ['#0a0f1c', '#141a2c'])
        mansion(c, 960, 640, 1.1, a=0.9)
        for i in range(2):
            x = 560 + i * 800
            cc = '#e0463d' if int(st * 4 + i) % 2 else '#2b6fd6'
            c.drawCircle(x, 200, 200, P(shader=rad(x, 200, 200, [(cc, 0.35), (cc, 0)])))
        k = pop(st, 0.5)
        if k > 0:
            pill(c, '2005: POLICE SEARCH', 960, 790, int(50 * k) + 1, bg=RED)

    def D(c, t, st):
        draw_img(c, cached('sky', _sky), 0, 0)
        c.drawRect(skia.Rect(0, 640, W, H), P('#c2a57a'))
        mansion(c, 960, 660, 1.2, a=1 - clamp(st / 1.5), ghost=False)
        mansion(c, 960, 660, 1.2, a=clamp(st / 1.5), ghost=True)
        k = pop(st, 1.4)
        if k > 0:
            pill(c, 'TORN DOWN IN 2021', 960, 230, int(52 * k) + 1, bg=RED)

    def E(c, t, st):
        desk(c, st)
        notebook(c, 960, 430, 1.05, [('Clue 1: the face', 'WEAK', RED, -1), ('Clue 2: the name', 'REAL MAN', GREEN, -1),
                                     ('Clue 3: Palm Beach', 'COINCIDENCE', RED, 0.3)], st)
        pen(c, 1200, 470, st)

    shots = [(0, A), (C.cut(1), B), (C.cut(3), Cq), (C.cut(5), D), (C.cut(7), E)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= L5 THE CONNECTION =======================
def poodle(c, x, y, s, st):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for (px, py, r) in [(0, -60, 34), (-40, -55, 26), (46, -96, 26), (52, -130, 22), (-62, -50, 16)]:
        c.drawCircle(px, py, r, P('#f0ece6'))
    for lx in (-30, 28):
        c.drawLine(lx, -40, lx + 4 * math.sin(st * 8 + lx), 0, P('#e2ddd5', stroke=12))
    c.restore()


def scene_connection(C):
    def A(c, t, st):
        party_room(c, st)
        person(c, 700, 860, 380, body='#203a72', shadow=True)
        person(c, 1240, 860, 380, body='#3a3a3a', shadow=True, flip=True)
        text(c, 'PETE', 700, 380, 48, 'black', YEL, eout(st / 0.4))
        text(c, '?', 1240, 380, 80, 'anton', '#ffffff', eout(st / 0.4))

    def B(c, t, st):
        vgrad(c, ['#9fb6d8', '#d8e2ef'], y1=700)
        c.drawRect(skia.Rect(0, 700, W, H), P('#8a8f98'))
        for i in range(7):
            x = ((i * 300 - st * 80) % 2200) - 120
            rrect(c, x, 150, x + 220, 700, 4, P('#6b7587'))
        x = lerp(1600, 600, clamp(st / 5))
        person(c, x, 880, 360, body='#4a4a52', flip=True, pose=pose_walk(st))
        poodle(c, x - 170, 880, 0.9, st)
        poodle(c, x - 300, 880, 0.9, st + 0.3)
        pill(c, 'GARMENT DISTRICT', 960, 160, 46, bg=NAVY)

    def Cq(c, t, st):
        desk(c, st)
        notebook(c, 960, 430, 1.05, [('Clue 4: he met Epstein?', '...', NAVY, 0.1)], st)
        pen(c, 1200, 470, st, writing=False)

    def D(c, t, st):
        party_room(c, st)
        person(c, 640, 860, 380, body='#203a72', shadow=True)
        person(c, 1280, 860, 380, body='#3a3a3a', shadow=True, flip=True)
        k = pop(st, 0.3)
        if k > 0:
            big(c, '1 + 1 = 2 PEOPLE', 260, int(110 * k), YEL)

    def E(c, t, st):
        desk(c, st)
        notebook(c, 960, 430, 1.05, [('Clue 3: Palm Beach', 'COINCIDENCE', RED, -1), ('Clue 4: same party', 'AGAINST', GREEN, 0.3)], st)
        pen(c, 1200, 470, st)
        rating(c, 'TWO PEOPLE. ONE ROOM.', 960, 830, st, 0.6, NAVY)

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Cq), (C.cut(5), D), (C.cut(7), E)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= L6 THE JAIL NIGHT =======================
def scene_jail(C):
    def A(c, t, st):
        c.save()
        cam(c, 960, 500, lerp(1.0, 1.1, st / 6))
        jail(c, st)
        c.restore()
        pill(c, 'AUGUST 2019', 960, 200, 52, bg=NAVY)
        text(c, 'FEDERAL JAIL, MANHATTAN', 960, 860, 40, 'black', '#ffffff', eout(st / 0.5))

    def B(c, t, st):
        jail(c, st, glow=0.7)
        camera(c, 760, 230, 1.6, st, recording=False)
        k = pop(st, 0.6)
        if k > 0:
            c.save()
            c.translate(1300, 300)
            c.scale(k, k)
            rrect(c, -260, -110, 260, 110, 16, P('#0b1020', 0.9))
            text(c, 'LIVE: ON', 0, -20, 50, 'black', GREEN)
            text(c, 'RECORDING: OFF', 0, 60, 50, 'black', RED)
            c.restore()

    def Cq(c, t, st):
        vgrad(c, ['#1a1d23', '#0b0d10'])
        clock(c, 700, 450, 230, 10, 40 + st * 2)
        k = pop(st, 0.4)
        if k > 0:
            big(c, 'NO ROUNDS', 520, int(110 * k), RED, x=1330)
            text(c, 'after about 10:40 PM', 1330, 620, 44, 'bold', '#ffffff', k)

    def D(c, t, st):
        vgrad(c, ['#1a1d23', '#0b0d10'])
        clipboard(c, 960, 460, 1.3, st, stamp_t=0.9)
        text(c, '2 GUARDS CHARGED', 960, 860, 50, 'anton', '#ffffff', eout((st - 1.2) / 0.4))

    def E(c, t, st):
        c.save()
        cam(c, 960, 500, lerp(1.1, 1.0, st / 4))
        jail(c, st, glow=0.5)
        c.restore()
        clock(c, 1600, 220, 110, 6, 30)
        k = pop(st, 1.2)
        if k > 0:
            big(c, 'THEORY: STRONGEST HERE', 520, int(90 * k), YEL)

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Cq), (C.cut(4), D), (C.cut(6), E)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= L7 THE MISSING MINUTE =======================
def scene_minute(C):
    def A(c, t, st):
        vgrad(c, ['#10131c', '#05070d'])
        timeline_bar(c, st, play=clamp(st / 5) * 0.62)
        text(c, 'HALLWAY VIDEO', 960, 300, 64, 'anton', '#ffffff', eout(st / 0.4))

    def B(c, t, st):
        vgrad(c, ['#10131c', '#05070d'])
        c.save()
        cam(c, 1220, 520, lerp(1.0, 1.8, eio(clamp(st / 2))))
        timeline_bar(c, st, play=0.65)
        c.restore()
        k = pop(st, 1.0)
        if k > 0:
            big(c, '1 MINUTE MISSING', 240, int(110 * k), RED)

    def Cq(c, t, st):
        vgrad(c, ['#141a2c', '#07090f'])
        text(c, 'NIGHTLY RESET?', 960, 420, 120, 'anton', '#ffffff', eout(st / 0.3))
        if st > 1.0:
            stamp(c, 'NOBODY BUYS IT', 960, 640, st - 1.0, size=90, color=RED, rot=-6)

    def D(c, t, st):
        vgrad(c, ['#10131c', '#05070d'])
        timeline_bar(c, st, gap_fill=eout(clamp(st / 1.5)), play=0.62)
        k = pop(st, 0.6)
        if k > 0:
            pill(c, 'FULLER VERSION RELEASED', 960, 300, int(52 * k) + 1, bg=GREEN)

    def E(c, t, st):
        jail(c, st, glow=0.6)
        rrect(c, 300, 640, 640, 700, 6, P('#6a5240'))
        x = lerp(500, 1500, clamp(st / 5))
        person(c, x, 880, 320, body='#4c5a6e', pose=pose_walk(st), shadow=True)
        clock(c, 1650, 200, 90, 11, 59)
        for i in range(4):
            c.drawRect(skia.Rect(40, 40 + i * 4, W - 40, 42 + i * 4), P('#ffffff', 0.04))

    def F(c, t, st):
        desk(c, st)
        notebook(c, 960, 430, 1.05, [('Clue 5: jail night', 'MESSY', RED, -1), ('Clue 6: missing minute', 'SOLVED', GREEN, 0.3)], st)
        pen(c, 1200, 470, st)

    shots = [(0, A), (C.cut(2), B), (C.cut(4), Cq), (C.cut(5), D), (C.cut(7), E), (C.cut(9), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= L8 THE AUTOPSY FIGHT =======================
def scene_autopsy(C):
    def A(c, t, st):
        vgrad(c, ['#dfe6ee', '#b9c4d2'])
        c.drawRect(skia.Rect(0, 820, W, H), P('#9aa6b5'))
        doctor(c, 620, 880, 420, st)
        doctor(c, 1300, 880, 420, st, flip=True)
        text(c, 'SAME CASE', 960, 200, 80, 'anton', NAVY, eout(st / 0.4))

    def B(c, t, st):
        vgrad(c, ['#dfe6ee', '#b9c4d2'])
        c.drawRect(skia.Rect(0, 820, W, H), P('#9aa6b5'))
        doctor(c, 620, 880, 420, st)
        speech(c, 620, 330, 'SUICIDE', eout(st / 0.3), color=NAVY, tcol='#ffffff')
        pill(c, 'NYC MEDICAL EXAMINER', 760, 150, 40, bg='#ffffff', fg=NAVY)

    def Cq(c, t, st):
        vgrad(c, ['#dfe6ee', '#b9c4d2'])
        c.drawRect(skia.Rect(0, 820, W, H), P('#9aa6b5'))
        doctor(c, 1300, 880, 420, st, flip=True)
        speech(c, 1300, 330, 'MORE LIKE HOMICIDE', eout(st / 0.3), color=RED, tcol='#ffffff')
        pill(c, "HIRED BY EPSTEIN'S BROTHER", 1300, 150, 40, bg='#ffffff', fg=NAVY)
        if st > 2.4:
            text(c, '"not conclusive"', 1300, 560, 44, 'black', NAVY, clamp((st - 2.4) / 0.4))

    def D(c, t, st):
        vgrad(c, ['#141a2c', '#07090f'])
        k1 = pop(st, 0.1)
        k2 = pop(st, 0.4)
        if k1 > 0:
            card(c, 620, 440, 520, 300, 'SUICIDE', ['= he died'], a=k1, rot=-2)
        if k2 > 0:
            card(c, 1300, 440, 520, 300, 'MURDER', ['= he died'], a=k2, rot=2)
        if st > 1.4:
            stamp(c, 'NEITHER SAYS ALIVE', 960, 820, st - 1.4, size=84, color=YEL, rot=-3)

    shots = [(0, A), (C.cut(1), B), (C.cut(3), Cq), (C.cut(6), D)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= L9 THE INVESTIGATIONS =======================
def scene_verdict(C):
    labels = ['FBI', 'MEDICAL EXAMINER', 'DOJ WATCHDOG']

    def A(c, t, st):
        cork(c)
        for i, lab in enumerate(labels):
            k = pop(st, 0.2 + i * 0.4)
            if k > 0:
                card(c, 400 + i * 560, 440, 440, 320, lab, None, a=k, rot=(i - 1) * 2)

    def B(c, t, st):
        cork(c)
        for i, lab in enumerate(labels):
            card(c, 400 + i * 560, 440, 440, 320, lab, None, rot=(i - 1) * 2)
            t0 = [C.L(1), C.L(2), C.L(3)][i] - (t - st)
            if st > t0:
                stamp(c, ['NO CRIME', 'SUICIDE', 'NO CONFLICT'][i], 400 + i * 560, 500, st - t0, size=64, color=RED, rot=-8)

    def Cq(c, t, st):
        vgrad(c, ['#141a2c', '#07090f'])
        big(c, 'MESSY NIGHT.', 300, 110, '#ffffff', eout(st / 0.3))
        big(c, 'CARELESS GUARDS.', 470, 110, '#ffffff', eout((st - 0.6) / 0.3))
        big(c, 'ONE DEAD MAN.', 640, 110, YEL, eout((st - 1.2) / 0.3))

    def D(c, t, st):
        draw_img(c, cached('sky', _sky), 0, 0)
        c.drawRect(skia.Rect(0, 640, W, H), P('#6b9a5a'))
        palm(c, 300, 660, 1.0, math.sin(st))
        person(c, 960, 900, 420, body='#203a72', shadow=True, pose=dict(rarm=120 + 15 * math.sin(st * 4), rarm2=150))
        k = pop(st, 0.4)
        if k > 0:
            speech(c, 960, 300, '"I\'m so not Jeffrey Epstein"', k, color='#ffffff')

    def E(c, t, st):
        draw_img(c, cached('sky', _sky), 0, 0)
        c.drawRect(skia.Rect(0, 640, W, H), P('#6b9a5a'))
        person(c, 760, 900, 420, body='#203a72', shadow=True, pose=dict(rarm=150, rarm2=170))
        k = pop(st, 0.3)
        if k > 0:
            c.save()
            c.translate(1320, 420)
            c.scale(k, k)
            rrect(c, -300, -150, 300, 150, 20, P('#ffffff'))
            text(c, 'PETE', 0, -20, 90, 'anton', RED)
            text(c, 'FOR MAYOR?', 0, 80, 70, 'anton', NAVY)
            c.drawRect(skia.Rect(-10, 150, 10, 420), P('#8a8f98'))
            c.restore()

    shots = [(0, A), (C.cut(1), B), (C.cut(4), Cq), (C.cut(5), D), (C.cut(7), E)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= L10 THE PAPER TRAIL =======================
def scene_paper(C):
    def party_tv(st):
        def f(c2, w, h):
            vgrad(c2, ['#3a2252', '#1a0f2a'], x1=w, y1=h)
            for i in range(8):
                c2.drawCircle(60 + i * (w - 120) / 7, 60, 12, P(['#ffd166', '#ff6b9a', '#6bd4ff'][i % 3], 0.8))
            c2.save()
            c2.scale(w / W, h / H)
            person(c2, 760, 1000, 520, body='#2a2a32', shadow=True, pose=dict(rarm=70 + 20 * math.sin(st * 3), rarm2=90))
            person(c2, 1180, 1000, 500, body='#c0397a', flip=True, shadow=True, pose=dict(rarm=70, rarm2=90))
            c2.restore()
            text(c2, '2011', w - 90, h - 40, 60, 'anton', '#ffffff', 0.9)
        return f

    def A(c, t, st):
        vgrad(c, ['#10131c', '#05070d'])
        tv(c, 960, 430, 1000, 560, st, party_tv(st))

    def B(c, t, st):
        vgrad(c, ['#10131c', '#05070d'])
        c.save()
        cam(c, 960, 430, lerp(1.0, 1.25, st / 6))
        tv(c, 960, 430, 1000, 560, st, party_tv(st))
        c.restore()
        pill(c, 'REAL HOUSEWIVES OF NYC', 960, 820, 46, bg=NAVY)

    def Cq(c, t, st):
        vgrad(c, ['#141a2c', '#07090f'])
        x0, x1, y = 200, 1720, 520
        c.drawLine(x0, y, x1, y, P('#ffffff', stroke=8))
        marks = [(2011, 'PETE ON TV'), (2019, 'EPSTEIN DIES'), (2026, 'HIGHWAY CLIP')]
        for i, (yr, lab) in enumerate(marks):
            k = pop(st, 0.2 + i * 0.5)
            if k <= 0:
                continue
            x = lerp(x0, x1, (yr - 2009) / 19)
            c.drawCircle(x, y, 22 * k, P(YEL if i != 1 else RED))
            text(c, str(yr), x, y - 60, 60, 'anton', '#ffffff', k)
            text(c, lab, x, y + 90, 38, 'black', YEL if i != 1 else RED, k)

    def D(c, t, st):
        vgrad(c, ['#141a2c', '#07090f'])
        person(c, 640, 860, 440, body='#2a2a32', shadow=True)
        person(c, 1280, 860, 440, body='#4a4a52', shadow=True, flip=True)
        text(c, 'TWO MEN', 960, 220, 100, 'anton', '#ffffff', eout(st / 0.3))
        text(c, 'TWO LIVES', 960, 340, 100, 'anton', YEL, eout((st - 0.5) / 0.3))

    def E(c, t, st):
        cork(c)
        card(c, 640, 440, 520, 340, 'SYRACUSE', ['class of 1977'], a=eout(st / 0.3), rot=-2)
        card(c, 1280, 440, 520, 340, 'COLLEGE TENNIS', ['his own record'], a=eout((st - 0.3) / 0.3), rot=2)

    def F(c, t, st):
        desk(c, st, 1.2)
        notebook(c, 960, 420, 1.0, [('Clue 1-4', 'NOT HIM', GREEN, -1), ('Clue 5-8', 'HE DIED', GREEN, -1),
                                    ('Clue 9: 2011 TV', 'TWO MEN', GREEN, 0.2)], st, title='VERDICT')
        if st > 1.0:
            stamp(c, 'NOT EPSTEIN', 960, 800, st - 1.0, size=110, color=RED, rot=-5)

    shots = [(0, A), (C.cut(1), B), (C.cut(3), Cq), (C.cut(5), D), (C.cut(6), E), (C.cut(7), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= CLOSE =======================
NAMES = ['The Clip', 'The Face', 'The Name', 'Palm Beach', 'The Connection', 'Jail Night', 'Missing Minute',
         'Autopsy Fight', 'Investigations', 'Paper Trail']


def scene_close(C):
    def A(c, t, st):
        vgrad(c, ['#141a2c', '#07090f'])
        text(c, 'WHICH CLUE ALMOST FOOLED YOU?', 960, 170, 84, 'anton', '#ffffff', eout(st / 0.4), shadow=0.5)
        hot = (5, 6)
        for i, nm in enumerate(NAMES):
            r_, c_ = divmod(i, 5)
            x, y = 240 + c_ * 360, 270 + r_ * 240
            k = pop(st, 0.2 + i * 0.07, 0.35)
            if k <= 0:
                continue
            c.save()
            c.translate(x, y + 100)
            c.scale(k, k)
            on = i in hot
            rrect(c, -160, -110, 160, 110, 20, P(YEL if on else '#16213f'))
            text(c, str(i + 1), 0, 10, 110, 'anton', '#14254f' if on else YEL)
            text(c, nm.upper(), 0, 80, fit(nm.upper(), 26, 290, 'black'), 'black', '#14254f' if on else '#ffffff')
            c.restore()
        if st > 1.4:
            k = back((st - 1.4) / 0.35)
            c.save()
            c.translate(960, 812)
            c.scale(k, k)
            rrect(c, -330, -60, 330, 50, 30, P('#ffffff'))
            text(c, 'COMMENT YOUR LEVEL', 0, 14, 48, 'black', '#14254f')
            c.restore()

    def B(c, t, st):
        vgrad(c, ['#7fc3ff', '#ffe9c9'], x1=W, y1=800)
        c.drawRect(skia.Rect(0, 800, W, H), P('#5aa05c'))
        c.drawCircle(1700, 180, 80, P('#fff1c4'))
        rrect(c, 1360, 560, 1640, 800, 10, P('#f6d36b'))
        rrect(c, 1340, 520, 1660, 580, 10, P('#e0463d'))
        text(c, 'LEMONADE', 1500, 690, 44, 'black', '#14254f')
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
        fill(c, '#000000', ss(C.dur - 0.9, C.dur, t))

    shots = [(0, A), (C.cut(1), B)]
    return lambda c, t: run_shots(c, t, shots)


BUILDERS = dict(open=scene_open, clip=scene_clip, face=scene_face, name=scene_name, house=scene_house,
                connection=scene_connection, jail=scene_jail, minute=scene_minute, autopsy=scene_autopsy,
                verdict=scene_verdict, paper=scene_paper, close=scene_close)
