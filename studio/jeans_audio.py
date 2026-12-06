import sys, numpy as np, soundfile as sf
from synth import *
# same groove family as towels/hoodies, a fourth down; a denim swish for the leg fold, a heavier one for the knee fold,
# a little metal clink from the button on each fold
D = 8.0; PAD = 1.5
tr = Track(D + PAD)
chords = [[57, 61, 64, 68], [54, 57, 61, 64], [50, 54, 57, 61], [52, 56, 59, 62]]
roots = [45, 42, 38, 40]
def fwip(d=.13, lo=1800, hi=7000):
    t = T(d); return bp(rng.standard_normal(len(t)), lo, hi) * np.sin(np.pi * t / d) ** 2
def flump():
    t = T(.3)
    body = np.sin(2*np.pi*np.cumsum(70 + 90*np.exp(-t*30))/SR) * np.exp(-t * 14)
    cloth = lp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 22) * .8
    return body * .9 + cloth
def clink():
    t = T(.18); return (np.sin(2*np.pi*3100*t) + .5*np.sin(2*np.pi*4650*t)) * np.exp(-t * 40) * .4
for c in range(8):
    t0 = c * 1.0
    tr.add(t0 + .01, whoosh(.13), .14, pan=-.5)                   # tossed in from the left
    tr.add(t0 + .17, fwip(.2, 900, 5000), .55, pan=-.2)            # left leg over the right
    tr.add(t0 + .3, clink(), .3, pan=.2)
    tr.add(t0 + .45, fwip(.18, 700, 4200), .55)                    # fold up at the knee
    tr.add(t0 + .58, clink(), .22)
    tr.add(t0 + .66, whoosh(.17), .15)
    tr.add(t0 + .84, flump(), .8)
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
