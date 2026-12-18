"""Episode 7 sound cues. Loaded by engine/mix.py.

L(scene, i) = start time (s) of line i in that scene, D(scene, i) = its duration.
Level whooshes/booms, the title boom and fact-card dings are added automatically; only extras are listed here.
"""


def DRIVE(L, D):
    # double-time hats: the racing first night, and the search for the lost bag
    return [(L('ferda', 0), L('ferda', 5)), (L('paycheck', 9), L('paycheck', 10))]


def STOPS(L, D):
    # silence before "He didn't wake up." and before "The end."
    return [(L('fired', 6) - 0.5, L('fired', 6) + 0.05), (L('call', 7) - 0.45, L('call', 7) + 0.05)]


def cues(m):
    L, D, put = m.L, m.D, m.put

    def at(sid, i, frac=0.0):
        return L(sid, i) + D(sid, i) * frac

    # cold open: things gone, one by one
    for k, f in enumerate((0.0, 0.3, 0.62)):
        put(m.clunk(), at('open', 2, f) + 0.45, 0.45)
    put(m.whoosh(1.2, 0.7), L('open', 6) - 0.2, 0.5)

    # level 1: rewind, the fryer timer, the burned basket
    put(m.whoosh(0.8, 0.9), L('fryer', 1), 0.5)
    for k in range(3):
        put(m.beep(1046, 0.12), at('fryer', 3, 0.5) + k * 0.25, 0.35)
    put(m.buzz(0.3), at('fryer', 3, 0.6), 0.35)

    # level 2: the group chat pings, the crash
    for k in range(4):
        put(m.beep(1568, 0.05), L('ferda', 2) + 0.2 + k * 0.5, 0.3)
    put(m.rumble(1.2), L('ferda', 5), 0.4)

    # level 3: the car pulls up at close, 19%
    put(m.rumble(1.4), L('weekends', 1) + 0.2, 0.35)
    put(m.popfx(), L('weekends', 7), 0.55)

    # level 4: SOLD, the frantic search
    put(m.clunk(), at('paycheck', 6, 0.55), 0.5)
    for k in range(3):
        put(m.clunk(), at('paycheck', 9, 0.25 + k * 0.25), 0.35)

    # level 5: the heartbeat at night
    for k in range(6):
        put(m.boom(0.25), L('writeup', 4) + 0.3 + k * 0.43, 0.3)

    # level 6: the bus in the rain
    put(m.rumble(1.6), L('car', 6) + 1.0, 0.4)

    # level 8: FIRED stamp
    put(m.clunk(), L('fired', 0) + 1.2, 0.6)

    # level 9: 31,700, the plug pulls in
    put(m.boom(1.0), L('booth', 6), 0.55)
    put(m.rumble(1.4), L('booth', 9) + 0.8, 0.4)

    # level 10: the slam, the run, the storybook end, then the dial tones
    put(m.boom(1.0), L('call', 1), 0.6)
    put(m.whoosh(1.4, 0.8), at('call', 2, 0.45), 0.5)
    put(m.ding(2093), L('call', 6) + 0.2, 0.45)
    for k in range(10):
        put(m.beep([941, 1209, 1336, 1477][k % 4], 0.07), L('call', 9) + 0.4 + k * 0.16, 0.25)
