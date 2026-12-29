#!/usr/bin/env python3
"""seen_945.py: our weight on theirs (item 945).  Own code; nothing borrowed.
--selftest  21 checks, each against a number of its own road, the record or print
--mutants   every check once with its broken part put in; each must fail
--lean      Seen945.lean, then broken copies of it, each of which must be refused
--words     the numbers the page prints, against this file's
--show      the table of the page
R: their gravity over ours, each by its own metre and clock.  s = sqrt(R).  w: their warmth read from here, ours 1.
f: how full by their own metre, ours 1.  W = R^2 f: what their atoms weigh on us, ours 1.  Unseen here: 5.36.
"""
import math, os, re, subprocess, sys, tempfile
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import solve_banded

BAD = {}
def b(key, good): return BAD.get(key, good)
def near(x, y, tol): return abs(x - y) <= tol * abs(y)

DARK, KINDS, XTRA = 5.36, 7.45, .107          # unseen over ordinary; a sky like ours in kinds; the most that is allowed
AGE, H0, T0, EFOLD = 13.8, 68.17, 2.7255, 17.5
WMAX = (XTRA / KINDS) ** .25
ETA = 6.1e-10

# ---- 1. one list, two units ------------------------------------------------------------------------------------------
def shared(R, w, f):
    """their sky read from here: number in our metre, weight of a piece, then ours over the same"""
    s = math.sqrt(R)
    n = f * s ** b('metre', 3); piece = s
    return dict(atoms=n * piece, heat=w ** 4, push=1.)      # heat by its warmth as read from here

def own(R, w, f):
    """the same, wholly in their own units: their gravity R, their densities, and ours as they measure it"""
    s = math.sqrt(R)
    rho_theirs = f; rho_ours = 1 / s ** 3 / s               # ours: thinned by their metre, each piece reads 1/s
    heat_theirs = (w / s) ** 4; heat_ours = 1 / s ** 4
    G = R if b('ownG', True) else math.sqrt(R)
    return dict(atoms_ours=G * rho_ours, atoms_theirs=G * rho_theirs, heat_ours=G * heat_ours,
        heat_theirs=G * heat_theirs)

def kern(kl, d, Y=40., n=40000):
    """the pull between two planes in one bent depth of reach 1, ours at 0 and theirs at d, for a wave 1/kl long"""
    y = np.linspace(0, Y, n + 1); h = y[1] - y[0]
    c = np.exp(-4 * (y[:-1] + h / 2)) / h; m = kl ** 2 * np.exp(-2 * y) * h; m[0] /= 2; m[-1] /= 2
    s = np.exp(2 * y); di = m.copy(); di[:-1] += c; di[1:] += c
    ab = np.zeros((3, n + 1)); ab[0, 1:] = ab[2, :-1] = -c * s[:-1] * s[1:]; ab[1] = di * s * s
    j = int(round(d / h)); B = np.zeros((n + 1, 2)); B[0, 0] = B[j, 1] = 1
    u = solve_banded((1, 1), ab, B)
    return u[0, 0], u[0, 1] * s[j], u[j, 1] * s[j] ** 2
def both(kl, d):
    a, x, c = kern(kl, d)
    if not b('tilt', True): c *= math.exp(-2 * d)
    return x * x / (a * c) if b('cross', True) else x / a

# ---- 2. ages, by integrating the growth in each one's own units ----------------------------------------------------
def age_own(R, om=.303, steps=20000):
    s = math.sqrt(R); h = H0 / 3.0857e19 / (s if b('clock', True) else 1)
    x = (np.arange(steps) + .5) / steps
    return float(np.sum(1 / (h * np.sqrt(om / x + (1 - om) * x * x))) / steps) / 3.15576e16

# ---- 3. the first minutes: own net of nuclei, eight steps ------------------------------------------------------------
ME, Q, TAU, K9, HB, MPL, Z3 = .51099895, 1.29333, 878.4, .0861733, 6.582e-22, 1.220890e22, 1.2020569
_x = np.linspace(0, 40, 3001)[1:]
def _pairs(T):
    m = ME / T; E = np.sqrt(_x ** 2 + m * m); g = 1 / (np.exp(E) + 1); dx = _x[1] - _x[0]
    return (2 / math.pi ** 2 * T ** 4 * np.sum(_x ** 2 * E * g) * dx,
            2 / math.pi ** 2 * T ** 4 * np.sum(_x ** 4 / (3 * E) * g) * dx)
