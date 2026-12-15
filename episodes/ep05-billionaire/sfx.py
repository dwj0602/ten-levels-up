"""Episode 5 sound cues. Loaded by engine/mix.py.

L(scene, i) = start time (s) of line i in that scene, D(scene, i) = its duration.
A level scene starts 1.2 s before its first line (0.6 s for the cold open); shots cut 0.12 s before a line starts.
Level whooshes/booms, the title boom and fact-card dings are added automatically; only extras are listed here.
"""


def DRIVE(L, D):
    # double-time hats: the opening bell to "officially a billionaire", and the trillion reveal
    return [(L('bell', 3), L('bell', 7)), (L('top', 5), L('top', 6))]


def STOPS(L, D):
    # a silent beat before the open loop pays off ("A trillion dollars.")
    return [(L('top', 5) - 0.45, L('top', 5) + 0.05)]


def cues(m):
    L, D, put = m.L, m.D, m.put

    def at(sid, i, frac=0.0):
        return L(sid, i) + D(sid, i) * frac

    def s0(sid):
        return L(sid, 0) - 1.2

    # cold open: phone buzz, counter ticking up, flashback whoosh, the taped dollar, the ladder
    for k in range(3):
        put(m.buzz(0.18), L('open', 0) - 0.5 + k * 0.28, 0.45)
    for k in range(8):
        put(m.beep(1320 + k * 60, 0.04), at('open', 0, 0.35) + k * 0.2, 0.25)
    put(m.ding(1568), at('open', 0, 0.8), 0.6)
    put(m.whoosh(1.0, 0.8), L('open', 2) - 0.25, 0.6)
    put(m.ding(1046, 1.2), L('open', 3) + 0.1, 0.5)
    put(m.rumble(D('open', 4) + 1.4), L('open', 4) - 0.1, 0.35)
    put(m.popfx(), L('open', 5) - 0.05, 0.7)

    # level 1: LOSING MONEY stamp, price tags, empty cash box, the move, cups, the tape, 31 YEARS
    put(m.clunk(), s0('lemonade') + 1.3, 0.7)
    put(m.popfx(), L('lemonade', 1) + 0.2, 0.6)
    put(m.buzz(0.3), at('lemonade', 1, 0.45), 0.5)
    put(m.clunk(), L('lemonade', 2) + 1.8, 0.6)
    put(m.clunk(), at('lemonade', 2, 0.82), 0.7)
    put(m.whoosh(1.4, 0.6), L('lemonade', 3) + 1.1, 0.5)
    for k in range(10):
        put(m.beep(1568, 0.04), L('lemonade', 4) + k * 0.2, 0.25)
    put(m.popfx(), L('lemonade', 5) + 0.9, 0.6)
    put(m.boom(1.2), L('lemonade', 8) - 0.05, 0.6)

    # level 2: $10 tags, the squeak, camera flashes, SOLD, $80, counting bills
    for k in range(3):
        put(m.popfx(), L('bikes', 1) + 0.08 + k * 0.4, 0.5)
    for k in range(3):
        put(m.beep(2400 - k * 300, 0.12), L('bikes', 2) + 0.2 + k * 0.45, 0.3)
    put(m.popfx(), L('bikes', 3) + 1.5, 0.5)
    put(m.popfx(), L('bikes', 3) + 2.9, 0.5)
    put(m.clunk(), at('bikes', 4, 0.25), 0.7)
    put(m.ding(1760), at('bikes', 4, 0.3), 0.5)
    put(m.clunk(), L('bikes', 5) + 0.3, 0.6)
    for k in range(3):
        put(m.popfx(), L('bikes', 6) + k * 0.75, 0.35)
    put(m.ding(1318), at('bikes', 9, 0.62), 0.5)

    # level 3: camera snap, zero downloads, the viral climb, servers melting
    put(m.popfx(), at('dorm', 1, 0.3), 0.6)
    put(m.ding(1568), at('dorm', 1, 0.75), 0.5)
    put(m.buzz(0.4), L('dorm', 2) + 0.2, 0.5)
    put(m.whoosh(1.6, 1.0), L('dorm', 7) - 0.1, 0.6)
    put(m.crackle(D('dorm', 8) + 0.6), at('dorm', 8, 0.5), 0.35)
    put(m.buzz(0.6), at('dorm', 8, 0.7), 0.5)

    # level 4: NO, forty crosses, the guess, the money landing
    put(m.clunk(), at('pitch', 2, 0.12), 0.7)
    for k in range(8):
        put(m.beep(330 - k * 10, 0.05), L('pitch', 3) + 0.4 + k * 0.25, 0.25)
    put(m.popfx(), L('pitch', 5), 0.5)
    put(m.popfx(), L('pitch', 5) + 0.4, 0.5)
    put(m.boom(1.2), L('pitch', 6) - 0.05, 0.6)
    put(m.ding(1568), at('pitch', 9, 0.55), 0.5)
    for k in range(6):
        put(m.beep(1046 + k * 80, 0.05), L('pitch', 10) + k * 0.18, 0.3)

    # level 5: rent houses, payday, the warning, the phone ringing
    for k in range(6):
        put(m.popfx(), s0('team') + 0.4 + k * 0.2, 0.25)
    put(m.clunk(), at('team', 1, 0.6), 0.6)
    put(m.clunk(), s0('team') + (L('team', 4) - s0('team')) + 1.4, 0.6)
    put(m.buzz(0.5), at('team', 7, 0.4), 0.55)
    for k in range(3):
        put(m.beep(1320, 0.25), L('team', 8) + k * 0.7, 0.4)
        put(m.beep(1046, 0.25), L('team', 8) + k * 0.7 + 0.3, 0.4)

    # level 6: the check slides in, cash, the choice, NO, the fire, the crash
    put(m.whoosh(0.8, 0.9), L('offer', 0) - 1.1, 0.6)
    put(m.ding(1568), L('offer', 0) - 1.2 + 1.2, 0.45)
    put(m.popfx(), at('offer', 1, 0.75), 0.5)
    put(m.boom(1.4), L('offer', 7) - 0.05, 0.7)
    put(m.crackle(D('offer', 8) + 0.3), L('offer', 8), 0.45)
    put(m.rumble(2.2), L('offer', 9) + 0.6, 0.55)
    put(m.clunk(), L('offer', 9) + 1.0, 0.7)

    # level 7: calls going unanswered, GONE, the box, the email
    for k in range(4):
        put(m.beep(440, 0.4), L('crash', 1) + 0.2 + k * 0.7, 0.3)
    put(m.whoosh(0.9, 0.5), at('crash', 2, 0.7), 0.5)
    put(m.clunk(), at('crash', 4, 0.5), 0.5)
    put(m.ding(1318), L('crash', 8) + 0.9, 0.55)
    put(m.ding(1760, 2.0), L('crash', 9) + 0.25, 0.5)

    # level 8: confetti, the horn, the unicorn count, Jo's text
    put(m.popfx(), L('unicorn', 0) + 1.6, 0.6)
    put(m.ding(2093, 1.8), at('unicorn', 2, 0.65), 0.5)
    for k in range(6):
        put(m.beep(1568 + k * 40, 0.04), at('unicorn', 3, 0.55) + k * 0.15, 0.25)
    put(m.buzz(0.25), L('unicorn', 7) - 0.1, 0.45)
    put(m.buzz(0.25), L('unicorn', 7) + 0.25, 0.45)
    put(m.popfx(), L('unicorn', 8) + 0.4, 0.4)
    put(m.popfx(), L('unicorn', 8) + 1.0, 0.4)
    put(m.boom(1.2), at('unicorn', 9, 0.75), 0.55)

    # level 9: the opening bell, the jump, a billion by lunch, Jo's message
    ring = at('bell', 3, 0.45)
    put(m.ding(784, 3.0), ring, 0.75)
    put(m.ding(1175, 2.4), ring + 0.02, 0.45)
    put(m.boom(1.6), ring, 0.6)
    put(m.whoosh(0.8, 1.0), L('bell', 5) - 0.1, 0.5)
    put(m.ding(1568), L('bell', 7), 0.5)
    put(m.buzz(0.25), L('bell', 8) + 0.1, 0.45)
    put(m.popfx(), L('bell', 9) + 0.25, 0.5)

    # level 10: the fortune, the trillion, the hourglass, the photo, Jo's reply
    for k in range(8):
        put(m.beep(1320 + k * 60, 0.04), L('top', 1) + k * 0.2, 0.25)
    put(m.boom(1.8), L('top', 5) + 0.05, 0.75)
    put(m.popfx(), L('top', 8), 0.5)
    put(m.popfx(), at('top', 9, 0.45), 0.6)
    put(m.ding(1318), L('top', 10) + 0.3, 0.5)

    # close
    put(m.popfx(), L('close', 1), 0.5)
    put(m.whoosh(1.2, 0.6), L('close', 2) - 0.2, 0.5)
