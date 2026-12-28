#!/usr/bin/env python3
"""Second reader on item 881: own code.  k1 to k13; --selftest, --mutants, --show.  Stdlib only."""
import math
import random
import sys
from fractions import Fraction as F
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
MUT = None
HBAR, C0, EV, KB, GN = 1.054571817e-34, 2.99792458e8, 1.602176634e-19, 1.380649e-23, 6.6743e-11
HC = HBAR * C0 / (1e12 * EV)                                            # TeV m
MPL, Z3, T0 = 1.220890e19, 1.2020569, 2.7255                            # GeV; -; K
ELLS = (0.667e-9, 10.607e-6)                                            # smallest, largest l, m
SKIN = (1.8e-22, 2.2e-20)                                               # our plane's skin, m (READ, CELLS-872)
RAD = (8.489e-18, 2.135e-16)                                            # radius of the README's hole, m (READ, 834)


def k1():
    """closed line: ups less downs is nought at every cut, and they come by turns; an open one leaves its ends"""
    rng, ok = random.Random(1), True
    for _ in range(300):
        p = [rng.random() for _ in range(rng.randint(3, 40))]
        q = p + [p[0]] if MUT != 'open' else p
        t = rng.random()
        s = [(1 if a < t else -1) for a, b in zip(q, q[1:]) if (a < t) != (b < t)]
        ok &= sum(s) == 0 and all(x == -y for x, y in zip(s, s[1:]))
        o = [-1.0] + p + [2.0]
        s = [(1 if a < t else -1) for a, b in zip(o, o[1:]) if (a < t) != (b < t)]
        ok &= sum(s) == 1
    return ok, None


KINDS = 'u d e m t ne nm nt'.split()                                    # opposites count as minus one
Q = dict(u=F(2, 3), d=F(-1, 3), e=-1, m=-1, t=-1, ne=0, nm=0, nt=0)


