#!/usr/bin/env python3
"""own_879.py -- item 879: can the board's own bulk keep the heavy half and the electron apart at a(n)?

Beside OWN-879.md and OWN-879.tsv.  Own code.  Nothing is read from outside and nothing of half_876.py is imported.
a(n): the electron -1/2, the proton +1, the muon -1, the tau -3/2; the tau's neutrino is the heavy half, -1/2.
"ours" is our electric charge, "kinds" is (electron's kind) - (tau's kind).
  o1  exact     one light can't give -1 here and -1/2 there; two can, in one mixture only
  o2  exact     the sums of the second charge come to nought
  o3  exact     which rest-energy terms change a kind, and what each costs in ours and in kinds
  o4  exact     no heap of light things has the heavy half's numbers, unless the tie goes by ones; what a proton allows
  o5  exact     light can't turn one into the other in any mixture; the weak Z can; one tilt is real, at home none
  o6  estimate  lives by three light ones, by light; the tilt that is asked for, and as a rest energy
  o7  exact     light's even wave and where its heavy waves begin
  o8  computed  kinds at different depths of our plane: how small their touch can be
  o9  computed  the same for our muon: what light's heavy waves allow
  o10 exact     the walls' turns: what is left when the four planes' senses are fixed
  o11 exact     what those turns do to the weights of three kinds, and to how neutrinos change
  o12 exact     what magnetism sees of the two
  o13 computed  the second light at home: how strong, how heavy; our muon by known law; light's strength at a(n)
  o14 estimate  what gravity alone does
  o15 computed  "mass is motion": what one step of motion outside costs
  o16           page and table
  o17 exact     both ways out: into an electron, and into the electron neutrino's opposite, which a proton swallows;
                which candidate bars which; computed: what a mere habit leaves of the second
Recalled: particle weights, weak strength, the muon's limits (1e-12 for three electrons, 1.5e-13 for light), the usual
formulas for these decays.  From the record: the heavy field 9.8 TeV at strength one, its share table (PARTICLES-702),
1.9 TeV and 3 TeV, the bulk's scale 1.6e6 and 4e7 TeV, 1.6e-13 of gravity, the neutrinos' numbers (constants26).
From half_876.tsv: a proton swallows the electron neutrino's opposite in 4.9e3, 0.054, 5.7e-6 s at 10, 100, 1,000 MeV.
python3.11, numpy, scipy.   [--selftest | --mutants | --tsv]
"""
import itertools
import math
import os
import sys
import time
from fractions import Fraction as F

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import gammaln
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
GF, AL, HB, YR = 1.1663788e-5, 1 / 137.035999, 6.582119569e-25, 3.15576e7      # GeV^-2, -, GeV s, s
ME, MMU, MTAU, MP, MN = .51099895, 105.65838, 1776.93, 938.27209, 939.56542     # MeV
VEV, S2W, HBC = 246.22, .2312, 1.973269804e-16                                  # GeV, -, GeV m
SKY, QUIET = 1e10 * YR, 4.3e27 / 8000                                           # s; HALF-876's two demands
HEAVY = 9.8e3                                                                   # GeV, the heavy field at strength one
H = F(1, 2)
MUT = None


def mu(n):
    return MUT == n


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


# ---------------------------------------------------------------------------------------- charges
KIND = {"e": 1, "mu": 0, "tau": -1}                                             # electron's kind less tau's kind
OURS = {"p": (F(1), F(0)), "n": (F(0), F(0))}
for _k, _x in KIND.items():
    OURS[_k], OURS["nu_" + _k] = (F(-1), F(_x)), (F(0), F(_x))


def there(c, b=H):
    return c[0] + b * c[1]


def o1():
    one = {a: (a * OURS["e"][0]) / (a * OURS["p"][0]) for a in (F(1), F(1, 2), F(2), F(3))}
    grid = [F(k, 12) for k in range(-36, 37)]
    two = [b for b in grid if there(OURS["e"], b) / there(OURS["p"], b) == -H]
    q = {k: there(v) for k, v in OURS.items()}
    want = {"p": 1, "n": 0, "e": -H, "nu_e": H, "mu": -1, "nu_mu": 0, "tau": F(-3, 2), "nu_tau": -H}
    lights = {"p": 1, "n": 1, "e": -1, "nu_e": -1}                              # heavies less lights: 803's other a(n)
    alike = lights["p"] == lights["n"] == -lights["e"]
    ok = alike and set(one.values()) == {F(-1)} and two == [H if not mu("o1") else F(1, 3)] and q == want
    return ok, ("with one light the electron over the proton is -1 whatever its strength; with ours + b x kinds it is "
                "-1/2 at b = %s only (73 tried), and then %s" % (two[0], ", ".join("%s %s" % x for x in q.items())))


def fields(xs, partner):
    """left-handed fields: (copies of colour, copies of weak, hypercharge, X)"""
    out = []
    for _ in range(3):
        out += [(3, 2, F(1, 6), 0), (3, 1, F(-2, 3), 0), (3, 1, F(1, 3), 0)]
    for x, p in zip(xs, partner):
        out += [(1, 2, -H, x), (1, 1, F(1), -x)] + ([(1, 1, F(0), -x)] if p else [])
    return out


