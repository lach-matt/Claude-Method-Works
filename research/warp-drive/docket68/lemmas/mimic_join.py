#!/usr/bin/env python3
"""mimic_join.py -- item 687: two different geometries that mimic each other, and how sharing becomes an opening.

M, 687: "Entanglement happens not between the same geometry in two positions, but two different geometries that mimic
each other"; and, on the line "Nothing yet shows how sharing becomes an opening", to look at elements 119 to 122.

  J1 (computed, exact) Whatever is entangled mimics.  In any whole state of two systems the two sides have the same list
     of weights, whatever they are made of and however big each is (Schmidt).
  J2 (computed, exact) In a still whole (685) only levels that match can be shared, up to one rate between the clocks:
     (a H1 - b H2)|W> = 0 has a part for each pair with a E = b E'.  No match, nothing shared.  Nothing else about the
     two has to agree.  97: "Clock synchronizing doesn't need the relative time to match at both positions".
  J3 (computed, exact) Different geometries can match in every level.  Two four-dimensional boxes, of the kind found by
     Schiemann and by Conway and Sloane, sound every note alike and are not the same box (counted here to norm 60).  In
     three dimensions and fewer there is no such pair (READ, 2110.09457); four is the first.
  J4 (computed, exact) Hydrogen has such a mimic.  Its bound levels go, one for one and in the same numbers, n^2 at each,
     with those of free motion on a three-dimensional sphere, n^2 - 1 (Fock 1935).
  J5 (computed, exact) So do two holes that hold the same N bits in worlds of different gravity.  In five flat dimensions
     S = c G^(1/2) E^(3/2), and one rate, (G1/G2)^(1/3), carries the whole of one curve onto the other.  Their sizes
     differ by (G2/G1)^(1/3).  So the two faces of a corridor need not be the same size.  They need the same N (240; V6
     of arrival_small, 338).  Such a hole is ours in its own units; what makes the worlds differ is a second scale, the
     bend l.  Then the rate still works for the whole curve if l goes as the size.  If not, or if the laws are quite
     unlike, it works to one bit within T sqrt(2 ln 2 / |1/C1 - 1/C2|) of the matched energy, C the heat capacities: for
     a hole of four flat dimensions with one of five, 2.9 T sqrt(S), as wide as a hole's own spread.
  J6 (computed, exact) The bounce between two different worlds.  In bounce_qm's quantum mechanics a falling state, at one
     mass, is F(T + s): it runs to the middle s = 0 and its amount is lost there.  A rising one is F(T - s).  Alone
     neither keeps its amount, and neither can be mended: its deficiency numbers are (1, 0) or (0, 1).  Together they are
     (1, 1), and the mending joins what falls in one to what rises in the other.  It asks nothing about gravity, bend or
     size.  With n states falling and m rising there is a join if and only if n = m, and each join is a one-to-one map U.
  J7 (computed, exact) A fully shared state of N bits is the same thing as such a map: |W> = 2^(-N/2) sum |k>|Uk> gives U
     and U gives |W>.  So the sharing already is what a join needs, state for state.  Shared by half, it is a map on
     2^(N/2) of the 2^N states, and there is no join for the rest.
  J8 (computed, exact) Shared and open are one state seen two ways.  At one value of the bulk's constant the joined state
     is half falling here and half rising there, for ever: still, and shared.  Over a spread of values it goes from
     wholly here to wholly there.  685's stillness, with the opening inside it.
  J9 (computed) Matching is not enough by itself.  Two alike pairs of spins, fully shared: a push on one is not felt by
     the other, however well they match, until something acts on both.  In the atom that is the wall both hollows share;
     in J6 it is the middle.  And alike things can be shared too: that is two spins, and it is ordinary.

WHAT THIS IS NOT.  J6 is the record's own bounce, which rests on 273 and on one mass at a time, carried to two worlds.
That nature takes the shared map as the join is not derived: any one-to-one map would keep the amount, one back into our
own universe as well.  How many bits are shared before, and the draining in the write (686, C8), are where they were.
That two cells are never alike is M's 687 (a cell is its conditions and amounts), with 686's measure: d(x, x) = 1, and a
cell shares nothing with itself.

python3 mimic_join.py [--selftest | --mutants]
"""
import itertools
import math
import os
import sys

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402

