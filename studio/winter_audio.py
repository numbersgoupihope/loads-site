import sys, numpy as np, soundfile as sf
from synth import *
# winter.html: same cozy plucked groove as thanks_audio.py, now with sleigh-style shakers and bells;
# a falling tone as the thermometer drops, teeth chatter, ice tinks, steam hiss, scarf swish, hoodie flumps, gulp
D = 11.0
tr = Track(D)
IT = [1.7, 3.6, 5.6, 7.5]; END = 9.1
def pluck(m, d=1.0):
    f = hz(m); N = int(SR / f); buf = rng.uniform(-1, 1, N); out = np.zeros(int(d * SR))
    for i in range(len(out)):
        out[i] = buf[i % N]; buf[i % N] = .5 * (buf[i % N] + buf[(i + 1) % N]) * .995
    return out * .6
bpm = 104; b = 60 / bpm
prog_ = [[57, 60, 64, 69], [53, 57, 60, 65], [55, 59, 62, 67], [52, 55, 59, 64]]
roots = [45, 41, 43, 40]
M = Track(D)
for k in range(int(D / b) + 1):
    t = k * b; c = (k // 4) % 4; ch = prog_[c]
    for j, s16 in enumerate((0, .5)):
        M.add(t + s16 * b, pluck(ch[(k * 2 + j) % 4] + 12, .9), .3, pan=-.25 + .5 * j)
    if k % 2 == 0: M.add(t, kick(), .5)
    if k % 2 == 1: M.add(t, lp(clap(), 3000), .25)
    for j in range(4): M.add(t + j * b / 4, shaker(.06), .2 if j % 2 else .12, pan=.35)   # sleigh-ish shaker
    if k % 4 == 0: M.add(t, bass(roots[c], b * 3.5), .5)
    if k % 8 == 0: M.add(t, bell(81 + (k // 8) % 2 * 3, 1.2), .08, pan=-.4)
fade = np.ones(M.n); i0 = int((D - 1.0) * SR); fade[i0:] = np.linspace(1, 0, M.n - i0)
M.x *= fade[:, None]; tr.x += M.x * .6
tr.add(0.03, bell(81, 1.4), .35); tr.add(0.12, bell(88, 1.4), .3)
for a in IT: tr.add(a - .05, whoosh(.3), .25, pan=-.3)
# step 1: thermometer pops in, temperature slides down, chattering teeth
tr.add(IT[0] + .08, pop(1.0), .45, pan=-.4)
def fall(d=.85):
    t = T(d); f = 900 * (0.4 ** (t / d)); ph = 2*np.pi*np.cumsum(f)/SR
    return np.sin(ph) * env(len(t), .03, .1) * .35
tr.add(IT[0] + .35, fall(), .5, pan=-.3)
def chatter(d=.7):
    s = np.zeros(int(d * SR))
    for k in range(int(d / .045)):
        i = int(k * .045 * SR); tk = tick(); s[i:i + len(tk)] += tk * (.6 + .4 * (k % 2))
    return lp(s, 5000)
tr.add(IT[0] + 1.15, chatter(), .5, pan=.3)
tr.add(IT[0] + 1.2, pop(.7), .3)
# step 2: ice cubes pop out and tink, steam hiss, a careful sip
for i in range(2):
    tr.add(IT[1] + .3 + i * .12, pop(1.8 + i * .3), .35, pan=.4)
    tr.add(IT[1] + .8 + i * .12, bell(96 + i * 2, .4), .12, pan=.6)
def hiss(d=1.0):
    t = T(d); return bp(rng.standard_normal(len(t)), 3000, 9000) * np.sin(np.pi * t / d) ** 2 * .25
tr.add(IT[1] + .6, hiss(), .35, pan=.45)
tr.add(IT[1] + 1.1, slurp(.4), .4, pan=.3)
# step 3: scarf swish around, tail boing, proud hop
def fwip(d=.2, lo=1500, hi=7000):
    t = T(d); return bp(rng.standard_normal(len(t)), lo, hi) * np.sin(np.pi * t / d) ** 2
tr.add(IT[2] + .3, fwip(.3), .55)
def boing():
    t = T(.5); f = 340 * (1 + .5 * np.exp(-t * 6) * np.sin(2*np.pi*14*t)); ph = 2*np.pi*np.cumsum(f)/SR
    return np.sin(ph) * np.exp(-t * 6) * .45
tr.add(IT[2] + .66, boing(), .45, pan=.2)
tr.add(IT[2] + 1.4, thud(), .5); tr.add(IT[2] + 1.42, pop(1.3), .25)
# step 4: three hoodies flump into a pile, then get thrown in and gulped
def flump():
    t = T(.3)
    body = np.sin(2*np.pi*np.cumsum(70 + 90*np.exp(-t*30))/SR) * np.exp(-t * 14)
    return body * .9 + lp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 22) * .8
for i in range(3):
    tr.add(IT[3] + .1 + i * .2, whoosh(.25), .18, pan=-.6)
    tr.add(IT[3] + .4 + i * .2, flump(), .6, pan=-.4)
tr.add(IT[3] + .85, whoosh(.45), .45, pan=.2)
tr.add(IT[3] + 1.35, pop(.55), .8); tr.add(IT[3] + 1.37, kick(), .3)
# end: chime + slurp
tr.add(END + .2, whoosh(.4), .3)
tr.add(END + .6, pop(1.1), .45)
for k, m in enumerate((81, 84, 88, 93)): tr.add(END + .62 + k * .07, bell(m), .3, pan=-.3 + .2 * k)
tr.add(END + 1.0, slurp(.5), .45, pan=.25)
out = master(tr.x, 0); sf.write(sys.argv[1], out, SR); print('ok')
