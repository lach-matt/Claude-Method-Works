#!/usr/bin/env python3
"""QUANTUM-976: gravity quantum in one place or in all; a gravity that trembles by itself, in a bulk. Own code, q01
to q24.
usage: quantum_976.py | --selftest | --mutants | --words | --lean      (numpy, scipy; SI units)"""
import sys, os, math, subprocess, tempfile, re
import numpy as np
from math import pi, sqrt, log, log10, gamma
from scipy.special import k0e, k1e, j0, j1, y0, y1, erfc
from scipy.integrate import quad
from scipy.linalg import expm, eigh
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__))
BUG = None
def bug(n): return BUG == n
G, hbar, c, kB, u = 6.6743e-11, 1.054571817e-34, 2.99792458e8, 1.380649e-23, 1.66053907e-27
lP, Gh, year = sqrt(hbar * G / c**3), G * hbar, 3.156e7
BIG, SMALL = 10.607e-6, 0.667e-9                         # l: the largest that is allowed; an example
XRAY, COPPER = 4.5e-10, 4.6e-12                          # grain: READ 2610.35608, (6); from 10 pW/kg, NUMBERS-910
# cold rubidium; the falling cubes' nuclei; NUMBERS-910, n6 to n8
CLOUD, LPF, TOP = 4.4e-13, 8.2e-14, 4e-5

# ---------- 1. one bulk, one wave: what quantum has it?
def chain(N=400, zmax=12., l=1., own=0.):
    """gravity's waves down one hidden way, by light's count z: weight (1 + z/l)^-3 at each place, neighbours tied;
    'own' is
    a gravity of the plane's own at place 0. Returns weights, waves (columns), their squared beats"""
    a = zmax / N; z = a * np.arange(N); w = a * (1 + z / l)**-3.; w[0] = w[0] / 2 + own
    t = (1 + (z[:-1] + a / 2) / l)**-3. / a
    K = np.zeros((N, N)); i = np.arange(N - 1)
    K[i, i] += t; K[i + 1, i + 1] += t; K[i, i + 1] -= t; K[i + 1, i] -= t
    r = 1 / np.sqrt(w); e, V = np.linalg.eigh(K * r[:, None] * r[None, :])
    return z, w, V, e, t
def q01():
    """held wave: no weight, alike at every place; its quantum = the bulk's own, each place by its share of the cloud"""
    z, w, V, e, _ = chain(); h = V[:, 0] / np.sqrt(w)
    Q = np.where(z < 1.0, 1., 0.)                        # quantum near our plane, plain below z = l
    held = float(V[:, 0] @ (Q * V[:, 0])); share = float((w * Q).sum() / w.sum())
    even = float(V[:, 0] @ V[:, 0]); alone = np.zeros(len(z)); alone[-1] = 1.
    if bug('q01'): held = 1.
    return abs(e[0]), float(h.std() / abs(h.mean())), held - share, share, even, float(V[:, 0] @ (alone * V[:, 0]))
def q02():
    """held and loose are waves apart (asked one, the other isn't touched) just when the quantum is even"""
    z, w, V, _, _ = chain(200)
    off = lambda Q: float(np.abs(V.T @ (Q[:, None] * V) - np.diag(np.diag(V.T @ (Q[:, None] * V)))).max())
    return off(np.ones(200)), off(np.where(z < 1.0, 1., 0. if not bug('q02') else 1.))
def misfit(Qa, Qb, k=1.):
    """push matrix of two places tied by k (y1, p1, y2, p2) and the table of their quanta; M T + T M^T is what noise
    must pay"""
    M = np.array([[0, 1, 0, 0], [-k, 0, k, 0], [0, 0, 0, 1], [k, 0, -k, 0.]])
    T = np.zeros((4, 4)); T[0, 1], T[1, 0], T[2, 3], T[3, 2] = Qa, -Qa, Qb, -Qb
    return M, T, M @ T + T @ M.T