_T = np.exp(np.linspace(math.log(3e-3), math.log(300), 520))
_p = np.array([_pairs(T) for T in _T])
_re = math.pi ** 2 / 15 * _T ** 4 + _p[:, 0]; _pe = math.pi ** 2 / 45 * _T ** 4 + _p[:, 1]
_N = ((_re + _pe) / _T / (4 / 3 * math.pi ** 2 / 15 * 11 / 4)) ** (1 / 3)          # neutrinos' warmth, 1 over the size
_rt = _re + 3 * 7 / 8 * math.pi ** 2 / 15 * _N ** 4
_lN, _lT, _lr = np.log(_N), np.log(_T), np.log(_rt)
def light(tn): return math.exp(np.interp(math.log(tn), _lN, _lT)) if tn > _N[0] else tn * 1.40102
def weight(tn):
    if tn < _N[0]: return _rt[0] * (tn / _N[0]) ** 4
    return math.exp(np.interp(math.log(tn), _lN, _lr)) if tn < _N[-1] else _rt[-1] * (tn / _N[-1]) ** 4
def _weak(T, Tn):
    e = np.linspace(ME, ME + 60 * max(T, Tn) + 5, 4001)[1:]; d = e[1] - e[0]; k = np.sqrt(e * e - ME * ME)
    F = lambda x: 1 / (np.exp(np.clip(x, -500, 500)) + 1)
    y = 2 * math.pi / 137.036 * e / k; C = y / (1 - np.exp(-y)); u = e > Q; g = e - Q
    a = C * e * k * g ** 2; c = e * k * (e + Q) ** 2
    np_ = np.sum(a * np.where(u, F(-e / T) * F(g / Tn), F(-e / T) * F(g / Tn))) + np.sum(c * F(e / T) * F(-(e + Q) / Tn))
    pn_ = np.sum(a * F(e / T) * F(-g / Tn)) + np.sum(c * F(-e / T) * F((e + Q) / Tn))
    return np_ * d, pn_ * d
_e = np.linspace(ME, Q, 20001)[1:-1]; _k = np.sqrt(_e * _e - ME * ME); _y = 2 * math.pi / 137.036 * _e / _k
_L0 = np.sum(_y / (1 - np.exp(-_y)) * _e * _k * (Q - _e) ** 2) * (_e[1] - _e[0])
_W = np.log(np.maximum(np.array([_weak(T, n) for T, n in zip(_T, _N)]) / _L0 / TAU, 1e-300))
def weak(T):
    if T < _T[0]: return 1 / TAU, 0.
    x = math.log(T); return math.exp(np.interp(x, _lT, _W[:, 0])), math.exp(np.interp(x, _lT, _W[:, 1]))
def rates(t):                                                    # the usual fits of print, recalled
    a = t ** (1 / 3); c = a * a; d = t * a; g = t * c; h = math.sqrt(t); E = lambda x: math.exp(max(-700, min(700, x)))
    td = 1.063e11 / c * E(-4.559 / a - (t / .0754) ** 2) * (1 + .092 * a - .375 * c - .242 * t + 33.82 * d + 55.42 * g) \
        + 8.047e8 / c * E(-.4857 / t)
    hd = 5.021e10 / c * E(-7.144 / a - (t / .27) ** 2) * (1 + .058 * a + .603 * c + .245 * t + 6.97 * d + 7.19 * g) \
        + 5.212e8 / h * E(-1.762 / t)
    return ((4.742e4 * (1 - .8504 * h + .4895 * t - .09623 * t * h + 8.471e-3 * t * t - 2.8e-4 * t * t * h),
             4.71e9 * t ** 1.5 * E(-25.82 / t)),
            (2.65e3 / c * E(-3.72 / a) * (1 + .112 * a + 1.99 * c + 1.56 * t + .162 * d + .324 * g),
             1.63e10 * t ** 1.5 * E(-63.75 / t)),
            (3.95e8 / c * E(-4.259 / a) * (1 + .098 * a + .765 * c + .525 * t + 9.61e-3 * d + .0167 * g),
                1.73 * E(-37.935 / t)),
            (4.17e8 / c * E(-4.258 / a) * (1 + .098 * a + .518 * c + .355 * t - .010 * d - .018 * g),
                1.73 * E(-46.798 / t)),
            (max(7.21e8 * (1 - .86 * h + .429 * t) if t < 1 else 4.2e8, 1e8), E(-8.864 / t)),
            (td, 5.54 * E(-204.117 / t)), (hd, 5.55 * E(-212.98 / t)))
