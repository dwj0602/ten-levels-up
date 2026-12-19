"""Voices, music and sound effects for a Biscuit episode (all free and local).

Usage: python dogs/audio.py dogs/episodes/epNN-slug
Writes build/seg_<id>.wav (mixed audio per segment), build/timeline.json (line timings + mouth envelope).
Biscuit's voice is Kokoro, pitched up into a puppy voice; Mom is Kokoro, softer and roomier (she is behind the camera).
The music is an original music-box arrangement of public-domain carols (Jingle Bells, 1857; Deck the Halls, Welsh
traditional), synthesized here, so there is nothing to license.
"""
import json
import math
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

SR = 48000
FPS = 30
EP = os.path.abspath(sys.argv[1])
BUILD = os.path.join(EP, 'build')
os.makedirs(BUILD, exist_ok=True)
S = json.load(open(os.path.join(EP, 'script.json')))
MODELS = os.environ.get('TLU_MODELS', os.path.join(os.path.expanduser('~'), '.cache', 'tlu-models'))
rng = np.random.default_rng(3)


def kokoro():
    from kokoro_onnx import Kokoro
    return Kokoro(os.path.join(MODELS, 'kokoro-v1.0.onnx'), os.path.join(MODELS, 'voices-v1.0.bin'))


def ff_filter(x, sr_in, filt):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(sr_in), '-ac', '1', '-i', '-', '-af', filt,
                        '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-'], input=x.astype('<f4').tobytes(),
                       capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype='<f4').astype(np.float32)


def voice(k, text, who, whisper=False):
    cfg = S['voices'][who]
    a, sr = k.create(text, voice=cfg['voice'], speed=cfg['speed'], lang='en-us')
    a = np.asarray(a, dtype=np.float32)
    p = cfg.get('pitch', 1.0)
    filt = []
    if p != 1.0:   # pitch up, keep the timing
        filt.append('asetrate=%d,aresample=%d,atempo=%.4f' % (int(sr * p), sr, 1 / p))
    if who == 'biscuit':
        filt.append('highpass=f=140,equalizer=f=3200:t=q:w=1.2:g=3')
    else:   # behind the camera: a little room, a little further away
        filt.append('highpass=f=110,lowpass=f=9000,aecho=0.8:0.5:35|60:0.18|0.10')
    out = ff_filter(a, sr, ','.join(filt))
    gain = 0.95 if who == 'biscuit' else (0.40 if whisper else 0.62)
    out = out / (np.abs(out).max() + 1e-6) * gain
    return out


def env(x, n):
    """Mouth openness per frame (0..1) from loudness."""
    hop = SR // FPS
    v = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(x) else 0 for i in range(n)])
    if v.max() > 0:
        v = v / np.percentile(v[v > 0], 90)
    v = np.clip(v, 0, 1)
    out = np.zeros_like(v)
    for i in range(len(v)):   # quick open, softer close
        prev = out[i - 1] if i else 0
        out[i] = prev + (v[i] - prev) * (0.75 if v[i] > prev else 0.45)
    return out


# ---------- synth ----------
def tone(f, dur, kind='box', amp=0.3):
    t = np.arange(int(dur * SR)) / SR
    if kind == 'box':   # music box: bright, bell-ish, fast decay
        e = np.exp(-t * 3.2)
        y = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2 * t) * np.exp(-t * 6) + \
            0.18 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 9)
        a = np.minimum(1, t / 0.004)
        return (y * e * a * amp).astype(np.float32)
    if kind == 'bass':
        e = np.exp(-t * 2.0) * np.minimum(1, t / 0.01)
        return ((np.sin(2 * np.pi * f * t) + 0.2 * np.sin(4 * np.pi * f * t)) * e * amp).astype(np.float32)
    raise ValueError(kind)


NOTE = {'C': -9, 'D': -7, 'E': -5, 'F': -4, 'G': -2, 'A': 0, 'B': 2}


def hz(n):
    name, octv = n[:-1], int(n[-1])
    semi = NOTE[name[0]] + (1 if '#' in name else 0) + (octv - 4) * 12
    return 440 * 2 ** (semi / 12)


