import sys, numpy as np, soundfile as sf
from synth import *
# suitcase.html (same timing as chair.html, so the same sound design): 9 s seamless loop at 80 BPM (12 beats). Each garment leaves with a whoosh and a cloth swish and lands on the
# stack with a flump and a rising note; sparkle chord when the suitcase is empty; the stack slides off; then the clothes plop
# back into the suitcase with falling notes. The tail wraps to the start.
D = 9.0; PAD = 1.5
tr = Track(D + PAD)
b = 0.75
chords = [[60, 64, 67, 71], [57, 60, 64, 67], [53, 57, 60, 64]]
roots = [48, 45, 41]
for k in range(12):
    t = k * b; c = (k // 4) % 3
    if k % 2 == 0: tr.add(t, kick(), .5)
    if k % 2 == 1: tr.add(t, lp(clap(), 3500), .22)
    tr.add(t + b / 2, hat(), .12, pan=.3); tr.add(t, hat(), .07, pan=.3)
    if k % 4 == 0:
        tr.add(t, keys([m + 12 for m in chords[c]], b * 3.8, bright=.6), .3, pan=-.15)
        tr.add(t, bass(roots[c], b * 3.5), .45)
def fwip(d=.13, lo=1800, hi=7000):
    t = T(d); return bp(rng.standard_normal(len(t)), lo, hi) * np.sin(np.pi * t / d) ** 2
def flump(f0=70):
    t = T(.3)
    body = np.sin(2*np.pi*np.cumsum(f0 + 90*np.exp(-t*30))/SR) * np.exp(-t * 14)
    return body * .9 + lp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 22) * .8
up = [72, 74, 76, 79, 81, 84, 86, 88]
for k in range(8):
    s = .45 + k * .48
    tr.add(s, whoosh(.3), .16, pan=.3)
    tr.add(s + .18, fwip(.16, 1500, 7000), .4, pan=.4)
    tr.add(s + .42, flump(), .6, pan=.45)
    tr.add(s + .42, bell(up[k], .5), .13, pan=.45)
clear = .45 + 7 * .48 + .42
tr.add(clear + .05, glint(), .4)
for j, m in enumerate((84, 88, 91, 96)): tr.add(clear + .08 + j * .06, bell(m, .9), .2, pan=-.3 + .2 * j)
tr.add(clear + .15, pop(1.1), .45)
tr.add(5.45, whoosh(.55), .3, pan=.6)                     # the stack slides off
tr.add(6.1, pop(1.0), .45)
down = [79, 77, 76, 74, 72, 71, 69, 67]
for i in range(8):
    a = 6.25 + i * .3
    tr.add(a, whoosh(.25), .14, pan=-.6)
    tr.add(a + .36, flump(60), .5, pan=-.1)
    tr.add(a + .36, pop(.7 + .03 * i), .22)
    tr.add(a + .36, bell(down[i], .3), .08)
n = int(D * SR); x = tr.x
x[:x.shape[0] - n] += x[n:]
out = master(x[:n], 0)
sf.write(sys.argv[1], out, SR); print('ok')
