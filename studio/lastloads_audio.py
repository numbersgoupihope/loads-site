import sys, numpy as np, soundfile as sf
from synth import *
# lastloads.html (9.5 s, loops): the towels groove (towels_audio.py) for the eight folds, with a bell on each landing that
# climbs as the count drops to 0, then a party popper, a fizz of sparkles and a big chord for 2027 at 7.84 s.
D = 9.5; PAD = 1.5
tr = Track(D + PAD)
chords = [[60, 64, 67, 71], [57, 60, 64, 67], [53, 57, 60, 64], [55, 59, 62, 65]]
roots = [48, 45, 41, 43]
climb = [72, 74, 76, 77, 79, 81, 83, 84]
def fwip(d=.16, lo=1800, hi=7000):
    t = T(d); return bp(rng.standard_normal(len(t)), lo, hi) * np.sin(np.pi * t / d) ** 2
def flump():
    t = T(.3)
    body = np.sin(2*np.pi*np.cumsum(70 + 90*np.exp(-t*30))/SR) * np.exp(-t * 14)
    cloth = lp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 22) * .8
    return body * .9 + cloth
def popper():
    t = T(.35); nz = rng.standard_normal(len(t))
    return (bp(nz, 800, 6000) * np.exp(-t * 18) + np.sin(2*np.pi*np.cumsum(200 + 300*np.exp(-t*50))/SR) * np.exp(-t * 30)) * .9
def fizz(d=1.0):
    s = np.zeros(int(d * SR))
    for _ in range(40):
        i = rng.integers(0, len(s) - 4000); f = rng.uniform(3000, 7000); tt = np.arange(3000) / SR
        s[i:i+3000] += np.sin(2*np.pi*f*tt) * np.exp(-tt * 60) * rng.uniform(.2, .6)
    return s * np.linspace(1, .2, len(s))
for c in range(8):
    t0 = c * 1.0
    tr.add(t0 + .01, whoosh(.14), .14, pan=-.5)                   # tossed in from the left
    tr.add(t0 + .14, fwip(.22, 1200, 6000), .5, pan=-.2)          # fold 1
    tr.add(t0 + .40, fwip(.2, 1600, 7000), .45, pan=.2)           # fold 2
    tr.add(t0 + .64, whoosh(.18), .15)
    tr.add(t0 + .84, flump(), .75)
    tr.add(t0 + .84, kick(), .45)
    tr.add(t0 + .34, lp(clap(), 3500), .2)
    for h in range(4): tr.add(t0 + .07 + h * .25, hat(), .14 if h % 2 else .08, pan=.3)
    tr.add(t0 + .84, bell(climb[c], .8), .16 + .015 * c, pan=.25)
    tr.add(t0 + .84, bass(roots[(c // 2) % 4], .45), .45)
    if c % 2 == 0: tr.add(t0 + .84, keys([m + 12 for m in chords[(c // 2) % 4]], 2.0, bright=.8), .3, pan=-.15)
# 2027
tr.add(7.86, popper(), .7)
tr.add(7.9, fizz(1.0), .35)
for m in (60, 64, 67, 72, 76): tr.add(7.9, keys([m + 12], 1.2, bright=1.0), .16)
tr.add(7.9, bass(36, 1.0), .5)
tr.add(7.95, pop(1.3), .3)                                     # pill
tr.add(9.22, pop(.9), .2)
# wrap the tail past 9.5 s back to the start so the loop is seamless
n = int(D * SR); x = tr.x
x[:x.shape[0] - n] += x[n:]
out = master(x[:n], 0)
sf.write(sys.argv[1], out, SR); print('ok')