def sums(f, g=None):
    g = g or [r[3] for r in f]
    n = [r[0] * r[1] for r in f]
    y, x = [r[2] for r in f], [r[3] for r in f]
    s = [sum(a * b for a, b in zip(n, v)) for v in (
        y, x, [t ** 3 for t in y], [t * t * u for t, u in zip(y, x)], [t * u * u for t, u in zip(y, x)],
        [u ** 3 for u in x], [u * u * w for u, w in zip(x, g)], [u * w * w for u, w in zip(x, g)])]
    s += [sum(r[0] * r[k] for r in f if r[1] == 2) for k in (2, 3)]
    s += [sum(r[1] * r[k] for r in f if r[0] == 3) for k in (2, 3)]
    return s


def o2():
    bare, full = fields((1, 0, -1), (0, 0, 0)), fields((1, 0, -1), (1, 1, 1))
    second = fields((0, 1, -1), (0, 0, 0)), fields((0, 1, -1), (1, 1, 1))
    lone = fields((1, 0, 0), (1, 1, 1))
    count = [{(3, 2): F(1, 3), (3, 1): F(-1, 3), (1, 2): F(-1), (1, 1): F(1)}[r[:2]] for r in full]
    beside = sums(full, count)
    alone = sums([r[:3] + (c,) for r, c in zip(full, count)])
    jobs = [c for c in (F(k, 6) for k in range(-12, 13)) if H * -c == 0]       
        # neutron's charge if kinds + c x count tie
    both0 = sums(bare, [r[3] for r in second[0]])
    both1 = sums(full, [r[3] for r in second[1]])
    a = not any(sums(bare)) and not any(sums(full))
    if mu("o2"):
        a = not any(sums(lone))
    ok = a and any(both0) and not any(both1) and any(sums(lone)) and not any(beside) and not any(alone) and jobs == [0]
    return ok, ("electron's kind less tau's kind: all 12 sums nought, with second hands or without; the electron's kind "
                "alone: %d sums out; two such differences together: out without second hands, nought with them; the "
                "count beside "
                "kinds: nought with them; one light for both jobs would charge the neutron" % sum(map(bool, sums(lone))))


def terms():
    """pair, Higgs up or down, second hand: what the term costs in ours and in kinds"""
    out = []
    for l, r in itertools.product(KIND, KIND):
        for name, y in ((r, F(-1)), ("nu_" + r, F(0))):
            for h in (H, -H):
                out.append(((l if h > 0 else "nu_" + l), name, H + y + h, F(KIND[r] - KIND[l])))
    return out


def o3():
    t = terms()
    a_n = [x for x in t if x[2] + H * x[3] == 0 and (x[2], x[3]) != (0, 0)]
    home = [x for x in t if x[2] == 0 and x[3] != 0]
    cost = sorted({(x[2], x[3]) for x in a_n})
    blocked = sorted({H * x[3] for x in home})
    two = {}
    for a, b in itertools.combinations_with_replacement([k for k in OURS if k not in "pn"], 2):
        c = (OURS[a][0] + OURS[b][0], OURS[a][1] + OURS[b][1])
        if there(c) == 0:
            two[a, b] = c
    ok = (sorted(x[:2] for x in a_n) == [("e", "nu_tau"), ("nu_tau", "e")] and cost == [(-1, 2), (1, -2)]
          and len(home) == 12 and 0 not in blocked and two[("nu_e", "nu_tau")] == (0, 0))
    if mu("o3"):
        ok = ok and len(a_n) == 3
    return ok, ("at a(n) just two terms join unlike kinds: %s; each costs one of ours and two of kinds, %s; the %d "
        "terms "
                "that let our kinds change have a charge there, %s, so none can stand; without the count (electron's "
                "neutrino, heavy half) may join, at no cost: %s" % (
                    ", ".join("%s-%s" % x[:2] for x in a_n), " or ".join("(%s, %s)" % c for c in cost), len(home),
                    ", ".join(map(str, blocked)), two[("nu_e", "nu_tau")] == (0, 0)))


def o4():
    """numbers: charge there, heavies, lights, kinds modulo 2j (the tie goes j steps of (1, -2) at a time)"""
    opens = []
    for j in (1, 2, 3, 4, 5, 6):
        m = 2 * j
        if any(F(-n, 2) == -H and (n - (-1)) % m == 0 for n in range(-8, 9)):   
            # n electrons less opposites; rest nought
            opens.append(j)
    k = {"p": (F(1), 1, 0, 0, MP), "n": (F(0), 1, 0, 0, MN)}
    for n, w in (("e", ME), ("nu_mu", 0.), ("mu", MMU), ("nu_e", 1e5)):
        q = there(OURS[n])
        k[n], k["anti-" + n] = (q, 0, 1, int(OURS[n][1]), w), (-q, 0, -1, -int(OURS[n][1]), w)
    best = {}
    for j in (1, 2, 3):
        goal, lo = (H, 1, 1, -1 % (2 * j)), (1e9, ())
        for size in range(1, 5):
            for c in itertools.combinations_with_replacement(k, size):
                t = [sum(k[x][i] for x in c) for i in range(5)]
                if (t[0], t[1], t[2], t[3] % (2 * j)) == goal and t[4] < lo[0]:
                    lo = (t[4], c)
        best[j] = lo
    ok = opens == ([1] if not mu("o4") else [1, 2]) and best[1][1] == ("p", "e") and sorted(best[2][1]) == sorted(
        ("n", "anti-e", "nu_mu", "nu_mu")) and best[2] == best[3]
    return ok, ("electrons, light and the muon's neutrino have the heavy half's numbers only if the tie goes by %s; on "
        "a "
                "proton, by ones: %s; by twos or threes: %s (%.2f MeV over the proton), a four-way contact" % (
                    opens, " + ".join(best[1][1]), " + ".join(best[2][1]), best[2][0] - MP))


