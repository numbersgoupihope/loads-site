import sys, numpy as np, soundfile as sf
from synth import *
D = 12.5
tr = Track(D)
S1, S2, S3, S4 = 1.6, 4.1, 6.6, 9.0
def saw(f, t): return 2 * ((f * t) % 1) - 1
def brass(midis, d, cutoff=2600):
    t = T(d); s = np.zeros(len(t))
    for m in midis:
        for det in (.996, 1.0, 1.005): s += saw(hz(m) * det, t)
    return lp(s, cutoff) * env(len(t), .015, .35) * np.exp(-t * 1.2) / (3 * len(midis))
def timpani(m=40, d=1.2):
    t = T(d); f = hz(m) * (1 + .15 * np.exp(-t * 12)); ph = 2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph) + .3*np.sin(2*ph)) * np.exp(-t * 3.2) + lp(rng.standard_normal(len(t)), 500) * np.exp(-t * 30) * .5
def violin(m, d, vib=5.5):
    t = T(d); f = hz(m) * (1 + .006 * np.sin(2*np.pi*vib*t) * np.minimum(1, t / .25)); ph = 2*np.pi*np.cumsum(f)/SR
    return lp(2 * ((ph / (2*np.pi)) % 1) - 1, 3200) * env(len(t), .12, .2) * .5
def pluck(m, d=1.0):
    f = hz(m); N = int(SR / f); buf = rng.uniform(-1, 1, N); out = np.zeros(int(d * SR))
    for i in range(len(out)):
        out[i] = buf[i % N]; buf[i % N] = .5 * (buf[i % N] + buf[(i + 1) % N]) * .996
    return out * .6
def choir(midis, d):
    t = T(d); s = np.zeros(len(t))
    for m in midis:
        for det in (.995, 1.0, 1.006): s += np.sin(2*np.pi*hz(m)*det*t) * (1 + .1*np.sin(2*np.pi*5*t))
    return lp(s, 1800) * env(len(t), .3, .6) / (3 * len(midis))
def squeak(m=84, d=.25):
    t = T(d); f = hz(m) * (1 + .25 * np.sin(np.pi * t / d)); ph = 2*np.pi*np.cumsum(f)/SR
    return np.sin(ph) * np.sin(np.pi * t / d) * .5

# ---- cold open: EP. 2 sting, ticking suspense, harp run
tr.add(0.0, brass([57, 60, 64, 69], 1.3, 3000), .9); tr.add(0.0, timpani(38, 1.5), .9)
for k, m in enumerate([57, 60, 64, 69, 72, 76, 81]): tr.add(.05 + k * .05, pluck(m, .8), .3, pan=-.4 + k * .12)
for k in range(6): tr.add(.35 + k * .2, tick(), .5, pan=(-.3 if k % 2 else .3))
tr.add(.2, choir([57, 64, 69], 1.4), .3)

# ---- Venice: surf, ukulele-ish plucks, hops, the shout, the deflate
t = T(2.5); surf = lp(rng.standard_normal(len(t)), 900) * (0.55 + 0.45 * np.sin(2*np.pi*0.6*t) ** 2) * env(len(t), .2, .3)
tr.add(S1, surf, .35)
tr.add(S1 - .02, whoosh(.3), .4)
for k, (ch, r) in enumerate([([60, 64, 67], 48), ([65, 69, 72], 53)]):
    for j, m in enumerate(ch + [ch[0] + 12]): tr.add(S1 + k * .65 + j * .09, pluck(m + 12, .6), .3, pan=-.2 + j * .12)
    tr.add(S1 + k * .65, bass(r, .6), .35)
for k in range(3): tr.add(S1 + k * .2 + .05, pop(1.3 + k * .1), .3)
tr.add(S1 + .6, squeak(88, .3), .5); tr.add(S1 + .6, brass([72, 76, 79], .4), .5)
for k in range(2): tr.add(S1 + 1.3 + k * .3, pop(1.5), .3)
tr.add(S1 + 1.95, womp(60, .3), .55); tr.add(S1 + 2.25, womp(55, .5), .55)
t = T(.6); tr.add(S1 + 2.0, bp(rng.standard_normal(len(t)), 300, 1600) * np.sin(np.pi * t / .6) * np.linspace(1, .3, len(t)), .3)

