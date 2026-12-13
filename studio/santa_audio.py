import sys, numpy as np, soundfile as sf
from synth import *
# santa.html: same chat timing and lo-fi bed as guests_audio.py, a step down, with a sleigh jingle on the off-beats
D = 10.5; END = 8.95; TYPE = .42
tr = Track(D)
MSG = [(0.0, 'in'), (1.05, 'out'), (2.0, 'in'), (2.85, 'in'), (3.85, 'out'), (4.6, 'out'), (5.65, 'in'), (6.7, 'out'), (8.0, 'in')]

# lo-fi beat, 86 BPM, maj7 keys; tape-stops when mom caves, restarts on the end card
bpm = 86; b = 60 / bpm
chords = [[63, 67, 70, 74], [60, 63, 67, 70], [65, 68, 72, 75], [58, 62, 65, 68]]
roots = [39, 36, 41, 34]
M = Track(D)
for k in range(int(D / b) + 1):
    t = k * b; c = (k // 4) % 4; beat = k % 4
    if beat == 0 or (beat == 2 and k % 8 == 6): M.add(t, kick(), .8)
    if beat == 2 and k % 8 != 6: M.add(t + b * .5, kick(), .45)
    if beat in (1, 3): M.add(t, lp(clap(), 4000), .4)
    for h in range(2): M.add(t + h * b * .55, hat(), .18 if h else .12, pan=.25)
    if beat == 0: M.add(t, keys([m + 12 for m in chords[c]], b * 3.7, bright=.6), .4, pan=-.15)
    M.add(t, bass(roots[c], b * .85), .6)
mono = M.x.mean(axis=1)
mono = tape_stop(mono, 8.0, .55)
music = np.stack([mono, mono], axis=1)
# restart: one warm chord + kick under the end card
E2 = Track(D)
E2.add(END + .3, keys([63, 67, 70, 74, 77], 1.5, bright=.8), .5); E2.add(END + .3, bass(39, 1.2), .6); E2.add(END + .3, kick(), .7)
gate = np.ones(len(mono)); i0, i1 = int((4.55) * SR), int((4.75) * SR); gate[i0:i1] = .3
fade = np.ones(len(mono)); j0 = int((D - .6) * SR); fade[j0:] = np.linspace(1, 0, len(mono) - j0)
tr.x += (music * gate[:, None] + E2.x) * fade[:, None] * .55

def ding2():      # incoming message
    return np.concatenate([bell(88, .14)[:int(.09 * SR)], bell(93, .5)]) * .7
def send():       # outgoing message
    t = T(.22); f = 500 * (6 ** (t / .22)); ph = 2*np.pi*np.cumsum(f)/SR
    return np.sin(ph) * np.sin(np.pi * t / .22) ** 2 * .5 + whoosh(.22) * .4
def ticks(d=.4):
    s = np.zeros(int(d * SR))
    for k in range(5):
        i = int(k * .08 * SR); tk = tick(); s[i:i + len(tk)] += tk * (.5 + .1 * (k % 2))
    return s
for i, (a, side) in enumerate(MSG):
    if i: tr.add(a - TYPE, ticks(), .22, pan=(-.4 if side == 'in' else .4))
    tr.add(a, ding2() if side == 'in' else send(), .55, pan=(-.35 if side == 'in' else .35))
# punchline hit on "I do Loads."
tr.add(4.6, kick(.4), .8); tr.add(4.6, clap(), .45)
for k, m in enumerate((72, 76, 79, 84)): tr.add(4.62 + k * .04, bell(m, 1.0), .25, pan=-.3 + .2 * k)
tr.add(4.9, pop(1.5), .3)
# Santa wants in: record-stop then a sheepish boing on the shake
def boing():
    t = T(.6); f = 260 * (1 + .5 * np.exp(-t * 6) * np.sin(2*np.pi*14*t)); ph = 2*np.pi*np.cumsum(f)/SR
    return np.sin(ph) * np.exp(-t * 5) * .5
tr.add(8.35, boing(), .5, pan=-.3)
# end card
tr.add(END, whoosh(.45), .35)
tr.add(END + .6, pop(1.1), .45)
tr.add(END + .85, thud(), .5)
tr.add(END + .8, glint(), .35)
tr.add(END + 1.0, slurp(.5), .45, pan=.25)
def jingle():
    t = T(.18); s = np.zeros(len(t))
    for f in (5200, 6100, 7300): s += np.sin(2*np.pi*f*t + rng.uniform(0, 6)) * np.exp(-t * 26)
    return s * .3 + shaker(.18)[:len(t)] * .8
for k in range(int(8.0 / b)): tr.add(k * b + b * .5, jingle(), .14, pan=.3 * (1 if k % 2 else -1))
for k in range(3): tr.add(END + .3 + k * b * .5, jingle(), .2, pan=-.2 + .2 * k)
out = master(tr.x, 0); sf.write(sys.argv[1], out, SR); print('ok')