# ---------------------------------------------------------------------------------------- mixing
def tilt(m_e, m_h, d1, d2):
    """rows: left hands (electron's pair, half's pair); columns: right hands (electron, half)"""
    m = np.array([[m_e, d1], [d2, m_h]])
    u, s, vt = np.linalg.svd(m)
    u, vt = u[:, ::-1], vt[::-1]                                                # light one first
    return u, s[::-1], vt


def o5():
    m = 100.
    d1, d2 = 2e-5, 3e-4
    u, s, vt = tilt(ME, m, d1, d2)
    th = abs(u[0, 1])
    say = (d1 * m + ME * d2) / m ** 2
    light = max(abs((u.T @ (-.5 * np.eye(2)) @ u)[0, 1]), abs((vt @ (-.5 * np.eye(2)) @ vt.T)[0, 1]))
    left = abs((u.T @ np.diag([-.5, .5]) @ u)[0, 1])                            # weak seat: unlike at a(n)
    home = abs((u.T @ np.diag([-.5, -.5]) @ u)[0, 1])                           # alike at home: electron and muon
    right = abs((vt @ np.diag([0., 0.]) @ vt.T)[0, 1])
    if mu("o5"):
        left = home
    ok = near(th, say, 1e-4) and light < 1e-16 and near(left, th, 1e-6) and home < 1e-16 and right == 0
    return ok, ("terms of 2e-5 and 3e-4 MeV at 100 MeV: the left hands tilt by %.3e, by the formula %.3e; light turns "
        "one "
                "into the other with %.0e, the Z with %.3e at a(n) and %.0e where both have one seat, as our electron "
                "and "
                "muon" % (th, say, light, left, home))


def free(m):
    """a muon-like decay for a weight of m GeV, a second"""
    return GF ** 2 * m ** 5 / (192 * math.pi ** 3) / HB


def ways(m):
    """three light ones by the Z, in units of free(m) x tilt^2: the muon's neutrino, electrons, light quarks
    over 0.5 GeV"""
    g = lambda t, q: (t - q * S2W, -q * S2W)
    e, n = g(-.5, -1), g(.5, 0)
    k = 4 * n[0] ** 2 + 2 * (2 * e[0]) ** 2 + (2 * e[1]) ** 2
    if m > .5:
        k += sum(12 * (a * a + b * b) for a, b in (g(.5, 2 / 3), g(-.5, -1 / 3), g(-.5, -1 / 3)))
        k += 4 * (e[0] ** 2 + e[1] ** 2)
    return k


def asked(m, secs):
    return math.sqrt(1 / (secs * free(m) * ways(m)))


def by_light(m):
    """to an electron and one quantum of light, a round trip, in units of free x tilt^2 (order of size: 27 alpha/4 pi)"""
    return 27 * AL / (4 * math.pi)


def o6():
    out = []
    for m in (.01, .1, 1.):
        three, one = 1 / (free(m) * ways(m) * 1e-24), 1 / (free(m) * by_light(m) * 1e-24)
        out.append((m * 1e3, three / YR, one / YR, asked(m, SKY), asked(m, QUIET), asked(m, SKY) * m * 1e9,
                    asked(m, QUIET) * m * 1e9))
    if mu("o6"):
        out[1] = tuple(x * 3 for x in out[1])
    ok = near(1 / free(MMU / 1e3), 2.197e-6, .01) and 1.5e-12 < out[1][3] < 2.5e-12 and 1.2e-15 < out[1][4] < 2.2e-15
    ok &= near(math.sqrt(1 / (SKY * free(.1) / 4)), 6e-12, .05) and near(ways(.1), 1.79,
        .02) and out[1][2] > 50 * out[1][1]
    return ok, ("with a tilt of 1e-12, years by three light ones and by light: %s; asked at the most, for 1e10 years "
        "and for "
                "a quiet body: %s; HALF's 6e-12 counts a quarter of one way, mine 1.79 ways" % (
                    "; ".join("%g MeV %.0e, %.0e" % x[:3] for x in out),
                    "; ".join("%g MeV %.1e, %.1e (a term of %.0e, %.0e eV)" % ((x[0],) + x[3:]) for x in out)))


# ---------------------------------------------------------------------------------------- depth
def o7():
    n, L = 6001, 60.
    y = np.linspace(-L, L, n)
    h = y[1] - y[0]
    pot = 1 - 2 / np.cosh(y) ** 2 if not mu("o7") else 1 - 1 / np.cosh(y) ** 2
    e = eigh_tridiagonal(2 / h ** 2 + pot, -np.ones(n - 1) / h ** 2, select="i", select_range=(0, 2))[0]
    ok = abs(e[0]) < 1e-3 and .999 < e[1] < 1.01
    return ok, ("light whose strength fades as the record has it: one wave without weight, the same at every depth "
                "(weight^2 %.0e), and the next at %.3f of the heavy field's, no other "
                "held" % (abs(e[0]), math.sqrt(e[1])))


