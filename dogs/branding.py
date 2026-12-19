"""Channel logo (800x800) and banner (2560x1440) drawn from the real Biscuit. Usage: python dogs/branding.py OUTDIR"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'engine'))
import skia  # noqa: E402
from engine import P, lin, rad, text, tw  # noqa: E402
import puppy as PUP  # noqa: E402

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
pp = PUP.Puppy()
ST = dict(t=0, tilt=-7, mouth=0.25, blink=0, look=(0, 0), ear_l=-4, ear_r=-4, tail=0, breathe=0.5, brow=1, eye_scale=1.08)

# logo: head and shoulders on a warm sky-blue disc (reads at 98 px)
s = skia.Surface(800, 800)
c = s.getCanvas()
c.clear(skia.ColorTRANSPARENT)
c.drawCircle(400, 400, 400, P(shader=rad(400, 330, 520, ['#bfe3ff', '#6db4f2', '#3f86d6'])))
c.save()
c.clipPath(skia.Path().addCircle(400, 400, 400), skia.ClipOp.kIntersect, True)
c.translate(400 - 500 * 1.05, 470 - 430 * 1.05)
c.scale(1.05, 1.05)
pp.draw(c, ST)
c.restore()
c.drawCircle(400, 400, 392, P('#ffffff', 0.9, stroke=16))
s.makeImageSnapshot().save(os.path.join(OUT, 'biscuit_logo.png'), skia.kPNG)

# banner: everything that matters inside the 1546x423 safe area in the middle
W, H = 2560, 1440
s = skia.Surface(W, H)
c = s.getCanvas()
c.drawRect(skia.Rect(0, 0, W, H), P(shader=lin(0, 0, W, H, ['#ffd98f', '#ffb36b', '#f58a6a'])))
import random
rnd = random.Random(4)
for _ in range(60):
    x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(16, 34)
    c.drawCircle(x, y, r, P('#ffffff', 0.13))
sx, sy = (W - 1546) / 2, (H - 423) / 2
c.save()
c.translate(sx + 250 - 500 * 0.62, sy + 215 - 450 * 0.62)
c.scale(0.62, 0.62)
pp.draw(c, ST)
c.restore()
size = 150
text(c, 'Biscuit Says', sx + 520, sy + 230, size, 'black', '#ffffff', align='left', stroke=12, stroke_col='#5a3216')
text(c, 'A talking puppy and his mom.', sx + 528, sy + 320, 50, 'bold', '#5a3216', align='left')
s.makeImageSnapshot().save(os.path.join(OUT, 'biscuit_banner.jpg'), skia.kJPEG, 92)
p = skia.Surface(W, H)
pc = p.getCanvas()
pc.drawImage(s.makeImageSnapshot(), 0, 0)
pc.drawRect(skia.Rect(sx, sy, sx + 1546, sy + 423), P('#ff0000', stroke=6))
p.makeImageSnapshot().save('/tmp/banner_check.jpg', skia.kJPEG, 80)
print('ok')