JINGLE = [('E5', 1), ('E5', 1), ('E5', 2), ('E5', 1), ('E5', 1), ('E5', 2), ('E5', 1), ('G5', 1), ('C5', 1.5), ('D5', .5),
          ('E5', 4), ('F5', 1), ('F5', 1), ('F5', 1.5), ('F5', .5), ('F5', 1), ('E5', 1), ('E5', 1), ('E5', .5), ('E5', .5),
          ('E5', 1), ('D5', 1), ('D5', 1), ('E5', 1), ('D5', 2), ('G5', 2),
          ('E5', 1), ('E5', 1), ('E5', 2), ('E5', 1), ('E5', 1), ('E5', 2), ('E5', 1), ('G5', 1), ('C5', 1.5), ('D5', .5),
          ('E5', 4), ('F5', 1), ('F5', 1), ('F5', 1.5), ('F5', .5), ('F5', 1), ('E5', 1), ('E5', 1), ('E5', .5), ('E5', .5),
          ('G5', 1), ('G5', 1), ('F5', 1), ('D5', 1), ('C5', 4)]
DECK = [('G5', 1.5), ('F5', .5), ('E5', 1), ('D5', 1), ('C5', 1), ('D5', 1), ('E5', 1), ('C5', 1),
        ('D5', .5), ('E5', .5), ('F5', .5), ('D5', .5), ('E5', 1.5), ('D5', .5), ('C5', 1), ('B4', 1), ('C5', 4),
        ('G5', 1.5), ('F5', .5), ('E5', 1), ('D5', 1), ('C5', 1), ('D5', 1), ('E5', 1), ('C5', 1),
        ('D5', .5), ('E5', .5), ('F5', .5), ('D5', .5), ('E5', 1.5), ('D5', .5), ('C5', 1), ('B4', 1), ('C5', 4)]
BASS = {'C5': 'C3', 'D5': 'G2', 'E5': 'C3', 'F5': 'F2', 'G5': 'G2', 'B4': 'G2'}


def melody(notes, bpm, total):
    beat = 60 / bpm
    out = np.zeros(int(total * SR) + SR, np.float32)
    t = 0.0
    while t < total:
        bt = 0.0
        for n, b in notes:
            i = int((t + bt * beat) * SR)
            if i >= len(out) - SR:
                break
            y = tone(hz(n), min(2.5, b * beat + 1.2), 'box', 0.22)
            out[i:i + len(y)] += y[:len(out) - i]
            if abs(bt - round(bt)) < 1e-6 and int(round(bt)) % 2 == 0:
                yb = tone(hz(BASS.get(n, 'C3')), 1.4, 'bass', 0.16)
                out[i:i + len(yb)] += yb[:len(out) - i]
            bt += b
        t += bt * beat
    # sleigh bells on the beat (soft)
    for k in range(int(total / beat)):
        i = int(k * beat * SR)
        n = int(0.09 * SR)
        y = rng.normal(0, 1, n).astype(np.float32) * np.exp(-np.arange(n) / (0.025 * SR)).astype(np.float32)
        y = np.convolve(y, [1, -0.97], 'same').astype(np.float32) * 0.04
        out[i:i + n] += y[:len(out) - i]
    return out[:int(total * SR)]


def sfx(kind):
    t = lambda d: np.arange(int(d * SR)) / SR  # noqa: E731
    if kind == 'crash':
        tt = t(1.2)
        n = rng.normal(0, 1, len(tt)) * np.exp(-tt * 5)
        ring = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * d) for f, d in ((2100, 4), (3170, 5), (4480, 7), (5230, 6)))
        return (0.35 * n + 0.22 * ring).astype(np.float32)
    if kind == 'crunch':
        out = np.zeros(int(1.0 * SR), np.float32)
        for k in range(7):
            i = int(rng.uniform(0, 0.85) * SR)
            n = int(0.05 * SR)
            y = rng.normal(0, 1, n) * np.exp(-np.arange(n) / (0.012 * SR))
            out[i:i + n] += (y * 0.35).astype(np.float32)[:len(out) - i]
        return out
    if kind == 'squeak':
        out = np.zeros(int(1.0 * SR), np.float32)
        for k, st in enumerate((0.05, 0.45)):
            tt = t(0.28)
            f = 1300 + 700 * np.sin(np.pi * tt / 0.28)
            y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / 0.28) * 0.35
            i = int(st * SR)
            out[i:i + len(y)] += y.astype(np.float32)
        return out
    if kind == 'whoosh':
        tt = t(0.45)
        n = rng.normal(0, 1, len(tt))
        y = np.convolve(n, np.ones(6) / 6, 'same') * np.sin(np.pi * tt / 0.45) ** 2 * 0.35
        return y.astype(np.float32)
    if kind == 'howl':
        tt = t(1.6)
        f = 520 + 260 * np.sin(np.pi * np.clip(tt / 1.3, 0, 1)) + 12 * np.sin(2 * np.pi * 6 * tt)
        ph = 2 * np.pi * np.cumsum(f) / SR
        y = (np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.15 * np.sin(3 * ph)) * np.minimum(1, tt / 0.15) * np.exp(-np.maximum(0, tt - 1.1) * 4)
        return (y * 0.25).astype(np.float32)
    raise ValueError(kind)


