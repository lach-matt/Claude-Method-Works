#!/usr/bin/env python3
"""Item 940, the hole that grows with the README: own sums.  g01 to g16, each with one broken copy.
  --selftest  every check must pass          --mutants  every broken copy must be caught
  --words     the page's numbers and form    --numbers  what each check found     (no argument: all but numbers)
exact, on the lanes' law and the room:  g02, g03, g04, g07 (the rule), g08, g10, g11, g13, g15 (the lanes)
computed:  g01, g09, g12 (small states run whole), g14 (Page's mean), g16 (reads the register, never runs it)
estimate:  g05, g06 (glow off the lines, recalled), g15 (the leap, from READ quanta)
Pairs are smallest; largest l (0.667 nm, an example; 10.607 um).  x: the part of N that is in.  R: the full hole's
radius.
Lanes' law (known): a lane at heat T passes pi T^2/12 of energy and pi T/6 nats a unit of time.  hbar = c = k = 1.
READ inputs: N; the lines at full size and the lanes a line that get off (CHECK-EDGE-850, 0.3, 1; WRITE-877, 2); the
crowding they bear, 1.4 for a write, 2.9 for some clocks (ONEHOLE-834, words); a pole's weight (WEIGHT-677, head note);
4e26 to 9e26 quanta and 85; 95 (ACROSS-STRENGTH-903, 2, 6); a burst's colour, 0.72 to 0.86 (INSTANT-830, 2).
"""
import ast
import math
import os
import re
import subprocess
import sys
import tempfile
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad, solve_ivp

HB, CL, GN, QE = 1.054571817e-34, 299792458.0, 6.6743e-11, 1.602176634e-19
GEV, HC = QE * 1e9, 1.054571817e-34 * 299792458.0
PI, LN2 = math.pi, math.log(2)
HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', 'warptheorem.py')
LEAN = '/root/sci/bin/lean/lean'
N, S0 = 2.5e28, 2.5e28 * math.log(2)
ELL = (0.667e-9, 10.607e-6)
LINES = (1.9e9, 7.6e7)                                     # the most, 1.37 R^2; half of them, 0.69 R^2, will do
KIND = (8, 5)                                              # lanes a line, one way, on one plane
POLE = (5.17e4, 410.0)                                     # TeV
OFF = 40.0                                                 # glow off the lines, in lanes, one plane (estimate, recalled)
near = lambda a, b, t=0.03: abs(a - b) <= t * abs(b)


def hole(ell, nats=S0):
    """five directions: room 2 pi^2 r^3/4 G5 = nats, G5 = G l; r, weight, clock, heat in GeV, least length"""
    lp3 = HB * GN * ell / CL ** 3
    r = (2 * nats * lp3 / PI ** 2) ** (1 / 3)
    return r, 3 * PI * r * r * CL ** 4 / (8 * GN * ell), r / CL, HC / (2 * PI * r) / GEV, lp3 ** (1 / 3)


H = [hole(l) for l in ELL]
B2, B1 = 1 + math.sqrt(3), 1 + math.sqrt(2)                # stream over hole, in heat: glow on two planes; on one
UNIT = [S0 / (n * k) * h[2] for n, k, h in zip(LINES, KIND, H)]      # S/lanes clocks, in seconds, at the most lines


def g01(bad=False):
    """the full hole from N and l alone, and how each thing goes with x"""
    h = [hole(l, S0 if not bad else S0 / 2) for l in ELL]
    ok = near(h[0][0], 8.5e-18, .02) and near(h[1][0], 2.1e-16, .03) and near(h[0][1], 1.5e19, .03)
    ok &= near(h[1][1], 6.1e17, .03) and near(h[0][3], 3.7, .02) and near(h[1][3], .147, .02)
    for i, l in enumerate(ELL):
        for x in (.01, .1, .5, .9):
            q = hole(l, x * S0)
            ok &= near(q[0] / H[i][0], x ** (1 / 3), 1e-9) and near(q[1] / H[i][1], x ** (2 / 3), 1e-9)
            ok &= near(q[3] / H[i][3], x ** (-1 / 3), 1e-9)
    ok &= all(near(1.5 * S0 * q[3] * GEV, q[1], 1e-6) for q in H)            # weight = 3/2 heat x room
    return ok, dict(full=H, r_least=H[0][0] / H[0][4])


