"""Extra Short x02 sound cues (Level 10 of a scientist: the Nobel call). Loaded by engine/mix.py."""


def DRIVE(L, D):
    return [(L('c1', 7), L('c1', 8))]


ARP_QUIET = ('c1', 11)


def cues(m):
    L, D, put = m.L, m.D, m.put
    cut = lambda sid, i: L(sid, i) - 0.12  # noqa: E731

    # the phone buzzing at 2 AM
    for k in range(6):
        put(m.buzz(), L('c1', 0) + 0.5 + k * 0.5, 0.25)
    put(m.whoosh(0.8), L('c1', 1) - 0.1, 0.45)     # LEVEL 10
    for k in range(3):
        put(m.buzz(), L('c1', 2) + 0.4 + k * 0.6, 0.2)
    put(m.popfx(), L('c1', 3) + 0.3, 0.5)          # speech bubble
    put(m.ding(), L('c1', 3) + 1.6, 0.25)          # the globe lights up
    put(m.whoosh(1.0), cut('c1', 4), 0.45)
    put(m.popfx(), L('c1', 4) + 0.8, 0.4)          # GUESS
    put(m.boom(), L('c1', 5) + 0.02, 0.55)         # 58
    put(m.whoosh(0.7), cut('c1', 6), 0.4)
    for k in range(12):
        put(m.clunk(), L('c1', 6) + 0.3 + k * 0.22, 0.18)   # the failed runs
    put(m.whoosh(0.9), cut('c1', 7), 0.45)
    put(m.boom(), L('c1', 7) + 2.6, 0.45)          # counter lands
    put(m.popfx(), L('c1', 8) + 0.1, 0.45)         # medal
    put(m.popfx(), L('c1', 8) + 0.7, 0.45)         # diploma
    put(m.whoosh(0.8), cut('c1', 9), 0.4)
    put(m.clunk(), L('c1', 9) + 2.1, 0.45)         # split three ways
    put(m.whoosh(0.8), cut('c1', 10), 0.4)
    put(m.boom(), L('c1', 10) + 1.7, 0.5)          # 125 YEARS
    put(m.ding(), L('c1', 11) + 1.2, 0.35)