MUT = {}
WORDS = ("Entanglement happens not between the same geometry in two positions, but two different geometries that mimic "
         "each other", "Nothing yet shows how sharing becomes an opening")


def bits(p):
    p = np.asarray(p)
    p = p[p > 1e-13]
    return float(-(p * np.log2(p)).sum())


def schmidt(tries=20):
    """J1: a chance whole of a system of 3 states and one of 7: the two sides' weights"""
    rng, worst = np.random.default_rng(687), 0.0
    for _ in range(tries):
        c = rng.normal(size=(3, 7)) + 1j * rng.normal(size=(3, 7))
        c /= np.linalg.norm(c)
        a = np.sort(np.linalg.eigvalsh(c @ c.conj().T))[::-1]
        b = np.sort(np.linalg.eigvalsh(c.T @ c.conj()))[::-1]
        worst = max(worst, abs(a - b[:3]).max(), abs(b[3:]).max())
    return worst


def still(h1, h2, rate=1.0):
    """J2: the most bits a still whole of (H1, H2) can share, rate the ratio of their clocks: the null space of
    H1 - rate H2, each side turned to its own axes first, and its dimension against the matching pairs"""
    rng = np.random.default_rng(5)

    def turned(h):
        q = np.linalg.qr(rng.normal(size=(len(h), len(h))))[0]
        return q @ np.diag(h) @ q.T
    a, b = turned(h1), turned(rate * np.asarray(h2, float))
    val = np.linalg.eigvalsh(np.kron(a, np.eye(len(h2))) - np.kron(np.eye(len(h1)), b))
    null = int((abs(val) < 1e-9).sum())
    levels = {round(x, 9) for x in h1} & {round(rate * x, 9) for x in h2}
    pairs, rank = 0, 0
    for v in levels:
        n, m = sum(abs(x - v) < 1e-8 for x in h1), sum(abs(rate * x - v) < 1e-8 for x in h2)
        pairs, rank = pairs + n * m, rank + min(n, m)
    return null == pairs, math.log2(rank) if rank else None


def boxes(top=60):
    """J3: how many vectors of each norm the two lattices have, and what tells them apart: the inner products among the
    vectors of norm 8 or less"""
    plus = ((4, -1, -4, -4), (-1, 8, 0, -4), (-4, 0, 12, 1), (-4, -4, 1, 16))
    minus = ((4, 2, 2, 5), (2, 8, -3, 2), (2, -3, 12, -2), (5, 2, -2, 16))
    if MUT.get("other_box"):
        minus = ((4, 2, 2, 5), (2, 8, -3, 2), (2, -3, 12, -2), (5, 2, -2, 17))
    out = []
    for g in (plus, minus):
        g = np.array(g)
        inv = np.linalg.inv(g)
        side = [int(math.sqrt(top * inv[i, i])) for i in range(4)]
        v = np.array(list(itertools.product(*[range(-s, s + 1) for s in side])))
        n = ((v @ g) * v).sum(1)
        short = v[(n > 0) & (n <= 8)]
        out.append((round(float(np.linalg.det(g))), np.bincount(n[n <= top], minlength=top + 1).tolist(),
                    sorted((short @ g @ short.T).ravel().tolist())))
    return out[0][0] == out[1][0], out[0][1] == out[1][1], out[0][2] == out[1][2], sum(out[0][1])


def sphere(top=12):
    """J4: at each n, hydrogen's 2l + 1 summed over l < n; and the free motion on the three-sphere of K = n - 1: its
    number, from harmonic polynomials in four variables, and its level K(K + 2)"""
    ok = True
    for n in range(1, top + 1):
        k = n - 1
        def poly(d):
            return math.comb(d + 3, 3) if d >= 0 else 0
        ok &= sum(2 * l + 1 for l in range(n)) == n * n == poly(k) - poly(k - 2) and k * (k + 2) == n * n - 1
    return ok


