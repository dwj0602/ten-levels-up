"""Join the segment videos into the full episode (1920x1080), laid out like a stream, plus its thumbnail.

Usage: python dogs/longvideo.py dogs/episodes/epNN-slug
Each segment (a vertical Short) sits in the middle; the left panel lists every part with the current one lit,
the right panel shows what is on now and what is next. Between parts: a 0.6 s "PART N" card with a whoosh.
Writes build/final.mp4, build/thumbnail.jpg, build/chapters.json.
"""
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'engine'))
import skia  # noqa: E402
from engine import P, lin, rad, text, tw, mix  # noqa: E402

EP = os.path.abspath(sys.argv[1])
BUILD = os.path.join(EP, 'build')
S = json.load(open(os.path.join(EP, 'script.json')))
TL = json.load(open(os.path.join(BUILD, 'timeline.json')))
W, H = 1920, 1080
CX0, CX1 = 656, 1264     # centre column (the 9:16 video, 608 wide)
N = len(S['segments'])
CARD = 0.6


def run(cmd):
    subprocess.run(cmd, check=True)


def surf():
    arr = np.zeros((H, W, 4), np.uint8)
    s = skia.Surface(arr, colorType=skia.kRGBA_8888_ColorType)
    return arr, s, s.getCanvas()


def save_png(s, path):
    s.makeImageSnapshot().save(path, skia.kPNG)


def panels(k, path):
    arr, s, c = surf()
    c.clear(skia.ColorTRANSPARENT)
    for x0, x1 in ((0, CX0), (CX1, W)):
        c.drawRect(skia.Rect(x0, 0, x1, H), P('#0b0d16', 0.62))
    c.drawRect(skia.Rect(CX0 - 6, 0, CX0, H), P('#ffd21f', 0.9))
    c.drawRect(skia.Rect(CX1, 0, CX1 + 6, H), P('#ffd21f', 0.9))
    # left: the run of show
    text(c, S['series'].upper(), 328, 110, 44, 'black', '#ffd21f')
    text(c, 'A TALKING PUPPY AND HIS MOM', 328, 158, 26, 'bold', '#c9cfdb')
    y = 240
    for i, seg in enumerate(S['segments']):
        cur = i == k
        done = i < k
        if cur:
            c.drawRoundRect(skia.Rect(60, y - 44, 596, y + 22), 18, 18, P('#ffd21f'))
        col_ = '#101320' if cur else ('#7d8599' if done else '#ffffff')
        text(c, '%d' % (i + 1), 104, y, 34, 'black', col_)
        name = seg['name']
        size = 32
        while tw(name, size, 'bold') > 440 and size > 22:
            size -= 2
        text(c, name, 140, y, size, 'black' if cur else 'bold', col_, align='left')
        y += 78
    # right: now / next / subscribe
    seg = S['segments'][k]
    text(c, 'NOW', 1592, 200, 30, 'black', '#ffd21f')
    nm = seg['name'].upper()
    size = 52
    while tw(nm, size, 'black') > 560 and size > 30:
        size -= 2
    text(c, nm, 1592, 270, size, 'black', '#ffffff')
    text(c, 'PART %d OF %d' % (k + 1, N), 1592, 320, 28, 'bold', '#c9cfdb')
    if k + 1 < N:
        text(c, 'UP NEXT', 1592, 470, 30, 'black', '#ffd21f')
        nn = S['segments'][k + 1]['name']
        size = 40
        while tw(nn, size, 'bold') > 560 and size > 24:
            size -= 2
        text(c, nn, 1592, 528, size, 'bold', '#ffffff')
    c.drawRoundRect(skia.Rect(1412, 760, 1772, 850), 45, 45, P('#e0263a'))
    text(c, 'SUBSCRIBE', 1592, 821, 44, 'black', '#ffffff')
    text(c, 'for more Biscuit', 1592, 900, 30, 'bold', '#c9cfdb')
    save_png(s, path)


def card(k, path):
    arr, s, c = surf()
    c.clear(skia.Color(14, 16, 28))
    c.drawRect(skia.Rect(0, 0, W, H), P(shader=rad(W / 2, H / 2, 900, ['#2a2f52', '#0e101c'])))
    text(c, 'PART %d' % (k + 1), W / 2, 500, 150, 'anton', '#ffd21f')
    nm = S['segments'][k]['name'].upper()
    text(c, nm, W / 2, 610, 70, 'black', '#ffffff')
    save_png(s, path)


def endcard(path):
    arr, s, c = surf()
    c.clear(skia.Color(14, 16, 28))
    c.drawRect(skia.Rect(0, 0, W, H), P(shader=rad(W / 2, H / 2, 900, ['#2a2f52', '#0e101c'])))
    text(c, 'MERRY CHRISTMAS FROM BISCUIT', W / 2, 300, 72, 'black', '#ffd21f')
    text(c, 'Subscribe so you never miss his next story', W / 2, 380, 40, 'bold', '#ffffff')
    save_png(s, path)


