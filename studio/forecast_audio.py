import sys, numpy as np, soundfile as sf
from synth import *
D = 11.0
tr = Track(D)
IT = [1.7, 3.6, 5.5, 7.4]; END = 9.1

# smooth "weather channel" groove: electric piano 9ths, walking bass, brushes, 92 BPM
bpm = 92; b = 60 / bpm
chords = [[62, 65, 69, 72, 76], [55, 59, 62, 65, 69], [60, 64, 67, 71, 74], [57, 60, 64, 67, 71]]
walks = [[38, 41, 43, 45], [43, 47, 50, 48], [36, 40, 43, 45], [45, 43, 41, 40]]
M = Track(D)
for k in range(int(D / b) + 1):
    t = k * b; bar = k // 4; c = bar % 4; beat = k % 4
    if beat == 0: M.add(t, keys(chords[c], b * 3.8, bright=.7), .4, pan=-.15)
    if beat == 2: M.add(t + b * .5, keys([m + 12 for m in chords[c][2:]], b * 1.2, bright=.5), .18, pan=.2)
    M.add(t, bass(walks[c][beat], b * .9), .55)
    M.add(t, lp(shaker(.12), 6000), .22, pan=.3)
    M.add(t + b * .62, hat(), .12, pan=.3)
    if beat in (1, 3): M.add(t, lp(clap(), 2200), .16)
    if beat == 0: M.add(t, kick(.3), .35)
fade = np.ones(M.n); i0 = int((D - 1.0) * SR); fade[i0:] = np.linspace(1, 0, M.n - i0)
M.x *= fade[:, None]; tr.x += M.x * .6

# forecast intro chime on the hook
for k, m in enumerate((72, 76, 79)): tr.add(0.02 + k * .12, bell(m, 1.2), .3, pan=-.2 + .2 * k)
def fwip(d=.16, lo=1800, hi=7000):
    t = T(d); return bp(rng.standard_normal(len(t)), lo, hi) * np.sin(np.pi * t / d) ** 2
for i, a in enumerate(IT):
    tr.add(a - .05, whoosh(.3), .25, pan=-.3)
    tr.add(a + .02 if i == 0 else a, fwip(), .45, pan=-.35)     # card pops / flips
    tr.add(a + .05, pop(.8), .25)                                 # Big Load lands
def plip(m, d=.18):
    t = T(d); f = hz(m) * (1 + .6 * np.exp(-t * 40)); ph = 2*np.pi*np.cumsum(f)/SR
    return np.sin(ph) * np.exp(-t * 26) * .6
# Friday: red wine rain
for k in range(9): tr.add(IT[0] + .25 + k * .17, plip(84 - (k % 3) * 3), .3, pan=-.5 + (k % 5) * .2)
# Saturday: glitter shimmer
for k in range(6): tr.add(IT[1] + .15 + k * .2, glint(), .32, pan=-.4 + (k % 4) * .25)
t = T(1.6); tr.add(IT[1] + .15, hp(rng.standard_normal(len(t)), 8000) * np.sin(np.pi * t / 1.6) * .25, .5)
tr.add(IT[1] + .5, glint(), .4)   # Big Load's shades glint
# Sunday: eggnog drips + a slurp of matcha
for k in range(9): tr.add(IT[2] + .3 + k * .15, plip(70 - (k % 3) * 2, .22), .32, pan=-.4 + (k % 5) * .2)
tr.add(IT[2] + .65, slurp(.45), .35, pan=.25)
# Monday: sun comes out, stack builds
for k, m in enumerate((74, 78, 81, 86)): tr.add(IT[3] + .05 + k * .06, bell(m, 1.0), .28, pan=-.3 + .2 * k)
def flump():
    t = T(.3)
    body = np.sin(2*np.pi*np.cumsum(70 + 90*np.exp(-t*30))/SR) * np.exp(-t * 14)
    return body * .9 + lp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 22) * .8
for k in range(1, 5): tr.add(IT[3] + .35 + k * .18, flump(), .45)
tr.add(IT[3] + .6, glint(), .35)
# end card: spin, chime, slurp
tr.add(END + .2, whoosh(.6), .4)
tr.add(END + .6, pop(1.1), .45)
for k, m in enumerate((74, 78, 81, 86)): tr.add(END + .62 + k * .07, bell(m), .3, pan=-.3 + .2 * k)
tr.add(END + 1.0, slurp(.5), .45, pan=.25)
out = master(tr.x, 0); sf.write(sys.argv[1], out, SR); print('ok')