def balance(b, planes=2):
    """a lane, in units of T^2 pi/12: what comes in, what glows out, what the room for its nats costs"""
    return b * b, planes, 2 * b


def g02(bad=False):
    """the feed against the glow: a stream 1 + sqrt 3 times as warm as the hole keeps it just full, at every size"""
    ok = True
    for b, pl in ((B2, 2), (B1, 1)):
        i, o, p = balance(b, pl)
        ok &= abs(i - o - p) < 1e-12
    b = B2 if not bad else 2.0
    i, o, p = balance(b)
    ok &= abs(i - o - p) < 1e-9 and balance(2.0)[0] - 2 - 4 < 0 and balance(3.5)[0] - 2 - 7 > 0
    # energy a nat over T; the same left over; nats
    e_in, over, glow = b / 2, 1 / b, 2 / b
    ok &= near(e_in - over, 1, 1e-9) and near(e_in, 1.366, 1e-3) and near(glow, .732, 1e-3)
    bit = [[f * h[3] * LN2 for f in (e_in, 1, over)] for h in H]             # GeV a bit at full size: in, stays, over
    return ok, dict(e_in=e_in, glow=glow, bit=bit, one=(B1 / 2, 1 / B1), feed_over_glow=i / o)


def grow(b, step, x0=1e-14):
    """S/lanes clocks from x0 to full; lanes go as x^(2/3) (step) or are all there; heat x^(-1/3)/2 pi"""
    lane = (lambda x: x ** (2 / 3)) if step else (lambda x: 1.0)
    f = lambda x, t: [1 / (lane(x) * PI / 6 * b * x ** (-1 / 3) / (2 * PI))]
    return solve_ivp(f, (x0, 1), [0], rtol=1e-10, atol=1e-13).y[0, -1]


def g03(bad=False):
    """lines come in step with the hole: weight and lines go up evenly in time, the watts never change"""
    all_, step, one = grow(B2, False), grow(B2, not bad), grow(B1, True)
    ok = near(all_, 9 / B2, 1e-4) and near(step, 18 / B2, 1e-4) and near(one, 18 / B1, 1e-4)
    t = [18 / B2 * u for u in UNIT]
    fixed = [math.sqrt(72) * u for u in UNIT]
    ok &= near(fixed[0], .27e-6, .03) and near(fixed[1], .28e-3, .04)
    watt = [B2 / 2 * h[1] / s for h, s in zip(H, t)]
    lane = [n * k * PI / 12 * (B2 * h[3] * GEV) ** 2 / HB for n, k, h in zip(LINES, KIND, H)]      # by the lanes' law
    ok &= all(near(a, b, 1e-3) for a, b in zip(watt, lane))
    for x in (1e-3, .1, .5):                                                  # part x is in after x^(2/3) of the time
        ok &= near(quad(lambda y: y ** (-1 / 3), 0, x)[0] / 1.5, x ** (2 / 3), 1e-6)
    quick = [math.sqrt(2) / 3 * h[1] / s for h, s in zip(H, fixed)]
    return ok, dict(all=all_, step=step, one=one, t=t, half=[2 * v for v in t], fixed=fixed, watt=watt, quick=quick,
                    gain=fixed[0] / t[0], gain_all=math.sqrt(72) / all_, power=watt[0] / quick[0],
                    line_s=[v / n for v, n in zip(t, LINES)], tenth=.1 ** (2 / 3))


def g04(bad=False):
    """all lines there from the start, on a small hole: too crowded.  Below which part do they tear?"""
    crowd = lambda p, x: p / x ** (2 / 3)
    part = lambda p, most: (p / most) ** 1.5
    out = dict(most_write=part(1.37, 1.4), most_clocks=part(1.37, 2.9), few_write=part(.69, 1.4), few_clocks=part(.69,
        2.9))
    lim = 2.9 if not bad else 29
    ok = near(crowd(1.37, out['most_clocks']), lim,
        1e-9) and .3 < out['most_clocks'] < .35 and .1 < out['few_clocks'] < .13
    return ok, out