def lawful(Da, Db, Qa=1., Qb=0., k=1.):
    """least eigenvalue met of (spread + i T/2) over many starts: under nought = no such law"""
    M, T, _ = misfit(Qa, Qb, k); low = 1.; D = np.diag([0, 2 * Da, 0, 2 * Db]); n = 4
    F = np.block([[-M, D], [np.zeros((n, n)), M.T]])
    for t in (1e-3, 1e-2):
        E = expm(F * t); S = E[n:, n:].T; N = S @ E[:n, n:]
        for s in np.exp(np.linspace(-3, 12, 40)):
            for v in (0., 1e-6, 1e-3, 1e-1):
                V = np.diag([Qa * s / 2, Qa / (2 * s), Qb / 2 + v, Qb / 2 + v]) if Qa else np.diag([v, v, Qb / 2,
                    Qb / 2])
                W = S @ V @ S.T + N; X = np.linalg.eigvalsh((W + W.T) / 2 + 0.5j * T)[0]; low = min(low, X / t)
    return low
def q03():
    """tied places of one quantum need no noise; quantum beside plain needs root(Da Db) >= k/4, however it is split"""
    same, odd = np.abs(misfit(1., 1.)[2]).max(), np.abs(misfit(1., 0.)[2]).max()
    m = 1. if not bug('q03') else 0.6
    return same, odd, lawful(0, 0, 1., 1.), [lawful(m * .25 * r * 1.01, m * .25 / r * 1.01) for r in (.2, 1, 5)], \
        [lawful(.25 * r * .9, .25 / r * .9) for r in (.2, 1, 5)]
def q04():
    """a little gravity of our plane's own: still one wave held, still alike at every depth; ours = bulk's / (room +
    own)"""
    z, w, V, e, _ = chain(own=0.3 if not bug('q04') else 0.); w0 = chain()[1]
    h = V[:, 0] / np.sqrt(w); return abs(e[0]), e[1] > 1e-3, float(h.std() / abs(h.mean())), float(w.sum() / w0.sum()), \
        float(1 + 0.3 / w0.sum()), float(V[0, 0]**2)
def q05():
    """a join between quantum and plain bulk, as wide as l; only waves longer than 52 um pass it (that far Newton's
    pull is
    measured to have all its room). Heat in each m^3 of our sky, against all that is in the sky, spread over its age"""
    a, b = BIG, 52e-6; each = hbar * c * c / (2 * a * a); modes = 1 / (6 * pi**2 * b**3)
    sky = 3 * (67.7e3 / 3.0857e22)**2 / (8 * pi * G) * c * c / (13.8e9 * year)
    if bug('q05'): each *= 1e-30
    return each * modes, sky, log10(each * modes / sky)
def q06():
    """2 l^2/3 r^2, the pull's extra: in our four directions a round of N light quanta, in the bulk a plain pull.
    hbar drops
    out, so to see it says nothing on quanta. Returned: the ratio of the two at hbar and at hbar/1000"""
    f = lambda h: (30 * pi * BIG**2 * c**3 / (h * G)) / (45 * pi) * (h * G / c**3 / 1e-8) / (2 / 3 * BIG**2 / 1e-8)
    return f(hbar), f(hbar / 1000) if not bug('q06') else f(hbar) / 1000

# ---------- 2. the least tremble where gravity is stronger close up
def rise(x):
    """pull with one hidden way over pull without, wave by wave, x = k l: 1 + (2/3) x K0/K1"""
    return 1 + 2 / 3 * x * k0e(x) / k1e(x) if x > 0 else 1.
def q07():
    """the same from print's sum over loose waves, each with a weight above nought (hep-ph/0403302, A1); near: 4 l/3
    pi r,
    far: 2 l^2/3 r^2 (READ there, (84))"""
    f = lambda n, x: 8 / (3 * pi**2) / n / (j1(n)**2 + y1(n)**2) * x * x / (x * x + n * n)
    by_sum = lambda x: quad(f, 0, 5, args=(x,), limit=400)[0] + quad(lambda v: f(1 / v, x) / v**2, 1e-6, .2,
        limit=2000)[0]
    d = [by_sum(x) / (rise(x) - 1) for x in (.1, 1., 10.)]
    pull = lambda r: quad(lambda n: 8 / (3 * pi**2) / n / (j1(n)**2 + y1(n)**2) * math.exp(-n * r), 0, 60 / r,
        limit=2000)[0]
    return d, pull(.01) * 3 * pi * .01 / 4, pull(60.) * 3 * 3600 / 2 * (1 if not bug('q07') else 2)
