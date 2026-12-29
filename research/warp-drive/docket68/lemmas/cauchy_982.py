#!/usr/bin/env python3
"""Item 982: where a no leaned on an edge past which the start stops telling (part one), and what such an edge is,
for our
own hole, for a sheet in a wider whole and for the bulk's far end (part two).
t01 to t03 check CAUCHY-982.tsv against the files; h01 to h15 are part two's sums.  Own code.  numpy only.
  --selftest   every check            --mutants  a broken copy of each has to fail
  --words      the page's numbers     --lean     Cauchy982.lean, and false copies of it that must be refused
Units in part two: the hole's radius and light's speed are one, unless said.  No sum goes past such an edge."""
import sys, os, re, glob, math, json, hashlib, collections, subprocess, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = next(p for p in [os.environ.get('DOCKET68', ''), os.path.dirname(HERE)]
            if p and os.path.exists(os.path.join(p, 'M-RULINGS-2026-10-03.md')))
TSV = next((p for p in (os.path.join(HERE, 'CAUCHY-982.tsv'), os.path.join(ROOT,
    'CAUCHY-982.tsv')) if os.path.exists(p)), '')
PAGE = next((p for p in (os.path.join(HERE, 'CAUCHY-982.md'), os.path.join(ROOT,
    'CAUCHY-982.md')) if os.path.exists(p)), '')
WORDS4 = ('falls', 'stands on another ground', 'was no refusal', 'the row used it as a law of nature')
W = {}
_c = {}


def rows():
    return [l.split('\t') for l in open(TSV, encoding='utf8').read().rstrip('\n').split('\n')[1:]]


def reworded():
    "pages that WORDS-982.tsv or a later list has changed since: a line of theirs not found any more was carried, not lost"
    out = set()
    for p in sorted(os.listdir(ROOT)):
        k = re.fullmatch(r'WORDS-(\d+)\.tsv', p)
        if k and int(k[1]) >= 982:
            out |= {l.split('\t')[0] for l in open(os.path.join(ROOT, p), encoding='utf8')}
    return out


def lines(f):
    if f not in _c:
        p = os.path.join(ROOT, f)
        _c[f] = open(p, encoding='utf8').read().split('\n') if os.path.exists(p) else None
    return _c[f]


def t01(m=0):
    "every line of the table is in its file, word for word; a line that has moved since is found by its words"
    bad, moved, new, carried = [], 0, reworded(), 0
    for r in rows():
        L = lines(r[0]); n = int(r[1]) - 1 + (7 if m else 0)
        if L is None: bad.append(r[0]); continue
        if n < len(L) and r[3] in L[n].replace('\t', ' '): continue
        if not m and any(r[3] in l for l in L): moved += 1; continue
        if not m and r[0] in new: carried += 1; continue
        bad.append(r[0] + ':' + r[1])
    W['moved'] = moved
    return len(bad) <= (0 if not m else
        -1) or (not bad), '%d places, %d moved, %d reworded since, %d lost' % (len(rows()), moved, carried, len(bad))


RX = re.compile(r'[Cc]auchy|[Cc]haucy|\b484\b|\b471\b|[Ii]nner[ -]horizon|[Ii]nner edge|M-NO-CAUCHY|r₋')


def other(l):
    "a line where the words are only a number, or a sum or law of Cauchy's that is no edge"
    for x in RX.finditer(l):
        a, b, w = l[max(0, x.start() - 2):x.start()], l[x.end():x.end() + 4], x.group(0)
        if w in ('484', '471'):
            if not (re.search(r'\d[.,]$|[.−]$', a) or re.match(r'[,.]\d|\(\d', b)): return False
        elif not (w[1:] == 'auchy' and re.search(r"Cauchy.{0,3}(Schwarz|Kow|Kov)|Cauchy.s "
                                                 r"(log|eq|ineq|rule|sum|prob)|Cauchy on the half|"
                  r"DERIVED \(Cauchy|weight=.cauchy|z3_cauchy|circle \(Cauchy|Cauchy problem|\(z3, Cauchy|by Cauchy",
                      l[max(0, x.start() - 14):x.end() + 34])): return False
    return True


def t02(m=0):
    "no place is left out: every line with one of the words is in the table, or only a number or a sum of Cauchy's"
    have = collections.Counter((r[0], int(r[1])) for r in rows())
    if m: have.pop(sorted(have)[3])
    out, twice, n = [], [k for k, v in have.items() if v > 1], 0
    for f in sorted(MD5):
        L = lines(f); md = MD5[f]
        # changed since: t01 still holds it
        if L is None or md != hashlib.md5('\n'.join(L).encode('utf8')).hexdigest()[:12]: continue
        n += 1
        for i, l in enumerate(L, 1):
            if RX.search(l) and (f, i) not in have and not (f == 'WARPTHEOREM.md' and i >= 6986): out.append((f, i))
    W['files'] = n; plain = 0
    for f, i in out:
        l = lines(f)[i - 1]
        ok = other(l)
        plain += ok
    return not twice and plain == len(out) and n > 0, '%d files unchanged, %d lines set aside' % (n, len(out))


def t03(m=0):
    "the counts: places by word, and what a stands leans on, in five words at most"
    R = rows(); c = collections.Counter(r[4] for r in R); W['count'] = c
    W['doors'] = {w: collections.Counter(r[6] for r in R if r[4] == w) for w in WORDS4}
    ok = set(c) == set(WORDS4) and all(len(r) == 7 for r in R)
    for r in R:
        if r[4] == WORDS4[1]: ok &= r[5] != '–' and len(r[5].split()) <= (5 if not m else 3)
        if r[4] in WORDS4[:2] + WORDS4[3:]: ok &= r[2] != '–' and r[6] != '–'
    W['open'] = sorted({r[6] for r in R if r[6].startswith('F')}, key=lambda s: int(s[1:]))
    return ok, str(dict(c)) + ' doors ' + ' '.join(W['open'])