def touch(b, c1, c2):
    """shared part of two kinds held with strength b, pushed off the middle by c1, c2 (depths in the plane's
    thickness)"""
    s = (c1 + c2) / 2
    g = gammaln
    return math.exp(g(b + s) + g(b - s) - .5 * (g(b + c1) + g(b - c1) + g(b + c2) + g(b - c2)))


def share(b, n=2):
    """what n fields held with b take of our plane's own push at strength one (PARTICLES-702: s0, and b^5 beyond 3)"""
    s0 = np.interp(b, [1, 1.5, 2, 3], [.0042, .057, .27, 2.2]) if b <= 3 else 2.2 * (b / 3) ** 5
    return n * s0 / 2


def o8():
    y = np.linspace(-80, 80, 400001)
    f = lambda b, c: np.exp(-b * np.log(np.cosh(y)) - c * y)
    a, b = f(1.2, .7), f(1.2, -.4)
    num = (a * b).sum() / math.sqrt((a * a).sum() * (b * b).sum())
    t = HBC / HEAVY                                                             # m, the plane's thickness
    tail = t / 1.1e-19                                                         
        # may not reach farther than colliders look
    best = {x: touch(x, x - tail, tail - x) for x in (1.2, 2., 3.9)}
    want = asked(.1, SKY) * .1 / 174.1
    quiet = asked(.1, QUIET) * .1 / 174.1
    need = brentq(lambda x: math.log(touch(x, x - tail, tail - x) / want), 3, 80)
    needq = brentq(lambda x: math.log(touch(x, x - tail, tail - x) / quiet), 3, 90)
    mass = [HEAVY / 1e3 * (1 / share(x)) ** .25 for x in (need, needq)]
    wide = [(-math.log(x)) / 1.2 for x in (want / (.1 / 174.1), quiet / (.1 / 174.1))]
    walls = brentq(lambda x: 3 * math.log(touch(x, x - .2, .2 - x)) - math.log(want), 1.5, 60)
    if mu("o8"):
        best[1.2] = 1e-13
    ok = near(num, touch(1.2, .7, -.4), 1e-6) and .1 < best[1.2] < .3 and best[3.9] > 1e-4 and need > 15
    ok &= max(mass) < 1.9
    return ok, ("closed form against a plain sum %.7f, %.7f; least touch held with 1.2, 2, 3.9 and reaching no farther "
        "than "
                "1.1e-19 m: %s; asked %.0e (%.0e quiet); that takes a hold of %.0f (%.0f) and a heavy field under %.2f "
                "(%.2f) TeV, for more and the two outweigh it; at 1.2 the asked fall is that of %.0f (%.0f) "
                "thicknesses; "
                "along all three walls at once a hold of %.0f" % (
                    num, touch(1.2, .7, -.4), ", ".join("%.1e" % v for v in best.values()), want, quiet, need, needq,
                    mass[0], mass[1], wide[0], wide[1], walls))


def contact(b, c1, c2):
    """what light's heavy waves add between two kinds, in e^2 t^2: lines that the even wave doesn't carry"""
    y = np.linspace(-25, 25, 50001)
    h = y[1] - y[0]
    w = 1 / np.cosh(y) ** 2 / 2

    def left(c):
        r = np.exp(-2 * b * np.log(np.cosh(y)) - 2 * c * y)
        r /= r.sum() * h
        d = np.cumsum(r - w) * h
        back = -np.cumsum((r - w)[::-1])[::-1] * h                              # from the far end, for the small tail
        return np.where(y < 0, d, back)
    return float((left(c1) * left(c2) / w).sum() * h)


def o9():
    rows = []
    for b, c in ((1.2, .3), (1.2, .5), (2., 1.)):
        k = contact(b, -c, c) - contact(b, c, c)                                # muon at -c, electron at +c
        for M, name in ((8.9e3, "largest l"), (1.1e6, "smallest l")):
            g = 4 * math.pi * AL * k / M ** 2 * VEV ** 2 / 2                   
                # against the weak strength, for a full tilt
            rows.append((b, c, name, abs(k), math.sqrt(1e-12 / 3) / abs(g)))
    nat = touch(1.2, .5, -.5)
    big = [8.9 * math.sqrt(nat / r[4]) for r in rows if r[2] == "largest l"]       # TeV, for a tilt as large as that
    if mu("o9"):
        rows[0] = rows[0][:4] + (1e-9,)
    lim = [r[4] for r in rows if r[2] == "largest l"]
    ok = all(1e-3 < x < 3 for x in lim) and all(r[4] > 10 for r in rows if r[2] == "smallest l") and .2 < nat < 1
    ok &= abs(contact(1., 0, 0)) < 1e-9 < contact(1.2, 0, 0)                    # spread as light is: nothing is added
    return ok, ("our muon to three electrons by light's heavy waves: the tilt may be %s at the largest l (heavy field "
        "8.9 "
                "TeV), anything at the smallest; kinds one step apart in our plane touch by %.2f, and a tilt as large "
                "as that asks "
                "a heavy field over %.0f to %.0f TeV; a kind spread just as light is feels no heavy wave" % (
                    ", ".join("%.2f" % x for x in lim), nat, min(big), max(big)))


