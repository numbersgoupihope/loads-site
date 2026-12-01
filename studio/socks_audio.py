import sys, numpy as np, soundfile as sf
from synth import *
# same groove family as towels_audio.py, a step down, with slides from both sides, a snap, and the ankle fold
D = 8.0; PAD = 1.5
tr = Track(D + PAD)
chords = [[58, 62, 65, 69], [55, 58, 62, 65], [51, 55, 58, 62], [53, 57, 60, 63]]
roots = [46, 43, 39, 41]
def fwip(d=.13, lo=1800, hi=7000):
    t = T(d); return bp(rng.standard_normal(len(t)), lo, hi) * np.sin(np.pi * t / d) ** 2
def flump():
    t = T(.3)
    body = np.sin(2*np.pi*np.cumsum(70 + 90*np.exp(-t*30))/SR) * np.exp(-t * 14)
    cloth = lp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 22) * .8
    return body * .9 + cloth
for c in range(8):
    t0 = c * 1.0
    tr.add(t0 + .0, whoosh(.14), .16, pan=-.6); tr.add(t0 + .03, whoosh(.14), .16, pan=.6)   # slide in from both sides
    tr.add(t0 + .19, pop(1.6), .45); tr.add(t0 + .2, tick(), .4)                                # snap into a pair
    tr.add(t0 + .34, fwip(.16, 1500, 7000), .5)                   # ankle fold
    tr.add(t0 + .5, pop(.9), .25)                                 # settles
    tr.add(t0 + .64, whoosh(.2), .15)
    tr.add(t0 + .84, flump(), .75)
    tr.add(t0 + .84, kick(), .45)
    tr.add(t0 + .34, lp(clap(), 3500), .2)
    for h in range(4): tr.add(t0 + .07 + h * .25, hat(), .14 if h % 2 else .08, pan=.3)
    tr.add(t0 + .84, bass(roots[(c // 2) % 4], .45), .45)
    if c % 2 == 0: tr.add(t0 + .84, keys([m + 12 for m in chords[(c // 2) % 4]], 2.0, bright=.8), .32, pan=-.15)
# wrap the tail past 8 s back to the start so the loop is seamless
n = int(D * SR); x = tr.x
x[:x.shape[0] - n] += x[n:]
out = master(x[:n], 0)
sf.write(sys.argv[1], out, SR); print('ok')