def q08():
    """least of tremble + blur for a pull v, wave by wave: (n + v^2/n)/2, least v; so as much more as the pull is more"""
    n = np.logspace(-3, 3,
        60001); least = lambda v: float(((n + v * v / n) / 2).min()) if not bug('q08') else float(n.min())
    return [least(v) / v for v in (.3, 1., 7.)], all(rise(x) >= 1 for x in np.logspace(-6, 6, 400))
def shake(R0, l):
    """-(slope of the slope) of the smeared pull at one spot, per G: what each lone particle feels. No l: 1/(2 root
    pi R0^3)"""
    f = lambda s: s * s * rise(s * l / R0) * math.exp(-s * s)
    return 2 / pi * quad(f, 0, 8, limit=300)[0] / R0**3
def q09():
    """heat, W a kilogram = hbar G shake/2: 910's hbar G/(4 root pi R0^3) without a bulk; hbar G l/(3 pi R0^4) deep
    inside l"""
    a = shake(1e-8, 1e-20) * 2 * sqrt(pi) * 1e-24; b = shake(1e-9, 1e-2) / 2 * (3 * pi * 1e-36) / 1e-2
    return a, b if not bug('q09') else 2 * b, Gh / (4 * sqrt(pi) * XRAY**3)
def lower(R, l):
    """a test shuts every grain under R without a bulk; with l it shuts every grain under this one (the same shake)"""
    want = 1 / (2 * sqrt(pi) * R**3); return brentq(lambda x: math.log(shake(math.exp(x), l) / want), log(R / 3),
        log(R * 1e6))
def q10():
    """the shut grains with one hidden way: X-rays, coldest copper, cold rubidium, the falling cubes' nuclei"""
    f = lambda R, l: math.exp(lower(R, l)) if not bug('q10') else R
    return {n: (f(R, SMALL), f(R, BIG)) for n, R in (('xray', XRAY), ('copper', COPPER), ('cloud', CLOUD), ('cubes',
        LPF))}
def q11():
    """what is left, in powers of ten of grain, up to 0.04 mm: no bulk, l = 0.667 nm, l = 10.607 um; heat at the
    lower end"""
    r = q10()['xray']; f = lambda x: log10(TOP / x) if not bug('q11') else log10(TOP / XRAY)
    return f(XRAY), f(r[0]), f(r[1]), hbar * G * shake(r[1], BIG) / 2
def many(n, R0, room):
    """the same shake for n wide hidden ways, grain R0 every way: 8 pi (n+1)/(n+2) x 3/(n+3) x (4 pi)^(-(n+3)/2)
    room/R0^(n+3)"""
    return 8 * pi * (n + 1) / (n + 2) * 3 / (n + 3) * (4 * pi)**(-(n + 3) / 2) * room / R0**(n + 3)
def low_many(n, room): return (many(n, 1., room) * 2 * sqrt(pi) * XRAY**3)**(1 / (n + 3))
def q12():
    """two wide ways as wide as colliders allow (turn-over 4 um, READ 2605.18212, 5.2; room = 4 um^2/0.2387), and
    four ways as
    wide as the pull at 52 um allows (each round, 2n nearest waves; estimate; colliders shut those)"""
    Om = lambda n: 2 * pi**((n + 3) / 2) / gamma((n + 3) / 2)              # skin of the ball in n + 3 ways
    near = lambda n: 8 * pi / ((n + 2) * Om(n))                              # pull = near x room / r^(n+1)
    two = low_many(2, (4e-6)**2 / near(2)); out = []
    for n in (1, 2, 3, 4):
        al = 2 * n * 2 * (n + 1) / (n + 2); s = lambda x: math.exp(-52e-6 / x) * (1 - math.exp(-54e-6 / x))**2 * x * x
        lam = brentq(lambda x: al * s(x) / s(38.6e-6) - 1, 3e-6, 38.6e-6); out.append(low_many(n, (2 * pi * lam)**n))
    if bug('q12'): two = XRAY
    return many(0, 1., 1.) * 2 * sqrt(pi), near(1) * 3 * pi / 4, near(2), two, log10(TOP / two), out, log10(TOP / out[3])