_memo = {}
def start(R=1., w=0., eta=ETA, ours=True, begin=12.):
    """their first minutes by their own measure: helium by weight, and heavy hydrogen over plain"""
    key = (R, w, eta, ours, tuple(sorted((k, v) for k, v in BAD.items() if k in ('weigh', 'strength', 'pace'))))
    if key in _memo: return _memo[key]
    # our neutrinos' warmth over theirs, by their thermometer
    s = math.sqrt(R); up = s / w if ours else 0.
    G = R if b('strength', True) else 1.
    def pace(tn):
        r = weight(tn)
        if ours and b('weigh', True): r += weight(tn * up) / R ** 2          # ours in their joules and cubic metres
        return b('pace', 1) * math.sqrt(8 * math.pi * G / 3 * r) / MPL / HB
    nb = eta * 2 * Z3 / math.pi ** 2 * 11 / 4 * 1.66054e-24 / 1.973270e-11 ** 3
    def go(x, Y):
        tn = begin * math.exp(-x); T = light(tn); rb = nb * tn ** 3; u, v = weak(T); r = rates(T / K9)
        n, p, d, t, h, he = Y
        a = r[0][0] * (rb * n * p - r[0][1] * d); c = r[1][0] * (rb * d * p - r[1][1] * h)
        e = rb * r[2][0] * (d * d / 2 - r[2][1] * h * n); g = rb * r[3][0] * (d * d / 2 - r[3][1] * t * p)
        i = rb * r[4][0] * (h * n - r[4][1] * t * p); j = rb * r[5][0] * (t * d - r[5][1] * he * n)
        k = rb * r[6][0] * (h * d - r[6][1] * he * p); q = u * n - v * p
        return np.array([-q - a + e - i + j, q - a - c + g + i + k, a - c - 2 * e - 2 * g - j - k, g + i - j,
                         c + e - i - k, j + k]) / pace(tn)
    u, v = weak(begin); n0 = v / (u + v)
    Y = solve_ivp(go, (0, math.log(begin / 7e-3)), [n0, 1 - n0] + [1e-20] * 4, method='BDF', rtol=1e-5,
        atol=1e-13).y[:, -1]
    _memo[key] = 4 * Y[5], Y[2] / Y[1]
    return _memo[key]
def eta_of(R, w, f): return ETA * f * (math.sqrt(R) / w) ** b('photons', 3)
def helium(R, w, f): return start(R, w, eta_of(R, w, f))[0]
def haste(R, w): return math.sqrt(R * (1 + w ** 4)) / w ** 2      # their growth over ours, at one warmth of their own
def print_helium(x):                                              # hep-ph/0008105, eq. 22, for gravity as ours
    q = 1 + x ** -4
    return 2 * math.exp(-200 / 886.7 / q ** .5) / (1 + math.exp(1.29 / (.8 * q ** (1 / 6))))

# ---- 4. what our data leave, and what they'd find --------------------------------------------------------------------
CASES = (.03, .12, .5, 1., 2., 7.)
FULLEST = .25                                                    # the most their atoms may weigh on us (853: 0.1 to 0.4)
def case(R):
    w = min(WMAX, math.sqrt(R)); f = min(1., FULLEST / R ** 2); return w, f, R * R * f
def unseen(R, f): return (1 + DARK) / (R ** b('sees', 2) * f)     # all of ours over their own atoms
def kinds(w): return KINDS / w ** b('kind', 4)                    # ours, in their own kinds of neutrino
def thermo(R, w): return T0 * w / math.sqrt(R)
def cool_rate(R, f): return f * math.sqrt(R) if b('rate', True) else f
def cooled(R, f): return .55 * min(1, math.sqrt(cool_rate(R, f)))                  # share of the gas that gets down
def cold_enough(R, f, v=200., spin=.025):                         # how slow their grains must be before their gas clumps
    m = R * R * f / (1 + DARK) * cooled(R, f)
    return v * m / (2 * math.sqrt(2) * math.e * spin) * b('clump', 1)