# ---------------------------------------------------------------------------------------- the walls' turns
def signed():
    out = []
    for p in itertools.permutations(range(3)):
        for s in itertools.product((1, -1), repeat=3):
            m = np.zeros((3, 3), int)
            for i, j in enumerate(p):
                m[i, j] = s[i]
            out.append(m)
    return out


def order(m):
    a, n = m, 1
    while not (a == np.eye(3, dtype=int)).all():
        a, n = a @ m, n + 1
    return n


def o10():
    g = signed()
    turns = [m for m in g if round(np.linalg.det(m)) == 1]
    corner = np.ones(3, int)
    keep = [m for m in turns if (m @ corner == corner).all()]
    wide = [m for m in g if (m @ corner == corner).all()]
    n = corner / math.sqrt(3)
    j = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])
    steps = sorted(np.round(np.linalg.eigvals(1j * j).real, 9))
    third = next(m for m in keep if order(m) == 3)
    ph = {}
    for val, vec in zip(*np.linalg.eig(third)):
        ph[round(float((vec.conj() @ (1j * j) @ vec).real))] = val
    diff = {(a, b): abs(ph[a] - ph[b]) > .1 for a, b in ((1, 0), (1, -1), (0, -1))}
    z = np.random.default_rng(1).normal(size=(200, 3))
    fits = []
    for d in range(1, 361):
        a = math.radians(d)
        r = np.eye(3) + math.sin(a) * j + (1 - math.cos(a)) * j @ j
        if np.allclose(abs(z @ r.T).sum(1), abs(z).sum(1), atol=1e-9):
            fits.append(d)
    ok = len(g) * 2 == 96 and len(turns) == 24 and {order(m) for m in g} == {1, 2, 3, 4, 6} and len(keep) == 3
    ok &= len(wide) == 6 and np.allclose(steps, [-1, 0, 1]) and all(diff.values()) and np.allclose(third @ j, j @ third)
    ok &= fits == ([120, 240, 360] if not mu("o10") else [90, 180, 270, 360])
    tie = [k for k in range(1, 8) if (-2 * k) % 3 == 0]
    ours = [d for d in (1, 2) if d % 3 == 0]
    ok &= tie == [3, 6] and not ours
    return ok, ("2 x %d mirrors and exchanges, %d of 48 plain turns; if each wall has a sense, %d turns are left, by "
        "thirds "
                "(with mirrors %d); a turn about the walls' diagonal has steps %s; of all degrees only %s leave the "
                "walls "
                "alone; all three steps answer a third unlike; a tie that all three walls see alike goes by %s; what "
                "lets our neutrinos change does not look alike from all three" % (
                    len(g), len(turns), len(keep), len(wide), [int(x) for x in steps], fits, tie))


def commuting(ms):
    a = np.vstack([np.kron(m, np.eye(3)) - np.kron(np.eye(3), m.T) for m in ms])
    return 9 - np.linalg.matrix_rank(a)


def o11():
    turns = [m for m in signed() if round(np.linalg.det(m)) == 1]
    corner = np.ones(3, int)
    keep = [m for m in turns if (m @ corner == corner).all()]
    wide = [m for m in signed() if (m @ corner == corner).all()]
    free_n = commuting(turns), commuting(wide), commuting(keep)
    w = np.exp(2j * math.pi / 3)
    u = np.array([[w ** (i * k) for k in range(3)] for i in range(3)]) / math.sqrt(3)
    m = u @ np.diag([ME, MMU, MTAU]) @ u.conj().T                               # any three weights fit a third
    fit = np.allclose(np.linalg.svd(m)[1][::-1], [ME, MMU, MTAU]) and np.allclose(m[0, 0], m[1, 1])
    apart = np.array([[1, 0, 0], [0, 1, 1], [0, 1, -1]]) / np.array([[1], [math.sqrt(2)], [math.sqrt(2)]])
    p = abs(u.conj().T @ apart.T) ** 2                                          # rows: thirds; columns: one wall apart
    e = p[0]
    s13 = e[2]
    s12 = e[0] if e[0] < e[1] else e[1]
    s23 = p[1][2] / (1 - s13)
    ok = free_n == ((1, 2, 3) if not mu("o11") else (3, 2, 3)) and fit
    ok &= near(s12, 1 / 3, 1e-9) and near(s23, .5, 1e-9) and s13 < 1e-12
    return ok, ("how many weights three kinds may have: all 24 turns %d, a corner with mirrors %d, thirds alone %d; so "
        "ours "
                "fit only the last; with one wall apart for the neutrinos alone they change by %.3f, %.3f, %.3f, "
                "measured "
                "0.307, 0.533, 0.0217" % (free_n + (s12, s23, s13)))


