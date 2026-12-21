"""Join the segment videos into the full episode (1920x1080), laid out with warm cozy Biscuit panels, plus its thumbnail.

Usage: python dogs/longvideo.py dogs/episodes/epNN-slug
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
META_PATH = os.path.join(EP, 'meta.json')
M = json.load(open(META_PATH)) if os.path.exists(META_PATH) else {}
TL = json.load(open(os.path.join(BUILD, 'timeline.json')))
W, H = 1920, 1080
CX0, CX1 = 656, 1264     # centre column (the 9:16 video, 608 wide)
N = len(S['segments'])
CARD = 0.55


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
    # Warm cozy espresso-amber translucent panels matching Biscuit's golden retriever palette
    for x0, x1 in ((0, CX0), (CX1, W)):
        c.drawRect(skia.Rect(x0, 0, x1, H), P(shader=lin(0, 0, 0, H, [('#24160c', 0.78), ('#140c06', 0.86)])))
    c.drawRect(skia.Rect(CX0 - 6, 0, CX0, H), P('#ffd21f', 0.92))
    c.drawRect(skia.Rect(CX1, 0, CX1 + 6, H), P('#ffd21f', 0.92))
    # left: the run of show
    text(c, 'BISCUIT SAYS', 328, 98, 48, 'black', '#ffd21f')
    sub = S.get('series', 'A Talking Puppy & His Mom').upper()
    sub_sz = 24
    while tw(sub, sub_sz, 'bold') > 560 and sub_sz > 16:
        sub_sz -= 2
    text(c, sub, 328, 146, sub_sz, 'bold', '#f5dec4')
    # smooth chapter spacing for 6..10 parts
    step = min(104, int(760 / max(N, 1)))
    y = 245 if N <= 6 else 225
    for i, seg in enumerate(S['segments']):
        cur = i == k
        done = i < k
        if cur:
            c.drawRoundRect(skia.Rect(52, y - 46, 602, y + 26), 20, 20, P('#ffd21f'))
        else:
            c.drawRoundRect(skia.Rect(52, y - 46, 602, y + 26), 20, 20, P('#ffffff', 0.06))
        col_ = '#1a1008' if cur else ('#9e8c7a' if done else '#fff8ee')
        text(c, '%d' % (i + 1), 98, y, 34, 'black', col_)
        name = seg['name']
        size = 32 if N <= 6 else 28
        while tw(name, size, 'bold') > 445 and size > 20:
            size -= 2
        text(c, name, 138, y, size, 'black' if cur else 'bold', col_, align='left')
        y += step
    # right: now / progress / up next / subscribe
    seg = S['segments'][k]
    text(c, 'NOW PLAYING', 1592, 195, 28, 'black', '#ffd21f')
    nm = seg['name'].upper()
    size = 50
    while tw(nm, size, 'black') > 560 and size > 28:
        size -= 2
    text(c, nm, 1592, 265, size, 'black', '#ffffff')
    text(c, 'PART %d OF %d' % (k + 1, N), 1592, 318, 28, 'bold', '#f5dec4')
    # episode progress bar
    bx0, bx1, by = 1380, 1804, 366
    c.drawRoundRect(skia.Rect(bx0, by, bx1, by + 14), 7, 7, P('#ffffff', 0.18))
    pw = (bx1 - bx0) * ((k + 1) / max(N, 1))
    c.drawRoundRect(skia.Rect(bx0, by, bx0 + pw, by + 14), 7, 7, P('#ffd21f'))
    if k + 1 < N:
        text(c, 'UP NEXT', 1592, 495, 28, 'black', '#ffd21f')
        nn = S['segments'][k + 1]['name']
        size = 38
        while tw(nn, size, 'bold') > 560 and size > 24:
            size -= 2
        text(c, nn, 1592, 555, size, 'bold', '#fff8ee')
    c.drawRoundRect(skia.Rect(1408, 765, 1776, 855), 45, 45, P('#e0263a'))
    text(c, 'SUBSCRIBE', 1592, 826, 44, 'black', '#ffffff')
    text(c, 'for more Biscuit & Mom', 1592, 906, 28, 'bold', '#f5dec4')
    save_png(s, path)


def card(k, path):
    arr, s, c = surf()
    c.clear(skia.Color(26, 16, 8))
    c.drawRect(skia.Rect(0, 0, W, H), P(shader=rad(W / 2, H / 2, 950, ['#54341c', '#1a1008'])))
    text(c, 'PART %d' % (k + 1), W / 2, 495, 150, 'anton', '#ffd21f', stroke=8, stroke_col='#120a04')
    nm = S['segments'][k]['name'].upper()
    sz = 70
    while tw(nm, sz, 'black') > 1640 and sz > 38:
        sz -= 4
    text(c, nm, W / 2, 608, sz, 'black', '#ffffff', stroke=5, stroke_col='#120a04')
    save_png(s, path)


def endcard(path):
    arr, s, c = surf()
    c.clear(skia.Color(26, 16, 8))
    c.drawRect(skia.Rect(0, 0, W, H), P(shader=rad(W / 2, H / 2, 950, ['#54341c', '#1a1008'])))
    default_title = 'MERRY CHRISTMAS FROM BISCUIT' if 'christmas' in S.get('slug', '') else 'THANKS FOR WATCHING BISCUIT!'
    title = (M.get('endcard_title') or default_title).upper()
    size = 72
    while tw(title, size, 'black') > 1680 and size > 36:
        size -= 4
    text(c, title, W / 2, 300, size, 'black', '#ffd21f', stroke=6, stroke_col='#120a04')
    text(c, 'Subscribe so you never miss Biscuit & Mom!', W / 2, 385, 40, 'bold', '#fff8ee')
    save_png(s, path)


def thumbnail(path):
    import puppy as PUP
    import scenes as SC
    use_santa = bool(M.get('santa_hat', 'christmas' in S.get('slug', '')))
    bgs = SC.backgrounds(christmas=use_santa)
    first_scene = S['segments'][0].get('scene', 'living') if S.get('segments') else 'living'
    bg = bgs.get(first_scene) or bgs['living']
    s = skia.Surface(1280, 720)
    c = s.getCanvas()
    c.save()
    c.scale(1280 / 1080, 1280 / 1080)
    c.drawImage(bg, 0, -560)
    c.restore()
    pp = PUP.Puppy()
    c.save()
    c.translate(545, -165)
    c.scale(0.84, 0.84)
    st = dict(t=0.4, tilt=-9, mouth=0.40, blink=0, look=(0, 0), ear_l=-8, ear_r=-8, tail=16, breathe=0.5,
              brow=1, eye_scale=1.16, emotion='excited', blush=0.45, tongue=0.65,
              head_fx=(lambda cc: SC.santa_hat(cc, 0)) if use_santa else (lambda cc: SC.emotion_fx(cc, 'excited', 0.4)))
    pp.draw(c, st)
    c.restore()
    # high-contrast left gradient for bold mobile-readable text
    c.drawRect(skia.Rect(0, 0, 740, 720), P(shader=lin(0, 0, 740, 0, [('#1a1008', 0.86), ('#1a1008', 0)])))
    default_words = ['HIS GIFT', 'FOR MOM'] if 'christmas' in S.get('slug', '') else ['MOM,', 'EXPLAIN!']
    words = M.get('thumbnail_words') or default_words
    if isinstance(words, str):
        parts = words.strip().split()
        mid = max(1, len(parts) // 2)
        words = [' '.join(parts[:mid]), ' '.join(parts[mid:])] if len(parts) > 1 else [words, '']
    line1 = (words[0] if len(words) > 0 else default_words[0]).upper()
    line2 = (words[1] if len(words) > 1 else '').upper()
    sz1 = 132
    while tw(line1, sz1, 'anton') > 590 and sz1 > 56:
        sz1 -= 6
    text(c, line1, 340, 305, sz1, 'anton', '#ffffff', stroke=12, stroke_col='#120a04')
    if line2:
        sz2 = 132
        while tw(line2, sz2, 'anton') > 590 and sz2 > 56:
            sz2 -= 6
        text(c, line2, 340, 445, sz2, 'anton', '#ffd21f', stroke=12, stroke_col='#120a04')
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
        if k > 0:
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
        fc = ('[0:v]split[a][b];[a]scale=1920:-2,crop=1920:1080,boxblur=30:5,eq=brightness=-0.22[bg];'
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
    run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-t', '7', '-framerate', '30', '-i', ep,
         '-f', 'lavfi', '-t', '7', '-i', 'anullsrc=r=48000:cl=stereo', '-map', '0:v', '-map', '1:a'] + enc + [out])
    parts.append(out)
    end_ch = M.get('endcard_chapter') or ('Merry Christmas' if 'christmas' in S.get('slug', '') else 'Outro')
    chapters.append({'start': round(t, 2), 'name': end_ch})
    lst = os.path.join(work, 'list.txt')
    open(lst, 'w').write(''.join("file '%s'\n" % p for p in parts))
    joined = os.path.join(work, 'joined.mp4')
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', joined])
    p1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', joined, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json',
                         '-f', 'null', '-'], capture_output=True, text=True)
    m = json.loads(p1.stderr[p1.stderr.rindex('{'):p1.stderr.rindex('}') + 1])
    af = ('loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true'
          % (m['input_i'], m['input_tp'], m['input_lra'], m['input_thresh'], m['target_offset']))
    final_mp4 = os.path.join(BUILD, 'final.mp4')
    run(['ffmpeg', '-y', '-v', 'error', '-i', joined, '-af', af, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
         '-ar', '48000', '-movflags', '+faststart', final_mp4])
    LIMIT_MB = 95
    size_mb = os.path.getsize(final_mp4) / 1e6
    if size_mb > LIMIT_MB:
        total_dur = max(t + 7.0, 1.0)
        vk = max(800, int((LIMIT_MB - 4) * 8e6 / total_dur / 1000 - 192 - 16))
        print('final.mp4 is %.1f MB (GitHub limit 100 MB): re-encoding at %d kb/s, 2-pass' % (size_mb, vk))
        v2 = os.path.join(work, 'final_2pass.mp4')
        plog = os.path.join(work, 'x264_2pass')
        enc2 = ['-c:v', 'libx264', '-preset', 'veryfast', '-b:v', '%dk' % vk, '-pix_fmt', 'yuv420p', '-r', '30',
                '-passlogfile', plog]
        run(['ffmpeg', '-y', '-v', 'error', '-i', final_mp4] + enc2 + ['-pass', '1', '-an', '-f', 'mp4', os.devnull])
        run(['ffmpeg', '-y', '-v', 'error', '-i', final_mp4] + enc2 + ['-pass', '2', '-c:a', 'copy',
             '-movflags', '+faststart', v2])
        os.replace(v2, final_mp4)
    json.dump(chapters, open(os.path.join(BUILD, 'chapters.json'), 'w'), indent=1)
    thumbnail(os.path.join(BUILD, 'thumbnail.jpg'))
    print('final.mp4 %.1f s (%.1f MB), %d chapters' % (t + 7, os.path.getsize(final_mp4) / 1e6, len(chapters)))


if __name__ == '__main__':
    main()