def life(R, Y, sun=10.):                                          # a star in our Sun's place, own billion years
    L = lambda y: 10 ** (1.31 - 2.16 * y - .86 * y * y)           # astro-ph/0507153, eq. 10, at one Sun
    return sun * L(Y) / L(.24) / R ** b('burn', 1)
def dead(R): return 1.4 / R ** b('dead', 1)                       # heaviest dead star, as it weighs here

# ---- 5. ripples ------------------------------------------------------------------------------------------------------
def step_in(ad=1 / 1101., own0=0., W=.0144):
    """their ripple over ours today, let go at ad with a ripple own0 of its own; matter only, both in one pull"""
    part = W / (1 + DARK + W)
    def go(x, y):
        pull = 1.5 * ((1 - part) * y[0] + part * y[2]) if b('pull', True) else 1.5 * y[2]
        return [y[1], pull - .5 * y[1], y[3], pull - .5 * y[3]]
    r = solve_ivp(go, (0, math.log(1 / ad)), [1., 1., own0, 0.], rtol=1e-9, atol=1e-12).y[:, -1]
    return r[2] / r[0], r[0] - r[2]

# ---- 6. one amount, two readings; the trip ----------------------------------------------------------------------------
G_, HBAR, C_, KB = 6.6743e-11, 1.054572e-34, 2.99792458e8, 1.380649e-23
def planck(G): return math.sqrt(HBAR * C_ ** 5 / G)
def reading(R): return R ** (-.5 * b('read', 1))
def in_planck(E, R): return E * reading(R) / planck(G_ * R)
def earth(R): return 9.81 / math.sqrt(R) if b('fall', True) else 9.81 * R
def spread(E, T): return E / (KB * T)

# ---- 7. what comes back to us
# ------------------------------------------------------------------------------------------
def heard(R, f): return R * R * f * R * R ** (-2.5 if b('reach', True) else 0)     # their pairs heard over ours
def soft(R, m1=11., m2=7.6, L14=300.):                            # GW170608, if its two were dead stars of theirs
    L = lambda m: L14 * (1.4 / (m * R)) ** b('soft', 6)
    return 16 / 13 * ((m1 + 12 * m2) * m1 ** 4 * L(m1) + (m2 + 12 * m1) * m2 ** 4 * L(m2)) / (m1 + m2) ** 5
def softest(limit=565., **k):
    lo, hi = .02, 1.
    for _ in range(60):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if soft(mid, **k) > limit else (lo, mid)
    return lo
def in_our_sun(W, v=2e4, age=1.45e17):                            # their gas drawn in, as part of the Sun; at best
    return 4 * math.pi * 1.327e20 ** 2 * 1.67e-21 * W * b('drawn', 1) / v ** 3 * age / 1.989e30
def ball(kg, f, part=1.): return (3 * kg / part / (4 * math.pi * 1.67e-21 * f)) ** (1 / 3)

# ---- 8. the mirror
# -----------------------------------------------------------------------------------------------------
def heavy_sees(x=DARK): return 1 / x if b('turn', True) else x
def lamps(stars=.07): return stars / (1 + DARK)                   # our stars as part of all matter