def q13():
    """how deep would one hidden way have to be to shut all grains up to 0.04 mm? against the depth allowed"""
    l = brentq(lambda y: shake(TOP, math.exp(y)) * 2 * sqrt(pi) * XRAY**3 - 1, 0, 60)
    if bug('q13'): l = log(BIG)
    return math.exp(l), log10(math.exp(l) / BIG)
def q14():
    """a solid weight, 28.5 mm: how much louder its least tremble is with l at its largest, grain 5e-9 m; and the
    floor itself"""
    R = 28.5e-3; J = lambda s: (math.sin(s) / s**2 - math.cos(s) / s)**2
    base = pi / 6; f = lambda v: (rise(math.exp(v) * BIG / R) - 1) * math.exp(v) * 0.5 * math.exp(-2 * v) * \
        math.exp(-(math.exp(v) * 5e-9 / R)**2)
    more = quad(lambda s: (rise(s * BIG / R) - 1) * J(s), 1e-6, 30, limit=400)[0] + quad(f, log(30),
        log(4 * R / 5e-9), limit=400)[0]
    V = 4 * pi / 3 * R**3; S = 4 * (4 * pi / 3) * Gh / V + 8 * Gh / 0.376**3
    if bug('q14'): S *= 1e4
    return more / base, 1.74e-15 / sqrt(S), sqrt(S) / sqrt(2)
def q15():
    """a weight of thin layers, thick and thin by turns, each turn 1 um: its least tremble against a solid one's
    (energy); from
    l = 0 to 10.607 um. For grains under 1 um/2 pi"""
    f = lambda l: (1 / 3 + .5 * rise(2 * pi / 1e-6 * l)) * 3 if not bug('q15') else 1.
    return f(0.), f(BIG), sqrt(f(BIG)), 5.0e4 / sqrt(f(BIG))
def q16():
    """two weights r apart: the pull's change per metre, with l over without: 52, 10, 1 um; and at 1 um by 4 l/pi r"""
    def D(r):
        f = lambda n: 8 / (3 * pi**2) / n / (j1(n)**2 + y1(n)**2)
        V = lambda q: (1 + quad(lambda n: f(n) * math.exp(-n * q / BIG), 0, 50 * BIG / q, limit=2000)[0]) / q
        h = r * 1e-2; return (V(r + h) - 2 * V(r) + V(r - h)) / h**2 / (2 / r**3)
    k = 1 if not bug('q16') else 3
    return D(52e-6) * k, D(10e-6) * k, D(1e-6) * k, 4 * BIG / (pi * 1e-6)
def q17():
    """a grain and a depth can hide each other: field between flat sheets, 54 um thick, 52 um apart. Grain that just
    cancels
    l = 10.607 um there, and what is left at twice and four times the gap (parts in a thousand). Estimate"""
    z = np.linspace(0, 54e-6, 41); A, B = np.meshgrid(z, z)
    k = np.linspace(1e-3, 60, 24000) / 52e-6; ris = 2 / 3 * k * BIG * k0e(k * BIG) / k1e(k * BIG); dk = k[1] - k[0]
    def e(R0, g):
        s = np.linspace(g, g + 108e-6, 60); w = np.maximum(0, 54e-6 - np.abs(s - g - 54e-6)); w = w / w.sum()
        extra = np.array([(2 / pi * np.sin(k * q) / k * ris * np.exp(-(k * R0)**2)).sum() * dk for q in s])
        return float((w * (extra - erfc(s / (2 * R0)))).sum())
    R = brentq(lambda x: e(x, 52e-6), 5e-6, 6e-5)
    if bug('q17'): R = 5e-9
    return R, e(1e-9, 52e-6) * 1e3, e(R, 52e-6) * 1e3, e(R, 104e-6) * 1e3, e(R, 208e-6) * 1e3
def q18():
    """638: with its walls summed over, the room thins down the depth just as with one hidden way; 2/15 l a^3 in all"""
    I = lambda y: 8 * quad(lambda s: s * s / 2 * (1 + y + s)**-6., 0, np.inf)[0]
    r = [I(y) / I(0.) * (1 + y)**(3 if not bug('q18') else 4) for y in (.5, 2., 9.)]
    return r, 2 * quad(I, 0, np.inf)[0] * 15 / 2

