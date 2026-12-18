"""Episode 6 sound cues. Loaded by engine/mix.py.

L(scene, i) = start time (s) of line i in that scene, D(scene, i) = its duration.
A level scene starts 1.2 s before its first line (0.6 s for the cold open); shots cut 0.12 s before a line starts.
Level whooshes/booms, the title boom and fact-card dings are added automatically; only extras are listed here.
"""


def DRIVE(L, D):
    # double-time hats: the first flight, and the answer coming back from inside the dream
    return [(L('fly', 1), L('fly', 6)), (L('talk', 3), L('talk', 5))]


def STOPS(L, D):
    # silent beats before the door opens and before "Awake."
    return [(L('door', 9) - 0.45, L('door', 9) + 0.05), (L('fly', 7) - 0.4, L('fly', 7) + 0.05)]


def cues(m):
    L, D, put = m.L, m.D, m.put

    def at(sid, i, frac=0.0):
        return L(sid, i) + D(sid, i) * frac

    # cold open: the question from the sky, the eye swings, the answer
    put(m.whoosh(1.0, 0.5), L('open', 1) - 0.2, 0.45)
    for k in range(4):
        put(m.beep(660 if k % 2 == 0 else 880, 0.06), L('open', 4) + 0.15 + k * 0.32, 0.3)
    put(m.ding(1568), L('open', 5), 0.55)
    put(m.whoosh(1.2, 0.7), L('open', 6) - 0.2, 0.5)

    # level 1: the pudding floor, the hallway melting, Kit snoring
    put(m.splash(), at('first', 1, 0.6), 0.45)
    put(m.whoosh(1.4, 0.6), at('first', 5, 0.35), 0.55)
    put(m.rumble(1.2), L('first', 6) + 0.3, 0.3)

    # level 2: the notebook lands, the morning alarm
    put(m.clunk(), L('journal', 1) + 0.4, 0.55)
    for k in range(3):
        put(m.beep(1320, 0.12), at('journal', 7, 0.5) + k * 0.3, 0.35)

    # level 3: the watch beeps, the study result drops
    for k in range(2):
        put(m.beep(2093, 0.05), L('checks', 2) + 0.1 + k * 0.18, 0.3)
    put(m.buzz(0.35), at('checks', 7, 0.6), 0.45)

    # level 4: the 3 a.m. alarm, 17%, almost half
    for k in range(4):
        put(m.beep(1046, 0.18), L('alarm', 0) + 0.6 + k * 0.4, 0.4)
    put(m.popfx(), at('alarm', 5, 0.75), 0.55)
    put(m.ding(1568), at('alarm', 7, 0.7), 0.5)

    # level 5: the jump, the sky, the yell and waking up
    put(m.whoosh(1.0, 1.0), at('fly', 1, 0.7), 0.6)
    put(m.whoosh(1.6, 0.8), L('fly', 2), 0.45)
    put(m.boom(1.2), L('fly', 7) - 0.05, 0.65)

    # level 6: the world swap, the 50% reveal
    put(m.whoosh(0.9, 0.9), at('director', 1, 0.55), 0.5)
    put(m.whoosh(0.9, 0.9), at('director', 2, 0.4), 0.5)
    put(m.popfx(), at('director', 5, 0.6), 0.55)

    # level 7: the breathing, waking up gasping, the door opening
    put(m.rumble(D('door', 2) + 1.0), L('door', 2) - 0.1, 0.4)
    put(m.boom(1.2), at('door', 3, 0.7), 0.55)
    put(m.clunk(), L('door', 9) + 0.1, 0.6)
    put(m.ding(1046, 2.0), at('door', 9, 0.55), 0.45)

    # level 8: swish, miss, swish, and the coin in the cup
    put(m.whoosh(0.5, 1.2), L('practice', 3), 0.45)
    put(m.clunk(), at('practice', 3, 0.45), 0.5)
    put(m.whoosh(0.5, 1.2), at('practice', 3, 0.75), 0.45)
    put(m.ding(1760), at('practice', 4, 0.8), 0.4)
    put(m.buzz(0.25), L('practice', 8) - 0.05, 0.45)

    # level 9: the signal on the screen, the brain lights up
    for k in range(4):
        put(m.beep(440 if k % 2 == 0 else 550, 0.08), L('lab', 5) + 0.2 + k * 0.35, 0.3)
    put(m.whoosh(1.2, 0.8), at('lab', 6, 0.5), 0.45)

    # level 10: the voice, the answer, 29 of 158, Kit's text
    put(m.whoosh(1.0, 0.5), L('talk', 3) - 0.2, 0.5)
    for k in range(4):
        put(m.beep(660 if k % 2 == 0 else 880, 0.06), L('talk', 4) + 0.1 + k * 0.3, 0.3)
    put(m.ding(1568), at('talk', 4, 0.85), 0.55)
    put(m.boom(1.4), L('talk', 8) - 0.05, 0.6)
    put(m.buzz(0.25), L('talk', 10) - 0.1, 0.45)

    # close
    put(m.popfx(), L('close', 1), 0.5)
    put(m.buzz(0.3), L('close', 2) + 0.3, 0.45)
