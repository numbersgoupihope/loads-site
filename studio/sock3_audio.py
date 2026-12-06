import sys, numpy as np, soundfile as sf
from synth import *
# sock3.html (finale): same telenovela kit as sock2_audio.py (helpers copied from it); this time it resolves in a major key
D = 14.0
tr = Track(D)
S1, S2, S3, S4 = 1.7, 5.0, 8.4, 11.6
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


# ---- cold open: FINALE sting, ticking suspense, harp run
tr.add(0.0, brass([57, 60, 64, 69], 1.4, 3000), .9); tr.add(0.0, timpani(38, 1.5), .9)
for k, m in enumerate([57, 60, 64, 69, 72, 76, 81]): tr.add(.05 + k * .05, pluck(m, .8), .3, pan=-.4 + k * .12)
for k in range(6): tr.add(.35 + k * .2, tick(), .5, pan=(-.3 if k % 2 else .3))
tr.add(.2, choir([57, 64, 69], 1.5), .3)

# ---- Big Load's block: his beat, Lefty hops in, the call-out, the jolt, the shrug, the guilty sock wiggle
tr.add(S1 - .02, whoosh(.3), .4)
bpm = 96; b = 60 / bpm
for k in range(6):
    a = S1 + k * b
    tr.add(a, kick(), .55)
    if k % 2: tr.add(a, lp(clap(), 3500), .3)
    tr.add(a + b / 2, hat(), .2)
    tr.add(a, bass(41 if k < 3 else 43, b * .8), .45)
tr.add(S1 + .35, slurp(.4), .3, pan=.3)
for k in range(3): tr.add(S1 + .15 + k * .3, pop(1.3 + k * .1), .35, pan=-.4)
tr.add(S1 + 1.25, squeak(88, .3), .5); tr.add(S1 + 1.25, brass([72, 76, 79], .4), .6); tr.add(S1 + 1.25, timpani(40, .8), .5)
def boing():
    t = T(.5); f = 300 * (1 + .5 * np.exp(-t * 6) * np.sin(2*np.pi*14*t)); ph = 2*np.pi*np.cumsum(f)/SR
    return np.sin(ph) * np.exp(-t * 6) * .45
tr.add(S1 + 1.4, boing(), .45, pan=.3)
tr.add(S1 + 2.2, womp(55, .45), .45, pan=.3)
for k in range(5): tr.add(S1 + 2.3 + k * .15, squeak(86 + (k % 2) * 3, .12), .28, pan=.25)
tr.add(S1 + 2.6, glint(), .3, pan=.3)

# ---- the reveal: drum roll, pop, choir "ahh", harp up, Righty waves, Lefty's happy tear
tr.add(S2 - .02, whoosh(.3), .4)
roll = np.zeros(int(.66 * SR))
for k in range(24):
    i = int(k * .025 * SR); tk = lp(rng.standard_normal(int(.04 * SR)), 2500) * np.exp(-np.arange(int(.04 * SR)) / SR * 60)
    roll[i:i + len(tk)] += tk * (.3 + .7 * k / 24)
tr.add(S2, roll, .5)
tr.add(S2 + .6, pop(.8), .9); tr.add(S2 + .6, timpani(45, 1.2), .6)
tr.add(S2 + .62, choir([60, 64, 67, 72], 2.2), .55)
for k, m in enumerate([60, 64, 67, 72, 76, 79, 84]): tr.add(S2 + .62 + k * .04, pluck(m, .9), .3, pan=-.3 + k * .1)
tr.add(S2 + .65, squeak(91, .25), .35, pan=-.5)                      # Lefty gasps
for k in range(4): tr.add(S2 + 1.25 + k * .35, pluck(79 + (k % 2) * 5, .4), .25, pan=.2)   # the wave
tr.add(S2 + 1.9, bell(84, 1.2), .3, pan=-.5)                         # happy tear
tr.add(S2 + 2.35, slurp(.4), .3, pan=.3)

# ---- the reunion: strings, hops from both sides, the hug, hearts, the jump onto the stack
tr.add(S3 - .02, whoosh(.3), .4)
for a, ch in [(0, [60, 64, 67]), (1.0, [57, 60, 64]), (2.0, [65, 69, 72])]:
    tr.add(S3 + a, choir(ch, 1.2), .35); tr.add(S3 + a, bass(ch[0] - 12, 1.0), .4)
for a, m, d in [(.05, 72, .45), (.5, 76, .45), (.95, 79, .9), (1.9, 77, .4), (2.3, 76, .4), (2.7, 72, .5)]: tr.add(S3 + a, violin(m, d), .4)
for k in range(3):
    tr.add(S3 + .1 + k * .28, pop(1.2 + k * .1), .3, pan=-.5); tr.add(S3 + .14 + k * .28, pop(1.25 + k * .1), .3, pan=.5)
t = T(.5); squish = lp(rng.standard_normal(len(t)), 700) * np.sin(np.pi * t / .5) * .6
tr.add(S3 + .95, squish, .5)
for i in range(7): tr.add(S3 + 1.0 + i * .12, pop(1.6 + i * .08), .22, pan=-.4 + i * .13)
tr.add(S3 + 1.5, whoosh(.4), .25)                                    # the stack slides up
tr.add(S3 + 1.75, whoosh(.3), .3)                                    # jump
tr.add(S3 + 2.3, thud(), .6); tr.add(S3 + 2.32, glint(), .35)

# ---- end card: the big major resolve, Big Load lands, the pill, a slurp
tr.add(S4 - .02, whoosh(.35), .4)
tr.add(S4, brass([60, 64, 67, 72], 1.8, 3200), .8); tr.add(S4, timpani(36, 1.5), .7); tr.add(S4, choir([60, 67, 72, 76], 2.2), .35)
tr.add(S4 + .7, thud(), .5)
tr.add(S4 + .7, pop(1.1), .45)
for k, m in enumerate((79, 84, 88, 91)): tr.add(S4 + .75 + k * .07, bell(m), .25, pan=-.3 + .2 * k)
tr.add(S4 + .9, slurp(.5), .4, pan=.3)
x = tr.x; i0 = int((D - .4) * SR); x[i0:] *= np.linspace(1, 0, x.shape[0] - i0)[:, None]
out = master(x, 0); sf.write(sys.argv[1], out, SR); print('ok')
