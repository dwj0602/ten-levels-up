"""Extra Short x01 sound cues (Level 10 of a pro gamer). Loaded by engine/mix.py."""


def DRIVE(L, D):
    return [(L('c1', 4), L('c1', 5))]


ARP_QUIET = ('c1', 8)


def cues(m):
    L, D, put = m.L, m.D, m.put
    cut = lambda sid, i: L(sid, i) - 0.12  # noqa: E731

    put(m.boom(), L('c1', 0) + 1.7, 0.45)          # banner
    put(m.whoosh(0.8), L('c1', 1) - 0.1, 0.45)     # LEVEL 10
    put(m.whoosh(0.9), cut('c1', 2), 0.4)
    for k in range(5):
        put(m.beep(1320, 0.08), L('c1', 2) + 0.4 + k * 0.4, 0.15)   # counter ticks
    put(m.popfx(), L('c1', 3) - 0.1, 0.5)          # speech bubble
    put(m.whoosh(1.0), cut('c1', 4), 0.45)
    put(m.clunk(), L('c1', 4) + 1.8, 0.5)          # lights go down
    put(m.popfx(), L('c1', 5) + 0.2, 0.45)         # question mark
    put(m.boom(), L('c1', 6) + 1.8, 0.5)           # counter lands
    put(m.whoosh(0.7), cut('c1', 7), 0.4)
    put(m.boom(), cut('c1', 8) + 0.1, 0.45)        # here's the catch
    put(m.whoosh(0.6), cut('c1', 9), 0.4)
    put(m.ding(), L('c1', 10) + 1.4, 0.3)
    put(m.popfx(), L('c1', 11) + 0.3, 0.45)
    put(m.popfx(), L('c1', 11) + 0.7, 0.45)