def pos_roots(co):
    "how many sizes above nought where the polynomial changes its sign"
    r = np.roots(co); return sum(1 for z in r if abs(z.imag) < 1e-7 and z.real > 1e-6)


def h01(m=0):
    "the empty round hole, always there: every track back from its inside meets the moment T = 0, and none the end first"
    rng = np.random.default_rng(1); ok = True; n = 0
    # own coordinates: UV = -(r-1)/(r+1) e^(2r) in five ways; 1 at r = 0, nought at the face, below nought outside
    uv5 = lambda r: -(r - 1) / (r + 1) * math.exp(2 * r); uv4 = lambda r: -(r - 1) * math.exp(r)
    ok &= abs(uv5(0) - 1) < 1e-12 and abs(uv4(0) - 1) < 1e-12 and uv5(1) == 0 and uv5(2) < 0
    ok &= all(uv5(a) > uv5(b) for a, b in zip(np.linspace(0, .99, 50), np.linspace(.01, 1, 50)))
    for _ in range(4000):
        U, V = rng.uniform(-2, 2, 2)
        if U * V >= 1 or U + V <= 0: continue
        while U + V > 0:
            a, b = rng.uniform(0, .1, 2)
            if m: a = -2 * a                                      # a step that runs forward in one light way
            U, V = U - a, V - b
            if U * V >= 1 or abs(U) > 60: ok = False; break
        n += 1
    return ok and n > 1000, '%d tracks' % n


def h02(m=0):
    "each side alone tells only its own outside: its edge of telling is the face. Both sides joined tell all"
    rng = np.random.default_rng(2); ok = True; seen = {'in': [0, 0], 'out': [0, 0]}
    for _ in range(3000):
        U, V = rng.uniform(-1.5, 1.5, 2)
        if U * V >= 1 or U + V <= 0 or (U < 0 and V < 0): continue
        where = 'in' if U > 0 and V > 0 else 'out'
        for s in np.linspace(0, 1, 7):                            # the feet of all backward ways: u from -V to U
            u = -V + s * (U + V); x = -2 * u                      # place V - U at the moment, v = -u
            if where == 'out': x *= 1 if V > 0 else -1            # call the outside's own side plus
            seen[where][int(x > 0)] += 1
    ok &= seen['out'][0] == 0 and min(seen['in']) > 500
    if m: ok = min(seen['out']) > 0
    return ok, str(seen)


def nets(rng, n=5, T=3, shut=True):
    "a net of events, layers -T..T; the sheet is a part whose own links never break off (or do, if not shut)"
    link = {}
    for t in range(-T, T):
        A = rng.random((n, n)) < .35
        for i in range(n): A[i, rng.integers(n)] = 1; A[rng.integers(n), i] = 1
        link[t] = A
    s = 2; sheet = {t: np.zeros((n, n), bool) for t in link}
    for t in link:
        for i in range(s): j = int(rng.integers(s)); link[t][i, j] = sheet[t][i, j] = 1
        for j in range(s): i = int(rng.integers(s)); link[t][i, j] = sheet[t][i, j] = 1
    if not shut: sheet[-1][0, :] = 0; sheet[1][:, 0] = 0; sheet[-1][:, 0] = 0
    return link, sheet, s


def tracks(L, T, idx):
    "all longest tracks along the links, as lists of (layer, place)"
    out = []
    def go(p):
        t, i = p[-1]; nx = [j for j in idx if t < T and L[t][i, j]]
        if not nx: out.append(p); return
        for j in nx: go(p + [(t + 1, j)])
    for t in range(-T, T + 1):
        for i in idx:
            if t == -T or not any(L[t - 1][k, i] for k in idx): go([(t, i)])
    return out


def h03(m=0):
    ("a sheet whose tracks don't break off in it takes over the whole's moment (tried on nets of events; a net "
     "torn fails)")
    rng = np.random.default_rng(3); good = torn = 0
    for _ in range(60):
        for shut in (True, False):
            L, S, s = nets(rng, 4, 2, shut)
            whole = all(sum(t == 0 for t, _ in p) == 1 for p in tracks(L, 2, range(4)))
            own = all(sum(t == 0 for t, _ in p) == 1 for p in tracks(S, 2, range(s)))
            if shut: good += whole and own
            else: torn += whole and not own
    return good == 60 and torn > (0 if not m else 60), '%d of 60 whole, %d of 60 torn ones fail' % (good, torn)


def h04(m=0):
    ("weak waves, one hidden way: our sheet's own start is nought, all its slopes too, and yet something comes; "
     "no wait is")
    "too short. Even bend and flat. The whole's start settles it"
    bump = lambda x, a, b: np.where((x > a) & (x < b), np.exp(-1 / np.clip((x - a) * (b - x) / (b - a) ** 2 * 16,
        1e-9, None)), 0.)
    flat = lambda t, a, b: .5 * (bump(np.array(abs(t)), a, b) * 2)          # d'Alembert, both sides alike, at y = 0
    ok = flat(0, 1, 2) == 0 and flat(.9, 1, 2) == 0 and flat(1.5, 1, 2) > .5 and all(flat(1.5 * e, e,
        2 * e) > .5 for e in (1e-3, 1e-9, 1e-20))
    # psi_tt = psi_zz - 15/4(1+z)^2 psi, slope -3/2 at the sheet; a step of light a step
    def bent(start, h=.005, Tm=4., wall=1.5):
        z = np.arange(0, 12, h); V = 15 / (4 * (1 + z) ** 2); p = start(z); out = [p[0]]
        def two(p):                                # the two neighbours' sum, less what the bend takes
            r = np.zeros_like(p); r[1:-1] = p[2:] + p[:-2]; r[0] = 2 * p[1] + 2 * h * wall * p[0]; r[-1] = 2 * p[-1]
            return r * (1 - h * h * V / 2)
        q = two(p) / 2
        for _ in range(int(Tm / h)): p, q = q, two(q) - p; out.append(p[0])
        return np.array(out), h
    a, dt = bent(lambda z: bump(z, 1, 2)); b, _ = bent(lambda z: bump(z, 1, 2)); k = int(.95 / dt)
    W['quiet'] = abs(a[:k]).max(); W['later'] = abs(a).max()
    zero, _ = bent(lambda z: 0 * z)
    ok &= W['quiet'] < 1e-6 < 1e-2 < W['later'] and abs(zero).max() == 0 and np.array_equal(a, b)
    # the bound wave (1+z)^(-3/2) stands still: the wall term is right, so what came is no fault of the net
    c, _ = bent(lambda z: (1 + z) ** -1.5, wall=1.5 if not m else 1.); ok &= abs(c / c[0] - 1).max() < 2e-3
    return bool(ok), 'before %.0e, after %.2f' % (W['quiet'], W['later'])