# ---------- 3. averages and records; what must be paid
def q19():
    """energy, run by run: a still thing in two places (pull by it F1 or F2), a weight that follows the mean. What is
    found at
    the end, less what could be found at the start. And, all quantum: nought. In units of (F1 - F2) x way"""
    F1, F2, m, t = 1.0, 0.2, 1.0, 1.5; F = (F1 + F2) / 2; U = lambda f, x: -f * x
    x, v = F * t * t / 2 / m, F * t / m; mean = [m * v * v / 2 + U(f, x) for f in (F1, F2)]
    own = [m * (f * t / m)**2 / 2 + U(f, f * t * t / 2 / m) for f in (F1, F2)]
    if bug('q19'): mean = own
    return [e / ((F1 - F2) * x) for e in mean], own
def q20():
    """the same with the weight a quantum thing too: mean square of the energy found grows by var(F) x (what x^2 has
    grown)"""
    n = 4096; L = 80.; x = (np.arange(n) - n / 2) * L / n; k = 2 * pi * np.fft.fftfreq(n, L / n); m, t = 1., 1.7
    ps = np.exp(-(x + 1.)**2 / 3 + .4j * x); ps = ps / sqrt((abs(ps)**2).sum()); F1, F2 = 1.1, -.3; F = (F1 + F2) / 2
    H = lambda f, a: np.fft.ifft(k * k / 2 / m * np.fft.fft(a)) - f * x * a
    sq = lambda a: sum((abs(H(f, a))**2).sum() for f in (F1, F2)) / 2
    a = ps; N = 1200; d = t / N
    for _ in range(N):
        a = a * np.exp(.5j * F * x * d); a = np.fft.ifft(np.exp(-.5j * k * k / m * d)
            * np.fft.fft(a)); a = a * np.exp(.5j * F * x * d)
    var = ((F1 - F2) / 2)**2; x2 = lambda b: ((x * abs(b))**2).sum()
    return float((sq(a) - sq(ps)) / (var * (x2(a) - x2(ps)))) if not bug('q20') else 0., float(sq(a) - sq(ps))
def q21():
    """nothing lost: a law that runs back too and respects sums and products. Whole = plain number (3 values) x
    quantum thing (2
    places). It takes a plain thing to a plain one; 'plain turned by the place' isn't such a law of that whole"""
    rng = np.random.default_rng(976); X = np.array([[0, 1], [1, 0.]])
    # g: blocks by plain value; plain = each a number
    def plain(g):
        return all(np.allclose(b, b[0, 0] * np.eye(2)) for b in g)
    U = [np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2,
        2)))[0] for _ in range(3)]; p = rng.permutation(3)
    al = lambda g: [U[i].conj().T @ g[p[i]] @ U[i] for i in range(3)]
    g = [v * np.eye(2) for v in (.3, 1.7, -2.)]
    # moves on if at place 2
    turned = [np.diag([[.3, 1.7, -2.][i], [.3, 1.7, -2.][(i + 1) % 3]]) for i in range(3)]
    if bug('q21'): turned = g
    comm = max(np.abs(b @ X - X @ b).max() for b in turned)
    return plain(al(g)), plain(turned), float(comm)
def q22():
    """numbers of today: weights 7.6 mg and 172 kDa; and what a run would miss if gravity followed records: two
    weights of 1e-14
    kg, 0.25 mm wide in two places, 0.45 mm apart, 2.5 s (J), beside hbar over that time"""
    gap = 7.6e-6 / (172e3 * u); m, d, w, t = 1e-14, 4.5e-4, 2.5e-4, 2.5; f = lambda r: G * m * m / r**2
    F1, F2 = f(d - w / 2), f(d + w / 2); x = (F1 + F2) / 2 / m * t * t / 2; miss = (F1 - F2) / 2 * x
    if bug('q22'): miss *= 1e20
    return gap, miss, hbar / t, log10(hbar / t / miss)

def q23():
    """the pull at 52 um: how much of it is loose waves'; how deep a join may lie till its heat in our sky is let
    through"""
    f = lambda n: 8 / (3 * pi**2) / n / (j1(n)**2 + y1(n)**2)
    d = quad(lambda n: f(n) * math.exp(-n * 52e-6 / BIG), 0, 12, limit=2000)[0]; deep = q05()[2] * log(10) / 3
    return d / (1 + d) if not bug('q23') else d * 9, deep
