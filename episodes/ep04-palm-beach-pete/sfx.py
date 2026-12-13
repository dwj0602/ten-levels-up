"""Episode 4 sound cues. Loaded by engine/mix.py.

L(scene, i) = start time (s) of line i in that scene, D(scene, i) = its duration.
Level whooshes/booms, the title boom and fact-card dings are added automatically; only extras are listed here.
"""


def DRIVE(L, D):
    # kick/hat drive under the viral view counter and the missing-minute reveal
    return [(L('open', 0), L('open', 1)), (L('minute', 5), L('minute', 7))]


# the arpeggio drops out for the verdict and comes back with the close
ARP_QUIET = ('paper', 7)


def cues(m):
    L, D, put = m.L, m.D, m.put

    def at(sid, i, frac=0.0):
        return L(sid, i) + D(sid, i) * frac

    # cold open: highway, comment pops, the board of clues, the stamp
    put(m.whoosh(1.2, 0.5), L('open', 0) - 0.3, 0.5)
    for k in range(6):
        put(m.popfx(), L('open', 1) - 0.12 + 0.15 + k * 0.2)
    put(m.clunk(), L('open', 3) - 0.12 + 1.6, 0.7)

    # level 1: the clip goes viral
    put(m.whoosh(1.0, 0.6), L('clip', 0) + 0.2, 0.5)
    for k in range(6):
        put(m.beep(1100 + k * 80, 0.05), L('clip', 4) + k * 0.3, 0.3)

    # level 2: the face, WEAK
    put(m.buzz(0.3), at('face', 7, 0.25), 0.5)

    # level 3: the name card, the paper trail string
    put(m.popfx(), L('name', 2) + 0.1)
    put(m.ding(1318), L('name', 6) + 0.2, 0.6)

    # level 4: the mansion falls
    put(m.rumble(1.6), L('house', 6) + 0.2, 0.6)

    # level 5: two people, one room
    put(m.clunk(), L('connection', 7) + 0.1, 0.7)

    # level 6: the jail night
    put(m.rumble(3.0), L('jail', 1) - 0.5, 0.4)
    for k in range(5):
        put(m.beep(880, 0.05), L('jail', 3) + k * 0.5, 0.25)
    put(m.clunk(), at('jail', 4, 0.6), 0.7)

    # level 7: the missing minute
    put(m.crackle(1.0), L('minute', 2) + 0.4, 0.5)
    put(m.ding(1568), L('minute', 7) + 0.2, 0.7)

    # level 8: the two doctors
    put(m.popfx(), L('autopsy', 1) + 0.4)
    put(m.popfx(), L('autopsy', 3) + 0.4)
    put(m.clunk(), at('autopsy', 8, 0.7), 0.8)

    # level 9: three stamps
    for i in (1, 2, 3):
        put(m.clunk(), L('verdict', i) + 0.15, 0.75)

    # level 10: the 2011 tape, the verdict stamp
    put(m.whoosh(0.8, 0.9), L('paper', 1) - 0.2, 0.5)
    put(m.boom(1.4), at('paper', 8, 0.35), 0.7)
    put(m.clunk(), at('paper', 8, 0.4), 0.9)
    put(m.ding(1568, 2.0), at('paper', 8, 0.45), 0.7)

    # close
    put(m.popfx(), L('close', 1))
    put(m.popfx(), L('close', 2) + 0.8)