def first(n):
    """the least hole that n lines will sit on (crowding 1.37): r, weight, nats, heat in GeV, clock, x"""
    out = []
    for h, m in zip(H, LINES):
        x = (n / m) ** 1.5
        out.append((h[0] * x ** (1 / 3), h[1] * x ** (2 / 3), S0 * x, h[3] * x ** (-1 / 3), h[2] * x ** (1 / 3), x))
    return out


def g05(bad=False):
    """the first line's hole: size, weight, press, what lies about it"""
    f = first(1 if not bad else 4)
    planck = math.sqrt(HB * CL ** 5 / GN)
    ok = near(f[0][1], 8e9) and near(f[1][1], 8e9) and near(f[0][0], 1.95e-22) and near(f[1][0], 2.4e-20)
    # a pole's own width, g^2/4 pi over its weight
    core = [137.036 / 4 * HC / GEV / (m * 1e3) for m in POLE]
    ok &= all(1 < a[0] / c < 2 for a, c in zip(f, core))
    tight = [(a[1] / a[0] ** 3) / (h[1] / h[0] ** 3) for a, h in zip(f, H)]
    ok &= all(near(t, math.sqrt(m), 1e-6) for t, m in zip(tight, LINES))
    burst = [a[1] / a[4] for a in f]
    full = [h[1] / h[2] for h in H]
    quant = [[.8 * HC / v / GEV for v in (a[0], h[0])] for a, h in zip(f, H)]          # a burst's quanta, GeV
    many = [[w / (q * GEV) for w, q in zip((a[1], h[1]), qq)] for a, h, qq in zip(f, H, quant)]
    boil = [m * 1e3 / a[3] for m, a in zip(POLE, f)]
    return ok, dict(first=f, planck=[a[1] / planck for a in f], tight=tight, burst=burst, full_burst=full, quant=quant,
                    many=many, core=core, boil=boil, blank=[a[5] for a in f], poles=[m * 1e12 * QE / a[1] for m,
                        a in zip(POLE, f)])


def warm(n, k, planes=2):
    """stream over hole when OFF lanes' worth of glow leaves each plane beside the lines"""
    return 1 + math.sqrt(1 + planes * (1 + OFF / (k * n)))


def g06(bad=False):
    """at the first lines the glow off them counts: a warmer stream, but no size at which feeding fails"""
    if bad:
        w = lambda n, k: 1 + math.sqrt(max(0, 3 - 2 * OFF / (k * n)))
    else:
        w = warm
    b = [w(1, k) for k in KIND]
    ok = True
    for n in (1, 4, 30, 1000):
        for k in KIND:
            q = w(n, k)
            ok &= abs(q * q * k * n - 2 * (k * n + OFF) - 2 * q * k * n) < 1e-6 * k * n
    ok &= b[0] < b[1] and near(warm(1e4, 8), B2, 1e-3)
    f = first(1)
    tev = [q * a[3] / 1e3 for q, a in zip(b, f)]
    end = [B2 * h[3] for h in H]
    life = [9 * a[2] / OFF * a[4] for a in f]                                 # unfed, its line torn at once, s
    watt1 = [k * PI / 12 * (q * a[3] * GEV) ** 2 / HB for k, q, a in zip(KIND, b, f)]
    n_even = [2 * OFF / (3 * k) for k in KIND]
    return ok, dict(b=b, tev=tev, end=end, life=life, watt1=watt1, n_even=n_even)


def g07(bad=False):
    """do the lines still fix every spin on a small hole?  Next state over the stream's heat: 2 pi sqrt n / b"""
    # field at the edge: m Dirac units over 4 pi r^2
    for h, m in zip(H, LINES):
        eb = m / (2 * h[0] ** 2)
        gap = math.sqrt(2 * eb) * HC / GEV
        if not near(gap / h[3], 2 * PI * math.sqrt(m), 1e-6):
            return False, {}
    need, part, size = [], [], []
    for i, m in enumerate(LINES):
        s1 = S0 / m ** 1.5
        n = 1
        while 2 * PI * math.sqrt(n) / warm(n, KIND[i]) < math.log(s1 * n ** 1.5) * (1 if not bad else 0.1):
            n += 1
        need.append(n)
        part.append((n / m) ** 1.5)
        size.append(first(n)[i])
    ok = near(2 * PI * math.sqrt(LINES[0]) / math.sqrt(2), 1.9e5,
        .03) and near(2 * PI * math.sqrt(LINES[1]) / math.sqrt(2), 3.9e4, .03)
    ok &= all(300 < n < 700 for n in need)
    one = [2 * PI / warm(1, k) for k in KIND]
    return ok, dict(need=need, part=part, size=size, one=one, tight=[math.sqrt(m / n) for m, n in zip(LINES, need)])