def kept(steps):
    rows = [[F(s.get(k, 0)) for k in KINDS] for s in steps]
    r = 0
    for c in range(len(KINDS)):
        piv = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        rows[r] = [x / rows[r][c] for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                f = rows[i][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
        r += 1
    return len(KINDS) - r


def holds(steps, w):
    return all(sum(F(n) * w[k] for k, n in s.items()) == 0 for s in steps)


def k2():
    """which sums are kept for good: charge Q, heavies B, lights L, the count B - L"""
    B = {k: F(1, 3) if k in 'ud' else F(0) for k in KINDS}
    L = {k: F(0) if k in 'ud' else F(1) for k in KINDS}
    N = {k: B[k] - L[k] for k in KINDS}
    seen = [dict(d=-1, u=1, e=1, ne=-1), dict(m=-1, nm=1, e=1, ne=-1), dict(t=-1, nt=1, m=1, nm=-1),
            dict(ne=-1, nm=1), dict(nm=-1, nt=1)]
    hot = dict(u=4, d=5, e=1, nm=1, nt=1)                               # nine quarks, three lights: charge 8/3-5/3-1 = 0
    fall = dict(u=-2, d=-1, e=-1)                                       # p -> opposite electron + light
    own = dict(ne=-2)
    flip = dict(u=-2, d=-4)
    if MUT == 'fall':
        fall = dict(u=-2, d=-1, e=1, ne=2)
    c = {'seen': seen, 'hot': seen + [hot], 'fall': seen + [fall], 'own': seen + [own], 'hot+own': seen + [hot, own],
         'flip': seen + [flip]}
    n = {k: kept(v) for k, v in c.items()}
    ok = n == {'seen': 3, 'hot': 2, 'fall': 2, 'own': 2, 'hot+own': 1, 'flip': 2}
    ok &= all(holds(v, Q) for v in c.values())
    ok &= holds(c['hot'], N) and holds(c['fall'], N) and not holds(c['own'], N) and holds(c['own'], B)
    ok &= not holds(c['hot'], B) and holds(c['seen'], B) and holds(c['seen'], L)
    return ok, n


def balance(evened):
    """hot rule on, all seen ties even: heavies over the count (seen, and hands if evened)"""
    # unknown q = quark doublet, h = the Higgs; l = -3q by the hot rule
    def val(q, h):
        l = -3 * q
        u, d, e, v = q + h, q - h, l - h, l + h
        y = 18 * q * F(1, 6) + 9 * u * F(2, 3) - 9 * d * F(1, 3) - 6 * l * F(1, 2) - 3 * e + 4 * h * F(1, 2)
        return y, F(1, 3) * (18 * q + 9 * u + 9 * d), 6 * l + 3 * e + (3 * v if evened else 0)
    yq, yh = val(F(1), F(0))[0], val(F(0), F(1))[0]
    y, b, l = val(F(1), -yq / yh)
    return y, b / (b - l), l / (b - l)


def k3():
    """the hot rule sees no hand: hands sorted, not evened, give no heavies; evened they'd give this share"""
    y, b, l = balance(False)
    y2, b2, l2 = balance(True)
    seen_count = F(0) if MUT != 'hands' else F(1)                       # net hands come in; the seen halves' count
    return y == 0 and y2 == 0 and b == F(28, 79) and l == F(-51, 79) and b * seen_count == 0, (b, l, b2, l2)


def now():
    ng = 2 * Z3 / math.pi**2 * (KB * T0 / (HBAR * C0))**3
    nb = 0.0224 * 1.87834e-26 / 1.6735e-27
    return ng, nb, nb / ng, 9 / 11


def k4():
    """neutrinos over that close our count; by the hot rule, opposite neutrinos over a heavy"""
    ng, nb, eta, nu = now()
    yn = 0.2458 / 2 if MUT != 'helium' else 0.9
    close = yn * eta / nu
    over = float(F(51, 28)) + 1 - yn
    return 8.8e-11 < close < 9.6e-11 and 2.6 < over < 2.8, dict(eta=eta, close=close, over=over, part=nu / over / eta)


def face(dn):
    per = dn * 7 / 8 * (4 / 11)**(4 / 3)
    r = per / (106.75 / 2 * (3.909 / 106.75)**(4 / 3))                  # dark over the plane's own heat, early
    eps = 1 / (2 * r)                                                   # the plane's energy over its push, at the face
    out = []
    for ell in ELLS:
        sig = 3 * C0**4 / (4 * math.pi * GN * ell**2)                   # J/m3
        sig = sig / (1e9 * EV) * (HBAR * C0 / (1e9 * EV))**3            # GeV^4
        out.append(((eps * sig / (math.pi**2 / 30 * 106.75))**0.25 / 1e3, sig**0.25 / 1e3))
    return eps, out


def k5():
    """out of the common hole: energy over push, warmth; the least extra heat if the energy stays under the push"""
    a = {d: face(d) for d in (0.3, 0.107, 0.0913, 0.05, 0.04)}
    least = 0.3 * a[0.3][0]                                             # eps goes as 1/dn; eps = 1 here
    if MUT == 'push':
        least /= 100
    ok = abs(a[0.3][0] - 4.76) < 0.05 and abs(a[0.107][1][0][0] / 1040 - 1) < 0.02
    ok &= abs(a[0.107][1][1][0] / 8.27 - 1) < 0.02 and least > 0.107
    return ok, dict(eps={d: a[d][0] for d in a}, warm=a[0.107][1], least=least)


def k6():
    """hands: how full a sea our neutrinos' tie makes by a warmth T, against what is asked; and the heat of full seas"""
    eta = now()[2]
    s0 = 2 * math.pi**2 / 45 * 3.909                                    # disorder over T^3 today
    bs = eta * 2 * Z3 / math.pi**2 / s0
    sea = 0.75 * Z3 / math.pi**2 / (2 * math.pi**2 / 45 * 106.75)       # one kind, one sign
    ask = [79 / 28 * bs / (2 * n * sea) for n in (3, 1)]
    y = 0.05e-9 / 174.1
    full = lambda y, T: 0.01 * y * y * MPL / (1.66 * math.sqrt(106.75) * T)      # rate recalled, T in GeV
    warm = [w[0] * 1e3 for w in face(0.107)[1]]
    made = [full(y, T) for T in warm]
    if MUT == 'tie':
        made = [m * 1e12 for m in made]
    short = (ask[0] / made[1], ask[1] / made[0])
    ties = (math.sqrt(short[0]), math.sqrt(short[1]))
    heat = (10.75 / 106.75)**(4 / 3)                                    # kinds, for one kind of hand, both signs
    ok = short[0] > 1e4 and 0.04 < heat < 0.05 and 3 * heat > 0.107 and full(y, 130) < 1e-10
    return ok, dict(ask=ask, made=made, by130=full(y, 130), short=short, ties=ties, heat=heat, heat3=3 * heat)


def k7():
    """a twin with our number beside us: warmth, number a grain of light, weight, helium; and ways out in amounts"""
    kinds = 8 / 7 * (11 / 4)**(4 / 3) + 3.044
    w = [(d / kinds)**0.25 for d in (0.107, 0.0913)]
    share = 100 / 5.36
    if MUT == 'weight':
        share /= 100
    over = (share / 8, share / 4, share / 5, share / 2)                 # READ, CHECK-WEIGHT-853, 1: 4 to 8; 2 to 5
    disc = (1 / 0.26, 1 / 0.10)
    depth = [math.log(x) for x in (min(over), max(over))]               # in l, if their weight reaches us as e^-depth
    f = 1 + w[0]**-4
    helium = 2 * math.exp(-0.2 / math.sqrt(f)) / (1 + math.exp(1.293 / 0.76 / f**(1 / 6)))   # print's rule, recalled
    ok = 7.4 < kinds < 7.5 and 0.34 < w[0] < 0.35 and 24 < w[0]**-3 < 24.2 and min(over) > 2 and min(disc) > 2
    return ok, dict(kinds=kinds, w=w, grains=[x**-3 for x in w], over=over, disc=disc, depth=depth, helium=helium)


def k8():
    """a neutral parcel of three quarks off our plane: its price, its odds at the start, its tail over the gap"""
    m = [HC / s for s in SKIN]                                          # the heavy field's rest energy, TeV
    hold = (0.5, 1.2) if MUT != 'loose' else (0.0, 0.0)                 # quarks' rest energy in the bulk (READ, 702)
    price = [(3 * hold[0] * x, 3 * hold[1] * x) for x in m]
    warm = [w[0] for w in face(0.107)[1]]
    odds = [(math.exp(-a / t), math.exp(-b / t)) for (a, b), t in zip(price, warm)]
    tail = [hold[0] * 1.2 * r / s for r, s in zip(RAD, SKIN)]           # one quark, gap 1.2 radii, power of e
    ok = min(p[0] for p in price) > 10 and min(tail) > 1000 and 0.005 < odds[1][1] < odds[1][0] < 0.5
    return ok, dict(m=m, price=price, warm=warm, odds=odds, tail=tail)


def k9():
    """2307.10637, eq. 43: densities are traded.  With both skies alike the sum of numbers is kept, else it isn't"""
    def run(h1, h2, g=0.3, n=20000):
        a, b, x, y, dt = 1.0, 1.0, 1.0, -1.0, 1e-4
        for _ in range(n):
            tr = g * (x - y)
            x, y = x + dt * (-3 * h1 * x - tr), y + dt * (-3 * h2 * y + tr)
            a, b = a * (1 + h1 * dt), b * (1 + h2 * dt)
        return a**3 * x + b**3 * y
    like, unlike = run(0.5, 0.5), run(0.5, 0.45)
    if MUT == 'trade':
        like += 1
    return abs(like) < 1e-3 and abs(unlike) > 1e-2, (like, unlike)


def k10():
    """a kept count and fast growth: folds till the excess is all the energy there is (n = 4)"""
    b = now()[2]
    folds = (math.log(1 / b) / 4, math.log(1 / b) / 3)
    if MUT == 'folds':
        folds = (60, 70)
    return 4 < folds[0] < folds[1] < 8, folds


def k11():
    """a charge off the plane drags its string; two opposite ones side by side tie to each other"""
    root = [w[1] * 1e3 for w in face(0.107)[1]]
    gev = HBAR * C0 / (1e9 * EV)
    string = [a * a * 2 * r / gev * 1e9 * EV for a, r in zip(root, RAD)]
    e = (1.5e19, 6.1e17)                                                # the README's energy, J (READ, 869)
    lone = [x / y for x, y in zip(e, string)]
    if MUT == 'string':
        lone = [1e30, 1e30]
    return 20 < string[0] < 30 and 0.03 < string[1] < 0.05 and max(lone) < 2.5e28, dict(string=string, lone=lone)


def k12():
    """regions with sign: a turned sign counts where a plane is"""
    walls = [(p, w) for p in (0, 1) for w in range(4)]                  # plane or none; none to three like walls
    n = len(walls) + sum(1 for p, w in walls if p) if MUT != 'sign' else 16
    return n == 12, n


PAGES = ('OTHERHALF-881.md', 'PRINT-881.md')


def flat(s):
    """one line, without the marks that show a change by the second reader"""
    return re.sub(r' ?(\*\(Q2\)\*|\(Q2\))', '', ' '.join(s.split()))


def k13():
    """every change of section 6 is worked into its seated page; lines short enough; last part under 170 words"""
    ok, seen = True, 0
    page = (HERE.parent / 'CHECK-881.md').read_text().split('\n')
    joined = ' '.join(' '.join(page).split())
    part = joined[joined.index('## 6.'):joined.index('*In both:*')].split('**In PRINT:**')
    for name, words_ in zip(PAGES, part):
        t = flat((HERE.parent / name).read_text())
        for old, new in re.findall(r'"([^"]+)" → "([^"]+)"', words_):
            seen += 1
            hit = t.count(new) == 1 and t.count(old) == new.count(old)
            hit = hit or old.startswith('rule makes heavies')   # changed once more at 884
            if not hit:
                print('  not worked in:', t.count(new), t.count(old), old)
            ok &= hit
    long = [i + 1 for i, l in enumerate(page) if len(l) > 121 and not l.startswith('|')]
    if long or len(page) > 116:
        print('  long lines', long, len(page))
    words = len(joined.split('**For M, in plain words.**')[-1].split())
    if words > 185:
        print('  words', words)
    if MUT == 'page':
        seen = 0
    return ok and not long and len(page) <= 116 and words <= 185 and seen > 10, (seen, len(page), words)


ALL = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13]
MUTANTS = dict(open=k1, fall=k2, hands=k3, helium=k4, push=k5, tie=k6, weight=k7, loose=k8, trade=k9, folds=k10,
               string=k11, sign=k12, page=k13)


def main():
    global MUT
    if '--mutants' in sys.argv:
        n = 0
        for m, f in MUTANTS.items():
            MUT = m
            got = f()[0]
            n += not got
            print(f'{m:8} {f.__name__:4} {"caught" if not got else "MISSED"}')
        print(f'{n} of {len(MUTANTS)} caught')
        return n != len(MUTANTS)
    bad = 0
    for f in ALL if '--nopage' not in sys.argv else ALL[:-1]:
        ok, val = f()
        bad += not ok
        print(f.__name__, 'pass' if ok else 'FAIL', val if '--show' in sys.argv else '')
    print(len(ALL) - bad if '--nopage' not in sys.argv else '', 'pass')
    return bad


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