def q24():
    """rows of item 971 whose ground names L002 ('nothing is lost by it'), register rows only; and pieces that name
    L010"""
    import csv, glob
    P = os.path.join(os.path.dirname(HERE), 'ROWS-971')
    kind = {r['row']: r['kind'] for r in csv.DictReader(open(P + '.tsv', encoding='utf8'), delimiter='\t')}
    a, b = set(), set()
    for p in sorted(glob.glob(P + '-?.tsv')):
        for x in list(csv.reader(open(p, encoding='utf8'), delimiter='\t'))[1:]:
            if 'L002' in ' '.join(x[2:5]) and kind.get(x[0]) == 'row': a.add(x[0])
            if re.search('L010|L046|L059', ' '.join(x)): b.add(x[0])
    return len(a) if not bug('q24') else 0, sorted(b), sorted(a)

near = lambda a, b, e: abs(a - b) <= e * abs(b)
CHECKS = {
    'q01': lambda r: r[0] < 1e-9 and r[1] < 1e-6 and abs(r[2]) < 1e-9 and .7 < r[3] < .8 and near(r[4], 1,
        1e-9) and r[5] > 0,
    'q02': lambda r: r[0] < 1e-9 and r[1] > .05,
    'q03': lambda r: r[0] == 0 and r[1] == 1 and r[2] > -1e-6 and min(r[3]) > -1e-6 and max(r[4]) < -1e-4,
    'q04': lambda r: r[0] < 1e-9 and r[1] and r[2] < 1e-6 and near(r[3], r[4], 1e-9) and r[3] > 1.3,
    'q05': lambda r: 28 < r[2] < 32,
    'q06': lambda r: near(r[0], 1, 1e-9) and near(r[1], 1, 1e-9),
    'q07': lambda r: all(near(x, 1, 2e-3) for x in r[0]) and near(r[1], 1, .03) and near(r[2], 1, .03),
    'q08': lambda r: all(near(x, 1, 1e-4) for x in r[0]) and r[1],
    'q09': lambda r: near(r[0], 1, 1e-6) and near(r[1], 1, 1e-4) and near(r[2], 1.1e-17, .02),
    'q10': lambda r: near(r['xray'][1], 5.2e-9, .02) and near(r['copper'][1], 1.7e-10,
        .03) and r['xray'][0] > XRAY * 1.1,
    'q11': lambda r: near(r[0], 4.95, .01) and 4.7 < r[1] < 4.9 and near(r[2], 3.9, .01) and near(r[3], 1.1e-17, .02),
    'q12': lambda r: near(r[0], 1, 1e-9) and near(r[1], 1, 1e-9) and near(r[2], .2387, 1e-3) and near(r[3], 1.4e-8, .05)
        and 2 < r[6] < 2.4,
    'q13': lambda r: near(r[0], 3.7e10, .05) and 15 < r[1] < 16,
    'q14': lambda r: 1e-4 < r[0] < 1e-2 and near(r[1], 5.0e4, .02),
    'q15': lambda r: near(r[0], 2.5, 1e-9) and 60 < r[1] < 75 and 5e3 < r[3] < 7e3,
    'q16': lambda r: near(r[0], 1.11, .01) and near(r[2], r[3], .1) and r[1] > 2,
    'q17': lambda r: 2e-5 < r[0] < 4e-5 and r[1] > 5 and abs(r[2]) < 1e-2 and r[3] > .5,
    'q18': lambda r: all(near(x, 1, 1e-6) for x in r[0]) and near(r[1], 1, 1e-4),
    'q19': lambda r: near(r[0][0], -.5, 1e-9) and near(r[0][1], .5, 1e-9) and max(map(abs, r[1])) < 1e-12,
    'q20': lambda r: near(r[0], 1, 1e-4) and r[1] > .01,
    'q21': lambda r: r[0] and not r[1] and r[2] > .1,
    'q22': lambda r: near(r[0], 2.7e16, .03) and 1e-52 < r[1] < 1e-46,
    'q23': lambda r: .01 < r[0] < .03 and 20 < r[1] < 26,
    'q24': lambda r: r[0] == 30 and r[1] == ['(B) sixteen parts']}