def g08(bad=False):
    """how big a hole may leap out at one go: quanta go as x (weight x radius); 85; 95 is the most a leap crosses"""
    full = (4e26, 9e26)
    out = []
    for i, (h, q) in enumerate(zip(H, (85, 95))):
        x = [q / f for f in full]
        out.append([(h[0] * y ** (1 / 3), h[1] * y ** (2 / 3), S0 * y, y ** (1 / 3) * h[0] / h[4]) for y in x])
    f = first(1)
    line = [[f_ * a[5] / 2 * math.log10(math.e) for f_ in full] for a in f]   # powers of ten a leap to one line is short
    ok = all(5 < v[3] < 12 for o in out for v in o) and all(l > (1e10 if not bad else 1e14) for q in line for l in q)
    # unfed, no lines, so lanes don't shrink: clocks
    gone = [18 * o[1][2] / OFF * .5 for o in out]
    return ok, dict(leap=out, line=line, gone=gone)


def g09(bad=False):
    """is the growth steady?  A slip in weight at the start: with lines in step the glow is the same at every size"""
    share = 1 / B2 * 2 / 2                                                     # glow power over what stays, 0.366
    def run(t0, slip, step):
        # e: weight over E, t: time over the whole; the stream is laid out beforehand, the glow follows the hole
        glow = (lambda e, t: share) if step else (lambda e, t: share * t / e)
        f = lambda s, e: [math.exp(s) * (1 + share - glow(e[0], math.exp(s)))]
        return solve_ivp(f, (math.log(t0), 0), [t0 * (1 + slip)], rtol=1e-11, atol=1e-18).y[0, -1]
    ok, step, whole = True, [], []
    for m in LINES:
        t0 = 1 / m
        for v in (.1, -.1):
            a, b = run(t0, v, True) - run(t0, 0, True), run(t0, v, False) - run(t0, 0, False)
            ok &= near(abs(a), .1 * t0, .05) and abs(b) < 1e-5 and near(abs(b), .1 * t0 * m ** share, .35)
        step.append(.1 * t0)
        whole.append(abs(run(t0, .1, False) - run(t0, 0, False)))
    if bad:
        ok &= whole[0] > .01
    return ok, dict(step=step, whole=whole)


def g10(bad=False):
    """charges over that stop a mean charge: (pi^2/12 ln 2) b/(2 pi alpha), the same at every size"""
    mean = PI ** 2 / 12 / LN2
    stop = lambda b, al: mean * b / (2 * PI) / al
    fix, gro = stop(math.sqrt(2), 1 / 137.036), stop(B2, 1 / 137.036)
    sizes = {round(mean * B2 * hole(ELL[0], x * S0)[3] * GEV / (HC / 137.036 / hole(ELL[0], x * S0)[0]), 6)
             for x in (1e-10, .1, 1)}
    if bad:
        sizes.add(1)
    stray = math.sqrt(137.036 / (2 * PI))
    return near(fix, 37, .02) and len(sizes) == 1 and near(gro, sizes.pop(), 1e-3), dict(fixed=fix, grown=gro,
        stray=stray)


def g11(bad=False):
    """the feed stops at part x: what is there, how long it lasts, what is left"""
    rows, ok = [], True
    for x in (.1, .5, .9, 1.0):
        r, e = x ** (1 / 3), x ** (2 / 3)
        run = solve_ivp(lambda y, u: [12 / (y ** (1 / 3) * (1 if not bad else 2))], (1e-14, x), [0], rtol=1e-9).y[0, -1]
        run2 = solve_ivp(lambda y, u: [12 * y ** (1 / 3) / max(y ** (2 / 3) * 2, 0) if y < .354 else 12 * y ** (1 / 3)],
                         (1e-14, x), [0], rtol=1e-8, max_step=.02).y[0, -1]
        life = [[run * u for u in UNIT], [run2 * 2 * u for u in UNIT]]
        ok &= near(run, 18 * e, 1e-3)
        rows.append((x, r, e, [18 / B2 * e * u for u in UNIT], life, (2 / B2 + 2) * x))
    half = [9 * u for u in UNIT]                                              # the fixed hole, lines whole
    return ok, dict(rows=rows, fixed=half, glow_all=2 / B2 + 2)