# ---------------------------------------------------------------------------------------- magnetism
def o12():
    lines = [(a, b) for a in range(-6, 7) for b in range(-6, 7) if (a, b) != (0, 0) and a == 2 * b]
    tracks = lambda k, l: OURS[k][0] * l[0] + OURS[k][1] * l[1]
    alike = all(tracks("e", l) == tracks("nu_tau", l) for l in lines)
    least = min(lines, key=lambda l: abs(l[0]) + (l[0] < 0))
    whole = {k: int(tracks(k, least)) for k in OURS}
    alone = {k: int(tracks(k, (0, 1))) for k in ("e", "nu_tau")}
    # three lanes of every kind from one magnetism?  left-handed kinds under a Y + b (B - L), all to be one number
    kinds = [(F(1, 6), F(1, 3)), (F(-2, 3), F(-1, 3)), (F(1, 3), F(-1, 3)), (-H, F(-1)), (F(1), F(1)), (F(0), F(1))]
    a = np.array([[float(k[0] - kinds[0][0]), float(k[1] - kinds[0][1])] for k in kinds[1:]])
    none = np.linalg.matrix_rank(a) == 2
    own = {"up": 3 * F(2, 3), "down": 3 * F(1, 3), "electron": 3, "neutrino": 0}
    if mu("o12"):
        alike = False
    ok = alike and least == (2, 1) and whole["e"] == whole["nu_tau"] == -1 and alone == {"e": 1, "nu_tau": -1} and none
    return ok, ("lines that may cross a(n)'s plane alone carry (2, 1) of (ours, kinds): lanes %s; the electron and the "
        "heavy "
                "half alike, to the sense; a line of kinds alone would tell them, %s; no magnetism of the known charges "
                "gives each kind three lanes (light's own with three steps: %s)" % (
                    ", ".join("%s %d" % x for x in whole.items()), alone, ", ".join("%s %s" % x for x in own.items())))


# ---------------------------------------------------------------------------------------- the second light
def o13():
    grav = 6.67430e-11 * 1.66053907e-27 ** 2 / (1.054571817e-34 * 2.99792458e8)
    far = 1.6e-13 * grav
    ti, pt = (22, 47.867, 25.92), (78, 195.084, 117.12)
    d_el, d_n = ti[0] / ti[1] - pt[0] / pt[1], ti[2] / ti[1] - pt[2] / pt[1]
    lim = lambda sc: VEV * math.sqrt(sc / (2 * math.sqrt(1e-12 / 3))) / 1e3       # TeV, value that breaks kinds
    full, seven = lim(.5), brentq(lambda s: lim(s) - 7, 1e-6, .5)
    ten = brentq(lambda s: lim(s) - 10, 1e-6, .5)
    s12, s13, s23, dl = math.sqrt(.307), math.sqrt(.0217), math.sqrt(.533), 1.21 * math.pi
    c12, c13, c23, x = math.sqrt(.693), math.sqrt(1 - .0217), math.sqrt(.467), np.exp(1j * dl)
    ue = np.array([c12 * c13, s12 * c13, s13 / x])
    um = np.array([-s12 * c23 - c12 * s23 * s13 * x, c12 * c23 - s12 * s23 * s13 * x, s23 * c13])
    amp = (um.conj() * ue * np.array([0, 7.6e-5, 7.6e-5 + 2.445e-3])).sum() / (80.37e9) ** 2
    loop = 3 * AL / (32 * math.pi) * abs(amp) ** 2
    e2 = 4 * math.pi * AL
    weak = {g: 1 - (1 + e2 / (4 * g * g)) ** -.5 for g in (.31, 1., 3.54)}        # charge of the proton there
    if mu("o13"):
        full *= 2
    ok = near(d_el, -d_n, .02) and 5e-52 < far < 2e-51 and 120 < full < 200 and 5e-4 < seven < 2e-3
    ok &= 1e-56 < loop < 1e-53 and .005 < weak[1.] < .02
    return ok, ("a second light without weight at home: at most %.0e of a full charge, %.0e of our light; made heavy "
        "by a "
                "value: over %.0f TeV whatever the tilt of our charged kinds, or a tilt under %.0e at 7, %.0e at 10 "
                "TeV; our "
                "muon by known law and the neutrinos' weights: %.0e in the rate; at a(n) the proton's charge is %s "
                "lower "
                "for a second light of strength 0.31, 1, 3.5" % (
                    far, far / AL, full, seven, ten, loop, ", ".join("%.1f %%" % (100 * v) for v in weak.values())))


