"""Voices, cozy original music and comic sound effects for a Biscuit episode (all free and local).

Usage: python dogs/audio.py dogs/episodes/epNN-slug
Writes build/seg_<id>.wav (mixed audio per segment), build/timeline.json (line timings + mouth envelope).
Biscuit's voice is Kokoro (am_puck), pitched up into his signature adorable puppy voice;
Mom is Kokoro (af_heart), warm and slightly roomier (behind the camera).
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
META_PATH = os.path.join(EP, 'meta.json')
M = json.load(open(META_PATH)) if os.path.exists(META_PATH) else {}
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
    else:   # behind the camera: warm, a little room, a little further away
        filt.append('highpass=f=110,lowpass=f=9000,aecho=0.8:0.5:35|60:0.18|0.10')
    out = ff_filter(a, sr, ','.join(filt))
    gain = 0.95 if who == 'biscuit' else (0.42 if whisper else 0.65)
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
    if kind == 'box':   # warm celesta / music box
        e = np.exp(-t * 3.4)
        y = np.sin(2 * np.pi * f * t) + 0.32 * np.sin(2 * np.pi * f * 2 * t) * np.exp(-t * 6) + \
            0.14 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 9)
        a = np.minimum(1, t / 0.004)
        return (y * e * a * amp).astype(np.float32)
    if kind == 'pluck':   # bouncy ukulele / pizzicato pluck
        e = np.exp(-t * 5.2)
        y = np.sin(2 * np.pi * f * t) + 0.45 * np.sin(2 * np.pi * f * 2 * t) * np.exp(-t * 8) + \
            0.2 * np.sin(2 * np.pi * f * 3 * t) * np.exp(-t * 14)
        a = np.minimum(1, t / 0.003)
        return (y * e * a * amp).astype(np.float32)
    if kind == 'bass':
        e = np.exp(-t * 2.2) * np.minimum(1, t / 0.01)
        return ((np.sin(2 * np.pi * f * t) + 0.2 * np.sin(4 * np.pi * f * t)) * e * amp).astype(np.float32)
    raise ValueError(kind)


NOTE = {'C': -9, 'D': -7, 'E': -5, 'F': -4, 'G': -2, 'A': 0, 'B': 2}


def hz(n):
    name, octv = n[:-1], int(n[-1])
    semi = NOTE[name[0]] + (1 if '#' in name else 0) + (octv - 4) * 12
    return 440 * 2 ** (semi / 12)


# Original cheerful, cozy, and sneaky procedural themes (zero copyright, year-round!)
PLAYFUL = [
    ('C5', 0.5), ('E5', 0.5), ('G5', 1), ('A5', 0.5), ('G5', 0.5), ('E5', 1),
    ('F5', 0.5), ('A5', 0.5), ('G5', 1), ('E5', 0.5), ('D5', 0.5), ('C5', 1),
    ('D5', 0.5), ('F5', 0.5), ('A5', 1), ('G5', 0.5), ('E5', 0.5), ('C5', 1),
    ('D5', 0.5), ('E5', 0.5), ('G5', 1), ('E5', 1), ('C5', 1),
]
COZY = [
    ('E5', 1.5), ('G5', 0.5), ('A5', 1), ('G5', 1), ('F5', 1.5), ('E5', 0.5), ('D5', 2),
    ('C5', 1.5), ('E5', 0.5), ('G5', 1), ('E5', 1), ('D5', 1), ('E5', 1), ('C5', 2),
]
SNEAKY = [
    ('A4', 0.5), ('C5', 0.5), ('E5', 0.5), ('A4', 0.5), ('D5', 0.5), ('C5', 0.5), ('B4', 1),
    ('A4', 0.5), ('C5', 0.5), ('E5', 0.5), ('G5', 0.5), ('F5', 0.5), ('E5', 0.5), ('D5', 1),
]
# Christmas carols (public domain, ONLY used on Christmas episodes)
JINGLE = [('E5', 1), ('E5', 1), ('E5', 2), ('E5', 1), ('E5', 1), ('E5', 2), ('E5', 1), ('G5', 1), ('C5', 1.5), ('D5', .5),
          ('E5', 4), ('F5', 1), ('F5', 1), ('F5', 1.5), ('F5', .5), ('F5', 1), ('E5', 1), ('E5', 1), ('E5', .5), ('E5', .5),
          ('E5', 1), ('D5', 1), ('D5', 1), ('E5', 1), ('D5', 2), ('G5', 2)]
DECK = [('G5', 1.5), ('F5', .5), ('E5', 1), ('D5', 1), ('C5', 1), ('D5', 1), ('E5', 1), ('C5', 1),
        ('D5', .5), ('E5', .5), ('F5', .5), ('D5', .5), ('E5', 1.5), ('D5', .5), ('C5', 1), ('B4', 1), ('C5', 4)]

BASS = {'A4': 'A2', 'B4': 'G2', 'C5': 'C3', 'D5': 'G2', 'E5': 'C3', 'F5': 'F2', 'G5': 'G2', 'A5': 'F2'}


def melody(notes, bpm, total, inst='pluck', bells=False):
    beat = 60 / bpm
    out = np.zeros(int(total * SR) + SR, np.float32)
    t = 0.0
    while t < total:
        bt = 0.0
        for n, b in notes:
            i = int((t + bt * beat) * SR)
            if i >= len(out) - SR:
                break
            y = tone(hz(n), min(2.0, b * beat + 0.9), inst, 0.20)
            out[i:i + len(y)] += y[:len(out) - i]
            if abs(bt - round(bt)) < 1e-6 and int(round(bt)) % 2 == 0:
                yb = tone(hz(BASS.get(n, 'C3')), 1.2, 'bass', 0.14)
                out[i:i + len(yb)] += yb[:len(out) - i]
            bt += b
        t += bt * beat
    if bells:
        for k in range(int(total / beat)):
            i = int(k * beat * SR)
            n = int(0.09 * SR)
            y = rng.normal(0, 1, n).astype(np.float32) * np.exp(-np.arange(n) / (0.025 * SR)).astype(np.float32)
            y = np.convolve(y, [1, -0.97], 'same').astype(np.float32) * 0.035
            out[i:i + n] += y[:len(out) - i]
    return out[:int(total * SR)]


def sfx(kind):
    t = lambda d: np.arange(int(d * SR)) / SR  # noqa: E731
    if kind == 'crash':
        tt = t(1.0)
        n = rng.normal(0, 1, len(tt)) * np.exp(-tt * 5)
        ring = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * d) for f, d in ((2100, 4), (3170, 5), (4480, 7), (5230, 6)))
        return (0.35 * n + 0.22 * ring).astype(np.float32)
    if kind == 'crunch':
        out = np.zeros(int(0.85 * SR), np.float32)
        for _ in range(7):
            i = int(rng.uniform(0, 0.7) * SR)
            n = int(0.05 * SR)
            y = rng.normal(0, 1, n) * np.exp(-np.arange(n) / (0.012 * SR))
            out[i:i + n] += (y * 0.35).astype(np.float32)[:len(out) - i]
        return out
    if kind == 'squeak':
        out = np.zeros(int(0.85 * SR), np.float32)
        for st in (0.05, 0.42):
            tt = t(0.26)
            f = 1350 + 750 * np.sin(np.pi * tt / 0.26)
            y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / 0.26) * 0.34
            i = int(st * SR)
            out[i:i + len(y)] += y.astype(np.float32)
        return out
    if kind == 'pop':
        tt = t(0.18)
        f = 320 + 680 * np.exp(-tt * 28)
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 26) * 0.45
        return y.astype(np.float32)
    if kind == 'boing':
        tt = t(0.55)
        f = 240 + 220 * np.exp(-tt * 5) + 45 * np.sin(2 * np.pi * 16 * tt) * np.exp(-tt * 4)
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 4.5) * 0.36
        return y.astype(np.float32)
    if kind == 'gasp':
        tt = t(0.42)
        n = rng.normal(0, 1, len(tt))
        y = np.convolve(n, np.ones(4) / 4, 'same') * np.sin(np.pi * tt / 0.42) ** 1.5
        tone_in = np.sin(2 * np.pi * (620 + 420 * tt / 0.42) * tt) * np.sin(np.pi * tt / 0.42) * 0.14
        return (y * 0.24 + tone_in).astype(np.float32)
    if kind == 'ding':
        tt = t(0.75)
        y = (np.sin(2 * np.pi * 1046.5 * tt) + 0.4 * np.sin(2 * np.pi * 2093 * tt)) * np.exp(-tt * 4.2) * 0.32
        return y.astype(np.float32)
    if kind == 'sniff':
        out = np.zeros(int(0.65 * SR), np.float32)
        for st in (0.04, 0.28):
            tt = t(0.18)
            n = rng.normal(0, 1, len(tt))
            y = np.convolve(n, [1, -0.85], 'same') * np.sin(np.pi * tt / 0.18) ** 2 * 0.26
            i = int(st * SR)
            out[i:i + len(y)] += y.astype(np.float32)
        return out
    if kind == 'bark_yip':
        out = np.zeros(int(0.65 * SR), np.float32)
        for st in (0.04, 0.30):
            tt = t(0.16)
            f = 680 + 520 * np.sin(np.pi * tt / 0.16) - 220 * (tt / 0.16)
            ph = 2 * np.pi * np.cumsum(f) / SR
            y = (np.sin(ph) + 0.45 * np.sin(2 * ph)) * np.sin(np.pi * tt / 0.16) * 0.32
            i = int(st * SR)
            out[i:i + len(y)] += y.astype(np.float32)
        return out
    if kind == 'doorbell':
        out = np.zeros(int(1.0 * SR), np.float32)
        y1 = tone(hz('E5'), 0.65, 'box', 0.38)
        y2 = tone(hz('C5'), 0.72, 'box', 0.38)
        out[:len(y1)] += y1
        i2 = int(0.28 * SR)
        out[i2:i2 + len(y2)] += y2[:len(out) - i2]
        return out
    if kind == 'sparkle':
        out = np.zeros(int(0.75 * SR), np.float32)
        for idx, n in enumerate(('C5', 'E5', 'G5', 'C6')):
            y = tone(hz(n), 0.45, 'box', 0.24)
            i = int(idx * 0.09 * SR)
            out[i:i + len(y)] += y[:len(out) - i]
        return out
    if kind == 'whoosh':
        tt = t(0.42)
        n = rng.normal(0, 1, len(tt))
        y = np.convolve(n, np.ones(6) / 6, 'same') * np.sin(np.pi * tt / 0.42) ** 2 * 0.34
        return y.astype(np.float32)
    if kind == 'howl':
        tt = t(1.5)
        f = 520 + 260 * np.sin(np.pi * np.clip(tt / 1.2, 0, 1)) + 12 * np.sin(2 * np.pi * 6 * tt)
        ph = 2 * np.pi * np.cumsum(f) / SR
        y = (np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.15 * np.sin(3 * ph)) * np.minimum(1, tt / 0.15) * np.exp(-np.maximum(0, tt - 1.0) * 4)
        return (y * 0.25).astype(np.float32)
    # fallback to pop for any unknown sfx string so a build never crashes
    return sfx('pop')


def main():
    k = kokoro()
    TL = {'episode': S['episode'], 'fps': FPS, 'segments': []}
    is_christmas = bool(M.get('santa_hat', 'christmas' in S.get('slug', '')))
    for si, seg in enumerate(S['segments']):
        parts = []
        lines = []
        t = 0.28   # fast 0.28s entry so the 3-second hook hits IMMEDIATELY!
        for li, ln in enumerate(seg['lines']):
            if ln['who'] == 'sfx':
                a = sfx(ln['sfx'])
                d = max(len(a) / SR, ln.get('dur', 0.4))
                parts.append((t, a, 'sfx'))
                lines.append({**ln, 'start': t, 'dur': d})
                t += d + 0.10
                continue
            a = voice(k, ln['text'], ln['who'], whisper=ln.get('whisper', False))
            if ln.get('howl'):
                h = sfx('howl')
                a = np.concatenate([a, np.zeros(int(0.08 * SR), np.float32), h])
            d = len(a) / SR
            parts.append((t, a, ln['who']))
            lines.append({**ln, 'start': t, 'dur': d})
            nxt = seg['lines'][li + 1]['who'] if li + 1 < len(seg['lines']) else None
            # Snappy comedic timing (0.20s same speaker, 0.30s back-and-forth with Mom)
            t += d + (0.20 if nxt == ln['who'] else 0.30)
        total = t + 0.65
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
        if is_christmas:
            mus = melody(JINGLE if si % 2 == 0 else DECK, 112 if si % 2 == 0 else 100, total, inst='box', bells=True)
        else:
            mood = seg.get('music_mood') or ('playful', 'sneaky', 'cozy')[si % 3]
            if mood == 'cozy':
                mus = melody(COZY, 96, total, inst='box', bells=False)
            elif mood == 'sneaky':
                mus = melody(SNEAKY, 118, total, inst='pluck', bells=False)
            else:
                mus = melody(PLAYFUL, 116, total, inst='pluck', bells=False)
        voice_env = np.convolve(np.abs(voc), np.ones(int(0.22 * SR)) / int(0.22 * SR), 'same')
        duck = 1.0 / (1.0 + 16 * voice_env)
        lift = np.ones(n, np.float32) * 0.50
        for ln in lines:
            if ln.get('music'):
                i0, i1 = int(ln['start'] * SR), int((ln['start'] + ln['dur'] + 0.35) * SR)
                lift[i0:i1] = 1.25
        lift = np.convolve(lift, np.ones(int(0.25 * SR)) / int(0.25 * SR), 'same')
        mix = voc + fx + mus * duck * lift * 0.48
        mix[:int(0.02 * SR)] *= np.linspace(0, 1, int(0.02 * SR))
        mix[-int(0.35 * SR):] *= np.linspace(1, 0, int(0.35 * SR))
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


if __name__ == '__main__':
    main()