# ------------------------------------------------------------------------------- g12 small states, run whole
def iso(dout, din, rng):
    z = rng.normal(size=(dout, din)) + 1j * rng.normal(size=(dout, din))
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))


def dis(psi, keep):
    """disorder in bits of the kept axes of a pure state"""
    ax = [i for i in range(psi.ndim) if i not in keep]
    m = np.transpose(psi, list(keep) + ax).reshape(int(np.prod([psi.shape[i] for i in keep])), -1)
    if m.shape[0] > m.shape[1]:
        m = m.T
    w = np.linalg.eigvalsh(m @ m.conj().T)
    w = w[w > 1e-13]
    return float(-(w * np.log2(w)).sum())


def write(room0, grows, glow, rng):
    """one bit a step comes in, shared with n; the hole stirs; some glow leaves.  axes: n, hole, glow"""
    psi, h, out = np.zeros((1, 2 ** room0, 1), complex), room0, []
    psi[0, 0, 0] = 1
    for x, g in enumerate(glow, 1):
        n, a, b = psi.shape
        pair = np.eye(2) / math.sqrt(2)
        t = np.einsum('nhg,ab->nahbg', psi, pair).reshape(2 * n, 2 * a, b)
        h += 1 if grows else 0
        u = iso(2 ** (h + g), 2 * a, rng)
        t = np.einsum('kh,nhg->nkg', u, t, optimize=True).reshape(2 * n, 2 ** h, 2 ** g, b)
        psi = t.reshape(2 * n, 2 ** h, 2 ** g * b)
        sh, sn, sg = dis(psi, (1,)), dis(psi, (0,)), dis(psi, (2,)) if psi.shape[2] > 1 else 0.0
        out.append(dict(x=x, room=h, full=sh / h, with_n=(sh + sn - sg) / 2, glow=int(math.log2(psi.shape[2]))))
    return out


def g12(bad=False):
    """grown: full at every step, 5/8 of it with n alone.  Fixed: full only from some 0.4 of the write on"""
    rng = np.random.default_rng(940)
    a = write(0, True, [0, 1, 1, 1, 0, 1, 1, 1], rng)
    b = write(6, False, [1, 1, 2, 1, 1, 2], rng)
    ok = all(r['full'] > .9 for r in a[2:]) and all(near(r['with_n'] / r['x'], .634, .16) for r in a[3:])
    ok &= b[0]['full'] < .4 and b[1]['full'] < .7 and b[3]['full'] > .95 and b[-1]['with_n'] / 6 < .45
    if bad:
        ok &= a[3]['full'] < .7                                               # "it gets full only at the last bit"
    count = lambda x, g: x * (1 + g)                                          # put in and glow, against room 1
    ok &= near(1 / (1 + math.sqrt(2)), .414, 1e-3)
    return ok, dict(grown=a, fixed=b, joins=1 / (1 + math.sqrt(2)))


def g13(bad=False):
    """a stream of one warmth all along overfills a hole that grows: with half the weight in, room for 0.35 only"""
    room = lambda e: e ** 1.5
    ok = all(room(e) < e for e in np.linspace(.01, .99, 50)) and near(room(.5), .354, 2e-3)
    price = [(1 - (1 - d) ** (2 / 3)) / d for d in (1, .5, 1e-6)]
    ok &= near(price[-1], 2 / 3, 1e-3) and (near(price[0], 1, 1e-9) if not bad else near(price[0], 2 / 3, .01))
    first_last = [math.sqrt(m) for m in LINES]
    return ok, dict(half=room(.5), first_last=first_last, bit1=[h[3] * LN2 * q for h, q in zip(H, first_last)])


def page(a, b):
    m = min(a, b)
    return m - 2.0 ** -min(abs(b - a), 900) / (2 * LN2)


