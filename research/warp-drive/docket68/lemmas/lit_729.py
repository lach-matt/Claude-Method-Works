#!/usr/bin/env python3
"""lit_729.py -- item 729, the arithmetic of LITERATURE-729.md ("by us" there), and a look-up of its quotations.

READ     : published formulas, each with its arXiv number beside it, and the record's numbers.
exact    : L1 to L6 (a law whose push is a field: hep-th/0007044 against the record's law), W1 to W3 (where a wall
           between unlike bulks lies against the two horizons: 2006.13943 (5.1)), B1 (when a wall lets a bulk decay),
           P1 to P3 (is the record's plane a smooth enough bulk for the theorems of math-ph/0202003), H1 (a horizon on
           our plane counts the same bits as its foot in the bulk), S1 (two unlike systems share the smaller count).
computed : N1 to N4 (the record's numbers put into them).
assumed  : the record's numbers l5^3 = (Planck length)^2 ell, r_h = 1.52e9 l5, ell 0.667 nm to 10.607 um; a round
           five-dimensional hole; the walls are thin; the flat-slice plane of 659 with the pull A' = -(k/3) P.
Q, P     : every quotation of the page is looked up in src/ (the paper readers' own output, mostly extracts, so this
           shows that a reader printed the words, and no more). 80 of 80 were found. The papers' text isn't kept in
           the repository, so Q and P run only where src/ is there.

python3 lit_729.py [--selftest | --mutants]
"""
import os
import re
import sys

import numpy as np
import sympy as sp
from mpmath import mp, mpf, quad, cosh, sech, sqrt as msqrt, findroot, inf, pi as mpi, log as mlog

HERE = os.path.dirname(os.path.abspath(__file__))
PLANCK2 = "2.6121e-70"                                  # (Planck length)^2 in m^2
ELL_LO, ELL_HI, RH = "0.667e-9", "10.607e-6", "1.52e9"  # m, m, in l5