def holes():
    """J5: five flat dimensions, S = 2 pi^2 r^3/(4 G), E = 3 pi r^2/(8 G): one rate for the whole curve, and the sizes;
    then with a bend, E = 3 pi r^2 (1 + r^2/l^2)/(8 G): the mismatch left over"""
    r, g1, g2, l1, l2, e = sp.symbols("r G1 G2 l1 l2 E", positive=True)
    s = lambda rr, g: sp.pi ** 2 * rr ** 3 / (2 * g)                        # noqa: E731
    en = lambda rr, g: 3 * sp.pi * rr ** 2 / (8 * g)                        # noqa: E731
    size = (g2 / g1) ** sp.Rational(1, 3)
    if MUT.get("same_size"):
        size = sp.Integer(1)
    same_n = sp.simplify(s(size * r, g2) / s(r, g1))
    rate = sp.simplify(en(size * r, g2) / en(r, g1))
    curve = lambda x, g: s(sp.sqrt(8 * g * x / (3 * sp.pi)), g)             # noqa: E731
    whole = sp.simplify(curve(rate * e, g2) / curve(e, g1))
    bend = sp.simplify((1 + size ** 2 * r ** 2 / l2 ** 2) / (1 + r ** 2 / l1 ** 2) - 1)
    tied = sp.simplify(bend.subs(l2, l1 * size))
    lead = sp.simplify(sp.limit(bend / r ** 2, r, 0))
    wide = math.sqrt(2 * math.log(2) / abs(-1 / 2 + 1 / 3))                 # C = -2 S in four dimensions, -3 S in five
    return same_n, sp.powsimp(rate * (g2 / g1) ** sp.Rational(1, 3)), whole, tied, lead, (wide, window(1e4))


def window(s0):
    """J5: how far from the matched energy the bits of a 4D flat hole and a 5D flat hole agree to one bit, in T sqrt S,
    counted from the curves S = S0 (1 + x)^2 and S0 (1 + x)^(3/2) with one rate and one shift matching value and slope"""
    x = np.linspace(-0.3, 0.3, 600001)                                      # the change of energy over (T S0)
    d4, d5 = (1 + x / 2) ** 2, (1 + 2 * x / 3) ** 1.5                       # both have slope 1 at x = 0
    good = x[abs(s0 * (d4 - d5)) < math.log(2)]
    return float((good.max() - good.min()) / 2 * math.sqrt(s0))


def push(link):
    """J9: two spins on each side, the two sides alike and fully shared, with the still whole's own state; the change on
    the far side after a push on this one, with a link between them or with none"""
    x, z, one = np.array([[0, 1], [1, 0.]]), np.diag([1, -1.]), np.eye(2)
    h = np.kron(z, z) + 0.7 * np.kron(x, one) + 0.4 * np.kron(one, x)
    kron = lambda a, b: np.kron(a, b)                                       # noqa: E731
    whole = kron(h, np.eye(4)) + kron(np.eye(4), h) + link * kron(kron(z, one), kron(z, one))
    w = np.eye(4).ravel() / 2
    val, vec = np.linalg.eigh(whole)
    go = vec @ np.diag(np.exp(-1.5j * val)) @ vec.T
    far = kron(np.eye(4), kron(z, one))

    def seen(state):
        out = go @ state
        return float((out.conj() @ far @ out).real)
    kick = kron(kron((one + 1j * x) / 2 ** 0.5, one), np.eye(4))
    # the push is told apart from none by the far side's answer, after its own spins have been set by a first look
    look = kron(np.eye(4), kron((one + z) / 2, one))
    first = look @ w
    first = first / np.linalg.norm(first)
    return abs(seen(kick @ first) - seen(first))


