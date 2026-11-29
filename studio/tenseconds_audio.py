import sys, numpy as np, soundfile as sf
from synth import *
D = 10.0
tr = Track(D)
ST = [1.2, 3.1, 5.0, 7.2]; END = 8.9; ZERO = 9.5; SEC = ZERO / 10
b = SEC / 2   # the beat is locked to the countdown: two beats per "second"
# upbeat groove, keys stabs, bass on the beat
chords = [[60, 64, 67, 72], [62, 65, 69, 74], [64, 67, 71, 76], [65, 69, 72, 77]]
roots = [48, 50, 52, 53]
M = Track(D)
for k in range(int(ZERO / b) + 1):
    t = k * b; c = (k // 4) % 4
    if k % 2 == 0: M.add(t, kick(), .7)
    else: M.add(t, lp(clap(), 4500), .35)
    M.add(t + b / 2, hat(), .16, pan=.25); M.add(t, hat(), .1, pan=.25)
    M.add(t, bass(roots[c], b * .8), .5)
    if k % 4 in (0, 3): M.add(t + (b / 2 if k % 4 == 3 else 0), keys([m + 12 for m in chords[c]], .3, bright=1.0), .28, pan=-.15)
i0 = int((ZERO - .05) * SR); M.x[i0:] *= np.linspace(1, 0, M.n - i0)[:, None] ** 3
tr.x += M.x * .55
# the clock: a tick every second, a ding at zero
for k in range(10): tr.add(k * SEC, tick(), .55, pan=.4)
for k, m in enumerate((84, 88, 91, 96)): tr.add(ZERO + k * .05, bell(m, 1.2), .35, pan=-.3 + .2 * k)
tr.add(.02, pop(1.2), .3)
for a in ST: tr.add(a - .05, whoosh(.28), .25, pan=-.3); tr.add(a, pop(1.0), .3)
# 1: pick a window, tap the button, booked
tr.add(ST[0] + .5, pop(1.8), .35); tr.add(ST[0] + 1.0, tick(), .6); tr.add(ST[0] + 1.0, pop(.8), .4)
for k, m in enumerate((79, 84)): tr.add(ST[0] + 1.08 + k * .08, bell(m, .6), .3)
# 2: bag drops, gets picked up
def flump():
    t = T(.3)
    body = np.sin(2*np.pi*np.cumsum(70 + 90*np.exp(-t*30))/SR) * np.exp(-t * 14)
    return body * .9 + lp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 22) * .8
tr.add(ST[1] + .3, flump(), .7)
tr.add(ST[1] + 1.0, whoosh(.45), .5, pan=-.6)
# 3: the wash (swish + bubbles), then folded pieces land, sparkle
t = T(1.1); swish = bp(rng.standard_normal(len(t)), 300, 1500) * (0.5 + 0.5 * np.sin(2*np.pi*3*t) ** 2) * env(len(t), .1, .2)
tr.add(ST[2], swish, .35)
for k in range(6): tr.add(ST[2] + .1 + k * .16, pop(2.0 + (k % 3) * .3), .18, pan=-.4 + (k % 4) * .25)
for k in range(1, 5): tr.add(ST[2] + 1.15 + k * .12, flump(), .45)
tr.add(ST[2] + 1.9, glint(), .4)
# 4: delivered, check
tr.add(ST[3] + .3, flump(), .7)
for k, m in enumerate((79, 84, 88)): tr.add(ST[3] + .55 + k * .05, bell(m, .7), .3)
# end card
tr.add(END + .05, whoosh(.45), .35)
tr.add(END + .5, pop(1.1), .45)
tr.add(END + .45, thud(), .45)
tr.add(END + .85, slurp(.45), .4, pan=.25)
out = master(tr.x, 0); sf.write(sys.argv[1], out, SR); print('ok')