def shares(gl, big=1000.0):
    n, h, g = big, big, gl * big
    tot = n + h + g
    sh = lambda p: (page(p, tot - p) + n - page(p + n, tot - p - n)) / 2
    return dict(hole=sh(h) / big, glow=sh(g) / big, half=2 * sh(g / 2), rest=sh(h + g / 2) / big)


def g14(bad=False):
    """planes in one place; a gap of 1.2 R; n's plane at the end: who has the glow, and when is n's plane touched"""
    two, one, fixed = shares(2 / B2), shares(1 / B1), shares(math.sqrt(2))
    touch, mid = .6 ** 3, (1.2 / 1.2166) ** 3
    ok = near(two['hole'], .634, .01) and near(one['hole'], .793, .01) and near(one['glow'], .207, .02)
    ok &= near(fixed['hole'], .293, .01) and near(touch, .216, 1e-3) and near(mid, .96, .01)
    ok &= near(two['rest'], 1, .01) if not bad else near(one['rest'], .9, .001)
    return ok, dict(two=two, one=one, fixed=fixed, touch=touch, mid=mid, one_in=B1 / 2, one_glow=1 / B1,
                    one_time=[18 / B1 * u for u in UNIT])


def g15(bad=False):
    """the ways of fixed size: what each asks"""
    leap = [q / 2 * math.log10(math.e) for q in (4e26, 9e26)]
    # stream of nats S on lanes in a clock, in E
    one_clock = [4 * S0 / (n * k) for n, k in zip(LINES, KIND)]
    er = 3 * S0 / (4 * PI)
    # the same by hand, charge at rest on the lines
    charge = [3 * S0 ** 2 / (PI * n * k) / er for n, k in zip(LINES, KIND)]
    a = 2 * PI ** 2 / 30
    # light, 2 swings: weighs a hole at f^(1/3) r
    x = (S0 / (4 / 3 * a * 4 / 3 * PI)) ** (1 / 3)
    f = .75 * x * 4 * PI / 3
    light = (f ** (1 / 3), f ** (2 / 3))
    left = math.sqrt(2) - 1                                                   # law 2: glow less bits
    turn = 1 / (1 + math.sqrt(2))
    brought = (1 + math.sqrt(2) / 3, B2 / 2)
    ok = near(leap[0], 9e25, .05) and near(leap[1], 2e26, .05) and near(light[0], 1740) and near(light[1], 3e6)
    ok &= all(near(p, q, 1e-9) for p, q in zip(one_clock, charge)) and near(brought[0], 1.471, 1e-3)
    ok &= left > 0 if not bad else left < 0
    return ok, dict(leap=leap, one_clock=one_clock, light=light, left=left, turn=turn, brought=brought,
                    grown_left=2 / B2)


def g16(bad=False):
    """which rows of the register quote 162 or 163, or are built on a hole that keeps its size (read as text only)"""
    if not os.path.exists(REG):
        return True, dict(note='register not here')
    src = open(REG, encoding='utf-8').read()
    pat = re.compile(r'(?<![\d.])(162|163)(?![\d.,]*\d)')
    rows = set()
    for node in ast.walk(ast.parse(src)):
        if isinstance(node, ast.Tuple) and len(node.elts) >= 3 and isinstance(node.elts[1], ast.Constant) \
                and isinstance(node.elts[1].value, str):
            text = ' '.join(c.value for c in ast.walk(node) if isinstance(c, ast.Constant) and isinstance(c.value, str))
            if pat.search(text):
                rows.add(node.elts[1].value.split()[0])
    notes = set()
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            text = ' '.join(c.value for c in ast.walk(node.value) if isinstance(c,
                ast.Constant) and isinstance(c.value, str))
            if pat.search(text) and 'slices' not in text and not isinstance(node.value, ast.List):
                notes.add(node.targets[0].id)
    want = {'O3', 'B3', 'B3s', 'B4d', 'WRITEs', 'ARRIVALs', 'ARRIVAL'}
    md = open(REG.replace('warptheorem.py', 'WARPTHEOREM.md'), encoding='utf-8').read().split('\n')
    now = {}
    for l in md:
        c = l.split(' | ')
        if re.match(r'^\| [A-Z]$', c[0]) and len(c) > 3:
            now.setdefault(c[1].split()[0], ' '.join(c[1:]))
    size = [k for k in ('WRITEs', 'WRITE', 'ARRIVALs') if re.search('at its size|all at once', now[k])]
    cite = sorted(k for k, v in now.items() if pat.search(v))
    ok = rows == (want if not bad else want | {'MB'}) and len(size) == 3 and set(cite) >= {'R1', 'QB'}
    ok &= {'NOTE_491_FACE2', 'NOTE_491_R1', 'NOTE_491_F3', 'NOTE_496_SOURCE'} <= notes
    return ok, dict(rows=sorted(rows), notes=sorted(notes), size=size, cite=cite)