def join():
    """J6: the record's exact solutions as running waves; the deficiency numbers of each world alone; and a stepwise
    model, n states falling in one world on one clock and m rising in the other on another"""
    y, k, lam, t, s = sp.symbols("Y k Lambda T s", positive=True)
    psi = sp.exp(sp.I * ((3 / k) * (lam * y ** 2 / 2 - 3 * y) + lam * t))       # bounce_qm Q3, at one k > 0
    fall = sp.simplify(psi / sp.exp(-9 * sp.I * y / k) / sp.exp(sp.I * lam * (t + 3 * y ** 2 / (2 * k))))
    ham = sp.I * k / (3 * y) * sp.diff(psi, y) - 3 / y * psi                    # H_S at one k, on exp(i k xi)
    schro = sp.simplify((sp.I * sp.diff(psi, t) - (-ham if MUT.get("sign") else ham)) / psi)
    # a falling wave obeys i dF/dT = i dF/ds on s > 0: the solutions of +-i are exp(+-s)
    number = [int(sp.integrate(sp.exp(2 * q * s), (s, 0, sp.oo)).is_finite) for q in (1, -1)]
    out = {}
    for n, m in ((3, 3), (3, 2), (2, 3)):
        out[(n, m)] = steps(n, m)
    return fall, schro, number, out


def steps(n, m, long=6):
    """n rows of cells that step towards the middle, m that step away; the best join; is the step one-to-one?"""
    rng = np.random.default_rng(1)
    u = np.linalg.qr(rng.normal(size=(max(n, m),) * 2) + 1j * rng.normal(size=(max(n, m),) * 2))[0][:m, :n]
    d1, d2 = n * long, m * long
    a = np.zeros((d1 + d2, d1 + d2), complex)
    for i in range(n):
        for j in range(1, long):
            a[i * long + j - 1, i * long + j] = 1                           # falls one cell nearer
    for i in range(m):
        for j in range(long - 1):
            a[d1 + i * long + j + 1, d1 + i * long + j] = 1                 # rises one cell further
        for q in range(n):
            a[d1 + i * long, q * long] = u[i, q]                            # the middle: U
    inner = [i * long + j for i in range(n) for j in range(long)] + [d1 + i * long + j for i in range(m)
                                                                     for j in range(long - 1)]
    keeps = np.allclose((a.conj().T @ a)[np.ix_(inner, inner)], np.eye(len(inner)))
    into = [i * long + j for i in range(n) for j in range(long - 1)] + list(range(d1, d1 + d2))
    back = np.allclose((a @ a.conj().T)[np.ix_(into, into)], np.eye(len(into)))
    return keeps and back


