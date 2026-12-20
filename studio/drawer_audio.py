import sys, numpy as np, soundfile as sf
from synth import *
# drawer.html (8 s, loops): every folded item that lands in the drawer plays the next note of a rising marimba line
# (a soft cloth thup under it), a bright chord and a glint when it is full, a pop for the pill, then a wooden slide and
# a thunk as the drawer closes, and a slide as the empty one opens. The pulse follows the landings (0.36 s apart).
D = 8.0; PAD = 1.5
tr = Track(D + PAD)
LAND = [0.2 + i * 0.36 for i in range(12)]
scale = [60, 62, 64, 67, 69, 72, 74, 76, 79, 81, 84, 86]          # major pentatonic, climbing
def marimba(m, d=.5):
    t = T(d); f = hz(m)
    return (np.sin(2*np.pi*f*t) + .25*np.sin(2*np.pi*4*f*t)*np.exp(-t*30) + .1*np.sin(2*np.pi*10*f*t)*np.exp(-t*60)) * np.exp(-t * 9) * env(len(t), .002, .05)
def thup():
    t = T(.18)
    return np.sin(2*np.pi*np.cumsum(110 + 120*np.exp(-t*40))/SR) * np.exp(-t * 26) * .7 + lp(rng.standard_normal(len(t)), 1800) * np.exp(-t * 45) * .4
def slide(d, up=True):
    t = T(d); nz = rng.standard_normal(len(t))
    s = bp(nz, 300, 2200) * (0.6 + 0.4 * np.sin(2*np.pi*31*t) ** 2)
    return s * np.sin(np.pi * t / d) ** .8 * .6
def wood():
    t = T(.3)
    return np.sin(2*np.pi*np.cumsum(90 + 60*np.exp(-t*30))/SR) * np.exp(-t * 16) + bp(rng.standard_normal(len(t)), 400, 1600) * np.exp(-t * 40) * .5
for i, tl in enumerate(LAND):
    tr.add(tl, marimba(scale[i]), .42, pan=-.6 + (i % 6) * .24)
    tr.add(tl, thup(), .5)
    tr.add(tl - .3, whoosh(.3, up=False), .07)
    tr.add(tl, hat(), .1, pan=.3); tr.add(tl + .18, hat(), .07, pan=.3)
    if i % 2 == 0: tr.add(tl, kick(), .3)
    if i % 4 == 0: tr.add(tl, bass([48, 45, 41][i // 4], 1.4), .38)
full = LAND[-1]
for m in (72, 76, 79, 84): tr.add(full + .02, keys([m], 1.6, bright=.9), .18)
tr.add(full + .1, glint(), .45, pan=.3)
tr.add(full + .2, pop(1.3), .3)                                    # pill
tr.add(5.25, pop(.9), .2)
tr.add(5.3, slide(.65), .5); tr.add(5.92, wood(), .7); tr.add(5.92, kick(), .35)
tr.add(6.0, slide(.8, False), .4)
tr.add(6.8, tick(), .2)
# the first item of the loop starts falling before the wrap
n = int(D * SR); x = tr.x
x[:x.shape[0] - n] += x[n:]
out = master(x[:n], 0)
sf.write(sys.argv[1], out, SR); print('ok')
