import sys, numpy as np, soundfile as sf
from synth import *
D = 11.0
tr = Track(D)
SLAM = [1.45 + i * .7 for i in range(7)]; KNOCK = [0, 2, 4, 6]
GULP, BACK, END = 7.75, 8.75, 9.35
b = .7 / 2   # half a slam interval; the music locks to the slams (85.7 BPM)

# 0-1.45: happy Saturday (bright keys, shaker)
for k, ch in enumerate([[60, 64, 67, 72], [65, 69, 72, 76]]):
    tr.add(.02 + k * .7, keys(ch, .8, bright=1.0), .4, pan=-.15)
    tr.add(.02 + k * .7, bass(48 if k == 0 else 53, .6), .45)
for k in range(8): tr.add(.02 + k * b * .5 + .0, shaker(), .16, pan=.3)
for k, m in enumerate((84, 88)): tr.add(.0 + k * .1, bell(m, .8), .25)

# slams: kick + thud on each, bass walks down, minor pad darkens
roots = [45, 44, 43, 42, 41, 40, 39]
for i, s in enumerate(SLAM):
    tr.add(s - .22, whoosh(.24, up=False), .3, pan=.2)
    tr.add(s, thud(), .85); tr.add(s, kick(), .6)
    tr.add(s, bass(roots[i], .6), .55)
    tr.add(s + b, hat(), .18, pan=.3); tr.add(s + b, lp(clap(), 3000), .22)
    tr.add(s, keys([roots[i] + 12, roots[i] + 15, roots[i] + 19], .65, bright=.4), .25, pan=-.2)
# each knocked-out plan: a swoosh off-screen and a sad little womp
for j, k in enumerate(KNOCK):
    s = SLAM[k]
    tr.add(s + .02, whoosh(.4), .35, pan=.6)
    tr.add(s + .12, womp(62 - j * 3, .36), .55, pan=.3)
    tr.add(s + .05, pop(1.8), .3)                  # counter ticks down
# FUN LEFT: 0 -> womp womp
tr.add(6.55, womp(55, .35), .6); tr.add(6.95, womp(50, .7), .6)

# Big Load to the rescue: hop in, gulp gulp gulp, hop out
tr.add(GULP - .55, whoosh(.4), .4, pan=.5)
tr.add(GULP - .05, thud(), .5)
for i in range(7): tr.add(GULP + i * .07 + .28, pop(.6 + i * .08), .45)
tr.add(GULP + .2, slurp(.5), .35)
tr.add(GULP + .6, glint(), .35)
tr.add(BACK + .1, whoosh(.5), .4, pan=.6)
# fun drops back in: rising pops, groove comes back in major
tr.add(BACK - .15, pop(1.3), .4)
for i in range(4): tr.add(BACK + i * .12 + .3, pop(1.0 + i * .2), .45, pan=-.3 + i * .2)
groove = [[60, 64, 67, 71], [65, 69, 72, 76], [67, 71, 74, 77], [60, 64, 67, 72]]
for k in range(5):
    a = BACK + .3 + k * .7
    if a > D: break
    tr.add(a, keys(groove[k % 4], .8, bright=1.0), .4, pan=-.15)
    tr.add(a, bass([48, 53, 55, 48, 48][k], .6), .5)
    tr.add(a, kick(), .55); tr.add(a + b, lp(clap(), 4000), .3)
    for h in range(2): tr.add(a + h * b, shaker(), .18, pan=.3)
# end card
tr.add(END, whoosh(.4), .3)
tr.add(END + .45, pop(1.1), .45)
for k, m in enumerate((79, 84, 88, 91)): tr.add(END + .5 + k * .07, bell(m), .28, pan=-.3 + .2 * k)
x = tr.x; i0 = int((D - .5) * SR); x[i0:] *= np.linspace(1, 0, x.shape[0] - i0)[:, None]
out = master(x, 0); sf.write(sys.argv[1], out, SR); print('ok')