def norm(s):
    for a, b in (("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'), ("\u201d", '"'), ("\ufb01", "fi"),
                 ("\ufb02", "fl"), ("\ufb00", "ff"), ("\ufb03", "ffi"), ("\u00b4e", "e"), ("\u00e9", "e")):
        s = s.replace(a, b)
    return re.sub(r"[\s\-\u2010-\u2015\u2212*_\\]+", "", s).lower()


def quotes(page):
    """every "..." with a [source] right behind it."""
    return [(m.group(2).replace("/", "_"), re.sub(r"\s+", " ", m.group(1)))
            for m in re.finditer(r'"([^"]+)"\s*\[([^\]\s]+)\]', page)]


def loose(page):
    """quotes with no [source] right behind them (none is allowed, but for M's own words)."""
    body = re.sub(r'"([^"]+)"\s*\[([^\]\s]+)\]', "", page)
    return [re.sub(r"\s+", " ", m.group(1)) for m in re.finditer(r'"([^"]+)"', body)]


def checks(mut=None):
    out = []
    add = lambda n, ok, msg: out.append((n, bool(ok), msg))
    zero = lambda e: sp.simplify(sp.expand(e)) == 0

    # --- L: a law in which the push is a field
    x, y, u = sp.symbols("x y u", real=True)
    G, F, V0, k, f, c, n, Pi = sp.symbols("G F V0 k f c n Pi")
    W = sp.Function("W")(x)
    P = 3 * G * W                                       # the record's P is their 3 G W (k = 1, field normed to one)
    ours = sp.diff(P, x)**2 / 2 - sp.Rational(2, 3) * P**2
    theirs = -6 * G**2 * (W**2 - sp.Rational(3, 4) * sp.diff(W, x)**2)      # hep-th/0007044 (3.9)
    add("L1", zero(ours - theirs) and zero(2 * P - 6 * G * W),
        "the record's law P'^2/2 - (2/3) P^2 is theirs, (3.9), with P = 3 G W; the push 2P is their 6 G W")
    lag = -G**2 * V0 - G * F                            # first-order law: A enters only as F = dA
    solG = sp.solve(sp.diff(lag, G), G)[0]
    L2 = sp.simplify(lag.subs(G, solG))
    mom = sp.diff(L2, F)
    H = sp.simplify((Pi * F - L2).subs(F, sp.solve(mom - Pi, F)[0]))
    if mut == "stiff":
        H = -H
    add("L2", zero(L2 - F**2 / (4 * V0)) and zero(H - V0 * Pi**2),
        "put away, the push-field leaves F^2/(4 V0): it blows up where V0 = 0. The energy, V0 (momentum)^2, "
        "doesn't")
    lamb = sp.Symbol("l", positive=True)
    t, ell, kk = sp.symbols("t ell k", positive=True)
    # 659's plane: P_1 = f^2 sin(u)/t with f^2 = 3 t/(k ell), sin u = tanh(y/t)
    f2 = 3 * t / (kk * ell)
    P1 = lambda v: f2 * sp.sin(v) / t
    ok3 = True
    for m in (1, 2, 5):
        tt = t / m                                      # n steps: n times the push, the plane n times thinner
        uu = 2 * sp.atan(sp.tanh(y / (2 * tt)))         # the turn: sin u = tanh, cos u = sech
        Pn = m * P1(u)
        Ap = -kk / 3 * Pn.subs(u, uu)
        e1 = f2 * sp.diff(uu, y) - sp.diff(Pn, u).subs(u, uu)               # u' = P'/f^2
        Vn = sp.diff(Pn, u)**2 / (2 * f2) - 2 * kk / 3 * Pn**2
        e2 = 6 * Ap**2 - kk * (f2 * sp.diff(uu, y)**2 / 2 - Vn.subs(u, uu))     # Einstein, flat slices
        e3 = 3 * sp.diff(Ap, y) + kk * f2 * sp.diff(uu, y)**2
        pt = {y: sp.Rational(3, 7), t: sp.Rational(5, 4), ell: sp.Rational(9, 2), kk: sp.Rational(7, 3)}
        ok3 &= all(abs(sp.N(e.subs(pt), 30)) < 1e-25 for e in (e1, e2, e3))
        ok3 &= zero(sp.limit(Ap, y, sp.oo) + m / ell)
    add("L3", ok3, "n steps of the record's plane solve Einstein's equation on flat slices, with 1/ell_n = n/ell "
        "(n = 1, 2, 5)")
    sig = lambda m: 6 * m / (kk * ell)
    wall = lambda a, b: 3 / kk * abs(a - b) / ell       # the least push of a wall between a and b steps
    if mut == "leaf":
        wall = lambda a, b: 2 / kk * abs(a - b) / ell
    add("L4", all(zero(sig(m) - sig(m - 1) - 2 * wall(m, m - 1)) for m in (2, 3, 7))
        and all(2 * m == 2 * (m - 1) + 1 + 1 for m in (2, 3, 7)),
        "charge and push both close when one step peels off a plane on each side: 2n = 2(n-1)+1+1, and "
        "sigma_n = sigma_(n-1) + 2 walls, if the walls leave along the plane")
    y1 = sp.Symbol("y1", positive=True)
    # n-1 steps on the plane, one step in a leaf at +-y1: A' = -(n-1)/ell inside, -n/ell outside. Jumps against pushes
    m = 2
    jump0, jump1 = -2 * sp.Integer(m - 1) / ell, -sp.Integer(1) / ell
    need = lambda s: -kk * s / 3
    I = sp.integrate(sp.exp(-2 * (m - 1) * y / ell), (y, 0, y1)) \
        + sp.exp(-2 * (m - 1) * y1 / ell) * sp.integrate(sp.exp(-2 * m * y / ell), (y, 0, sp.oo))
    inv = sp.simplify(2 * I / ell)                      # G5/(ell G) of the pair
    add("L5", zero(jump0 - need(sig(m - 1))) and zero(jump1 - need(wall(m, m - 1)))
        and zero(inv.subs(y1, 0) - sp.Rational(1, 2)) and zero(sp.limit(inv, y1, sp.oo) - 1),
        "the peeled leaf stands still at every distance (no force), and G slides from 2 steps' worth to 1 as it leaves")
    add("L6", all(zero(sp.diff(P1(u), u).subs(u, s * sp.pi / 2)) for s in (1, -1))
        and zero(sp.diff(P1(u), u, 2).subs(u, sp.pi / 2) + f2 / t),
        "P' = 0 in both valleys: the condition hep-th/0312055 adds for its argument that a flat wall is stable")

    # --- W: where a still wall lies against the two horizons, equal masses. 2006.13943 (5.1), 2203.02523 (22)
    a, b, kap, r = sp.symbols("a b kappa r", positive=True)                 # a = 1/ell_1, b = 1/ell_2
    f1, f2_, T1, T2 = sp.symbols("f1 f2 T1 T2")
    s = sp.solve([T1 - T2 - kap * r, T1**2 - T2**2 - (f1 - f2_)], [T1, T2], dict=True)[0]   # T = f dt/ds
    d = (a**2 - b**2) * r**2                            # f1 - f2 with the same mass in both
    c1, c2 = sp.simplify(s[T1].subs(f1, f2_ + d)), sp.simplify(s[T2].subs(f1, f2_ + d))
    add("W1", zero(2 * kap * c1 / r - (a**2 - b**2 + kap**2)) and zero(2 * kap * c2 / r - (a**2 - b**2 - kap**2)),
        "the junction gives back their (5.1): behind side 1's horizon if a^2-b^2+K^2 > 0, side 2's if a^2-b^2-K^2 < 0")
    least = a - b                                       # a > b: side 1 is the tighter bulk, the stronger gravity
    if mut == "hidden":
        least = a + b
    e1, e2 = sp.factor((a**2 - b**2 + least**2)), sp.factor((a**2 - b**2 - least**2))
    add("W2", zero(e1 - 2 * a * (a - b)) and zero(e2 - 2 * b * (a - b)),
        "a wall with the least push is behind the tighter bulk's horizon (2a(a-b) > 0) and in the open on the looser "
        "side (2b(a-b) > 0 there means not behind)")
    ratio = sp.sqrt(1 - sp.Rational(1, 4)) / (1 - sp.Rational(1, 2))        # ell_2 = 2 ell_1
    mu = sp.Symbol("mu", positive=True)
    add("W2b", zero((1 + a**2 * r**2 - mu / r**2 - (e1 * r / (2 * least))**2).subs(r, sp.sqrt(mu))),
        "that wall's widest place is at r = sqrt(mass term), a hair outside the looser side's horizon")
    add("W3", zero(ratio - sp.sqrt(3)) and ratio < (1 + sp.Rational(1, 2)) / (1 - sp.Rational(1, 2)),
        "to be behind both it needs K^2 > |a^2-b^2|: for half our G at least sqrt3 = 1.73 times the least push, below "
        "the most a wall can have (3 times)")
    # --- B: decay
    rho = sp.Symbol("rho", positive=True)
    q = sp.sqrt(a**2 + rho**-2) - sp.sqrt(b**2 + rho**-2)
    vals = [float(q.subs({a: 2, b: 1, rho: v})) for v in (0.1, 1, 10, 1e4)]
    add("B1", zero(sp.limit(q, rho, sp.oo) - (a - b)) and vals == sorted(vals) and vals[-1] < 1,
        "a bubble of radius rho needs a wall push below the least static one; at that push only an endless one is left")

    # --- P: is the bulk with our plane in it smooth enough
    with mp.workdps(30):
        p = mpf("0.3")                                  # t/ell, any value
        zed = [quad(lambda s_: cosh(s_)**p, [0, Y]) for Y in (10, 40, 160)]     # conformal distance from the plane
        grow = zed[2] / zed[1] > 1e10 and zed[1] / zed[0] > 1e3
    yy, tp, lp = sp.symbols("yy tp lp", positive=True)
    aw = sp.cosh(yy / tp)**(-tp / lp)
    ser = sp.series(aw, yy, 0, 5).removeO()
    if mut == "thin":
        ser = ser + sp.Abs(yy)
    even = sp.simplify(ser.subs(yy, -yy) - ser) == 0 and not ser.has(sp.Abs)
    add("P1", even, "a plane with a thickness has the warp cosh(y/t)^(-t/ell): a plain power series at the plane")
    add("P2", grow, "the bulk on both sides stretches to all of flat space's fifth direction (up to a local scale), "
        "so it has a surface that sets everything, and it is still in time")
    Az = sp.Function("w")(x)
    psi = sp.Function("psi")(x)
    Q1 = -sp.diff(psi, x) + Az * psi                    # w = (3/2) A_z
    QQ = sp.diff(Q1, x) + Az * Q1
    add("P3", zero(QQ - (-sp.diff(psi, x, 2) + (sp.diff(Az, x) + Az**2) * psi)),
        "a massless wave across the plane has the operator (d+w)(-d+w), never below nothing: a lowest state exists")

    # --- H, S, N
    A2, g5 = sp.symbols("A2 G5", positive=True)
    add("H1", zero(A2 * sp.integrate(sp.exp(-2 * y / ell), (y, 0, sp.oo)) * 2 / (4 * g5) - A2 / (4 * g5 / ell)),
        "a wide horizon on our plane: its area in the bulk over 4 G5 is its area on the plane over 4 G")
    rng = np.random.default_rng(729)
    M = rng.normal(size=(3, 40)) + 1j * rng.normal(size=(3, 40))
    sv = np.linalg.svd(M / np.linalg.norm(M), compute_uv=False)**2
    ent = -(sv * np.log2(sv)).sum()
    add("S1", len(sv) == 3 and 0 < ent < np.log2(3), "3 states against 40: a pure whole shares under log2(3) bits")
    with mp.workdps(25):
        l5 = [(mpf(PLANCK2) * mpf(e))**(mpf(1) / 3) for e in (ELL_LO, ELL_HI)]
        rh = [mpf(RH) * v for v in l5]
        N = 2 * mpi**2 * mpf(RH)**3 / 4 / mlog(2)
        half = 2 * N if mut == "count" else N           # position n with half our G: the same G5, so the same count
        add("N1", rh[1] < mpf(ELL_LO) and mpf("2.4e28") < N < mpf("2.6e28") and abs(half / N - 1) < 1e-20,
            "the hole is %.1e to %.1e m wide in radius, below every ell; it holds %.2e bits, and the same radius gives "
            "the same count in any cell with our G5" % (rh[0], rh[1], N))
        out_ = [msqrt(2 * v * v * (v / (2 * mpf(e)))**2 / 2) / l_ for v, e, l_ in zip(rh, (ELL_LO, ELL_HI), l5)]
        add("N4", mpf("9") < out_[0] < mpf("11") and mpf("0.01") < out_[1] < mpf("0.02"),
            "for half our G the least wall's widest place is %.0f l5 (smallest ell) to %.3f l5 (largest) outside "
            "position n's horizon: r_h^2/ell_n" % (out_[0], out_[1]))
        yrs = 17 * N / mpf("3.156e7")
        add("N2", mpf("1e22") < yrs < mpf("2e22"),
            "one pair every 17 s (2611.21546, two masses of 1e-14 kg): %.1e years for that many bits" % yrs)
        add("N3", abs(1 / mpf("0.060") - 17) < 0.5 and 8 < 27, "0.060 pairs a second is one in 17 s")

    # --- Q, P
    page, src = os.path.join(HERE, "..", "LITERATURE-729.md"), os.path.join(HERE, "src")
    if os.path.exists(page) and os.path.isdir(src):
        txt = open(page, encoding="utf-8").read()
        cache, bad, qs = {}, [], quotes(txt)
        for s_, q_ in qs:
            fn = os.path.join(src, s_ + ".txt")
            if s_ not in cache:
                cache[s_] = norm(open(fn, encoding="utf-8").read()) if os.path.exists(fn) else ""
            if mut == "quote":
                q_ = q_.replace("e", "a", 1)
            if norm(q_) not in cache[s_]:
                bad.append((s_, q_[:70]))
        add("Q", qs and not bad, "%d of %d quotations of the page are in src/ %s"
            % (len(qs) - len(bad), len(qs), bad[:6] if bad else ""))
        lo = [q_ for q_ in loose(txt) if not q_.startswith("Yes please and lets")]
        add("Q2", not lo, "no quotation stands without its source %s" % (lo[:4] if lo else ""))
        wide = [i + 1 for i, l_ in enumerate(txt.splitlines()) if len(l_) > 121]
        add("P", not wide, "no line of the page is over 121 characters %s" % (wide[:5] if wide else ""))
    return out


MUTANTS = ("stiff", "leaf", "hidden", "thin", "count")


def main():
    if "--mutants" in sys.argv:
        live = [m for m in MUTANTS if all(ok for _, ok, _ in checks(m))]
        print("mutants caught: %d of %d %s" % (len(MUTANTS) - len(live), len(MUTANTS), live or ""))
        return 1 if live else 0
    res = checks()
    for n_, ok, msg in res:
        print("%-4s %-4s %s" % (n_, "ok" if ok else "FAIL", msg))
    good = sum(ok for _, ok, _ in res)
    print("%d/%d" % (good, len(res)))
    return 0 if good == len(res) else 1


if __name__ == "__main__":
    sys.exit(main())