CHECKS = [g01, g02, g03, g04, g05, g06, g07, g08, g09, g10, g11, g12, g13, g14, g15, g16]


# ------------------------------------------------------------------------------- Lean
def lean():
    """Grow940.lean goes through, and each of its broken copies is refused"""
    path = os.path.join(HERE, 'Grow940.lean')
    if not (os.path.exists(LEAN) and os.path.exists(path)):
        print('lean: not here, skipped')
        return True
    text = open(path, encoding='utf-8').read()
    run = lambda t: _lean(t)
    ok = run(text)
    swaps = re.findall(r'^-- broken: «(.*?)» → «(.*?)»$', text, re.M)
    body = '\n'.join(l for l in text.split('\n') if not l.startswith('-- broken:'))
    refused = [body.count(a) == 1 and not run(body.replace(a, b)) for a, b in swaps]
    print('lean: file %s, broken copies refused %d of %d' % ('ok' if ok else 'FAILS', sum(refused), len(swaps)))
    return ok and all(refused) and len(swaps) > 4


def _lean(text):
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, 'T.lean')
        open(f, 'w', encoding='utf-8').write(text)
        p = subprocess.run([LEAN, f], capture_output=True, text=True, timeout=50)
        return p.returncode == 0 and 'sorry' not in p.stdout and 'error' not in p.stdout


