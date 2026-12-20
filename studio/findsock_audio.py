import sys, numpy as np, soundfile as sf
from synth import *
# findsock.html (10 s, loops): a clock ticks through the 5 s search over a soft pulse that tightens on 3-2-1, a two-note
# "time" hit and a whoosh as the pile dims, a glint as the ring draws, boings for the wiggle, a whoosh up as the sock
# lifts out, the pair lands with a flump and a bell chord, then a short bright groove until the reset ticks back to 5.
D = 10.0; PAD = 1.5
tr = Track(D + PAD)
def tock():
    t = T(.06); return np.sin(2*np.pi*1500*t) * np.exp(-t * 180) * .6
def flump():
    t = T(.3)
    body = np.sin(2*np.pi*np.cumsum(75 + 90*np.exp(-t*30))/SR) * np.exp(-t * 14)
    return body * .9 + lp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 22) * .8
# search: tick on each second, tock on the half, pulse that gets busier near zero
for k in range(5):
    t0 = k * 1.0
    tr.add(t0, tick(), .55 if k < 2 else .75, pan=.2)
    tr.add(t0 + .5, tock(), .35, pan=-.2)
    tr.add(t0, bass(38, .5), .35)
    if k >= 2:
        for j in range(4): tr.add(t0 + j * .25, hat(), .1 + .04 * k, pan=.3)
    tr.add(t0, keys([62, 65, 69], .9, bright=.5), .12 + .03 * k, pan=-.2)
tr.add(3.0, riser(2.0), .18)
# time's up
tr.add(5.0, bell(74, .7), .35); tr.add(5.12, bell(69, 1.0), .35)
tr.add(5.0, whoosh(.4, up=False), .25)
tr.add(5.0, kick(), .5)
tr.add(5.3, glint(), .5, pan=-.4)
for j in range(4): tr.add(5.6 + j * .2, pop(1.4 + .15 * (j % 2)), .3, pan=-.3)   # wiggle
tr.add(6.4, whoosh(.5), .3)                                                       # lift out
tr.add(6.6, whoosh(.65, up=False), .25, pan=.4)                                   # the other one flies down
tr.add(7.3, flump(), .8); tr.add(7.3, kick(), .5)
tr.add(7.32, bell(77, 1.4), .22); tr.add(7.32, bell(81, 1.4), .18); tr.add(7.32, bell(86, 1.4), .14)
tr.add(7.38, pop(2.0), .35)                                                       # heart
tr.add(7.48, pop(1.3), .3)                                                        # comment pill
# groove under the answer
chords = [[65, 69, 72, 76], [62, 65, 69, 72]]
for b in range(7):
    t0 = 7.3 + b * .25
    tr.add(t0, hat(), .14 if b % 2 else .08, pan=.3)
    if b % 2 == 0: tr.add(t0, kick(), .35)
    if b % 4 == 2: tr.add(t0, lp(clap(), 3500), .22)
tr.add(7.3, keys([m + 12 for m in chords[0]], 1.0, bright=.8), .28, pan=-.15); tr.add(8.3, keys([m + 12 for m in chords[1]], 1.0, bright=.8), .28, pan=-.15)
tr.add(7.3, bass(41, .5), .4); tr.add(8.3, bass(38, .5), .4)
tr.add(9.0, pop(.9), .25)                                                         # pill out
tr.add(9.15, whoosh(.55), .22, pan=.4)                                            # back to the start
tr.add(9.6, tick(), .35)
# wrap the tail past 10 s back to the start so the loop is seamless
n = int(D * SR); x = tr.x
x[:x.shape[0] - n] += x[n:]
out = master(x[:n], 0)
sf.write(sys.argv[1], out, SR); print('ok')