CHECKS = {
 'g01 one list, two units: product 1 for atoms and heat, any R, w, f': lambda: all(
     near(shared(R, w, f)['atoms'] * o['atoms_ours'] / o['atoms_theirs'], 1, 1e-9) and
     near(shared(R, w, f)['heat'] * o['heat_ours'] / o['heat_theirs'], 1, 1e-9)
     for R in (.03, .5, 2, 7) for w in (.1, .346) for f in (.05, 3) for o in [own(R, w, f)]),
 'g02 a full, as warm sky weighs R^2 here (record)': lambda: all(
     near(shared(R, math.sqrt(R), 1)['atoms'], R * R, 1e-9) for R in (.12, .5, 2)),
 'g03 both weights read the same growth: own gravity x all, over ours, is 1/R (clocks)': lambda: all(
     near((o['heat_ours'] + o['heat_theirs']) * R, 1 + w ** 4, 1e-9) for R in (.03, .5, 7) for w in (.1, .3)
     for o in [own(R, w, 1)]),
 'g04 one bent depth: far off product 1; at one reach nearly nought at 1.06': lambda: 1 - both(.003, 1.06) < 1e-4
     and near(1 - both(.01, 1.06), 8.54e-4, .02) and near(both(1, 1.06), .036, .05) and near(both(1, .3466), .746, .02),
 'g05 never over 1': lambda: all(both(k, d) <= 1 + 1e-9 for k in (.01, .3, 3) for d in (.35, 1.06, 2)),
 'g06 own ages 13.8 sqrt R': lambda: near(age_own(1), AGE, .02) and near(age_own(.12) / age_own(1), .3464, 1e-3),
 'g07 our own helium .245, heavy hydrogen 2.5e-5 (found)': lambda: near(start(ours=False)[0], .245, .01)
     and near(start(ours=False)[1], 2.53e-5, .08),
 'g08 helium under us against print, eq. 22': lambda: near(helium(1, .346, .25), print_helium(.346), .04)
     and near(start(1, .6, ETA)[0], print_helium(.6), .06),
 'g09 half our gravity: alone .19 (record, 691), under us .55': lambda: near(start(.5, ours=False)[0], .19, .1)
     and near(helium(.5, WMAX, 1), .55, .02),
 'g10 a start like ours at R .0143, 2.9 as warm by its own': lambda: near(haste(.01416, WMAX), 1, .005)
     and near(start(.01416, WMAX, ETA)[0], start(ours=False)[0], .02),
 'g11 their view: 25, 442; 520 kinds': lambda: near(unseen(1, .25), 25.4, .01) and near(unseen(.12, 1), 442, .01)
     and near(kinds(WMAX), 519, .01) and near(kinds(WMAX) * WMAX ** 4, KINDS, 1e-9),
 'g12 cooling at a quarter; clumping': lambda: near(cool_rate(.12, 1), .346, .01)
     and near(cold_enough(1, .25), 11.2, .05) and near(cold_enough(.12, 1), .77, .05),
 'g13 stars: 1.4/R (record); life 1/R by their clock': lambda: near(dead(.12), 11.7, .01)
     and near(life(.12, .24), 83, .01) and near(life(1, .8) / life(1, .24), .017, .2),
 'g14 ripples: in step to 3 in 1,000, whatever their own; what parts them grows by no weight': lambda: near(
     1 - step_in()[0], .0027, .03) and abs(step_in(own0=5.)[0] - step_in()[0]) < .01
     and near(step_in(W=2.)[1], step_in()[1], 1e-5),
 'g15 one amount in own Planck energies': lambda: all(near(in_planck(1.5e19, R), in_planck(1.5e19, 1), 1e-9)
     for R in (.03, .5, 7)) and near(reading(.5), 1.414, .001),
 'g16 our Earth there: 13.9 at a half (record)': lambda: near(earth(.5), 13.9, .003) and near(earth(.12), 28.3, .003),
 'g17 warmth: E spreads 2.9 times as far there, by either clock': lambda: near(
     spread(reading(.12), thermo(.12, WMAX)) / spread(1, T0), 1 / WMAX, 1e-6),
 'g18 pairs heard: f sqrt R': lambda: near(heard(.12, 1), .346, .01),
 'g19 GW170608 can be theirs from R .14 to .15 up; little gas in our Sun': lambda: near(softest(), .139,
     .01) and near(softest(L14=550.), .154, .01)
     and near(in_our_sun(.0144), 5e-8, .1),
 'g20 the heavy one sees us at .187': lambda: near(heavy_sees(), .1866, .001) and near(lamps(), .011, .02),
}
MUTANTS = {                                                       # the broken part, and the check that must catch it
 'metre': (2, 'g01'), 'ownG': (False, 'g03'), 'tilt': (False, 'g05'), 'pace': (1.3, 'g07'), 'cross': (False, 'g04'),
     'clock': (False, 'g06'), 'weigh': (False, 'g08'),
 'strength': (False, 'g09'), 'photons': (0, 'g11x'), 'sees': (1, 'g11'), 'kind': (3, 'g11'), 'rate': (False, 'g12'),
 'clump': (2, 'g12'), 'burn': (2, 'g13'), 'dead': (1.5, 'g13'), 'pull': (False, 'g14'), 'read': (2, 'g15'),
 'fall': (False, 'g16'), 'reach': (False, 'g18'), 'soft': (5, 'g19'), 'drawn': (3, 'g19'), 'turn': (False, 'g20'),
}
MORE = {'g11x baryons a grain of light: 6 times ours at R 1': lambda: near(eta_of(1, WMAX, .25) / ETA, 6.0, .02)}
EXTRA_MUT = {'g02': ('metre', 2), 'g10': ('weigh', False),
             'g17': ('read', 2)}
