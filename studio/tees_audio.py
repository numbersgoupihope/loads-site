import sys, numpy as np, soundfile as sf
from synth import *
# same groove family as hoodies_audio.py, two semitones up; tossed in from the right, two sleeve swishes, the bottom fold,
# and a bright two-note pop when the send line appears (5.55 s)
D = 8.0; PAD = 1.5
tr = Track(D + PAD)
chords = [[64, 68, 71, 75], [61, 64, 68, 71], [57, 61, 64, 68], [59, 63, 66, 69]]
roots = [52, 49, 45, 47]
def fwip(d=.13, lo=1800, hi=7000):
    t = T(d); return bp(rng.standard_normal(len(t)), lo, hi) * np.sin(np.pi * t / d) ** 2
def flump():
    t = T(.3)
    body = np.sin(2*np.pi*np.cumsum(70 + 90*np.exp(-t*30))/SR) * np.exp(-t * 14)
    cloth = lp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 22) * .8
    return body * .9 + cloth
for c in range(8):
    t0 = c * 1.0
    tr.add(t0 + .01, whoosh(.13), .14, pan=.5)                    # tossed in from the right
    tr.add(t0 + .13, fwip(), .45, pan=-.35)                       # left sleeve
    tr.add(t0 + .29, fwip(.13, 2200, 8000), .45, pan=.35)         # right sleeve
    tr.add(t0 + .49, fwip(.16, 1200, 6000), .5)                   # bottom folds up
    tr.add(t0 + .66, whoosh(.17), .15)
    tr.add(t0 + .84, flump(), .75)
    tr.add(t0 + .84, kick(), .45)
    tr.add(t0 + .34, lp(clap(), 3500), .2)
    for h in range(4): tr.add(t0 + .07 + h * .25, hat(), .14 if h % 2 else .08, pan=.3)
    tr.add(t0 + .84, bass(roots[(c // 2) % 4], .45), .45)
    if c % 2 == 0: tr.add(t0 + .84, keys([m + 12 for m in chords[(c // 2) % 4]], 2.0, bright=.8), .32, pan=-.15)
# send line pops in, then a soft whoosh as it leaves before the wrap
tr.add(5.55, pop(1.4), .5); tr.add(5.62, bell(88, .6), .16); tr.add(5.74, bell(95, .6), .14)
tr.add(7.55, whoosh(.3, up=False), .1)
# wrap the tail past 8 s back to the start so the loop is seamless
n = int(D * SR); x = tr.x
x[:x.shape[0] - n] += x[n:]
out = master(x[:n], 0)
sf.write(sys.argv[1], out, SR); print('ok')