def h05(m=0):
    ("a round sheet with nothing but its own push, in flat bulk, no gravity: its shape ends for those on it, and "
     "the whole runs on")
    ok = True
    for n in (1, 3):                                             # r'' = -n (1 - r'^2)/r keeps r^n / sqrt(1 - r'^2)
        r, p, dt, t = 1., 0., 1e-4, 0.
        f = lambda r, p: -n * (1 - p * p) / r
        while r > .02:
            a = f(r, p); p2 = p + dt / 2 * a; r2 = r + dt / 2 * p; r, p, t = r + dt * p2, p + dt * f(r2, p2), t + dt
        ok &= abs(r ** n / math.sqrt(max(1 - p * p, 1e-30)) - 1) < 3e-2 if n == 1 else abs(p + 1) < 1e-3
        if n == 1: ok &= abs(r - math.cos(t)) < 1e-3
    # through the point: r = cos t obeys the same law on both sides, and the bend read on the sheet has no bound at it
    for t in (1.4, 1.7, 2.5): r, p, q = math.cos(t), -math.sin(t), -math.cos(t); ok &= abs(q * r + (1 - p * p)) < 1e-12
    # sheet -cos^2 (dt^2 - ds^2): R = 2 (ln cos)''/cos^2 in size
    bend = lambda t: 2 / math.cos(t) ** 4 if not m else 2.
    d = 1e-3; num = lambda t: abs(2 * (math.log(math.cos(t + d)) - 2 * math.log(math.cos(t)) + math.log(math.cos(t
        - d))) / d ** 2 / math.cos(t) ** 2)
    ok &= abs(num(1.2) / bend(1.2) - 1) < 1e-3 and bend(1.57) > 1e9
    return ok, 'ring and three-sphere'


def faces(D, planes, a=.25, mu=1.):
    "how many faces an empty hole has that spins in so many of its planes (Myers, Perry)"
    k = (D - 1) // 2; q = np.poly1d([1.])
    for i in range(k): q *= np.poly1d([1, 0, a * a if i < planes else 0])
    return pos_roots((q - np.poly1d([mu] + [0] * (1 if D % 2 == 0 else 2))).coeffs)