CHECKS.update(MORE)

def selftest():
    bad = 0
    for k, c in CHECKS.items():
        ok = bool(c()); bad += not ok; print('ok  ' if ok else 'FAIL', k)
    print(len(CHECKS), 'checks,', bad, 'failed'); return bad

def mutants():
    missed = 0; caught = set()
    jobs = [(k, v, g) for k, (v, g) in MUTANTS.items()] + [(k, v, g) for g, (k, v) in EXTRA_MUT.items()]
    for k, v, g in jobs:
        BAD.clear(); BAD[k] = v
        name = next(n for n in CHECKS if n.split()[0] == g)
        try: ok = bool(CHECKS[name]())
        except Exception: ok = False
        BAD.clear(); missed += ok; caught |= {g} if not ok else set()
        print('caught' if not ok else 'MISSED', k, '->', v, 'by', g)
    left = [n.split()[0] for n in CHECKS if n.split()[0] not in caught]
    print(len(jobs), 'broken copies,', missed, 'missed; checks that caught none:',
        left or 'none'); return missed + len(left)

LEAN = '/root/sci/bin/lean/lean'
BROKEN = [('reads w i j * reads w j i = 1 := by', 'reads w i j * reads w j i = 2 := by'),
          ('reads w i j * reads w j k = reads w i k', 'reads w i j * reads w j k = reads w k i'),
          ('69 * theirs < ours', '70 * theirs < ours'),
          ('(a*d - b*c) * (a*d - b*c) := by grind', '(a*d + b*c) * (a*d - b*c) := by grind'),
          ('(a*b + c*d) * (a*b + c*d) ≤ (a*a + c*c) * (b*b + d*d)', '(a*b + c*d) * (a*b + c*d) < (a*a + c*c) * (b*b + '
              'd*d)'),
          ('Gₙ * (Eₙ * Eₙ) = G * (E * E)', 'Gₙ * Eₙ = G * E'),
          ('Lₙ * l = L * lₙ', 'Lₙ * lₙ = L * l'),
          ('Eₙ / m = (1 / s) * (E / m)', 'Eₙ / m = s * (E / m)'),
          ('(Eₙ / Tₙ) * w = E / T', '(Eₙ / Tₙ) = E / T'),
          ('(ours - E) + (theirs + E) = ours + theirs', '(ours - E) + (theirs - E) = ours + theirs'),
          ('.x - (run k p b n).x = a.x - b.x := by', '.x - (run k p b n).x = 0 := by'),
          ('(h : a.v = b.v) :', '(h : a.x = b.x) :')]
def lean():
    here = os.path.dirname(os.path.abspath(__file__)); src = open(os.path.join(here, 'Seen945.lean')).read()
    def run(t):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'T.lean'); open(p, 'w').write(t)
            r = subprocess.run([LEAN, p], capture_output=True, text=True, timeout=50); return r.returncode, r.stdout
    rc, out = run(src); print('Seen945.lean', 'passes' if rc == 0 else 'FAILS',
        out[:300]); bad = rc != 0 or 'sorry' in src
    for old, new in BROKEN:
        assert src.count(old) == 1, old
        rc, _ = run(src.replace(old, new)); bad += rc == 0; print('refused' if rc else 'PASSED', new)
    print(len(BROKEN), 'broken copies'); return bad

def rows():
    out = []
    for R in CASES:
        w, f, W = case(R); s = math.sqrt(R); Y = helium(R, w, f)
        out.append(dict(R=R, w=w, f=f, W=W, age=AGE * s, H=H0 / s, efold=EFOLD * s, T=thermo(R, w), haste=haste(R, w),
            Y=Y,
                        cold=start(R, .1, eta_of(R, .1, f))[0], unseen=unseen(R, f), kinds=kinds(w), rate=cool_rate(R,
                            f),
                        slow=cold_enough(R, f), life=life(R, Y), dead=dead(R), earth=earth(R), read=reading(R),
                        lam=1 / R ** 2, share=.0477 * W, heard=heard(R, f), eta=eta_of(R, w, f) / ETA))
    return out
