"""Episode 2 sound cues. Loaded by engine/mix.py.

L(scene, i) = start time (s) of line i in that scene, D(scene, i) = its duration.
A scene starts 1.5 s before its first line (0.6 s for the cold open).
Level whooshes/booms, the title boom and fact-card dings are added automatically; only extras are listed here.
"""


def DRIVE(L, D):
    # kick/hat drive under the record attempt and the final descent
    return [(L('limit', 4), L('limit', 6)), (L('bottom', 0), L('bottom', 1) + 0.5)]


# the music arpeggio drops out at touchdown on the bottom
ARP_QUIET = ('bottom', 7)


def cues(m):
    L, D, put = m.L, m.D, m.put
    # cold open: sub hum, hull creak under pressure, splash into the pool flashback
    put(m.rumble(D('open', 0) + 1.5), L('open', 0) - 0.3, 0.6)
    put(m.clunk(), L('open', 3) + 0.1, 0.7)
    put(m.clunk(), L('open', 3) + 0.6, 0.5)
    put(m.splash(), L('open', 4) + 0.1, 0.6)
    # level 1: first breath, ear pop, scuba card
    put(m.whoosh(0.9, 0.7), L('pool', 3) + 0.05, 0.7)
    put(m.popfx(), L('pool', 7) + D('pool', 7) * 0.45, 1.0)
    put(m.popfx(), L('pool', 8) + 0.1)
    # level 2: backward roll splash, "Rude."
    put(m.splash(), L('reef', 0) - 0.55, 0.9)
    put(m.popfx(), L('reef', 4) + D('reef', 4) * 0.72)
    # level 3: clanking tanks, "Longer."
    for k in range(4):
        put(m.clunk(), L('deep', 4) - 0.12 + k / 2.8, 0.6)
    put(m.ding(1175), L('deep', 8), 0.8)
    # level 4: welding arcs, "Suit up."
    put(m.crackle(D('school', 0) + 1.5), L('school', 0) - 1.4, 0.8)
    put(m.crackle(D('school', 5) + 0.4), L('school', 5) - 0.1, 0.8)
    put(m.clunk(), L('school', 9) + D('school', 9) * 0.7, 0.7)
    # level 5: helicopter, soda cap, "Snacks / Leaving"
    put(m.rumble(D('offshore', 1) + 0.6), L('offshore', 1) - 0.2, 0.5)
    put(m.splash(), L('offshore', 4) - 0.12 + 1.6, 0.6)
    put(m.popfx(), L('offshore', 7))
    put(m.buzz(), L('offshore', 7) + D('offshore', 7) * 0.5)
    # level 6: diving bell, squeaky helium voice, airlock
    put(m.clunk(), L('sat', 5) + 0.1, 0.7)
    for k in range(3):
        put(m.beep(1760 + 220 * k, 0.12), L('sat', 7) + 0.2 + k * 0.18, 0.6)
    put(m.clunk(), L('sat', 8) + 1.5, 0.6)
    # level 7: "Stop." warning, world record, walls close
    put(m.buzz(), L('limit', 0) - 1.5 + D('limit', 0) * 0.8, 0.9)
    put(m.ding(1568), L('limit', 5) + D('limit', 5) * 0.4, 0.9)
    put(m.clunk(), L('limit', 7) + 1.5, 0.6)
    # level 8: the bottle, the vent, the depth limit
    put(m.popfx(), L('alvin', 4) + D('alvin', 4) * 0.55)
    put(m.rumble(3.5), L('alvin', 6), 0.6)
    put(m.buzz(), L('alvin', 10) + 0.3, 0.6)
    # level 9: snailfish record, pilot taps the gauge
    put(m.ding(1318), L('hadal', 6) + 0.3, 0.8)
    for k in range(2):
        put(m.beep(660, 0.08), L('hadal', 9) + 0.15 + k * 0.6, 0.5)
    # level 10: touchdown in the mud, the reveal
    put(m.clunk(), L('bottom', 7) - 0.12 + 1.15, 0.9)
    put(m.splash(), L('bottom', 7) - 0.12 + 1.2, 0.4)
    put(m.ding(880, 2.4), L('bottom', 9), 0.9)
    # close
    put(m.popfx(), L('close', 1))
    put(m.popfx(), L('close', 2) + 0.8)