def main():
    k = kokoro()
    TL = {'segments': []}
    for si, seg in enumerate(S['segments']):
        t = 0.35
        parts = []
        lines = []
        for li, ln in enumerate(seg['lines']):
            if ln['who'] == 'sfx':
                a = sfx(ln['sfx'])
                d = max(ln.get('dur', 1.0), len(a) / SR)
                parts.append((t, a, 'sfx'))
                lines.append(dict(ln, start=t, dur=d))
                t += d + 0.15
                continue
            a = voice(k, ln['text'], ln['who'], ln.get('whisper'))
            if ln.get('howl'):
                h = sfx('howl')
                a = np.concatenate([a, np.zeros(int(0.1 * SR), np.float32), h * 1.6])
            d = len(a) / SR
            parts.append((t, a, ln['who']))
            lines.append(dict(ln, start=t, dur=d))
            nxt = seg['lines'][li + 1]['who'] if li + 1 < len(seg['lines']) else None
            t += d + (0.28 if nxt == ln['who'] else 0.42)
        total = t + 0.9
        n = int(total * SR)
        voc = np.zeros(n, np.float32)
        bisc = np.zeros(n, np.float32)
        fx = np.zeros(n, np.float32)
        for st, a, who in parts:
            i = int(st * SR)
            tgt = fx if who == 'sfx' else voc
            tgt[i:i + len(a)] += a[:n - i]
            if who == 'biscuit':
                bisc[i:i + len(a)] += a[:n - i]
        mus = melody(JINGLE if si % 2 == 0 else DECK, 112 if si % 2 == 0 else 100, total)
        # duck music under speech, lift it for "music" lines
        voice_env = np.convolve(np.abs(voc), np.ones(int(0.25 * SR)) / int(0.25 * SR), 'same')
        duck = 1.0 / (1.0 + 14 * voice_env)
        lift = np.ones(n, np.float32) * 0.55
        for ln in lines:
            if ln.get('music'):
                i0, i1 = int(ln['start'] * SR), int((ln['start'] + ln['dur'] + 0.4) * SR)
                lift[i0:i1] = 1.3
        lift = np.convolve(lift, np.ones(int(0.3 * SR)) / int(0.3 * SR), 'same')
        mix = voc + fx + mus * duck * lift * 0.55
        mix[:int(0.02 * SR)] *= np.linspace(0, 1, int(0.02 * SR))
        mix[-int(0.4 * SR):] *= np.linspace(1, 0, int(0.4 * SR))
        mix = mix / max(1.0, np.abs(mix).max() / 0.95)
        sf.write(os.path.join(BUILD, 'seg_%s.wav' % seg['id']), mix, SR)
        nf = int(math.ceil(total * FPS))
        TL['segments'].append({'id': seg['id'], 'dur': total, 'frames': nf, 'lines': lines,
                               'mouth': [round(float(v), 3) for v in env(bisc, nf)]})
        print(seg['id'], '%.1fs' % total, flush=True)
    for k2 in ('whoosh',):
        sf.write(os.path.join(BUILD, 'sfx_%s.wav' % k2), sfx(k2), SR)
    json.dump(TL, open(os.path.join(BUILD, 'timeline.json'), 'w'))
    print('TOTAL %.1fs' % sum(s['dur'] for s in TL['segments']))


main()