def show():
    r = rows()
    for k in r[0]: print('%-7s' % k, '  '.join('%9.3g' % x[k] for x in r))
    print('helium .1 as warm, R 1', helium(1, .1, .25), 'R .5 alone', start(.5, ours=False), 'ours', start(ours=False))
    print('softest', softest(), softest(L14=550.), 'soft at .12', soft(.12), 'sun', in_our_sun(.0144), in_our_sun(.25))
    print('ball 70 kg km', ball(70, 1) / 1e3, 'its C and O', ball(59, 1, .01) / 1e3, 'planck', in_planck(1.5e19, 1),
        in_planck(6.1e17, 1))
    print('spread', spread(1.5e19, T0), spread(6.1e17, T0), 'W for 1 km/s at R .12', 'f', [ (f, cold_enough(.12,
        f)) for f in (1,2,5,17)])
    print('kern', [(k, d, both(k, d)) for d in (.3466, 1.06) for k in (1, .1, .01)])
    print('haste of ours by them', math.sqrt(1 + WMAX ** 4) - 1, 'WMAX', WMAX, 'ours over all others', KINDS / XTRA)

def words():
    here = os.path.dirname(os.path.abspath(__file__)); page = open(os.path.join(here, '..', 'SEEN-945.md')).read()
    flat = re.sub(r'\s+(?:> )?', ' ', page); r = {x['R']: x for x in rows()}; bad = 0
    want = WORDS(r)
    for text, val, shown, tol in want:
        ok = text in flat and near(shown, val, tol); bad += not ok
        print('ok  ' if ok else 'FAIL', text, '| here', '%.4g' % val, '' if text in flat else '| NOT ON THE PAGE')
    print(len(want), 'numbers,', bad, 'wrong'); return bad