def thumbnail(path):
    import puppy as PUP
    import scenes as SC
    bg = SC._surf(lambda c: SC.living(c, 'morning'), 10)
    s = skia.Surface(1280, 720)
    c = s.getCanvas()
    c.save()
    c.scale(1280 / 1080, 1280 / 1080)
    c.drawImage(bg, 0, -620)
    c.restore()
    pp = PUP.Puppy()
    c.save()
    c.translate(560, -150)
    c.scale(0.78, 0.78)
    st = dict(t=0, tilt=-8, mouth=0.35, blink=0, look=(0, 0), ear_l=-6, ear_r=-6, tail=12, breathe=0.5,
              brow=1, eye_scale=1.1, head_fx=lambda cc: SC.santa_hat(cc, 0))
    pp.draw(c, st)
    c.restore()
    c.save()
    c.translate(330, -500)
    c.scale(0.9, 0.9)
    SC.duck(c, 0)
    c.restore()
    c.drawRect(skia.Rect(0, 0, 700, 720), P(shader=lin(0, 0, 700, 0, [('#0b0d16', 0.75), ('#0b0d16', 0)])))
    text(c, 'HIS GIFT', 330, 300, 120, 'anton', '#ffffff', stroke=10, stroke_col='#111111')
    text(c, 'FOR MOM', 330, 430, 120, 'anton', '#ffd21f', stroke=10, stroke_col='#111111')
    s.makeImageSnapshot().save(path, skia.kJPEG, 92)


def main():
    work = os.path.join(BUILD, 'long')
    os.makedirs(work, exist_ok=True)
    parts = []
    chapters = []
    t = 0.0
    enc = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', '30',
           '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-ac', '2']
    for k, seg in enumerate(S['segments']):
        sid = seg['id']
        if k > 0:   # quick switch card with a whoosh
            cp = os.path.join(work, 'card%02d.png' % k)
            card(k, cp)
            out = os.path.join(work, 'card%02d.mp4' % k)
            run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-t', str(CARD), '-framerate', '30', '-i', cp,
                 '-i', os.path.join(BUILD, 'sfx_whoosh.wav'), '-filter_complex',
                 '[1:a]apad,atrim=0:%s[a]' % CARD, '-map', '0:v', '-map', '[a]'] + enc + ['-shortest', out])
            parts.append(out)
            t += CARD
        pp = os.path.join(work, 'panel%02d.png' % k)
        panels(k, pp)
        out = os.path.join(work, 'wide_%s.mp4' % sid)
        fc = ('[0:v]split[a][b];[a]scale=1920:-2,crop=1920:1080,boxblur=30:5,eq=brightness=-0.25[bg];'
              '[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0[v1];[v1][1:v]overlay=0:0[v]')
        run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(BUILD, 'short_%s.mp4' % sid), '-i', pp,
             '-filter_complex', fc, '-map', '[v]', '-map', '0:a'] + enc + [out])
        parts.append(out)
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out],
                                   capture_output=True, text=True).stdout)
        chapters.append({'start': round(t if k else 0, 2), 'name': 'Part %d: %s' % (k + 1, seg['name'])})
        t += dur
    ep = os.path.join(work, 'end.png')
    endcard(ep)
    out = os.path.join(work, 'end.mp4')
    run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-t', '8', '-framerate', '30', '-i', ep,
         '-f', 'lavfi', '-t', '8', '-i', 'anullsrc=r=48000:cl=stereo', '-map', '0:v', '-map', '1:a'] + enc + [out])
    parts.append(out)
    chapters.append({'start': round(t, 2), 'name': 'Merry Christmas'})
    lst = os.path.join(work, 'list.txt')
    open(lst, 'w').write(''.join("file '%s'\n" % p for p in parts))
    joined = os.path.join(work, 'joined.mp4')
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', joined])
    # loudness -14 LUFS like the other channels
    p1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', joined, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json',
                         '-f', 'null', '-'], capture_output=True, text=True)
    m = json.loads(p1.stderr[p1.stderr.rindex('{'):p1.stderr.rindex('}') + 1])
    af = ('loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true'
          % (m['input_i'], m['input_tp'], m['input_lra'], m['input_thresh'], m['target_offset']))
    run(['ffmpeg', '-y', '-v', 'error', '-i', joined, '-af', af, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
         '-ar', '48000', '-movflags', '+faststart', os.path.join(BUILD, 'final.mp4')])
    json.dump(chapters, open(os.path.join(BUILD, 'chapters.json'), 'w'), indent=1)
    thumbnail(os.path.join(BUILD, 'thumbnail.jpg'))
    print('final.mp4 %.1f s, %d chapters' % (t + 8, len(chapters)))


if __name__ == '__main__':
    main()
