import sys, numpy as np, soundfile as sf
from synth import *
# same groove family as hoodies_audio.py, a step up and softer (baby clothes): two sleeve swishes, three little snap pops
# for the tab, the bottom fold, and Big Load's slurp every two seconds
D = 8.0; PAD = 1.5
tr = Track(D + PAD)
chords = [[64, 67, 71, 74], [60, 64, 67, 71], [57, 60, 64, 67], [59, 62, 66, 69]]
roots = [52, 48, 45, 47]
def fwip(d=.13, lo=1800, hi=7000):
    t = T(d); return bp(rng.standard_normal(len(t)), lo, hi) * np.sin(np.pi * t / d) ** 2
def flump():
    t = T(.3)
    body = np.sin(2*np.pi*np.cumsum(80 + 90*np.exp(-t*30))/SR) * np.exp(-t * 15)
    cloth = lp(rng.standard_normal(len(t)), 1300) * np.exp(-t * 22) * .7
    return body * .85 + cloth
for c in range(8):
    t0 = c * 1.0
    tr.add(t0 + .01, whoosh(.13), .13, pan=.5)                    # tossed in from the right
    tr.add(t0 + .13, fwip(.11, 2400, 8000), .4, pan=-.35)          # left sleeve
    tr.add(t0 + .26, fwip(.11, 2600, 9000), .4, pan=.35)           # right sleeve
    for j in range(3): tr.add(t0 + .4 + j * .03, pop(2.2 + j * .2), .18)   # snaps on the tab
    tr.add(t0 + .52, fwip(.15, 1300, 6500), .45)                   # bottom folds up
    tr.add(t0 + .66, whoosh(.17), .13)
    tr.add(t0 + .84, flump(), .7)
    tr.add(t0 + .84, kick(), .4)
    tr.add(t0 + .34, lp(clap(), 3500), .16)
    for h in range(4): tr.add(t0 + .07 + h * .25, hat(), .12 if h % 2 else .07, pan=.3)
    tr.add(t0 + .84, bass(roots[(c // 2) % 4], .45), .42)
    if c % 2 == 0: tr.add(t0 + .84, keys([m + 12 for m in chords[(c // 2) % 4]], 2.0, bright=.7), .3, pan=-.15)
for k in range(4): tr.add(k * 2 + .66, slurp(.3), .28, pan=-.5)    # Big Load sips (bottom left)
n = int(D * SR); x = tr.x
x[:x.shape[0] - n] += x[n:]
out = master(x[:n], 0)
sf.write(sys.argv[1], out, SR); print('ok')
