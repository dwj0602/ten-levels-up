"""Episode 3 sound cues. Loaded by engine/mix.py.

L(scene, i) = start time (s) of line i in that scene, D(scene, i) = its duration.
A scene starts 1.5 s before its first line (0.6 s for the cold open); shots cut 0.12 s before a line starts.
Level whooshes/booms, the title boom and fact-card dings are added automatically; only extras are listed here.
"""


def DRIVE(L, D):
    # kick/hat drive under the panic button-mash and the final game of the world final
    return [(L('stage', 5), L('stage', 6) + 0.4), (L('final', 6), L('final', 9))]


# the arpeggio drops out for the last fight and comes back with the close
ARP_QUIET = ('final', 8)


def cues(m):
    L, D, put = m.L, m.D, m.put

    def at(sid, i, frac=0.0):
        return L(sid, i) + D(sid, i) * frac

    # cold open: stadium roar squashed by the headset, heartbeat, stamp, flashback
    put(m.rumble(D('open', 0) + 0.8), L('open', 0) - 0.4, 0.55)
    put(m.whoosh(0.9, 0.5), at('open', 0, 0.55), 0.5)
    for k in range(4):
        put(m.clunk(), L('open', 2) + 0.25 + k * 0.53, 0.45)
    put(m.popfx(), L('open', 3) - 0.12 + 1.0)
    put(m.whoosh(1.0, 0.8), L('open', 4) - 0.25, 0.7)

    # level 1: the win, "works fine", the late-night clock, peas, the ranked button
    put(m.ding(1318), at('bedroom', 0, 0.7), 0.8)
    put(m.popfx(), L('bedroom', 2) - 0.12 + 0.15)
    for k in range(6):
        put(m.beep(1760, 0.04), L('bedroom', 4) + k * 0.42, 0.35)
    put(m.popfx(), L('bedroom', 8) + 0.15)
    put(m.beep(1320, 0.08), L('bedroom', 9) - 0.12 + 0.9, 0.6)

    # level 2: ten losses, climb and fall, the sneeze, squad chat pings
    s0 = L('ranked', 0) - 1.5
    for k in range(10):
        put(m.beep(330 - k * 12, 0.07), s0 + 1.6 + k * 0.22, 0.35)
    put(m.ding(1568, 0.9), at('ranked', 1, 0.48), 0.6)
    put(m.buzz(0.35), at('ranked', 1, 0.82), 0.6)
    put(m.popfx(), at('ranked', 5, 0.72))
    for fr in (0.0, 0.35, 0.7):
        put(m.beep(1046, 0.08), at('ranked', 9, fr) - 0.2, 0.55)

    # level 3: the drive, LOUD / HOT, the last-second loss, the medal
    put(m.whoosh(1.2, 0.6), L('lan', 1) - 0.3, 0.6)
    put(m.clunk(), L('lan', 3) - 0.1, 0.7)
    put(m.clunk(), at('lan', 3, 0.22), 0.7)
    put(m.buzz(), at('lan', 6, 0.75) - 0.2, 0.7)
    put(m.ding(1568), L('lan', 8) - 0.1, 0.8)

    # level 4: envelope, stamp, scout, FIRST, phone buzz
    s4 = L('scholarship', 0) - 1.5
    put(m.whoosh(0.7, 0.9), s4 + 0.1, 0.6)
    put(m.clunk(), s4 + 2.4, 0.7)
    put(m.popfx(), at('scholarship', 2, 0.6))
    put(m.clunk(), L('scholarship', 3) - 0.12 + 0.9, 0.7)
    put(m.buzz(0.3), L('scholarship', 8) - 0.05, 0.6)
    put(m.buzz(0.3), L('scholarship', 8) + 0.4, 0.5)

    # level 5: rewind, birthday stamp, SIGNED
    put(m.whoosh(0.6, 1.0), L('tryout', 2) - 0.12 + 1.0, 0.5)
    put(m.clunk(), L('tryout', 4) + 1.3, 0.7)
    put(m.clunk(), L('tryout', 9) - 0.05, 0.8)
    put(m.ding(1568), L('tryout', 9) + 0.1, 0.8)

    # level 6: the flight, three crosses, "You go.", the fragile wrist
    put(m.whoosh(1.6, 0.5), L('house', 0) + 0.2, 0.5)
    for fr in (0.18, 0.62, 0.92):
        put(m.clunk(), at('house', 1, fr) + 0.05, 0.6)
    put(m.ding(1175), L('house', 3), 0.8)
    put(m.clunk(), L('house', 8) - 0.1, 0.7)

    # level 7: the crowd, the floor shaking, panic, it worked, qualified
    put(m.rumble(D('stage', 0) + 1.5), L('stage', 0) - 1.2, 0.5)
    put(m.rumble(D('stage', 2) + 0.5), L('stage', 2), 0.6)
    put(m.crackle(D('stage', 5) + 0.3), L('stage', 5) - 0.1, 0.6)
    put(m.ding(1318), L('stage', 6), 0.8)
    put(m.clunk(), L('stage', 6) - 0.12 + 1.0, 0.7)
    put(m.ding(1568), L('stage', 9) - 0.12 + 2.4, 0.8)

    # level 8: the jet, the prize counter, ONE TOURNAMENT, eliminated, TIME
    put(m.rumble(3.0), L('worlds', 0) - 1.4, 0.45)
    for k in range(8):
        put(m.beep(1200 + k * 60, 0.05), L('worlds', 3) - 0.12 + 0.4 + k * 0.3, 0.35)
    put(m.clunk(), L('worlds', 6) - 0.1, 0.8)
    put(m.buzz(0.6), at('worlds', 7, 0.7), 0.8)
    put(m.boom(1.2), at('worlds', 9, 0.82), 0.7)

    # level 9: YOUNGER, 24, late, SMARTER, the final
    put(m.clunk(), L('clock', 3) - 0.05, 0.8)
    put(m.ding(880), L('clock', 4) + 0.1, 0.8)
    put(m.beep(660, 0.08), L('clock', 5) + 0.6, 0.5)
    put(m.beep(520, 0.08), L('clock', 5) + 0.78, 0.5)
    put(m.clunk(), at('clock', 8, 0.55), 0.8)
    put(m.ding(1568), L('clock', 9) + 1.2, 0.6)

    # level 10: the stadium, HIGHER, the viewer counter, one press, the win, the phone
    put(m.rumble(6.0), L('final', 0) - 1.2, 0.5)
    put(m.clunk(), L('final', 3) - 0.05, 0.8)
    for k in range(8):
        put(m.beep(900 + k * 90, 0.05), L('final', 4) - 0.12 + k * 0.26, 0.35)
    put(m.beep(1568, 0.25), at('final', 8, 0.75), 0.8)
    put(m.boom(1.6), L('final', 9) - 0.1, 0.8)
    put(m.ding(1568, 2.4), L('final', 9), 0.9)
    put(m.crackle(2.4), L('final', 9), 0.45)
    put(m.buzz(0.3), L('final', 10) - 0.05, 0.6)
    put(m.buzz(0.3), L('final', 10) + 0.4, 0.5)

    # close
    put(m.popfx(), L('close', 1))
    put(m.popfx(), L('close', 2) + 0.8)