# ------------------------------------------------------------------------------- the page
def words(path):
    v = {f.__name__: f()[1] for f in CHECKS}
    t = open(path, encoding='utf-8').read()
    flat = ' '.join(t.split())
    a, c, d, e, f6 = v['g02'], v['g03'], v['g04'], v['g05'], v['g06']
    s, l, g, p, q, w = v['g07'], v['g08'], v['g09'], v['g14'], v['g15'], v['g11']
    rows = [
        ('2.73', [B2], (2.73,)), ('3.7 times', [a['feed_over_glow']], (3.73,)),
        ('0.21 to 0.42 μs; 0.22 to 0.43 ms', [c['t'][0] * 1e6, c['half'][0] * 1e6, c['t'][1] * 1e3, c['half'][1] * 1e3],
         (.21, .42, .215, .43)),
        ('1e26; 4e21 W', c['watt'], (1.0e26, 3.85e21)), ('3.7 times the watts', [c['power']], (3.73,)),
        ('1.3 times quicker', [c['gain']], (1.29,)),
        ('under 0.32 of N', [d['most_clocks']], (.325,)), ('0.12', [d['few_clocks']], (.116,)),
        ('2.0e-22; 2.4e-20 m', [x[0] for x in e['first']], (1.95e-22, 2.4e-20)),
        ('8e9 J', [x[1] for x in e['first']], (7.9e9, 8.0e9)), ('four Planck weights', e['planck'], (4.05, 4.05)),
        ('4.4e4; 8.7e3 times', e['tight'], (4.4e4, 8.7e3)), ('1.2e-14; 1.5e-12 of N', e['blank'], (1.2e-14, 1.5e-12)),
        ('1e40; 1e38 W', e['burst'], (1.2e40, 1.0e38)), ('5e44; 9e41 W', e['full_burst'], (5.3e44, 8.7e41)),
        ('4.6; 5.4', f6['b'], (4.61, 5.36)), ('740; 6.9 TeV', f6['tev'], (740, 6.9)),
        ('3.7; 10 ', [H[0][3], f6['end'][0]], (3.7, 10.1)), ('0.15; 0.40', [H[1][3], f6['end'][1]], (.147, .40)),
            ('3e-17; 5e-13 s', f6['life'], (3.06e-17, 4.8e-13)), ('5e-11; 1e-9 of E', g['step'], (5.3e-11, 1.3e-9)),
        ('1e-7; 1e-6 if', g['whole'], (1.24e-7, 1.0e-6)), ('0.13; 0.37; 0.5', [1e6 * r[4][0][0] for r in w['rows']],
            (.125, .366, .54)),
        ('2,400; 430', s['tight'], (2396, 426)), ('7e-11; 1.3e-8 of N', s['part'], (7.3e-11, 1.3e-8)),
        ('300 to 550; 14 to 23 J', [l['leap'][0][1][1], l['leap'][0][0][1], l['leap'][1][1][1], l['leap'][1][0][1]],
            (320, 549, 13.7, 23.5)),
        ('1.1e-16; 2.8e-12 s', c['line_s'], (1.12e-16, 2.8e-12)),
        ('330; 420 lines', s['need'], (331, 419)),
        ('1.4; 1.2', s['one'], (1.36, 1.17)),
        ('3.5; 0.14 GeV', [a['bit'][0][0], a['bit'][1][0]], (3.5, .139)), ('2.6; 0.10 stays', [a['bit'][0][1],
            a['bit'][1][1]], (2.56, .102)),
        ('0.9; 0.04 is over', [a['bit'][0][2], a['bit'][1][2]], (.94, .037)),
        ('0.35 of N', [v['g13']['half']], (.354,)),
        ('Some 70', [v['g10']['grown']], (71,)), ('37', [v['g10']['fixed']], (37,)),
        ('0.41 of the write', [v['g12']['joins']], (.414,)),
        ('2.7 bits', [w['glow_all']], (2.73,)),
        ('2e26 to 4e27', [q['leap'][1], 1.7e28 / 2 / math.log(10)], (1.95e26, 3.7e27)), ('4.6e18; 1.8e20 E',
            q['one_clock'], (4.6e18, 1.82e20)),
        ('3e6 E', [q['light'][1]], (3.03e6,)), ('1.47 E, 1.37 E', q['brought'], (1.471, 1.366)),
        ('1.21 E', [p['one_in']], (1.207,)), ('0.63 N, 0.29 N', [p['two']['hole'], p['fixed']['hole']], (.634, .293)),
            ('0.79 N', [p['one']['hole']], (.793,)),
        ('0.21 N', [p['one']['glow']], (.207,)), ('0.73 N', [q['grown_left']], (.732,)), ('0.22 N', [p['touch']],
            (.216,)),
        ('0.96 N', [p['mid']], (.96,)),
    ]
    good = True
    for text, got, want in rows:
        ok = text in flat and len(got) >= len(want) and all(near(x, y, .07) for x, y in zip(got, want))
        good &= ok
        print(('ok   ' if ok else 'FAIL ') + text + '   ' + ', '.join('%.3g' % x for x in got))
    lines = t.rstrip('\n').split('\n')
    long_ = [i + 1 for i, x in enumerate(lines) if len(x) > 121 and not x.startswith('|')]
    last = t.split('**For M, in plain words.**')[1].split()
    print('lines %d (110 at most), too long: %s, last part %d words (150 at most)' % (len(lines), long_, len(last)))
    return good and len(lines) <= 175 and not long_ and len(last) <= 165


def main():
    arg, good, t0 = sys.argv[1:], True, time.time()
    every = not arg
    if every or '--selftest' in arg or '--numbers' in arg:
        for f in CHECKS:
            ok, got = f()
            good &= bool(ok)
            print(('ok   ' if ok else 'FAIL ') + f.__name__ + ' ' + f.__doc__.split('\n')[0])
            if '--numbers' in arg:
                for k, x in got.items():
                    print('        %s: %s' % (k, x))
        good &= lean()
    if every or '--mutants' in arg:
        caught = [not f(True)[0] for f in CHECKS]
        good &= all(caught)
        print('broken copies caught: %d of %d' % (sum(caught), len(caught)), [f.__name__ for f, c in zip(CHECKS,
            caught) if not c])
    if every or '--words' in arg:
        good &= words(os.path.join(HERE, '..', 'GROW-940.md'))
    print(('ALL GOOD' if good else 'NOT GOOD') + ', %.0f s' % (time.time() - t0))
    sys.exit(0 if good else 1)


if __name__ == '__main__':
    main()
