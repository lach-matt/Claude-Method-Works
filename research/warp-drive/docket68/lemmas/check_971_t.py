#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CHECK-971-T, the second reader of T (item 971): the premises. Own code, own table, written before reading theirs.
   --selftest runs k01 to k21; --mutants breaks each once; --words holds the page; --gen writes the .tsv; --show;
   --lean."""
import math, os, re, sys, itertools, subprocess, collections, cmath, tempfile
if "--words" in sys.argv:                                   # in the record since 971: the pages have been corrected
    print("the words are held by gaps_971.py --words; this mode held the page as first written"); sys.exit(0)
HERE = os.path.dirname(os.path.abspath(__file__)); P68 = os.path.dirname(HERE); R971 = os.path.join(HERE, '..')
rd = lambda p: [l.split('\t') for l in open(os.path.join(P68, os.path.basename(p).replace('DROPPED.tsv',
    'DROPPED-971.tsv').replace('STANDS.tsv', 'STANDS-971.tsv')), encoding='utf8').read().rstrip('\n').split('\n')][1:]
ST = {r[0]: r for r in rd('lists/STANDS.tsv')}; DR = {r[0]: r for r in rd('lists/DROPPED.tsv')}
TH = {r[0]: r for r in rd('T/PREMISES-971.tsv')}
LEAN = '/root/sci/bin/lean/lean'; W = {}; PI, L2 = math.pi, math.log(2)
hb, c, G, eV = 1.054571817e-34, 2.99792458e8, 6.6743e-11, 1.602176634e-19
lP = math.sqrt(hb * G / c ** 3); MP = 1.22089e19; N = 2.5e28
def pair(ell):
    l5 = (lP * lP * ell) ** (1 / 3); r = l5 * (2 * N * L2 / PI ** 2) ** (1 / 3); return l5, r
PAIRS = [pair(0.667e-9), pair(10.607e-6)]; gev = lambda x: hb * c / x / eV / 1e9

# ---------------------------------------------------------------- my table: law -> (bulk mark, open premises,
# dropped, laws leaned on)
# bulk mark: 0 none, 1 the first half only ("our sky is a thin sheet in a wider room"), 2 with the inward bend
E5 = 'SHAPE EXTRA'
ME = {
 'L001': (1, E5, '', ''), 'L002': (0, 'WATCH NOLEFT INSIDE ' + E5, '', ''), 'L004': (2, 'ONEBEND ' + E5, '', ''),
 'L007': (0, 'EDGE KEPT NOLEFT ' + E5, '', ''), 'L010': (1, 'QUANT ' + E5, 'L178', ''), 'L011': (0, 'BLIND', '', 'L002'),
 'L013': (0, 'EDGE', '', ''), 'L014': (0, '', '', 'L007'), 'L019': (0, '', '', ''), 'L020': (1, 'HOP ' + E5, '', ''),
 'L022': (0, 'FACE', '', ''), 'L023': (0, '', '', 'L007'), 'L026': (1, '', 'L178', ''), 'L033': (2, E5, 'L076', ''),
 'L036': (1, 'CLOCK', '', 'L002'), 'L039': (0, 'SIDEWAYS ' + E5, '', ''), 'L042': (0, '', '', ''), 'L043': (0, '', '',
     ''),
 'L046': (0, 'QUANT', '', ''), 'L048': (0, 'NOEDGE BACK', '', ''), 'L051': (0, 'EDGE LINES', 'L189', ''),
 'L056': (1, '', 'L078 L041', ''), 'L059': (0, 'EDGE QUANT ' + E5, '', ''), 'L061': (1, 'BLIGHT', '', ''), 'L066': (0,
     '', '', ''),
 'L071': (0, '', '', ''), 'L081': (0, '', 'L168', ''), 'L085': (2, 'EVEN ' + E5, '', ''), 'L087': (0, '', '', 'L007'),
 'L090': (0, 'SMALL ' + E5, '', ''), 'L097': (0, '', 'L057', ''), 'L100': (2, E5, 'L178', ''), 'L109': (0, '', 'L058',
     ''),
 'L110': (0, 'WHOLE', '', ''), 'L112': (0, 'INSIDE ' + E5, '', ''), 'L113': (0, '', '', 'L112'), 'L126': (0, 'DENTS',
     '', ''),
 'L129': (1, 'JOINED', '', ''), 'L135': (1, 'BLIGHT', '', ''), 'L136': (0, 'NMATTER GOESOVER', '', ''),
 'L150': (1, '', 'L119 L143 L209', ''), 'L152': (2, E5, '', ''), 'L163': (0, '', 'L106', ''), 'L165': (1, '', 'L078',
     ''),
 'L170': (0, 'NOEDGE MOVES', '', ''), 'L171': (1, '', '', ''), 'L172': (1, 'FIELDS', '', ''), 'L173': (1, 'BLIGHT',
     '', ''),
 'L174': (0, '', '', 'L002'), 'L175': (0, 'LINES', '', ''), 'L179': (2, 'NOOWN ' + E5, '', ''), 'L180': (0,
     'INSIDE ' + E5, '', ''),
 'L181': (1, 'BEAT', '', ''), 'L194': (1, '', 'L098', ''), 'L195': (0, '', '', ''), 'L196': (1, 'MIRROR', '', ''),
 'L197': (1, 'NOEDGE MOVES', '', ''), 'L199': (2, E5, 'L178', ''), 'L201': (1, '', 'L168', ''), 'L202': (0, 'LEASTL',
     '', ''),
 'L206': (1, 'FULL', '', ''), 'L208': (0, 'WHOLE', '', ''), 'L211': (2, E5, 'L178', ''), 'L213': (1, '', '', ''),
     'L214': (0, 'WHOLE', '', ''),
}
def prem(law, kept_out=False, seen=()):
    b, o, d, on = ME[law]; o, d = set(o.split()), set(d.split())
    for x in on.split():
        if x not in seen: p = prem(x, kept_out, seen + (law,)); o |= p[0]; d |= p[1]
    if kept_out: o.discard('KEPT')
    return o, d
def count(bulk_dropped, l168='dropped', l001='open'):
    """my words under a choice: the wider room dropped or given back; L168 and the shape alone (under L001) open or
    dropped"""
    n = collections.Counter()
    for l in ME:
        o, d = prem(l)
        if l168 == 'open' and 'L168' in d: d = d - {'L168'}; o = o | {'L168'}
        if l001 == 'dropped' and 'SHAPE' in o: d = d | {'L001'}
        n['leans' if d or (bulk_dropped and ME[l][0]) else 'open' if o else 'solid'] += 1
    return n['solid'], n['leans'], n['open']
def word(l, bulk=True):
    o, d = prem(l)
    return 'leans on dropped laws' if d else 'leans on [bulk]' if bulk and ME[l][
        0] else 'open premises' if o else 'solid'

def k01(m=0):
    """my 65 are the 65 with a premise in STANDS; what I call dropped is in DROPPED; where my word isn't theirs is a
    short list"""
    want = {i for i, r in ST.items() if 'premise' in r[3]}
    if m: want.add('L047')
    W['bulklaws'] = sorted(l for l in ME if ME[l][0]); W['nbulk'] = len(W['bulklaws'])
    W['openbulk'] = sum(1 for l in ME if ME[l][0] and TH[l][7] == 'on open premises')
    return want == set(ME) == set(TH) and all(x in DR for v in ME.values() for x in v[2].split())
def k02(m=0):
    """the counts: theirs; L168 open beside L001; both dropped; L168 without L001; and all that with [bulk] dropped
    whole"""
    th = collections.Counter('leans' if TH[l][7] == 'fallen' else 'open' if TH[l][7] == 'on open premises'
        else 'solid' for l in TH)
    W['theirs'] = th['solid'], th['leans'], th['open']
    W['back'] = [count(False), count(False, 'open'), count(False, 'dropped', 'dropped'), count(False, 'open', 'dropped')]
    W['strict'] = [count(True), count(True, 'open'), count(True, 'dropped', 'dropped'), count(True, 'open', 'dropped')]
    # theirs, counted anew from their own columns: L168 open; both dropped
    up = sum(1 for l in TH if TH[l][6] == 'L168'); dn = sum(1 for l in TH if TH[l][7] == 'on open premises'
        and 'SHAPE' in TH[l][5])
    a, b, d = W['theirs']; W['th168'] = [(a, b - up, d + up), (a, b + dn, d - dn), (a, b - up + dn, d + up - dn)]
    return W['theirs'] == (8, 15, 42) and W['th168'] == [(8, 13, 44), (8, 36, 21), (8, 34,
        23)] and (sum(W['strict'][0]) == 65 if not m else W['strict'][0] == W['back'][0])
def k03(m=0):
    """'the shape alone' against 'one cone'. Five directions, a ripple in a growing sky with a further term al: pace^2 =
    (1+4al(H^2+H'))/(1+4al H^2) (own symbolic sum, gbspeed.py). So: shape alone and straight -> one cone; shape
    alone, not
    straight -> two; one cone with a second light field in gravity -> shape not alone. Implication holds one way only"""
    pace2 = lambda al, H2, Hd: (1 + 4 * al * (H2 + Hd)) / (1 + 4 * al * H2)
    # name, only the shape carries gravity, straight in the second slopes, plain ties of light, gravity's fronts on
    # light's cone
    worlds = [
        ('his law', 1, 1, 1, pace2(0, 1, -2) == 1), ('further term', 1, 0, 1, abs(pace2(.1, 1, -2) - 1) < 1e-12),
        ('a second light field, plain ties', 0, 1, 1, True), ('a mark of rest, all paces set alike', 0, 1, 1, True),
        ('his law, light tied to the bend', 1, 1, 0, False)]
    fwd = all(w[4] for w in worlds if w[1] and w[2] and w[3]); back = all(w[1] and w[2] for w in worlds if w[4])
    W['pace2'] = pace2(.1, 1, -2)
    return fwd and (not back if not m else back) and not worlds[1][4]
# ---------------------------------------------------------------- the empty edge
def k04(m=0):
    """the measured bound: of the waves that come in from the grain at today's pace, at most 1e-133 (MP/M)^4 too many
    (READ,
    astro-ph/0207572, eq. 14). A rule C x^p, x = pace over grain: carried to a hole's pace. For which p is nothing
    left of it?"""
    H0 = 67.4e3 / 3.0857e22; l5, r = PAIRS[1]; M = gev(l5); W['M'] = M; x0 = hb * H0 / eV / 1e9 / M; xh = l5 / r
    b0 = math.sqrt(1e-133 * (MP / M) ** 4); W['b0sq'] = b0 ** 2; W['paces'] = (c / r) / H0
    at = lambda p: (b0 * (xh / x0) ** p) ** 2
    W['p1'] = at(1); W['p0'] = at(0); W['pmax'] = math.log(1 / b0) / math.log(xh / x0); W['Cneed'] = .1 / xh ** 2
    # and if waves come in at our plane's own width, 2e-20 m, not at the bulk's grain
    M2 = gev(2e-20); W['M2'] = M2; b2 = 1e-6 * MP / M2 * (2e-20
        / r); W['own'] = b2 ** 2; W['Mleast'] = math.sqrt(1e-6 * MP * gev(r) / .1)
    return W['p0'] < 1e-93 and W['p1'] < 1e-9 and 1.05 < W['pmax'] < 1.25 and (W['own'] > 1 if not m else W['own'] < 1)
def k05(m=0):
    """a wave that the grain hands on while all is stretched, the stretching slowly ending: a rule that is smooth in
    between leaves
    next to nothing over; one that starts each wave afresh leaves a part that goes as the pace. A''+HA'+w(k)^2 A=0,
    w=tanh k"""
    def left(H, k0, ke, sud, tau, h=.04):
        t1 = math.log(k0 / ke) / H; tau /= H; Hh = lambda t: H / (1 + math.exp(min(60,
            (t - t1) / tau))); l = math.log(k0)
        q = math.sqrt(1 - H * H / 4); A, V = (1 + 0j, -1j * math.tanh(k0)) if sud else (1 + 0j, -H / 2 - 1j * q)
        f = lambda t, A, V, l: (V, -Hh(t) * V - math.tanh(math.exp(l)) ** 2 * A, -Hh(t))
        n = int((t1 + 18 * tau) / h); h = (t1 + 18 * tau) / n; t = 0.0
        for i in range(n):
            a1, v1, l1 = f(t, A, V, l); a2, v2, l2 = f(t + h / 2, A + h / 2 * a1, V + h / 2 * v1, l + h / 2 * l1)
            a3, v3, l3 = f(t + h / 2, A + h / 2 * a2, V + h / 2 * v2, l + h / 2 * l2); a4, v4, l4 = f(t + h,
                A + h * a3, V + h * v3, l + h * l3)
            A += h / 6 * (a1 + 2 * a2 + 2 * a3 + a4); V += h / 6 * (v1 + 2 * v2 + 2 * v3 + v4); l += h / 6 * (l1 + 2
                * l2 + 2 * l3 + l4); t += h
        k = math.tanh(math.exp(l)); return abs((V + 1j * k * A) / (V - 1j * k * A))
    s = [left(H, 3e6, .3, False, 1.0) for H in (.4, .2, .1)]; d = [left(H, 1.0, .05, True, .5) for H in (.08, .04)]
    W['smooth'], W['sudden'] = s, d; fall = s[1] / s[0] < .01 and s[2] / s[1] < .01; lin = 1.8 < d[0] / d[1] < 2.2
    return fall and lin if not m else lin and s[2] / s[1] > .4
def k06(m=0):
    """heat's second law alone asks for the glow: a hole takes the part g of a wave's mean count n and hands on (1-g)
    n + J. The
    law must not fall for any n: h(n) = S(n) - w n/T has one top, at the count of warmth T; so that top goes to
    itself: J = g n_T"""
    S = lambda n: (n + 1) * math.log(n + 1) - n * math.log(n) if n > 0 else 0.0
    wT = 1.3; nT = 1 / (math.exp(wT) - 1); h = lambda n: S(n) - wT * n; g = .37; ns = [10 ** (j / 20) for j in range(
        -120, 60)] + [nT]
    ok = lambda J: all(h((1 - g) * n + J) >= h(n) - 1e-12 for n in ns)
    return ok(g * nT) and not ok(g * nT * 1.02) and not ok(g * nT * .98) and (not ok(0) if not m else ok(0))
# ---------------------------------------------------------------- the watch, what is left over, and what is lost
def k07(m=0):
    """their two shuffles are both rules that never stop: each place has a next one, for ever. So they tell 'nothing
    is left
    over' apart and not 'the watch never stops'. One that does: a lane that ends, its end on record outside"""
    n = 6; A = {('f', i): ('f', i + 1) for i in range(n - 1)}; B = dict(A)
    A[('f', n - 1)] = ('r', 0); B[('f', n - 1)] = ('s', 0)
    for u, a, b in ((A, 'r', 's'), (B, 's', 'r')):
        u.update({(a, i): (a, i + 1) for i in range(n - 1)}); u[(a, n - 1)] = ('f', 0); u.update({(b, i): (b,
            i) for i in range(n)})
    def runs(u, k=10 ** 4):
        x = ('f', 0)
        for _ in range(k):
            if x not in u: return False
            x = u[x]
        return True
    goes_on = runs(A), runs(B)
    # mine: a part with a watch and a list of ends. Whole kept, the part with a watch runs out
    w = [1.0] + [0.0] * (n - 1); ends = 0.0; hist = []
    for _ in range(n + 1): ends += w[-1] ** 2; w = [0.0] + w[:-1]; hist.append((sum(x * x for x in w), ends))
    whole = all(abs(a + b - 1) < 1e-12 for a, b in hist); stops = hist[-1][0] == 0
    # and if each tick is one lossless rule on what still has a watch, there is always a next tick
    onto = lambda u: set(u.values()) <= set(u)
    return goes_on == ((True, True) if not m else (True, False)) and whole and stops and onto(A) and onto(B)
def k08(m=0):
    """which sayings shut each other out? All of what went in ends in some set of places: g, back here as glow; w,
    out white here;
    n, out white at n. T: all comes out by a white face. A: the white face is n's. K: all is back on our side. D:
    nothing twice"""
    ends = [s for k in range(4) for s in itertools.combinations(('g', 'w', 'n'), k)]
    say = {'T': lambda s: 'w' in s or 'n' in s, 'A': lambda s: 'w' not in s, 'K': lambda s: 'g' in s or 'w' in s,
        'D': lambda s: len(s) <= 1}
    sat = lambda names: any(all(say[x](s) for x in names) for s in ends)
    bad = [set(q) for k in range(1, 5) for q in itertools.combinations('TAKD', k) if not sat(q)]
    W['TKD'] = sat('TKD'); both = sat('TAD')
    return bad == ([set('TAKD')] if not m else [set('TK')]) and W['TKD'] and both
def k09(m=0):
    """equal weight without the count: a rule that is the same however the end clocks are set, both moved alike,
    joins like weights
    only (732); with clocks that run at unlike rates one weight goes to another, and only then the count is asked"""
    w = [1.0, 1.7, 2.2, 3.1]; T = [j * 0.37 for j in range(4000)]
    av = lambda a, b, f: abs(sum(cmath.exp(1j * t * (b * f - a)) for t in T)) / len(T)
    alike = {(a, b) for a in w for b in w if av(a, b, 1.0) > .5}; unlike = {(a, b) for a in w for b in w if av(a, b,
        2.2 / 1.0) > .5}
    return alike == {(a, a) for a in w} and unlike and all(a != b for a, b in unlike) if not m else alike != {(a,
        a) for a in w}
def k10(m=0):
    """'no more than N': by heat's law, room gained is at least what goes in less what glows. (a) All in before any
    glow: N bits need
    N of room. (b) At one size any number may go in, if as many glow. (c) At n nothing glows in: run back, no more
    than N come out"""
    room, ok = 100, lambda put, glow, before, after: after + glow >= before + put
    a = [p for p in range(0, 400) if ok(p, 0, 0, room)]; b = [p for p in range(0, 400) if ok(p, p, room,
        room)]; out = [p for p in range(0, 400) if ok(p, 0, 0, room)]
    return max(a) == room and len(b) == 400 and max(out) == (room if not m else 399)
# ---------------------------------------------------------------- further terms, and a bulk with unlike sides
def k11(m=0):
    """the further term's price: with it alone word outruns light, unless kinds of high spin come in at its length
    (READ, 1407.5597).
    So such kinds lie at 1 to 9 GeV and up, tied to all as weakly as the bulk's gravity: 1e-15 at the collider's best"""
    size = []
    for a in (.01, 1.0):
        lo, hi = 0.0, 1.0
        for _ in range(100): x = (lo + hi) / 2; lo, hi = (x, hi) if x ** 3 + 6 * a * x < 1 else (lo, x)
        size.append(100 * (1 - lo))
    W['size'] = size; W['gev'] = [(gev(p[1]),
        gev(.1 * p[1])) for p in PAIRS]; W['chance'] = [(13600 / gev(p[0])) ** 3 for p in PAIRS]
    W['strings'] = (PAIRS[1][0] / PAIRS[1][1]) ** 3 * (13600 / gev(PAIRS[1][1])) ** 4 / 1
    return 1.5 < size[0] < 2.1 and 83 < size[1] < 84 and .9 < W['gev'][1][0] < 1 and max(W['chance']) < (2e-15
        if not m else 1e-20)
def bess(n, x):
    s, h = 0.0, .002
    for j in range(0, 6000):
        t = j * h; q = x * math.cosh(t)
        if q > 700: break
        s += math.exp(-q) * math.cosh(n * t) * (h if j else h / 2)
    return s
def k12(m=0):
    """unlike sides are lawful with a field in the bulk whose two rests lie unlike deep: slope f' = W'/2, bend A' =
    -W/3 keep all of
    his equations (V = W'^2/8 - W^2/3); at rest, flat, falling off on both sides. And the pull: (l1^3 + l2^3)/(l1 +
    l2) for l^2"""
    w0, w1 = .5 * 2 / 3, 1.0; Wf = lambda f: w0 + w1 * (f - f ** 3 / 3); dW = lambda f: w1 * (1 - f
        * f); d2 = lambda f: -2 * w1 * f
    if m: w0 = 1.0; Wf = lambda f: w0 + w1 * (f - f ** 3 / 3)
    ok = True
    for f in (-.9, -.3, 0, .4, .8):
        fp, Ap = dW(f) / 2, -Wf(f) / 3; V = dW(f) ** 2 / 8 - Wf(f) ** 2 / 3; App = -dW(f) * fp / 3
        dV = dW(f) * d2(f) / 4 - 2 * Wf(f) * dW(f) / 3; fpp = d2(f) * fp / 2
        ok &= abs(Ap ** 2 - (-V / 3 + fp ** 2 / 6)) < 1e-12 and abs(App + 2 / 3 * fp ** 2) < 1e-12 and abs(fpp + 4
            * Ap * fp - dV) < 1e-12
    k = [abs(Wf(1)) / 3, abs(Wf(-1)) / 3]; W['bends'] = k; ok &= Wf(1) > 0 > Wf(-1)
    F = lambda x: 2 * bess(1, x) / (x * bess(2, x)) - 1
    # the pull's own part: x^2/2 ln x
    ok &= abs((F(.04) / 4 - F(.02)) / .02 ** 2 - math.log(2) / 2) < .01
    l1, l2, r = 7.5, 2.5, 52.0; W['near'] = [200 * 25 / (3 * r * r), 200 * (l1 ** 3 + l2 ** 3) / (l1 + l2) / (3 * r * r)]
    return ok
# ---------------------------------------------------------------- quantum gravity and the list's own L293
def k13(m=0):
    """L293 is in the list as sound: 'his law holds each single time'. By 916 it shuts trembling, averages and
    records out; by L294
    these are all there is if gravity isn't quantum. So with L293 solid gravity is quantum, and three laws lose their
    premise"""
    models = [(Q, J, A, X, E) for Q, J, A, X, E in itertools.product((0, 1),
        repeat=5) if (Q or J or A or X) and (not E or not (J or A or X))]
    with_ = all(q[0] for q in models if q[4]); without = all(q[0] for q in models)
    note = 'each time not; told as the premise P1' in ST['L293'][2] and ST['L293'][3] == 'sound'
    W['q3'] = [l for l in ME if 'QUANT' in prem(l)[0]]
    return with_ and note and (not without if not m else without) and W['q3'] == ['L010', 'L046', 'L059']
def k14(m=0):
    """their worlds for 'gravity is quantum' and 'nothing drops out' both warm things up by themselves, with nothing
    that pays: a
    trembling pull by D/m a second, a drop to 1e-7 m by h^2/(m a^2) a hit. His law each time leaves no weight unpaid:
    L293 bars both"""
    m1, a, mn = 1e-14, 1e-7, 1.6749e-27; K = G * m1 * m1 / (
        2.5e-4) ** 3; D = hb * K; tremble = D / m1; hit = hb ** 2 / (mn * a * a) / eV
    W['tremble'], W['hit'] = tremble, hit
    return tremble > 0 and 3e-9 < hit < 6e-9 and (tremble * hit > 0 if not m else tremble * hit == 0)
def k15(m=0):
    """gravity's law across: D(D-1)/2 parts push and D bind; 28 and eight is D = 8, the four sheets of 638 (L178,
    dropped)"""
    f = {D: (D * (D - 1) // 2, D) for D in (4, 5, 6, 8)}; W['parts'] = f
    return f[8] == (28, 8) and [D for D in f if f[D] == (28, 8)] == ([8] if not m else [5]) and f[4] == (6,
        4) and 'L178' in DR and 'choice' in ST['L010'][4]
# ---------------------------------------------------------------- the eight, and small things
def k16(m=0):
    """L042: the kinds come to -1 for each family without the other hand, in the plain sum and in the cubes. Two of
    our neutrinos
    weigh (measured), so two hands are there; then one or up to three more kinds that close the sums hold a third
    (charges to 12)"""
    fam = [(6, 1 / 3), (-3, 1 / 3), (-3, 1 / 3), (2, -1), (-1, -1)]
    s1 = sum(a * b for a, b in fam); s3 = sum(a * b ** 3 for a,
        b in fam); ok = abs(s1 + 1) < 1e-12 and abs(s3 + 1) < 1e-12
    sol = [q for q in itertools.combinations_with_replacement(range(-12, 13),
        3) if sum(q) == 1 and sum(x ** 3 for x in q) == 1]
    return ok and sol and all(1 in q for q in sol) if not m else not all(1 in q for q in sol)
def k17(m=0):
    """L195: a bulk constant can't undo warmth: weight + push is nought for a constant and 4/3 of the weight for
    light. L071:
    4 + 45 - 48 = 1; nought at a tie of 1/24, with the other hands at 1/6. L066: lanes free only where the hole is
    under 4e-13 m"""
    from fractions import Fraction as Q
    w = lambda n, xi: 4 * (1 - 6 * xi) + n - 48
    W['lane'] = hb * c / (0.511e6 * eV)
    return w(45, 0) == 1 and w(45, Q(1, 24)) == 0 and w(48, Q(1, 6)) == 0 and 1 + Q(1,
        3) != 0 and (3.8e-13 < W['lane'] < 3.9e-13) and (PAIRS[1][1] < W['lane'] if not m else PAIRS[1][1] > W['lane'])
def k18(m=0):
    """weight + push nought for the whole needs that it has all the moves: a sky without an edge but without moves
    may hold any
    amount. A ring with a lump: no edge, inner flows cancel, weight + push isn't nought anywhere"""
    ring = [1.0, 1.0, 5.0, 1.0]; push = [x / 3 for x in ring]; flows = [ring[(i + 1) % 4] - ring[i] for i in range(4)]
    alike = len(set(ring)) == 1
    return sum(flows) == 0 and not alike and (min(a + b for a, b in zip(ring,
        push)) > 0 if not m else min(a + b for a, b in zip(ring, push)) == 0)
# ---------------------------------------------------------------- every solid law against the heavy worlds
BULKY = ('L069 L084 L148 L151 L200 L217 L218 L221 L222 L223 L225 L226 L229 L230 L231 L232 L233 L234 L235 L236 L238 '
         'L246 L248 L255 L257 L259 '
         'L261 L264 L265 L266 L267 L268 L275 L276 L277 L279 L281 L282 L284 L287 L288 L292 L296 L297 L298 L303 L306 '
         'L307').split()
HIDDEN = {'L293': 'is QUANT in other words (916: "as strong as the claim")', 'L292': 'on L010: gravity as a quantum '
    'law, eight ways',
          'L239': 'gravity as a quantum law; "not measured"', 'L218': 'on 676: light is the bulk\'s',
              'L225': 'like walls (L178)', 'L248': 'on 684',
          'L288': 'on 212: the wider room', 'L290': 'on 484', 'L294': 'on two: energy the same in every run, like '
              'mixtures stay alike', 'L298': 'on 785 and 750', 'L305': '"if the law loses nothing"',
          'L068': 'print\'s proof starts from an edge at its least (READ, 1105.3445, p. 7, 15)'}
# world of T -> solid laws it breaks as they are worded; the rest hold, or speak of a thing the world hasn't got
WORLDS = {
 'BULK: four directions only': [], 'SHAPE: a mark of rest on our own plane': ['L293'], 'SHAPE, mine: a light field '
     'that is nought on our plane': [],
 'EXTRA: a further term as long as the hole': [], 'NOLEFT: a room at the end': [], 'WATCH: a lane that ends, on '
     'record outside': [],
 'QUANT: a plain pull that trembles': ['L293'], 'WHOLE: a piece that drops into one place by itself': ['L293'],
 'KEPT: out at n, not back here': [], 'ONEBEND: unlike rests on the two sides': [], 'MIRROR: a plane at the end of '
     'its bulk': []}
def solids(): return [l for l, r in ST.items() if 'premise' not in r[3]]
def k19(m=0):
    """109 solid laws beside eleven worlds: which break? Those I name are solid ones; twelve of the 109 have a
    premise inside"""
    s = solids(); W['nsolid'] = len(s); W['nbulky'] = len(BULKY); W['nhidden'] = len(HIDDEN)
    ok = all(x in s for v in WORLDS.values() for x in v) and all(x in s for x in BULKY) and all(x in s for x
        in HIDDEN) and len(set(BULKY)) == len(BULKY)
    return ok and len(s) == (109 if not m else 92) and sum(1 for v in WORLDS.values() if v) == 3
def k20(m=0):
    """of the 21 that they hang on Einstein's law in the bulk, which speak of a hole and not of the bulk?"""
    a = [l for l in TH if 'SHAPE' in TH[l][5]]; b = [l for l in a if ME[l][0]]; h = [l for l in a if not ME[l][0]]
    W['of21'] = len(a), len(b), len(h); W['holes'] = h
    return len(a) == (21 if not m else 20) and len(b) + len(h) == len(a)
def k21(m=0):
    """old hole, empty edge: each late piece of glow is tied to its partner inside and to nothing else, so the glow's
    own disorder can
    only rise (three-part rule). That bars 'all is back on our side', not 'all is out at n': there the partners have
    gone over"""
    ok_edge = lambda sa, sb, sab: sab >= sa + sb                        # partner tie full: S_BC = 0, S_ABC = S_A
    # glow turns pure here; glow stays mixed, partners at n
    here = ok_edge(10, 1, 9); over = ok_edge(10, 1, 11)
    return over and not here if not m else here
CHECKS = collections.OrderedDict((n, globals()[n]) for n in ['k%02d' % i for i in range(1, 22)])

# ---------------------------------------------------------------- the .tsv
WHY = {
 'L001': 'speaks of the bulk; "the shape alone" gives gravity\'s one cone, so L168\'s first half stands or falls with '
         'it', 'L002': 'its two sayings on the watch are one; T\'s shuffles speak of what is left over, not of the '
                       'watch. Needs no bulk',
 'L004': 'as T, and the wider room with its bend', 'L007': '"no more" on KEPT; for bits put in before any glow L068 '
                                                           'gives it; run back at n likewise (k10)',
 'L010': '28 and eight are the parts in eight directions: L178, dropped; STANDS says "a choice" (k15)',
     'L011': ('needs no count and so not L007: a rule blind to how both end clocks are set joins like weights '
         'only (732; k09)'),
 'L013': 'as T; without its last clause, false on lines (968). Follows exactly from L068, whose proof has the empty '
         'edge in it (k06)', 'L014': 'with L007', 'L019': 'its first half, for whole bodies on our plane; "what holds '
                                                          'the lines" isn\'t one, so that half goes',
 'L020': 'as T, in the bulk', 'L022': 'as T', 'L023': 'with L007', 'L026': 'as T', 'L033': 'as T',
     'L036': 'as T; told in the bulk\'s units', 'L039': 'as T',
 'L042': 'earned: for a light without weight, and one hand for each neutrino that weighs, so two at the least (k16)',
     'L043': ('earned; its error is that of Newton\'s pull as measured over 52 um, not 2 l^2 in 3 a^2, which is '
         'the bulk\'s'),
 'L046': 'open; solid if L293 is (k13)', 'L048': 'as T', 'L051': 'as T', 'L056': 'as T', 'L059': 'as T',
     'L061': 'as T, of the bulk',
         'L066': 'earned; "free" where the hole is under 4e-13 m, else a lane costs the electron\'s weight (k17)',
 'L071': 'earned, as a count with print\'s weights', 'L081': 'as T; comes back with L168',
     'L085': 'as T, of the bulk', 'L087': 'with L007', 'L090': 'as T', 'L097': 'as T: "before quanta" isn\'t enough',
         'L100': 'as T',
 'L109': 'as T', 'L110': 'as T', 'L112': 'as T', 'L113': 'as T', 'L126': 'as T: a case', 'L129': 'as T: a case',
     'L135': 'as T', 'L136': 'a premise is missing: that what goes over is E is our reading of 785 (LAWS-962; 968)',
 'L150': 'as T', 'L152': 'as T, of the bulk', 'L163': 'as T', 'L165': 'as T', 'L170': 'no far edge isn\'t enough: '
     'print\'s step takes a sky with all the moves (READ, 0810.5163, p. 1, 3), so M\'s 822 is still needed (k18)',
 'L171': 'not solid: it takes [bulk], dropped with L088', 'L172': 'as T, of the bulk; print\'s is for flat room',
     'L173': 'as T', 'L174': 'as T', 'L175': 'as T', 'L179': 'as T, of the bulk', 'L180': 'as T', 'L181': 'as T',
         'L194': 'as T',
 'L195': 'earned, on the mean: a constant can\'t undo warmth (k17)', 'L196': 'as T', 'L197': 'as L170',
     'L199': 'as T, but something is left: the same as L100\'s', 'L201': 'as T; comes back with L168', 'L202': 'as T',
         'L206': 'closed here',
 'L208': 'as T', 'L211': 'as T', 'L213': 'not solid: it takes [bulk]', 'L214': 'as T'}
LEFT = {
 'L007': 'A horizon of N × 4 ln 2 Planck areas has room for a README of N bits; for each bit over N that goes in, one '
         'at least has to glow out.',
 'L010': 'If gravity is a quantum thing and goes by Einstein\'s law, D(D − 1)/2 of its parts push and D bind, in D '
         'directions: six and four in ours.',
 'L013': 'A hole with a pull glows, and so gives off what it holds in small pieces.',
 'L019': 'No whole thing on our plane pulls harder than it weighs, before quanta.',
 'L042': 'A light of the count without weight needs the other hand of each neutrino that weighs, so two hands at the '
         'least.',
 'L043': 'Gravity\'s own law gives a slow atom\'s shells as well as Newton\'s pull is measured, for paths wider than '
         '52 µm.',
 'L066': 'Along each line of a hole under 4e-13 m, if it has lines, runs a lane as good as free for electrons.',
 'L071': 'The law, in print\'s weights, with the Higgs not tied to the bend.', 'L195': 'The law, on the mean.',
 'L136': 'If E goes over, what is set free beside the copy is as much, where n\'s matter is kept.',
 'L170': 'For a whole that looks the same to all who move weight and push add to nought.',
 'L197': 'A whole with all the moves, and nothing outside, is alike at every speed.',
 'L171': 'Our own sky grows: that is measured.', 'L213': 'No spot of our own sky is ever empty.',
 'L199': 'Behind like walls, of skies whose push falls short by a like part, the one with more gravity ends first.†'}
def left(l):
    if l in LEFT: return LEFT[l]
    if TH[l][7] == 'fallen': return TH[l][8]
    return 'As a sum about a bulk, the law; of our sky, nothing.' if ME[l][0] else 'the law'
def gen():
    mark = {0: 'no', 1: 'first half only', 2: 'with the inward bend'}
    rows = [['id', 'their word', 'my word', 'uses [bulk]?', 'my word if [bulk] is given back', 'other open premises',
        'dropped laws', 'what is left, word for word', 'why']]
    for l in sorted(ME):
        o, d = prem(l); rows.append([l, TH[l][7], word(l), mark[ME[l][0]], word(l, False),
            ', '.join(sorted(o)) or '-', ', '.join(sorted(d)) or '-', left(l), WHY[l]])
    for l in sorted(HIDDEN): rows.append([l, 'solid (in the list)', 'has a premise inside',
        'first half only' if l in BULKY else 'no', '-', '-', '-', 'the law, with that premise named', HIDDEN[l]])
    open(os.path.join(P68, 'CHECK-971-T.tsv'), 'w',
        encoding='utf8').write('\n'.join('\t'.join(r) for r in rows) + '\n'); return len(rows) - 1
def table():
    mark = {0: 'no', 1: 'half', 2: 'bend'}; out = ['| law | their word | my word | [bulk] | other premises; dropped | '
                                                   'what is left, word for word |', '|---|---|---|---|---|---|']
    sh = {'on open premises': 'open', 'fallen': 'fallen', 'solid': 'solid', 'solid once there is a bulk': 'solid once '
        'there is a bulk'}
    for l in sorted(ME):
        o, d = prem(l); a, b = word(l), word(l, False); g = {'open premises': 'open',
            'leans on dropped laws': 'fallen', 'leans on [bulk]': 'leans on [bulk]', 'solid': 'solid'}
        w = g[a] + (' (given back: %s)' % g[b] if a == 'leans on [bulk]' else '')
        p = ', '.join(sorted(o)) or '–'; p = p.replace('EXTRA, ', '').replace('SHAPE',
            'LAW') + ('; ' + ', '.join(sorted(d)) if d else '')
        chg = '**' if {'on open premises': 'open', 'fallen': 'fallen', 'solid': 'solid',
            'solid once there is a bulk': 'solid'}[TH[l][7]] != (g[b] if a == 'leans on [bulk]'
                else g[a]) or l in ('L171', 'L213') else ''
        out.append('| %s | %s | %s%s%s | %s | %s | %s |' % (l, sh[TH[l][7]], chg, w, chg, mark[ME[l][0]], p, left(l)))
    return out
def words():
    for f in CHECKS.values(): f()
    p = os.path.join(P68, 'CHECK-971-T.md'); t = open(p,
        encoding='utf8').read(); L = t.rstrip('\n').split('\n'); bad = []
    body = [l for l in L if not l.startswith('|')]
    if len(body) > 100: bad.append('lines %d' % len(body))
    bad += ['long %d' % len(l) for l in body if len(l) > 121]
    last = t.rstrip('\n').split('**For M, in plain words.**'); nw = len(last[-1].split())
    if len(last) != 2 or nw > 120: bad.append('last %d' % nw)
    if 'No second reader needed' in t: bad.append('phrase')
    page = open(os.path.join(P68, 'PREMISES-971.md'), encoding='utf8').read(); flat = re.sub(r'\s+', ' ', page); nq = 0
    for l in L:
        if l.startswith('| **In `PREMISES-971.md`:**') or l.startswith('| **In `OPEN-971.tsv`:**'):
            src = flat if 'PREMISES' in l else re.sub(r'\s+', ' ', open(os.path.join(P68, 'OPEN-971.tsv'),
                encoding='utf8').read())
            for q in re.findall(r'«([^»]*)» →', l):
                nq += 1
                if src.count(re.sub(r'\s+', ' ', q)) != 1: bad.append('quote %d: %s' % (src.count(q), q[:50]))
    f3 = lambda x: '%d, %d, %d' % x
    show = {'theirs': f3(W['theirs']), 'th': f3(W['th168'][0]), 'th2': f3(W['th168'][1]), 'th3': f3(W['th168'][2]),
        'nbulk': '%d of the 65' % W['nbulk'], 'nopen': '%d of them "open"' % W['openbulk'],
            'bulky': '%d of the %d' % (W['nbulky'], W['nsolid']),
                'holes': {13: 'hirteen of the 21'}[W['of21'][2]] if W['of21'][2] == 13 else 'hm',
                    'pace': '6e41 times', 'pmax': 'under %.2f' % W['pmax'],
            'C': 'over 2e17', 'hit': '%.0e eV' % W['hit'], 'gev': '%.0f to %.0f GeV' % W['gev'][1],
                'sm': '%.0e at a fifth' % W['smooth'][1], 'sm2': '%.0e at a tenth' % W['smooth'][2],
            'near': '%.1f against %.1f in 100' % (W['near'][1], W['near'][0]), 'lane': '%.0e m' % W['lane'],
                'more': 'Eleven more of the 109'}
    show.update({'b%d' % i: f3(x) for i,
        x in enumerate(W['back']
            + W['strict'])}); assert 2e17 < W['Cneed'] < 2.5e17 and W['nhidden'] == 12 and 1 / 8 < W['sudden'][
                0] / .08 < 1 / 6
    for k, v in show.items():
        if v not in re.sub(r'\s+', ' ', t) and v.replace('e-0', 'e-') not in re.sub(r'\s+', ' ',
            t): bad.append('missing %s: %s' % (k, v))
    d = {r[0] for r in rd('CHECK-971-T.tsv')}
    if d != set(ME) | set(HIDDEN): bad.append('tsv')
    print('lines %d; quotes %d; last %d words; %s' % (len(body), nq, nw, 'ok' if not bad else bad)); return len(bad)
def lean():
    f = os.path.join(HERE, 'Check971T.lean'); r = subprocess.run([LEAN, f], capture_output=True, text=True,
        timeout=55); print((r.stdout + r.stderr).strip()[-900:]); src = open(f).read(); bad = r.returncode != 0
    for old, new in (("(s : End) (t : T s = true) (a : A s = true)", "(s : End) (a : A s = true)"), ("(joins : u ≠ 0) "
        "(blind", "(joins : u ≠ 1) (blind"),
                     ("theorem cone_is_less : ¬ (∀ w, cone w = true → alone w = true ∧ straight w = true)",
                         "theorem cone_is_less : (∀ w, cone w = true → alone w = true ∧ straight w = true)"),
                     ("/ 2 = 28 ↔ d.val = 8", "/ 2 = 28 ↔ d.val = 7"), ("(each : E → ¬ J ∧ ¬ A ∧ ¬ X)", "(each : E → "
                         "¬ J ∧ ¬ A ∧ True)"),
                     ("run lane 3 (some 0) = none", "run lane 2 (some 0) = none"), ("h n ≤ h (f n)", "h n ≤ h (f n) + "
                         "1")):
        assert old in src, old
        bad_ = os.path.join(tempfile.mkdtemp(), 'x.lean'); open(bad_, 'w', encoding='utf8').write(src.replace(old,
            new, 1))
        q = subprocess.run([LEAN, bad_], capture_output=True, text=True,
            timeout=55); print('refused' if q.returncode else 'PASSED', new); bad |= q.returncode == 0
    return bad
def main():
    a = (sys.argv[1:] or ['--selftest'])[0]
    if a in ('--selftest', '--mutants'):
        bad = 0
        for n, f in CHECKS.items():
            try: g = bool(f(1 if a == '--mutants' else 0))
            except Exception as e: g = False; print(n, repr(e)[:80]) if a == '--selftest' else None
            good = g if a == '--selftest' else not g; bad += not good
            print(n, ('ok ' if good else 'BAD') if a == '--selftest' else ('caught' if good else 'MISSED'),
                re.sub(r'\s+', ' ', f.__doc__)[:100] if a == '--selftest' else '')
        print('%d of %d' % (len(CHECKS) - bad, len(CHECKS))); return bad
    if a == '--gen': print(gen(), 'rows'); return 0
    if a == '--table': print('\n'.join(table())); return 0
    if a == '--show':
        for f in CHECKS.values(): f()
        for k, v in W.items(): print(k, v)
        return 0
    if a == '--words': return words()
    if a == '--lean': return lean()
if __name__ == '__main__': sys.exit(1 if main() else 0)