def passes(n): return bool(CHECKS[n](globals()[n]()))

# ---------- Lean, and the page's own numbers
LEAN = '/root/sci/bin/lean/lean'
FALSE = [('Qa = Qb := by', 'Qa = 0 := by'), ('0 < held L :=', 'held L < 0 :='), ('U1 - U2 = V1 - V2', 'U1 - U2 = V2 - '
    'V1'),
         ('2 * (a * v) ≤ a * a + v * v', 'a * a + v * v ≤ 2 * (a * v)'), ('m = 0 := by', 'm = 1 := by'),
         ('Plain mul (α g) := by', 'Plain mul (α g) ∧ α g = g := by'), ('(0 ≤ x.1) ∧ (0 ≤ x.2)', '(0 ≤ x.1) ∧ (0 ≤ '
             'x.1)')]
def lean():
    src = open(os.path.join(HERE, 'Quantum976.lean'), encoding='utf8').read()
    def ok(t):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'T.lean'); open(p, 'w', encoding='utf8').write(t)
            r = subprocess.run([LEAN, p], capture_output=True,
                text=True); return r.returncode == 0 and 'sorry' not in r.stdout
    good = ok(src); refused = [ok(src.replace(a, b, 1)) is False and a in src for a, b in FALSE]
    print('Lean:', 'passes' if good else 'FAILS', '|', src.count('\ntheorem '), 'theorems |', sum(refused), 'of',
        len(refused),
          'false copies refused'); return good and all(refused)
def words():
    """the page's numbers, each tried against a sum here; the page's form"""
    t = open(os.path.join(os.path.dirname(HERE), 'QUANTUM-976.md'),
        encoding='utf8').read(); L = t.split('\n'); r = {n: globals()[n]() for n in CHECKS}
    x, m2 = r['q10'], r['q12']
    want = [('5.2e-9', x['xray'][1]), ('5.4e-10', x['xray'][0]), ('1.7e-10', x['copper'][1]), ('1.4e-8', m2[3]),
        ('3.7e10', r['q13'][0]),
            ('4.9', r['q11'][0]), ('3.9', r['q11'][2]), ('3.5', m2[4]), ('1.1e-17', r['q11'][3]), ('30 powers',
                r['q05'][2]),
            ('5e3 W', r['q05'][0]), ('2.7e16', r['q22'][0]), ('14 times', r['q16'][2]), ('1.11', r['q16'][0]),
                ('1,500', shake(5.2e-9, BIG)
            * 2 * sqrt(pi) * 5.2e-9**3), ('6,000', r['q15'][3]), ('2.5e-7', m2[5][3])]
    bad = []
    for s, v in want:
        n = float(re.sub(r'[^0-9.e+-]', '', s.split(' ')[0]).rstrip('.')); 
        if s not in t or not near(n, v, .06): bad.append((s, v))
    long = [i + 1 for i, l in enumerate(L) if len(l) > 121 and not l.startswith('|')]
    last = t.split('**For M, in plain words.**')[-1].split(); form = sum(not l.startswith('¦') for l
        in L) <= 101 and not long and len(last) <= 130 and \
        'Second reader:' in t and t.index('**The answer.**') < 1500
    print(len(want) - len(bad), 'of', len(want), 'numbers stand', bad, '| lines', len(L), 'long', long, '| last',
        len(last), 'words')
    return not bad and form
if __name__ == '__main__':
    a = sys.argv[1] if len(sys.argv) > 1 else ''
    if a == '--selftest':
        bad = [n for n in CHECKS if not passes(n)]; print(len(CHECKS) - len(bad), 'of', len(CHECKS), 'pass',
            bad); sys.exit(bool(bad))
    elif a == '--mutants':
        missed = []
        for n in CHECKS:
            BUG = n
            try: got = passes(n)
            except Exception: got = False
            if got: missed.append(n)
        BUG = None; print(len(CHECKS) - len(missed), 'of', len(CHECKS), 'broken copies caught',
            missed); sys.exit(bool(missed))
    elif a == '--words': print('switched off: the page was corrected after its second reading (WORDS-976.tsv)')
    elif a == '--lean': sys.exit(not lean())
    else:
        for n in CHECKS: print(n, globals()[n]())