def WORDS(r):
    c = lambda k: [r[R][k] for R in CASES]; q = 2.7255; out = []
    def add(text, *pairs):
        for val, shown, tol in pairs: out.append((text, val, shown, tol))
    def row(text, key, shown, tol=.03): add(text, *[(v, x, tol) for v, x in zip(c(key), shown)])
    add('at most a seventieth of the weight of our heat', (KINDS / XTRA, 70, .01))
    add('0.4 to 0.7 of helium (ours 0.25)', (min(c('Y')), .4, .1), (max(c('Y')), .7, .05), (start(ours=False)[0], .25,
        .03))
    add('25 to 7,000 times their own atoms', (min(c('unseen')), 25, .02), (max(c('unseen')), 7000, .02))
    add('0.75 for a plane 0.35 ℓ down, 0.04 at 1.06', (both(1, .3466), .75, .01), (both(1, 1.06), .04, .125))
    add('over ten ℓ 0.996 and 0.92', (both(.1, .3466), .996, .001), (both(.1, 1.06), .92, .002))
    add('across a galaxy 1e-50 is lacking', (math.log10((1 - both(.01, 1.06)) / 1e-4 * (1.0607e-5 / 3e20) ** 2), -50,
        .01))
    row('| 2.7 | 2.7 | 1.3 | 0.94 | 0.67 | 0.36 |', 'T', (2.7, 2.7, 1.3, .94, .67, .36))
    row('| 1; 0.0009 | 1; 0.014 | 1; 0.25 | 0.25; 0.25 | 0.06; 0.25 | 0.005; 0.25 |', 'W', (.0009, .014, .25, .25,
        .25, .25))
    row('| 1; 0.0009 | 1; 0.014 | 1; 0.25 | 0.25; 0.25 | 0.06; 0.25 | 0.005; 0.25 |', 'f', (1, 1, 1, .25, .06, .005),
        .05)
    row('| 2.4; 394 | 4.8; 197 | 9.8; 96 | 13.8; 68 | 19.5; 48 | 36.5; 26 |', 'age', (2.4, 4.8, 9.8, 13.8, 19.5,
        36.5), .01)
    row('| 2.4; 394 | 4.8; 197 | 9.8; 96 | 13.8; 68 | 19.5; 48 | 36.5; 26 |', 'H', (394, 197, 96, 68, 48, 26), .01)
    row('| 5.8 times | 2.9 | 5.9 | 8.4 | 12 | 22 |', 'haste', (5.8, 2.9, 5.9, 8.4, 12, 22), .011)
    row('| 7,100 | 442 | 25 | 25 | 25 | 25 |', 'unseen', (7100, 442, 25, 25, 25, 25), .02)
    row('| 8,300 | 519 | 519 | 519 | 519 | 519 |', 'kinds', (8300, 519, 519, 519, 519, 519), .01)
    h = '| 0.53; 0.68 | **0.43;** 0.75 | **0.55;** 0.80 | **0.59;** 0.82 | 0.64; 0.84 | 0.68; 0.87 |'
    row(h, 'Y', (.53, .43, .55, .59, .64, .68), .01); row(h, 'cold', (.68, .75, .80, .82, .84, .87), .01)
    row('| 0.03; none | 0.8; few | 19; yes | 11; yes | 7; some | 3; few |', 'slow', (.03, .8, 19, 11, 7, 3), .16)
    row('| 50 | 25 | 2.6 | 1.0 | 0.35 | 0.07 |', 'life', (50, 25, 2.6, 1., .35, .07), .06)
    add('in step to 3 in 1,000', (1 - step_in()[0], .003, .13))
    low = lambda R, v: min(f for f in np.linspace(.002, 40, 20000) if cold_enough(R, f) >= v) * R * R
    add('*From W of 0.015 to 0.04 on', (low(.12, .8), .015, .05), (low(1, .8), .04, .1))
    add('else 0.09 to 0.2.*', (low(.12, 8), .09, .03), (low(1, 8), .2, .05))
    add('up to six times our fullness', (low(.12, 8) / .0144, 6, .05))
    add('hydrogen at 8,000 K has 8 km/s, at 100 K 0.8', (math.sqrt(KB * 8000 / (1.22 * 1.6735e-27)) / 1e3, 8, .1),
        (math.sqrt(KB * 100 / (1.22 * 1.6735e-27)) / 1e3, .8, .04))
    add('has 0.61 for 0.59', (print_helium(.346), .61, .01), (helium(1, .346, .25), .59, .01))
    add('(mine 0.185); under us it is 55', (start(.5, ours=False)[0], .185, .005), (r[.5]['Y'], .55, .01))
    add('ours is 0.19 of theirs', (heavy_sees(), .19, .02))
    add('1 in 100 of all matter', (lamps(), .01, .11))
    add('spreads 2.9 times as far', (1 / WMAX, 2.9, .01))
    add('for our README 7.7e9; 3.1e8', (in_planck(1.5e19, .12), 7.7e9, .01), (in_planck(6.1e17, 7), 3.1e8, .01))
    row('5.8, 2.9, 1.41, 1, 0.71, 0.38 E', 'read', (5.8, 2.9, 1.41, 1, .71, .38), .01)
    row('57, 28, 13.9, 9.8, 6.9, 3.7 m/s²', 'earth', (57, 28, 13.9, 9.8, 6.9, 3.7), .02)
    row('a person 10; 5; 2.5; 1.8; 1.2; 0.7 m', 'read', [x / 1.75 for x in (10, 5, 2.5, 1.8, 1.2, .7)], .06)
    add('gas 200 times thinner', (1 / r[7]['f'], 200, .03))
    add('70 kg fill a ball 22,000 km in radius', (ball(70, 1) / 1e3, 22000, .03))
    add('2.8 for d(n), 12 at 0.12', (dead(.5), 2.8, .001), (dead(.12), 12, .03))
    add('0.7 for d(n), 0.35 at 0.12', (heard(.5, 1), .7, .02), (heard(.12, 1), .35, .02))
    add('under R of 0.14 to 0.15', (softest(), .14, .01), (softest(L14=550.), .15, .03))
    add('0.3 to 5 in 100 of the unseen matter', (100 * .015 / DARK, .3, .08), (100 * .25 / DARK, 5, .08))
    add('some 20 times their own matter or more', ((1 + DARK) / .3, 20, .07))
    add('over 500 when counted in its own', (kinds(WMAX), 500, .05))
    return out

if __name__ == '__main__':
    a = sys.argv[1:] or ['--selftest']; rc = 0
    if '--selftest' in a: rc += selftest()
    if '--mutants' in a: rc += mutants()
    if '--lean' in a: rc += lean()
    if '--words' in a: rc += words()
    if '--show' in a: show()
    sys.exit(1 if rc else 0)
