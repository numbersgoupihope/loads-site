import sys, numpy as np, soundfile as sf
from synth import *
# pajamas.html: same groove family as hoodies/sweater (8 s seamless loop, one pajama top a second), with a little
# music-box line on top for Christmas Eve. Swishes on the two sleeve folds and the bottom fold, a soft button tick.
D = 8.0; PAD = 1.5
tr = Track(D + PAD)
chords = [[62, 66, 69, 73], [59, 62, 66, 69], [55, 59, 62, 66], [57, 61, 64, 67]]
roots = [50, 47, 43, 45]
melody = [78, 76, 74, 73, 74, 76, 74, 69]          # one music-box note per landing
def fwip(d=.13, lo=1800, hi=7000):
    t = T(d); return bp(rng.standard_normal(len(t)), lo, hi) * np.sin(np.pi * t / d) ** 2
def flump():
    t = T(.3)
    body = np.sin(2*np.pi*np.cumsum(70 + 90*np.exp(-t*30))/SR) * np.exp(-t * 14)
    cloth = lp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 22) * .8
    return body * .9 + cloth
def musicbox(m, d=.9):
    t = T(d); f = hz(m)
    return (np.sin(2*np.pi*f*t) + .3*np.sin(2*np.pi*4*f*t)*np.exp(-t*12)) * np.exp(-t * 4.5) * env(len(t), .002, .05)
for c in range(8):
    t0 = c * 1.0
    tr.add(t0 + .01, whoosh(.13), .14, pan=-.5)                   # tossed in from the left
    tr.add(t0 + .13, fwip(), .45, pan=-.35)                       # left sleeve
    tr.add(t0 + .29, fwip(.13, 2200, 8000), .45, pan=.35)         # right sleeve
    tr.add(t0 + .47, fwip(.17, 1200, 6000), .5)                   # bottom folds up
    tr.add(t0 + .55, tick(), .12)
    tr.add(t0 + .66, whoosh(.17), .15)
    tr.add(t0 + .84, flump(), .75)
    tr.add(t0 + .84, kick(), .45)
    tr.add(t0 + .34, lp(clap(), 3500), .2)
    for h in range(4): tr.add(t0 + .07 + h * .25, hat(), .14 if h % 2 else .08, pan=.3)
    tr.add(t0 + .84, musicbox(melody[c]), .2, pan=.25)
    tr.add(t0 + .84, bass(roots[(c // 2) % 4], .45), .45)
    if c % 2 == 0: tr.add(t0 + .84, keys([m + 12 for m in chords[(c // 2) % 4]], 2.0, bright=.8), .3, pan=-.15)
# wrap the tail past 8 s back to the start so the loop is seamless
n = int(D * SR); x = tr.x
x[:x.shape[0] - n] += x[n:]
out = master(x[:n], 0)
sf.write(sys.argv[1], out, SR); print('ok')
