import sys, numpy as np, soundfile as sf
from synth import *
# foldorball.html (9 s = two 4.5 s rounds, loops): the left column folds (three crisp swishes panned left, a neat thump on
# the stack), the right column balls it up (a frantic scrunch panned right, a cartoon boing on the heap). 120 bpm groove,
# two pops as the next pair of sheets opens. Same synth kit as the fold loops.
D = 9.0; PAD = 1.5
tr = Track(D + PAD)
def fwip(d=.13, lo=1800, hi=7000):
    t = T(d); return bp(rng.standard_normal(len(t)), lo, hi) * np.sin(np.pi * t / d) ** 2
def flump():
    t = T(.3)
    body = np.sin(2*np.pi*np.cumsum(70 + 90*np.exp(-t*30))/SR) * np.exp(-t * 14)
    return body * .9 + lp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 22) * .8
def scrunch(d):
    t = T(d); nz = rng.standard_normal(len(t))
    grit = bp(nz, 1500, 7000) * (0.5 + 0.5 * np.abs(np.sin(2*np.pi*11*t + 3*np.sin(2*np.pi*3*t))))
    return (grit * 0.6 + crackle(d, 60)[:len(t)] * 2.0) * np.sin(np.pi * t / d) ** .6
def boing(d=.45):
    t = T(d); f = 180 + 120*np.sin(2*np.pi*9*t)*np.exp(-t*6); ph = 2*np.pi*np.cumsum(f)/SR
    return np.sin(ph) * np.exp(-t * 6) * env(len(t), .005, .08) * .8
chords = [[60, 64, 67, 71], [57, 60, 64, 67], [62, 65, 69, 72], [55, 59, 62, 65]]
roots = [48, 45, 50, 43]
for r in range(2):
    t0 = r * 4.5
    tr.add(t0 + .35, fwip(.2, 900, 5000), .5, pan=-.55)     # fold 1
    tr.add(t0 + .95, fwip(.16, 1300, 6500), .45, pan=-.55)  # fold 2
    tr.add(t0 + 1.5, fwip(.14, 1800, 8000), .42, pan=-.55)  # fold 3
    tr.add(t0 + .35, scrunch(1.6), .38, pan=.6)              # balling it up
    tr.add(t0 + 2.05, whoosh(.38), .18, pan=-.4); tr.add(t0 + 2.05, whoosh(.38), .18, pan=.4)
    tr.add(t0 + 2.45, flump(), .75, pan=-.45)                # neat landing
    tr.add(t0 + 2.43, boing(), .5, pan=.5)                   # ball lands
    tr.add(t0 + 2.6, pop(.7), .2, pan=.5)
    tr.add(t0 + 2.55, whoosh(.4, up=False), .1)              # piles move down
    tr.add(t0 + 4.0, pop(1.2), .35, pan=-.4); tr.add(t0 + 4.05, pop(1.35), .35, pan=.4)
    tr.add(t0 + 4.0, whoosh(.45), .12)
for b in range(18):
    t0 = b * .5
    if b % 2 == 0: tr.add(t0, kick(), .4)
    if b % 4 == 2: tr.add(t0, lp(clap(), 3500), .22)
    tr.add(t0, hat(), .1, pan=.3); tr.add(t0 + .25, hat(), .14, pan=.3)
    if b % 4 == 0:
        k = (b // 4) % 4
        tr.add(t0, bass(roots[k], .9), .42)
        tr.add(t0, keys([m + 12 for m in chords[k]], 1.9, bright=.7), .26, pan=-.1)
# wrap the tail past 9 s back to the start so the loop is seamless
n = int(D * SR); x = tr.x
x[:x.shape[0] - n] += x[n:]
out = master(x[:n], 0)
sf.write(sys.argv[1], out, SR); print('ok')