# ---------------------------------------------------------------------------------------- gravity
def o14():
    spin = [h - s for h in (2, -2) for s in (.5, -.5)]                          # along the line of flight
    never = min(abs(x) for x in spin) > .5
    lightway = min(abs(h - s) for h in (1, -1) for s in (.5, -.5)) <= .5
    out = {}
    for M in (1.6e9, 4e10):                                                     # GeV
        out[M] = [HB * 1536 * math.pi ** 3 * M ** 4 / m ** 5 / YR for m in (.01, .1, 1.)]
    habit = {M: 174.1 * (174.1 / M) ** 2 / .1 for M in out}
    lives = {M: 1 / (free(.1) * ways(.1) * t * t) / YR for M, t in habit.items()}
    eaten = 1 / .054 / (16 * math.pi ** 2) ** 2                                
        # HALF's swallowing at 100 MeV, one more round
    rest = [1 / (eaten * (.1 / M) ** 4) / YR for M in (1e4, 1.6e9)]
    if mu("o14"):
        never = not never
    ok = never and lightway and rest[0] > 1e14 and out[1.6e9][1] > 1e13 \
        and 1e-11 < habit[1.6e9] < 1e-10 and habit[4e10] < 1e-13
    return ok, ("into an electron and one quantum of gravity: never, by spin; contacts at the bulk's own scale, 10, "
        "100, 1,000 "
                "MeV: %s years at the largest l, %s at the smallest; a rule that is only a habit, broken by (Higgs "
                "value / "
                "scale)^2: tilt %.0e, %.0e at 100 MeV, so %.0e, %.0e years; what the "
                "tie by twos leaves open on a proton: %.0e years at 10 TeV, %.0e at the bulk's scale" % (
                    ", ".join("%.0e" % x for x in out[1.6e9]), ", ".join("%.0e" % x for x in out[4e10]),
                    habit[1.6e9], habit[4e10], lives[1.6e9], lives[4e10], rest[0], rest[1]))


def o15():
    n, L, b = 8001, 40., 1.2
    y = np.linspace(-L, L, n)
    h = y[1] - y[0]
    pot = b * b - b * (b + 1) / np.cosh(y) ** 2
    e = eigh_tridiagonal(2 / h ** 2 + pot, -np.ones(n - 1) / h ** 2, select="i", select_range=(0, 1))[0]
    first = math.sqrt(e[1]) * HEAVY / 1e3
    want = math.sqrt(2 * b - 1) * HEAVY / 1e3
    if mu("o15"):
        want /= 100
    ok = abs(e[0]) < 1e-3 and near(first, want, .01) and first * 1e6 / MMU > 1e4
    return ok, ("the first moving state of a kind held with 1.2 weighs %.1f TeV (exact %.1f), %.0e muons" % (
        first, want, first * 1e6 / MMU))


# ---------------------------------------------------------------------------------------- both ways out
EAT = {10: 4.9e3, 100: .054, 1000: 5.7e-6}                                      # s, half_876.tsv
WAYS = {"electron": (1, -2, 0), "opposite": (0, 0, 2)}                          # what it costs: ours, kinds, lights


def pays(ties, cost):
    """can whole numbers of the ties add up to the cost?"""
    return any(tuple(sum(k * t[i] for k, t in zip(ks, ties)) for i in range(3)) == cost
               for ks in itertools.product(range(-12, 13), repeat=len(ties)))


def bars():
    half, el, op = (F(0), -1, 1), (F(-1), 1, 1), (F(0), -1, -1)                 # ours, kinds, lights
    alike = lambda f: (f(half) == f(el), f(half) == f(op))
    return {"thirds": alike(lambda c: c[1] % 3), "lanes": alike(lambda c: 2 * c[0] + c[1]),
            "lanes, kinds alone": alike(lambda c: c[1]), "kinds": alike(lambda c: (c[0], c[1])),
            "count": alike(lambda c: c[2]), "kinds and count": alike(lambda c: c)}


def o17():
    b = bars()
    ok = b["thirds"] == (False, True) and b["lanes"] == (True, True) and b["lanes, kinds alone"] == (False, True)
    ok &= b["kinds"] == (False, True) and b["count"] == (True, False) and b["kinds and count"] == (False, False)
    sets = {"ones": [(1, -2, 0), (0, 0, 3)], "twos; count by threes": [(2, -4, 0), (0, 0, 3)],
            "twos; count by twos": [(2, -4, 0), (0, 0, 2)], "ones with one of the count; "
            "threes": [(1, -2, 1), (0, 0, 3)]}
    out = {k: (not pays(t, WAYS["electron"]), not pays(t, WAYS["opposite"])) for k, t in sets.items()}
    ok &= list(out.values()) == [(False, True), (True, True), (True, False), (True, True)]
    lim = {m: (math.sqrt(t / SKY), math.sqrt(t / QUIET)) for m, t in EAT.items()}
    term = {M: 174.1 ** 2 / M for M in (1.6e9, 4e10)}                           # GeV: Higgs value squared over the scale
    left = {M: EAT[100] / (x / .1) ** 2 for M, x in term.items()}
    if mu("o17"):
        out["ones"] = (True, True)
        ok &= out["ones"] == (False, True)
    ok &= near(lim[100][0], 4e-10, .1) and all(v > 100 * .45e-9 for v in term.values()) and max(left.values()) < 100 * YR
    return ok, ("alike to (electron, neutrino's opposite)? %s; barred by ties %s; tilt towards the opposite at the "
        "most: %s; "
                "a habit broken at the bulk's scale leaves a term of %.0f and %.1f keV there, so %.0f days and %.0f "
                "years "
                "at 100 MeV, and the same for our neutrinos at home, seen under 0.45 eV" % (
                    b, out, "; ".join("%d MeV %.0e, %.0e" % ((m,) + v) for m, v in lim.items()), term[1.6e9] * 1e6,
                    term[4e10] * 1e6, left[1.6e9] / 86400, left[4e10] / YR))