def maps(n=4):
    """J7: a map on n bits, its state, the state's bits and the map read back; then a state shared by half"""
    rng, d = np.random.default_rng(3), 2 ** n
    u = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))[0]
    w = u.T / d ** 0.5                                                      # w[k, j] = <j|U|k> / sqrt d
    p = np.linalg.svd(w, compute_uv=False) ** 2
    back = np.abs(w.T * d ** 0.5 - u).max()
    half = w.copy()
    half[2 ** (n // 2):] = 0
    half *= 2 ** (n / 4)
    q = np.linalg.svd(half, compute_uv=False) ** 2
    return bits(p), back, bits(q), int((q > 1e-12).sum()), d


def views(spread=1.0):
    """J8: the joined state F(T + s) here, F(T - s) there: the share on the far side at T, for one constant (a window
    of it, evenly filled) and for a spread of constants"""
    t = np.linspace(-6, 6, 13)
    x = np.linspace(-40, 40, 160001)
    far = [(1 + math.erf(spread * v)) / 2 for v in t]                       # a bell-shaped packet: what has passed by T
    one = np.exp(1j * 1.7 * x)
    still = [float((abs(one[(x > v - 20) & (x < v)]) ** 2).sum() / (abs(one[abs(x - v) < 20]) ** 2).sum()) for v in t]
    return far, still


def compute():
    text = " ".join(el._item(687).split())
    h = [1.0, 2.0, 2.0, 5.0]
    return {"words": all(w in text for w in WORDS), "schmidt": schmidt(), "boxes": boxes(), "sphere": sphere(),
            "still": [still(h, h), still(h, [2.0, 4.0, 4.0, 10.0], 0.5), still(h, [2.0, 5.0, 7.0]),
                      still(h, [1.5, 3.0, 4.0])],
            "holes": holes(), "join": join(), "maps": maps(), "views": views(), "push": (push(0.0), push(0.5))}


def checks(o):
    r = [("J0", "read", "M's words 687", o["words"])]
    r.append(("J1", "computed, exact", "a system of 3 states with one of 7: the two sides' weights differ by %.0e"
              % o["schmidt"], o["schmidt"] < 1e-12))
    st = o["still"]
    r.append(("J2", "computed, exact", "a still whole's most: alike %.2f bits; alike at half the rate %.2f; two levels "
              "in common %.2f; none in common %s" % (st[0][1], st[1][1], st[2][1], st[3][1]),
              all(v[0] for v in st) and st[0][1] == st[1][1] == 2 and st[2][1] == 1 and st[3][1] is None))
    vol, same, alike, count = o["boxes"]
    r.append(("J3", "computed, exact", "two boxes in four dimensions: one volume %s, the same count at every norm to 60 "
              "(%d vectors) %s, the same shape %s" % (vol, count, same, alike), vol and same and not alike))
    r.append(("J4", "computed, exact", "hydrogen's levels and the three-sphere's, number for number to n = 12: %s"
              % o["sphere"], o["sphere"]))
    same_n, rate, whole, tied, lead, wide = o["holes"]
    r.append(("J5", "computed, exact", "two holes of the same N: bits' ratio %s, rate times (G2/G1)^(1/3) %s, the "
              "whole curve %s; with a bend, off by %s if l goes as the size, else by r^2 (%s); laws of four and five "
              "dimensions agree to one bit within %.2f T sqrt S (counted: %.2f)" % (
                  same_n, rate, whole, tied, lead, *wide),
              same_n == 1 and rate == 1 and whole == 1 and tied == 0 and lead != 0 and abs(wide[0] - wide[1]) < 0.02))
    fall, schro, number, steps_ = o["join"]
    r.append(("J6", "computed, exact", "the record's wave is a running one (%s), solves its equation (%s left over); "
              "the deficiency numbers of a falling world alone %s; a one-to-one join with 3 falling and 3 rising %s, 3 "
              "and 2 %s, 2 and 3 %s" % (fall, schro, tuple(number), steps_[(3, 3)], steps_[(3, 2)], steps_[(2, 3)]),
              fall == 1 and schro == 0 and sorted(number) == [0, 1] and steps_[(3, 3)] and not steps_[(3, 2)]
              and not steps_[(2, 3)]))
    full, back, half, states, d = o["maps"]
    r.append(("J7", "computed, exact", "a map on 4 bits is a state of %.4f bits and is read back to %.0e; by half, %.4f "
              "bits and %d of %d states mapped" % (full, back, half, states, d),
              abs(full - 4) < 1e-9 and back < 1e-12 and abs(half - 2) < 1e-9 and (states, d) == (4, 16)))
    far, one = o["views"]
    r.append(("J8", "computed, exact", "on the far side: over a spread of constants %.4f, %.4f, %.4f; at one constant "
              "%.4f, %.4f, %.4f" % (far[0], far[6], far[-1], one[0], one[6], one[-1]),
              far[0] < 1e-9 and far[6] == 0.5 and far[-1] > 1 - 1e-9 and max(abs(v - 0.5) for v in one) < 1e-4))
    r.append(("J9", "computed", "a push on one of two alike and fully shared sides moves the other by %.0e with no "
              "link, by %.2f with one" % o["push"], o["push"][0] < 1e-12 and o["push"][1] > 0.01))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """other_box: one edge of the second box changed; same_size: the two holes given one radius; sign: a falling wave's
    equation with the wrong sign"""
    caught = 0
    for name, tag in (("other_box", "J3"), ("same_size", "J5"), ("sign", "J6")):
        MUT[name] = True
        bad = [x[0] for x in checks(compute()) if not x[3]]
        MUT.clear()
        caught += tag in bad
        print("  [%s] %s: %s" % ("caught" if tag in bad else "MISSED", name, ", ".join(bad)))
    print("mutants: %d/3" % caught)
    return caught == 3


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
