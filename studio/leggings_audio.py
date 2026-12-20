import sys, numpy as np, soundfile as sf
from synth import *
# leggings.html: same groove family as jeans_audio.py, a step up; lighter stretch-fabric swishes for the leg and knee folds
# and a small elastic snap from the waistband in place of the jeans' button clink
D = 8.0; PAD = 1.5
tr = Track(D + PAD)
chords = [[59, 63, 66, 70], [56, 59, 63, 66], [52, 56, 59, 63], [54, 58, 61, 64]]
roots = [47, 44, 40, 42]
def fwip(d=.13, lo=1800, hi=7000):
    t = T(d); return bp(rng.standard_normal(len(t)), lo, hi) * np.sin(np.pi * t / d) ** 2
def flump():
    t = T(.3)
    body = np.sin(2*np.pi*np.cumsum(70 + 90*np.exp(-t*30))/SR) * np.exp(-t * 14)
    cloth = lp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 22) * .8
    return body * .9 + cloth
def clink():   # elastic snap: a quick pitch drop with a little noise
    t = T(.14); f = 900 * np.exp(-t * 30) + 180; ph = 2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph) * np.exp(-t * 35) + bp(rng.standard_normal(len(t)), 2000, 6000) * np.exp(-t * 80) * .4) * .5
for c in range(8):
    t0 = c * 1.0
    tr.add(t0 + .01, whoosh(.13), .14, pan=-.5)                   # tossed in from the left
    tr.add(t0 + .17, fwip(.2, 1500, 7000), .5, pan=-.2)            # left leg over the right
    tr.add(t0 + .3, clink(), .3, pan=.2)
    tr.add(t0 + .45, fwip(.18, 1200, 6000), .5)                    # fold up at the knee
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