# ---- Hills: wind, letters pop up, hopeful chord, then the sad violin
t = T(2.5); wind = bp(rng.standard_normal(len(t)), 300, 1200) * (0.5 + 0.5 * np.sin(2*np.pi*.4*t)) * env(len(t), .3, .4)
tr.add(S2, wind, .25); tr.add(S2 - .02, whoosh(.3), .4)
for i in range(7): tr.add(S2 + .15 + i * .1, pop(1.0 + i * .12), .4, pan=-.5 + i * .16)
tr.add(S2 + .9, keys([60, 64, 67, 72], 1.0, bright=.8), .4); tr.add(S2 + .9, bass(48, .9), .35)
for a, m, d in [(1.5, 72, .35), (1.85, 71, .3), (2.15, 67, .45)]: tr.add(S2 + a, violin(m, d), .45)
tr.add(S2 + 1.5, keys([57, 60, 64], 1.0, bright=.5), .35)

# ---- Downtown: night pad, spotlight clunk + hum, lonely piano
tr.add(S3 - .02, whoosh(.3), .4)
tr.add(S3, choir([50, 57, 62, 65], 2.4), .4)
t = T(.08); clunk = bp(rng.standard_normal(len(t)), 500, 3000) * np.exp(-t * 60)
tr.add(S3 + .35, clunk, .7); tr.add(S3 + .35, thud() * .5, .4)
t = T(2.0); hum = (np.sin(2*np.pi*120*t) * .3 + np.sin(2*np.pi*240*t) * .15) * env(len(t), .05, .4)
tr.add(S3 + .38, hum, .18)
for a, m in [(1.5, 62), (1.8, 60), (2.05, 57)]: tr.add(S3 + a, keys([m], .7, bright=.5), .45)
t = T(2.3); tr.add(S3, lp(rng.standard_normal(len(t)), 300) * .3 * env(len(t), .3, .3), .3)   # distant traffic

# ---- Street: Big Load's beat, matcha slurp, the sock waves, record scratch, cliffhanger
bpm = 96; b = 60 / bpm
for k in range(5):
    a = S4 + .15 + k * b
    if a > S4 + 1.9: break
    tr.add(a, kick(), .7)
    if k % 2: tr.add(a, clap(), .4)
    tr.add(a + b / 2, hat(), .25)
    tr.add(a, bass(41 if k < 2 else 43, b * .8), .5)
tr.add(S4 + .45, slurp(.45), .35, pan=.2)
for k in range(6): tr.add(S4 + 1.1 + k * .15, squeak(86 + (k % 2) * 3, .12), .3, pan=.2)
def scratch():
    t = T(.35); f = 600 + 900 * np.sin(2*np.pi*3*t); ph = 2*np.pi*np.cumsum(f)/SR
    return bp(rng.standard_normal(len(t)), 400, 4000) * (0.5 + 0.5*np.sin(ph)) * np.sin(np.pi*t/.35) * 1.2
tr.add(S4 + 1.85, scratch(), .7)
for k, (a, ch) in enumerate([(1.95, [45, 52, 57, 60]), (2.2, [46, 53, 58, 61]), (2.45, [47, 54, 59, 62])]):
    tr.add(S4 + a, brass([m + 12 for m in ch], .6 if k < 2 else 1.3), .9)
    tr.add(S4 + a, timpani(40 + k), .7)
tr.add(S4 + 2.5, pop(1.1), .45)
tr.add(S4 + 2.6, choir([57, 60, 64, 69], 1.0), .3)
x = tr.x; i0 = int((D - .4) * SR); x[i0:] *= np.linspace(1, 0, x.shape[0] - i0)[:, None]
out = master(x, 0); sf.write(sys.argv[1], out, SR); print('ok')
