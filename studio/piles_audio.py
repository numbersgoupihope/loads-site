import sys, numpy as np, soundfile as sf
from synth import *
D = 10.0; PAD = 1.5
tr = Track(D + PAD)
HL = [0.6, 2.2, 3.8, 5.4]; CTA = 7.0
def mar(m, d=.35):   # marimba-ish: wooden mallet tone
    t = T(d); f = hz(m)
    return (np.sin(2*np.pi*f*t) + .25*np.sin(2*np.pi*4*f*t)*np.exp(-t*30)) * np.exp(-t * 9) * env(len(t), .002, .05) * .6
# playful marimba groove, 100 BPM, loops on itself (tail wraps to the start)
bpm = 100; b = 60 / bpm
prog_ = [[60, 64, 67, 72], [57, 60, 64, 69], [53, 57, 60, 65], [55, 59, 62, 67]]
roots = [48, 45, 41, 43]
patt = [0, 2, 1, 3, 2, 1, 3, 2]
for k in range(int((D + PAD) / b) + 1):
    t = k * b; c = (k // 4) % 4; ch = prog_[c]
    for j in range(2): tr.add(t + j * b / 2, mar(ch[patt[(k * 2 + j) % 8]] + 12), .35, pan=-.3 + .6 * j)
    if k % 2 == 0: tr.add(t, kick(.3), .45)
    if k % 2 == 1: tr.add(t, lp(clap(), 3500), .25)
    tr.add(t + b / 2, shaker(), .16, pan=.3)
    if k % 4 == 0: tr.add(t, bass(roots[c], b * 3.4), .45)
# each tile's turn: a pop with a rising note (1, 2, 3, 4)
for i, a in enumerate(HL):
    tr.add(a, pop(1.0 + i * .15), .4); tr.add(a, bell([76, 79, 83, 88][i], .6), .28, pan=-.3 + i * .2)
def flump():
    t = T(.3)
    body = np.sin(2*np.pi*np.cumsum(70 + 90*np.exp(-t*30))/SR) * np.exp(-t * 14)
    return body * .9 + lp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 22) * .8
def fwip(d=.16, lo=1800, hi=7000):
    t = T(d); return bp(rng.standard_normal(len(t)), lo, hi) * np.sin(np.pi * t / d) ** 2
# 1: one more shirt lands on the chair
tr.add(HL[0] + .25, whoosh(.35, up=False), .35); tr.add(HL[0] + .6, flump(), .7)
# 2: hoodie flies onto the floor pile, dust puff
tr.add(HL[1] + .2, whoosh(.4), .4, pan=.5); tr.add(HL[1] + .6, flump(), .7)
t = T(.4); tr.add(HL[1] + .62, lp(rng.standard_normal(len(t)), 2000) * np.exp(-t * 10) * .4, .4)
# 3: towel tips over, clean sparkles
tr.add(HL[2] + .3, fwip(), .5, pan=.3)
for k in range(3): tr.add(HL[2] + .2 + k * .32, glint(), .3, pan=-.4 + k * .4)
# 4: Big Load hops, glint, check mark, sip
tr.add(HL[3] + .02, pop(.9), .4); tr.add(HL[3] + .5, thud(), .35)
tr.add(HL[3] + .3, glint(), .35)
for k, m in enumerate((84, 88, 91)): tr.add(HL[3] + .47 + k * .05, bell(m, .7), .3)
tr.add(HL[3] + .62, slurp(.45), .35, pan=.25)
# CTA: chord sting, tiles pulse
for k, m in enumerate((72, 76, 79, 84)): tr.add(CTA + k * .06, bell(m, 1.0), .3, pan=-.3 + .2 * k)
tr.add(CTA, whoosh(.3), .3)
for k in range(4): tr.add(CTA + .4 + k * .2, mar(84 + [0, 4, 7, 12][k]), .35)
tr.add(9.4, whoosh(.35, up=False), .3)
n = int(D * SR); x = tr.x
x[:x.shape[0] - n] += x[n:]
out = master(x[:n], 0); sf.write(sys.argv[1], out, SR); print('ok')