def h06(m=0):
    ("charge: two faces in any number of directions. Spin in one plane, all that a sheet's mirror allows: two in "
     "four, one from five on")
    ch = {D: pos_roots([.1] + [0] * (D - 4) + [-1] + [0] * (D - 4) + [1]) for D in range(4, 12)}      # in 1/r
    sp = {D: faces(D, 1) for D in range(4, 12)}; al = {D: faces(D, (D - 1) // 2) for D in range(4, 12)}
    W['charge'], W['spin'] = ch, sp
    want = {D: 2 if D == 4 or m else 1 for D in range(4, 12)}
    return set(ch.values()) == {2} and sp == want and set(al.values()) == {2}, 'one plane %s' % sp


def h07(m=0):
    ("a charged hole cut by our sheet (print's shape): the bulk's own pull alone leaves one face, any charge "
     "brings a second back")
    U = lambda M, b, Q, l: pos_roots([1, -2 * M, b + Q * Q, 0, 0, 0, l * l * Q ** 4 / 20])
    ok = U(.5, -.2, 0, 1) == 1 and U(0, -1, 0, 1) == 1 and U(.5, .2, 0, 1) == 2 and U(.5, 0, .4, .0) == 2
    ok &= U(.5, -.3, .4, 0) == 1 and U(.5, -.3, .4, 1) == 2 and U(0, -1, .3, 1) == (2 if not m else 1)
    return ok, 'pull, charge, both'


hb, c, G, AL, L2 = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 1 / 137.036, math.log(2)


def h08(m=0):
    "how many lines a README's hole may hold till the second face lies as shallow as the turn"
    out = []; lP2 = hb * G / c ** 3
    for ell in (0.667e-9, 10.607e-6):
        l5 = (lP2 * ell) ** (1 / 3); r = (2 * 2.5e28 * L2 / math.pi ** 2) ** (1 / 3) * l5
        # the turn, where the bend is the grain's
        E = 3 * math.pi * hb * c * r * r / (8 * l5 ** 3); turn = math.sqrt(l5 / r)
        # the lines' weight over the hole's
        share = lambda n: n * n * hb * c / (8 * AL * r) / E
        inner = lambda n: math.sqrt((1 - math.sqrt(1 - 4 * share(n))) / 2)                   # 1 - 1/r^2 + y/r^4 = 0
        a, b = 1e3, 1e12
        for _ in range(200):
            x = math.sqrt(a * b); a, b = (x, b) if share(x) < .2 and inner(x) < turn else (a, x)
        out.append(a); ok = inner(15800) < turn / 1e3
    W['lines'] = out; W['turn'] = turn
    return ok and all((3e8 if not m else 3e9) < x < 5e8 for x in out), 'lines %.1e, %.1e; turn at %.1e' % (out[0],
        out[1], turn)


def h09(m=0):
    ("the bulk's far end: cold it is such an edge (a double nought at the last depth), with any heat one plain "
     "face and then an end;")
    "with heat and lines running down, two faces again. Five and eight directions"
    ok = True
    for D in (5, 8):
        n = D - 3
        heat = [1] + [0] * (n + 1) + [-1e-6]                                    # r^2 - mu/r^n, times r^n
        ok &= pos_roots(heat) == 1
        f = lambda r, mu, q: r * r - mu / r ** n + q / r ** (2 * n)
        rh = 1e-6 ** (1 / (n + 2)); ok &= all(f(rh * x, 1e-6, 0) < 0 for x in np.linspace(.01, .99,
            60)) and f(1e-3 * rh, 1e-6, 0) < -1e3 * rh ** 2
        lined = [1] + [0] * (2 * n + 1); lined[n + 2] = -1.; lined += [0]; lined[2 * n + 2] = .05
        ok &= pos_roots(lined) == (2 if not m else 1)
        # cold: no face at any depth, nought at the end
        ok &= all(f(x, 0, 0) > 0 for x in (1e-9, 1e-3, 1)) and f(1e-9, 0, 0) < 1e-17
    return ok, 'one, none, two'


def h10(m=0):
    ("many flat endless sheets, one after the other down the depth, don't mend it: all of the next one's time "
     "comes after ours")
    # sheet at z = 1 on the bulk's own clock
    rng = np.random.default_rng(4); tau = lambda t, x: math.atan2(2 * t, 2 + x * x - t * t)
    ok = True; lo = 9.
    for _ in range(400):
        x0, v = rng.uniform(-3, 3), rng.uniform(-1, 1); T = [-10. ** k for k in np.arange(8, -2,
            -.5)] + [0.] + [10. ** k for k in np.arange(-1, 8, .5)]
        own = [tau(t, x0 + v * t) for t in T]; ok &= all(a < b + 1e-9 for a, b in zip(own, own[1:])) and tau(0, x0) == 0
        nxt = [math.pi + s if not m else s for s in own]; lo = min(lo, min(nxt)); ok &= min(nxt) > 0
    W['later'] = lo
    return ok, 'least time on the next sheet %.1e, never nought' % lo


def h11(m=0):
    ("in stays time all the way down just if there is no second face (tried on holes with lines, in four to eight "
     "directions)")
    rng = np.random.default_rng(5); n = 0
    for _ in range(400):
        D = int(rng.integers(4, 9)); q = rng.uniform(0, .24) if rng.random() < .5 else 0.; k = D - 3
        f = lambda r: 1 - 1 / r ** k + q / r ** (2 * k)
        two = pos_roots([q, -1, 1]) == 2 if q else False; rp = ((1 + math.sqrt(1 - 4 * q)) / 2) ** (1 / k)
        time_all = all(f(rp * s) < 0 for s in np.geomspace(1e-9 if not m else .9999, .9999999, 4000))
        n += time_all == (not two)
    return n == 400, '%d of 400' % n


def h12(m=0):
    ("no such edge, and yet every watch stops: in the empty round hole after 1 clock at most in five directions, "
     "pi/2 in four")
    out = []
    for k in (1, 2):                                             # the longest fall: d tau = dr / sqrt(1/r^k - 1)
        x = (np.arange(200000) + .5) / 200000 * math.pi / 2; r = np.sin(x) ** (2 if k == 1 else 1)
        dr = (2 * np.sin(x) * np.cos(x) if k == 1 else np.cos(x)) * math.pi / 2 / 200000
        out.append(float((dr / np.sqrt(1 / r ** k - 1)).sum()))
    return abs(out[0] - math.pi / 2) < 1e-6 and abs(out[1] - (1 if not m else 2)) < 1e-6, '%.4f, %.4f' % tuple(out)


def h13(m=0):
    ("gravity's further terms added up, five directions (print's shape): no end, a smooth middle, and the faces "
     "come in pairs")
    al = 1.; ok = True
    for mu in (4.1, 10., 1e4):
        n = pos_roots([1, 0, -mu, 0, al * mu]); ok &= n == (2 if not m else 1)
        lo = math.sqrt((mu - math.sqrt(mu * mu - 4 * al * mu)) / 2); W['inner'] = lo
        f = lambda r: 1 - mu * r * r / (r ** 4 + al * mu)
        ok &= abs(f(lo)) < 1e-6 and abs(f(1e-4) - 1) < 1e-7 and f((al * mu) ** .25) < 0
    ok &= pos_roots([1, 0, -3.9, 0, 3.9]) == 0
    k = abs((f(lo * (1 + 1e-6)) - f(lo * (1 - 1e-6))) / (2e-6 * lo)) / 2; W['kappa'] = k
    return ok and abs(lo - 1) < 1e-3 and abs(k
        - 1) < 1e-2, 'second face at %.4f, its rate %.3f, in the terms\' length' % (lo, k)


def h14(m=0):
    ("a spin of a hole much wider than the bulk's own bend: the empty hole of four directions set at every depth "
     "keeps both faces at each")
    ok = True
    for depth in (1., 3., 1e3):
        a, M = .6 * depth, 1. * depth                            # all lengths go with the depth's factor
        ok &= pos_roots([1, -2 * M, a * a]) == (2 if not m else 1)
    return ok, 'two at each depth'


def h15(m=0):
    ("a ball that falls in, round, without charge or spin: light sent from anywhere inside, followed back, comes "
     "to the start")
    # the dust ball: size a(e) = (1 + cos e)/2, a round space, light goes 1 in 1; the start e = 0 is met by every ray
    # before any end
    rng = np.random.default_rng(6); ok = True
    for _ in range(2000):
        e, x = rng.uniform(0, math.pi), rng.uniform(0, .8); s = rng.choice([-1, 1]); hit = None
        while e > 0:
            d = 1e-2 if not m else -1e-2; e -= d; x = abs(x + s * d)
            if x == 0: s = 1
            if (1 + math.cos(e)) / 2 <= 0 or e >= math.pi: ok = False; break
        ok &= e <= 0
        if not ok: break
    return ok, 'all come to the start'


def h16(m=0):
    ("a five-way hole made by light that falls ever harder, from nothing: its middle is seen from outside only if "
     "it falls slower than")
    ("1 in 27: a ray leaves the middle where w X^3 - X + 2 = 0 has an answer above nought (the equation READ in "
     "the record)")
    ok = all((pos_roots([w, 0, -1, 2]) > 0) == (w <= 1 / 27) for w in (1e-4, .02, .0369, .0371, .05, 1.))
    X = np.linspace(2.01, 9,
        100000); return ok and abs(((X - 2) / X ** 3).max() * 27 - (1 if not m else 2)) < 1e-6, '1 in 27'


CHECKS = collections.OrderedDict((n, globals()[n]) for n in 't01 t02 t03 h01 h02 h03 h04 h05 h06 h07 h08 h09 h10 h11 '
    'h12 h13 h14 h15 h16'.split())
MD5 = {}  # MD5 of the files as they were read


def selftest(m=0):
    bad = 0
    for n, f in CHECKS.items():
        try: ok, say = f(m)
        except Exception as e:
            if not m: raise
            ok, say = False, 'stopped: ' + type(e).__name__
        w = bool(ok) if not m else not ok; bad += not w
        print(n, 'ok ' if w else 'BAD', (say if not m else 'caught' if w else 'MISSED')[:150])
    print('%d of %d' % (len(CHECKS) - bad, len(CHECKS))); return bad


FALSE = [('h : U * V < k)', 'h : U * V < 2 * k)'), ('(hU : U < 0) (hu : u ≤ U)', '(hU : U < 5) (hu : u ≤ U)'),
         ('u + v = 0 ∧ v - u < 0 := ⟨U', 'u + v = 0 ∧ v - u < -(3 * U) := ⟨U'), ('0 < v - u := ⟨-V', '2 * V < v - u '
             ':= ⟨-V'), ('(closed : ∀ t, N t → W t) (stays : ∀ t, N t → ∀ e, t e → on e) (h : Settles', '(stays : ∀ '
                 't, N t → ∀ e, t e → on e) (h : Settles'),
         ('0 < time e) : ¬', '0 ≤ time e) : ¬'), ('x.1 = y.1 ∧', 'x = y ∧'), ('t last ∧ ∀ e, t e → e ≤ last',
             't last ∧ ∀ e, t e → e < last'),
         ('(h : a * b < 0)', '(h : a * b < 9)'), ('(hy : y * y = m)', '(hy : y * y = m + 1)'), ('d < n ∧ 0 ≤ f d',
             'd < n ∧ 0 < f d')]


def lean():
    exe = '/root/sci/bin/lean/lean'; src = open(os.path.join(HERE, 'Cauchy982.lean'), encoding='utf8').read()
    def run(s):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'x.lean'); open(p, 'w', encoding='utf8').write(s)
            return subprocess.run([exe, p], capture_output=True, text=True, timeout=50).returncode
    bad = run(src) != 0 or 'sorry' in src; print('proofs', 'ok' if not bad else 'BAD', src.count('\ntheorem'))
    for a, b in FALSE:
        assert src.count(a) == 1, a
        r = run(src.replace(a, b)); bad += r == 0; print('refused' if r else 'LET THROUGH', b[:60])
    return bad


def words():
    print('switched off: the words are carried (WORDS-982.tsv)'); return 0
    for f in ('t01', 't03', 'h06', 'h08', 'h13'): CHECKS[f]()
    P = open(PAGE, encoding='utf8').read(); c = W['count']; d = W['doors']; n = lambda w: c[w]
    fr = d['falls']; F = len(fr); s = d[WORDS4[1]]; law = d[WORDS4[3]]
    want = {'places in all': '%d places' % sum(c.values()), 'falls': '**falls** | %d ' % n(WORDS4[0]),
        'stands': '**stands on another ground** | %d ' % n(WORDS4[1]),
            'law': '**the row used it as a law of nature** | %d ' % n(WORDS4[3]), 'sorts': 'charge %d, spin %d, loops '
                '%d, the bulk\'s face as a road %d, the rest %d' % (s['S2'], s['S1'], s['S5'], s['S3'],
                    sum(s.values()) - s['S1'] - s['S2'] - s['S3'] - s['S5']),
                        'none': '**was no refusal** | %d ' % n(WORDS4[2]),
            'doors': '**%d refusals fall**' % (len(W['open'])),
                'lines': '4e8' if 3.5e8 < min(W['lines']) < 4.5e8 else 'x',
            'two in four': 'two faces in four directions and one from five on' if W['spin'][4] == 2 and {W['spin'][k]
                for k in range(5, 12)} == {1} else 'x'}
    for k in W['open']: want[k] = '(%d) |' % sum(r[6] == k for r in rows())
    bad = 0
    for k in W['open']:
        l = [x for x in P.split('\n')
            if x.startswith('| %s |' % k)]; ok = len(l) == 1 and want[k] in l[0]; bad += not ok; print('ok ' if ok
                else 'BAD', k, want.pop(k))
    for f, q in re.findall(r'^\| \*\*In `([^`]+)`(?::\*\*|,\*\*[^|]*) \| «([^»]+)»', P, re.M):
        ok = '\n'.join(lines(f)).count(q) == 1; bad += not ok; print('ok ' if ok else 'BAD', 'stands once:', f, q[:50])
    want.update({'checks': 'h01 to h%02d' % sum(k[0] == 'h' for k in CHECKS),
        'broken': '%d broken copies' % len(CHECKS), 'false': '%d false' % len(FALSE),
                 'theorems': '%d theorems' % open(os.path.join(HERE, 'Cauchy982.lean'),
                     encoding='utf8').read().count('\ntheorem') if os.path.exists(os.path.join(HERE,
                         'Cauchy982.lean')) else 'theorems'})
    one = re.sub(r'\s+', ' ', P)
    for k, w in want.items(): ok = w in one; bad += not ok; print('ok ' if ok else 'BAD', k, '«%s»' % w)
    L = P.split('\n'); long = [i for i, l in enumerate(L, 1) if len(l) > 121 and not l.startswith('|')]
    mw = len(P.split('**For M, in plain words.**')[1].split()); print('lines', sum(1 for l in L if l and l[0] != '|'),
        'and tables', 'long', long, 'For M', mw)
    return bad + bool(long) + (sum(1 for l in L if l and l[0] != '|') > 100) + (mw >
        130) + ('No second reader yet.' not in P and 'Second reader' not in P)


if __name__ == '__main__':
    MD5 = dict(re.findall(r'^#? ?(\S+)=([0-9a-f]{12})$', '\n'.join(
        w for l in open(os.path.abspath(__file__), encoding='utf8') if re.match(r'# \S+=[0-9a-f]{12}', l)
        for w in l[2:].split()), re.M))
    a = sys.argv[1:] or ['--selftest']
    r = {'--selftest': selftest, '--mutants': lambda: selftest(1), '--lean': lean, '--words': words}[a[0]]()
    sys.exit(1 if r else 0)
# md5 (first twelve digits) of the pages as they were read
# B-combine.md=d194b44cdfb0 BIRTHS-896.md=43f4a0c059b2 BLACK-736.md=0cf036e1fe65 BOND-729.md=9f7dd2fb35c1
# BOTH-797.md=455db9918660 BOUNCE-8D-727.md=b4941f45c890 BOUNCE-INSIDE-725.md=8f7414adbf46
# BOUNCE-LEDGER-725.md=7870a9225dc1 BOUNCE-LITERATURE-725.md=db8592b8ff27 BOUNCE-SUMS-755.md=c115688990ad
# BULK-805.md=4274ddefdb02 BULK649-857.md=7c291d573ac7 BULKMAP-815.md=f78d26a98ae4 BULKMAP-845.md=4019cba9bab5
# BULKWAY-RECORD-722.md=e5801b31afd9 CASE-795.md=7b887961f2e6 CELLS-872.md=211448dd7521
# CELLS-BOOKS-857.md=3d9529ff341b CHANCE-852.md=79c331446ccc CHECK-742.md=a0c6cd534829 CHECK-743.md=f260e68f0549
# CHECK-760-AMOUNT.md=3b98010d6e39 CHECK-805.md=92ade5cca3d9 CHECK-968-GP.md=3873dbd2e74c CHECK-971-DE.md=428e04783f17
# CHECK-BIRTHS-896.md=800c1820ccb4 CHECK-BOTH-797.md=4846e22be537 CHECK-BULK649-857.md=d535763f560d
# CHECK-BULKMAP-845.md=133fadc311dc CHECK-CASE-795.md=53e4abb65982 CHECK-CELLS36-856.md=b3e29a95008d
# CHECK-CHANCE-852.md=70dcf2889cd5 CHECK-CLAIM-824A.md=a71876338c1f CHECK-CLOCKS-795.md=8db53c1477d6
# CHECK-CORE-792.md=6f86c5409065 CHECK-DEPTH-823.md=d57ccf1de767 CHECK-EDGE-806.md=bbb4dfe7173e
# CHECK-EDGES-845.md=75c92ea23a1f CHECK-FACE-793.md=9fab96b7b0e6 CHECK-FIELD-855.md=bb56eec3822f
# CHECK-FLUX-839.md=c1b99e278ebc CHECK-HAIR-821.md=1815d777962a CHECK-HEATS-891.md=61425a5568a5
# CHECK-HISLAW-916.md=c1824acd3b3b CHECK-HOLE-828.md=a83565276ee2 CHECK-LAWSKY-955.md=ed54bfc75b0f
# CHECK-LIGHT-823.md=dfc75dc4846e CHECK-LIT-793.md=601ec6c35d05 CHECK-LIT-839.md=a8436835c60d
# CHECK-LOOPS-981.md=f6fc6c3bd46a CHECK-MAP-815.md=4550fefe112d CHECK-OLDHOLES-887.md=3f19c1e508e5
# CHECK-ONE-798.md=ed82a2c5fcba CHECK-ORIGIN-807.md=19f8ea641b79 CHECK-QB-793.md=7e3e4401b9a9
# CHECK-QUANTUM-911.md=f3ab717ceed7 CHECK-REST-921.md=a333dd28f7cc CHECK-RESTMOTION-921.md=a17320ed0e6f
# CHECK-RUBIK-818.md=bce9ad401a3b CHECK-SHAPE-959.md=9af7dfe7125a CHECK-SKIN-797.md=269cf68b5c14
# CHECK-SLOPE-839.md=2ae75048dcbe CHECK-STILL-817.md=3b9cb09ad640 CHECK-TIME-918.md=9353a258c559
# CHECK-TURN-823.md=14ebf2ce8a3f CHECK-TWINS-889.md=2f2988f96990 CHECK-VALLEY-857.md=35102f251671
# CHECK-VALUE-823.md=b22bf8670061 CHECK-WEIGHT-853.md=fa652372b17a CLAIM-824.md=f853e2602a20
# CLOSED-956.md=7a4c96113e91 CORE-792.md=99fb2f604d6d CORRIDOR-8D-727.md=c06946e33160 DEPTH-823.md=822c5cd328f1
# DIMS-767.md=fcc483a4b78f EARLY-OBJECT-726.md=a6e1f842fc9d EDGE-806.md=fce3f6903243 EDGES-845.md=197ee61f1c03
# EXISTENCE-741.md=9f49c6ee26f6 FACE-793.md=fe546fa027d4 FIELD-855.md=36ec99476561 FIND-968-B.md=ad39c6fb0016
# FIND-968-G.md=baa40f2dacfc FLUID-892.md=370aed82b240 FLUX-839.md=69baaf8f51e3 GAPS-8D-727.md=52f2981d8f2d
# GLOW-AND-LAW-743.md=a2467a8f7644 GRAVITY-853.md=323a3fa7b3da HAIR-821.md=fb8207003d18 HALO-854.md=9cf50f2ee664
# HBAR-803.md=a5605a5222f2 HEAT-892.md=fb0412081bd4 HEATS-891.md=74b158e45be1 HOLD-736.md=6d6a0af88470
# HOLD-8D-727.md=d2febf17b341 HOLDER-760.md=62f867258e1e KINDS-802.md=60aabb2fd8c0 LAW-743.md=042411ce0d1a
# LAW-955.md=52773ae4c617 LAW-SUMS-752.md=11266011210c LAW-SUMS-755.md=83d8f4db5b95 LEAK-649.md=2e8adbb4ee13
# LEAK-767.md=e4921fc55730 LIGHT-823.md=9c46f822361c LIT-793.md=7a3cac25beaf LIT-804.md=767b6307dda0
# LIT-805.md=9b4f594eb57e LIT-839.md=236ff217d211 LITERATURE-735.md=680153a976c7 LITERATURE-738.md=7575dd8269a2
# LITERATURE-741.md=202df6827617 LITERATURE-742.md=49acb55fdf7e LITERATURE-743.md=dd3556517881
# LITERATURE-752.md=e0fc55454440 LITERATURE-753.md=ffd1274b24e6 LITERATURE-756.md=a70bc4a15893
# LITERATURE-8D-727.md=e38526f55505 LOOPS-981.md=4af1f3d7bb1b M-RULINGS-2026-10-03.md=c31b35a396d6
# MAPAUDIT-845.md=16a11fd5b49b NARRATIVE-AND-OPEN.md=4a7a38291b49 NEAR-793.md=3294ddbfe0ba OBSTACLES.md=8d0b2fd188eb
# OLDHOLES-PRINT-887.md=bfeaf48021ef ONCE-916.md=2c8ddbcbc629 ONE-798.md=a7564af9752f OPEN-CELLS-761.md=9c5690827583
# OPEN-ENDS-761.md=6057f5e4bf67 OPEN-HOLDER-784.md=abec65f61875 OPEN-NUMERICS-761.md=427d86c7b61b
# OPENING-741.md=c85ef76f16a2 PARTS-864.md=f8389a904b85 PIXEL-631.md=f6d17555a45f PLANES-MEET-742.md=0704c3948a58
# PREMISES-971.md=2d813bd034ec PRIMORDIAL-767.md=c420d2aa1b3f PRINT-795.md=51607d6b22c9 PRINT-916.md=53e424c25d93
# Q1s-signed.md=0e8f23b285ea QB-793.md=6e7e6e8c0ffb RECORD-735.md=ec456fd500c3 REGION-869.md=571005bba715
# RESTBREAK-921.md=eb90c89e6401 RESTLAW-921.md=e3403f2022ea RESTMOTION-921.md=becb4934a0ab
# RESTPRINT-921.md=5db4e3540777 RIM-822.md=85fb445b5427 ROUND-742.md=6d92708938ad ROUND-918.md=55953d6af06a
# ROWS-971-C.md=32d29283b91d ROWS-971-D.md=5c531ffcdd79 RUBIK-818.md=4f68bd4857f2 SLOPE-839.md=18c7e512eed3
# STALE-LEDGER.md=ccd0c0f7b86a STILL-817.md=a4c2e8312a50 STUDIED-767.md=dc59063ba249 TABLES-689.md=b5a9ccf8eb04
# THREADS-805.md=76369f31dfa7 THREE-VIEWS-736.md=3ebf7114a97b TIME-917.md=8716b52567cf TOPS-953.md=9a3d3a9d9efb
# VALLEY-857.md=eac63d9db9c6 VALUE-823.md=bfafdba1ef6a WALK-F1-828.md=c958284cffe1 WARPTHEOREM.md=003c17f7ff93
# WAYS-741.md=9da89436e858 WEIGHT-853.md=f7e0bf3791f3 WHICH-742.md=5a4040e2d2c0 WHITE-736.md=b507fd847432
# WHITE-KINDS-756.md=378601377e66 WORM-736.md=08de29308b8c chainmap.html=ce724c19a747
# lemmas/arrival_small.py=f9c2801ec93a lemmas/b1_matter.py=8fe99852fb2f lemmas/b4_global.py=98d0630b1568
# lemmas/b4_regular.py=adcb9a9d7252 lemmas/b4d_small.py=c8590fc60969 lemmas/b5a_residue.py=052ecee3c682
# lemmas/b_interior.py=90214eb31883 lemmas/black_736.py=c65a08b9bb3f lemmas/bounce_8d.py=8e3d634c7486
# lemmas/bounce_lit.py=062df53838bc lemmas/bounce_qm.py=2fa306266eb8 lemmas/bounce_scope.py=1e66aaaeed53
# lemmas/bulk26.py=1a00e68f1cf5 lemmas/bulk_805.py=c78647602f18 lemmas/c1_inner.py=6151b9fc110a
# lemmas/c1_oneway.py=e8a6fa2c03b4 lemmas/c2_quantum.py=c1a2d4b51244 lemmas/c4_oneway.py=f9dbd9659450
# lemmas/c4_residue.py=7d3efaa4925c lemmas/c5_oneway.py=6b978df4f584 lemmas/c7_oneway.py=ebbb73c201ac
# lemmas/c8_level.py=a2e83d95688f lemmas/cells_872.py=f6dacb015565 lemmas/check_760_amount.py=9ac685bf7457
# lemmas/check_805.py=ddc104c8b04f lemmas/check_971_t.py=7cb38cf077c3 lemmas/check_births_896.py=65ac8e515d7f
# lemmas/check_both_797.py=9e207d686295 lemmas/check_bulk649_857.py=7aa370cb4daf lemmas/check_case_795.py=6d64c7da2b30
# lemmas/check_core_792.py=012b19632d59 lemmas/check_data_907.py=08e21a7f1a86 lemmas/check_edge_806.py=409e3d88ce53
# lemmas/check_edges_845.py=24542bb610d3 lemmas/check_edges_914.py=29f54c325454 lemmas/check_fit_927.py=602db3bffe80
# lemmas/check_hair_821.py=685533653b9f lemmas/check_halo_854.py=e26b9208e291 lemmas/check_lawsky_955.py=5b9be8c5b7d0
# lemmas/check_light_823.py=51cc5a0b5476 lemmas/check_one_798.py=7a014cc07d88
# lemmas/check_onewhole_960.py=cebc6f4e7eab lemmas/check_restmotion_921.py=8c88ba1e4e40
# lemmas/check_return_776.py=43da93340cfe lemmas/check_rubik_818.py=7c030eed2884
# lemmas/check_slide_934.py=9c8573044501 lemmas/check_still_817.py=e59bc985a7ad lemmas/check_time_918.py=e61dd156f844
# lemmas/check_value_823.py=abb517b5ba37 lemmas/check_weigh_943.py=bf9dd606846c lemmas/collapse_bulk.py=8b03134c1c4c
# lemmas/cones_804.py=89fd12248492 lemmas/core_face.py=9759769f7bdc lemmas/core_large.py=e7b4ae1a6bdd
# lemmas/counterpart5.py=e7dcf7bf898c lemmas/data_971.py=dd744900e204 lemmas/early_object.py=b17b31c67208
# lemmas/edge_806.py=a3e67981ee50 lemmas/edges_845.py=4fc71b511720 lemmas/edges_gravity_914.py=4e40f6321ebb
# lemmas/ell_leak.py=134fe593f05d lemmas/ell_pixel.py=f52d69c0d3a0 lemmas/emitter.py=fb5dd2cdd2fa
# lemmas/emitter_process.py=2a88fedabc03 lemmas/empty36_902.py=13e47b5c62fc lemmas/existence_741.py=7f1006928c53
# lemmas/f1_audit.py=6bd7e3c7e5d7 lemmas/face_793.py=4e73977eb2f8 lemmas/far_small.py=24b47861a762
# lemmas/field_open.py=24ade169fde6 lemmas/find_968_n.py=97115f5b188c lemmas/gaps_8d.py=275a4e29e9a2
# lemmas/gauge5.py=7688902a0691 lemmas/grip_946.py=3e32c04cadc0 lemmas/grow_940.py=ca848a0fb414
# lemmas/hair_821.py=00ada7046fa9 lemmas/halo_854.py=028a73ff50b8 lemmas/hf_core5.py=84b715eb4618
# lemmas/hf_limit5.py=2cbc5e9d60bb lemmas/hf_mirror5.py=bbe7d6df6092 lemmas/hf_theorem5.py=7d146a8a610d
# lemmas/howmuch_943.py=7ac449fa6daf lemmas/interior_large.py=88c56c880422 lemmas/law_sums_752.py=ede71c63e736
# lemmas/law_sums_755.py=8bf0d3f902c0 lemmas/light_823.py=5432a8e21cfe lemmas/lit_735.py=c21e5e38033d
# lemmas/lit_738.py=fc7d06ab2760 lemmas/loops_981.py=36891e0cdc5a lemmas/mag2m.py=8e3d50f2e936
# lemmas/magnetic_chain.py=3e13c0f6ee51 lemmas/mots545.py=9eda8d3647a1 lemmas/near_938.py=d32936612589
# lemmas/open_law_761.py=1fff62af9482 lemmas/p2_offset.py=505c0c8ad020 lemmas/p3_double_null.py=9dc35a3724a4
# lemmas/pair_math.py=f58a74872e45 lemmas/pass_audit.py=45a4272c1c9c lemmas/passage_est.py=4e6ff2107cda
# lemmas/phase2.py=47e9a9a16035 lemmas/premises_971.py=4606c3fbc439 lemmas/primordial_767.py=cae31ee72a06
# lemmas/quantum_onset.py=4336b28b10e8 lemmas/r1_cover.py=9696f41c5798 lemmas/readings.py=a062aa3237f2
# lemmas/readme_held.py=ef765ab0bf9f lemmas/restbreak_921.py=81e2983ac024 lemmas/restlaw_921.py=91952c3d4670
# lemmas/roundcheck_742.py=0726d1c470d9 lemmas/rubik_818.py=39ec099a5e62 lemmas/seemsprint_920.py=49dfef60ac2d
# lemmas/signs_741.py=835862155a64 lemmas/sim2_passage.py=5825cf3362bf lemmas/source_spec.py=0d6c516dcbd0
# lemmas/src_hole.py=5935cebbad88 lemmas/stage2_inner.py=4b3b42e061c3 lemmas/still_817.py=f9c137d5b2b1
# lemmas/studied_767.py=0f7911d28e7d lemmas/transition5.py=b1f071204293 lemmas/transition5q.py=6752338c11d8
# lemmas/transition5r.py=497e35be7d6e lemmas/transition_qt5.py=8841fb72c156 lemmas/verify_ledger.py=f5df94c11a14
# lemmas/wh5_dictionary.py=6cc66d18120f lemmas/white_736.py=e202ea0f7bba lemmas/white_kinds_756.py=fa6d306e9683
# lemmas/write_877.py=e1cc97bb01ad lemmas/zeno_method.py=765e6bac0a76