# ---------------------------------------------------------------------------------------- page, table
def rows():
    t = [("candidate", "bars the way into an electron?", "bars the way into the electron neutrino's opposite?",
          "our muon kept?", "our neutrinos free?", "our quarks change?", "for good or slow", "how sure", "checks"),
         ("(a) depth in our plane", "no: touch 0.15 to 2e-3 at the least, 1e-15 asked", "no: the same room",
          "from a heavy field of 33 to 64 TeV on", "yes", "yes", "slow only", "computed", "o7 o8 o9"),
         ("(b) thirds of a turn about the walls' diagonal", "yes, if kinds are such turns", "no", "yes",
          "only if they alone feel one wall apart", "no, and they do", "for good", "exact given the reading",
          "o10 o11 o17"),
         ("(c) magnetic filling, lanes", "no", "no", "no", "-", "-", "-", "exact", "o12 o17"),
         ("(d) kinds as the bulk's second light", "yes, if the tie goes by twos or more", "no",
          "in practice: value over 160 TeV or little tilt", "yes: the charge is broken here", "yes, it passes them by",
          "for good at a(n); slow here", "exact given the second light", "o1 o2 o3 o4 o13 o17"),
         ("(e) the hand", "no", "no", "no", "-", "-", "-", "exact", "o3 o5"),
         ("(f) a turned sign is another cell", "no", "no", "no", "-", "-", "-", "deduced", "o1"),
         ("(g) the count as a light of its own", "no", "yes, if its tie goes by threes or more", "not needed",
          "yes", "yes", "for good", "exact given that light", "o2 o17"),
         ("(d) and (g) together", "yes", "yes", "in practice", "yes", "yes", "for good at a(n)", "exact given both "
             "lights",
          "o2 o17"),
         ("a habit only, broken by gravity at the bulk's scale", "at the edge", "no: 17 days to 30 years at 100 MeV",
          "yes", "yes", "yes", "slow", "estimate", "o14 o17")]
    t.append(("weight, MeV", "years, three light ones, tilt 1e-12", "years, by light, tilt 1e-12",
              "tilt to the electron, 1e10 years", "the same, quiet body", "tilt to the opposite: 1e10 years; quiet body",
              "years, contacts at 1.6e6; 4e7 TeV", "how sure", "checks"))
    for m in (.01, .1, 1.):
        eat = EAT[round(m * 1e3)]
        t.append(("%g" % (m * 1e3), "%.0e" % (1 / (free(m) * ways(m) * 1e-24) / YR),
                  "%.0e" % (1 / (free(m) * by_light(m) * 1e-24) / YR), "%.1e" % asked(m, SKY), "%.1e" % asked(m, QUIET),
                  "%.0e; %.0e" % (math.sqrt(eat / SKY), math.sqrt(eat / QUIET)),
                  "; ".join("%.0e" % (HB * 1536 * math.pi ** 3 * M ** 4 / m ** 5 / YR) for M in (1.6e9, 4e10)),
                      "estimate",
                  "o6 o14 o17"))
    t.append(("kind", "ours", "kinds", "at a(n)", "lanes on a (2, 1) line", "-", "-", "exact", "o1 o12"))
    for k, c in OURS.items():
        t.append((k, str(c[0]), str(c[1]), str(there(c)), str(2 * c[0] + c[1]), "-", "-", "exact", "o1 o12"))
    return t


def o16():
    page, tab = os.path.join(HERE, "..", "OWN-879.md"), \
        os.path.join(HERE, "..", "OWN-879.tsv")
    if not (os.path.exists(page) and os.path.exists(tab)):
        return False, "page or table missing"
    text = unlit(open(page, encoding="utf-8").read()).rstrip("\n").split("\n")
    wide = [i + 1 for i, x in enumerate(text) if len(x) > (121 if not mu("o16") else 60) and not x.startswith("|")]
    same = unlit(open(tab, encoding="utf-8").read()) == "\n".join("\t".join(r) for r in rows()) + "\n"
    last = " ".join(text).split("**For M, in plain words**")[-1].split()
    ok = len(text) <= 118 and not wide and same and all(len(r) == 9 for r in rows()) and len(last) <= 190
    return ok, "%d lines, too wide: %s; table as computed: %s; last part %d words" % (len(text), wide or "none", same,
                                                                                    len(last))


CHECKS = [o1, o2, o3, o4, o5, o6, o7, o8, o9, o10, o11, o12, o13, o14, o15, o16, o17]


def main():
    global MUT
    t0 = time.time()
    if "--tsv" in sys.argv:
        with open(os.path.join(HERE, "..", "OWN-879.tsv"), "w", encoding="utf-8") as f:
            f.write("\n".join("\t".join(r) for r in rows()) + "\n")
        return 0
    if "--mutants" in sys.argv:
        missed = 0
        for f in CHECKS:
            MUT = f.__name__
            caught = not f()[0]
            missed += not caught
            print("%-4s broken copy %s" % (MUT, "caught" if caught else "MISSED"))
        MUT = None
        print("%d of %d caught, %.0f s" % (len(CHECKS) - missed, len(CHECKS), time.time() - t0))
        return 1 if missed else 0
    bad = 0
    for f in CHECKS:
        ok, text = f()
        bad += not ok
        print("%-4s %s  %s" % (f.__name__, "ok " if ok else "BAD", text))
    print("%d of %d checks pass, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
