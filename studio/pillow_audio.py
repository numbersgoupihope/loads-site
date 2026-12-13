import sys, numpy as np, soundfile as sf
from synth import *
# pillow.html: same groove family as towels_audio.py (the pillowcase folds like a towel: lengthwise, then in half), a
# minor third up; tossed in from the left, two swishes, the landing; and the same bright two-note pop as tees_audio.py
# when the offer line appears (5.55 s), so the only difference from the T-shirt send-pill test is the line itself
D = 8.0; PAD = 1.5
tr = Track(D + PAD)
chords = [[63, 67, 70, 74], [60, 63, 67, 70], [56, 60, 63, 67], [58, 62, 65, 68]]
roots = [51, 48, 44, 46]
def fwip(d=.16, lo=1800, hi=7000):
    t = T(d); return bp(rng.standard_normal(len(t)), lo, hi) * np.sin(np.pi * t / d) ** 2
def flump():
    t = T(.3)
    body = np.sin(2*np.pi*np.cumsum(70 + 90*np.exp(-t*30))/SR) * np.exp(-t * 14)
    cloth = lp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 22) * .8
    return body * .9 + cloth
for c in range(8):
    t0 = c * 1.0
    tr.add(t0 + .01, whoosh(.14), .13, pan=-.5)                   # tossed in from the left
    tr.add(t0 + .17, fwip(), .5, pan=-.25)                        # fold 1: lengthwise
    tr.add(t0 + .43, fwip(.14, 2500, 9000), .45, pan=.25)         # fold 2: the hem end over
    tr.add(t0 + .66, whoosh(.17), .15)
    tr.add(t0 + .84, flump(), .75)
    tr.add(t0 + .84, kick(), .45)
    tr.add(t0 + .34, lp(clap(), 3500), .2)
    for h in range(4): tr.add(t0 + .07 + h * .25, hat(), .14 if h % 2 else .08, pan=.3)
    tr.add(t0 + .84, bass(roots[(c // 2) % 4], .45), .45)
    if c % 2 == 0: tr.add(t0 + .84, keys([m + 12 for m in chords[(c // 2) % 4]], 2.0, bright=.8), .32, pan=-.15)
# offer line pops in, then a soft whoosh as it leaves before the wrap
tr.add(5.55, pop(1.4), .5); tr.add(5.62, bell(87, .6), .16); tr.add(5.74, bell(94, .6), .14)
tr.add(7.55, whoosh(.3, up=False), .1)
# wrap the tail past 8 s back to the start so the loop is seamless
n = int(D * SR); x = tr.x
x[:x.shape[0] - n] += x[n:]
out = master(x[:n], 0)
sf.write(sys.argv[1], out, SR); print('ok')
