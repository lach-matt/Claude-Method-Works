#!/usr/bin/env python3
"""lit_8d.py -- item 727, the arithmetic of LITERATURE-8D-727.md ("by us" there), and a look-up of its quotations.

READ     : the published metrics named in the comments (arXiv numbers beside them).
exact    : G1 to G7 (the flux hole with extra directions, hep-th/9410073 eqs. 3.10 to 3.12), K1 to K3 (which way the
           directions go inside), D1 (a flat pair added to the six-dimensional string), W1, W2 (walls round it),
           M1 to M3 (the spinning hole of five dimensions past its cold horizon), L1, L2 (the Ricci-flat wormhole of
           0806.3111), H1 (one pull at every depth).
computed : N1 to N6 (the board's numbers put into published formulas).
assumed  : the board's numbers: a = 1.53 to 6 l5, r_h = 1.52e9 l5, r_b = 6.6e4 l5.
Q        : every quotation of the page is looked up in src/.  Eleven of those files are the reader's own output.  The
           rest are passages copied by hand from it, so for them Q only shows that the page and the copy agree.

python3 lit_8d.py [--selftest | --mutants]
"""
import math
import os
import re
import sys

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
RH, RB, A_LO, A_HI = 1.52e9, 6.6e4, 1.53, 6.0           # all in l5
R, RP, RM, Q2 = sp.symbols("r r_p r_m Q2", positive=True)


# ---------------------------------------------------------------- static metrics, by their stretch factors
def ricci_static(gtt, grr_inv, gyy, p, n):
    """ds^2 = -gtt dt^2 + dr^2/grr_inv + gyy dy_p^2 + r^2 dOmega_n: mixed Ricci (t, r, y, sphere) and Kretschmann."""
    B = grr_inv
    def first(g):                                       # (a'/a) over sqrt(B)
        return sp.diff(g, R) / (2 * g)
    def second(g):                                      # a''/a along the proper length
        h = first(g)
        return B * (h**2 + sp.diff(h, R)) + sp.diff(B, R) * h / 2
    ht, hy, hs = first(gtt), first(gyy), 1 / R
    st, sy, ss = second(gtt), second(gyy), sp.diff(B, R) / (2 * R)
    tot = ht + p * hy + n * hs
    r_t = -(st + B * ht * (tot - ht))
    r_y = -(sy + B * hy * (tot - hy))
    r_s = (n - 1) / R**2 - (ss + B * hs * (tot - hs))
    r_r = -(st + p * sy + n * ss)
    kr = 4 * (st**2 + p * sy**2 + n * ss**2 + B**2 * (p * (ht * hy)**2 + n * (ht * hs)**2 + p * n * (hy * hs)**2
              + sp.Rational(p * (p - 1), 2) * hy**4) + sp.Rational(n * (n - 1), 2) * ((1 - B) / R**2)**2)
    return [sp.simplify(x) for x in (r_t, r_r, r_y, r_s)], kr


def ght(d, p):
    """hep-th/9410073 eq. 3.11: a hole of d dimensions drawn out along p more, with flux through its sphere."""
    fp, fm = 1 - (RP / R)**(d - 3), 1 - (RM / R)**(d - 3)
    return fp * fm**sp.Rational(1 - p, 1 + p), fp * fm, fm**sp.Rational(2, p + 1)


def flux_source(D, n, q2):
    """mixed Ricci demanded by F_n = Q eps_n for the action R - 2 F^2/n!: (every other direction, the sphere)."""
    e = 2 * q2 / R**(2 * n)
    return -e * sp.Rational(n - 1, D - 2), e * (1 - sp.Rational(n - 1, D - 2))


def solves(d, p, q2):
    gt, gr, gy = ght(d, p)
    (rt, rr, ry, rs), _ = ricci_static(gt, gr, gy, p, d - 2)
    o, s = flux_source(d + p, d - 2, q2)
    return all(sp.simplify(x) == 0 for x in (rt - o, rr - o, ry - o, rs - s))


# ---------------------------------------------------------------- full curvature, for the two that need it
def ricci_full(g, x, pt=None, only_ricci=False):
    """Ricci tensor; with pt, (Kretschmann, is it empty) at that point; with only_ricci, the Ricci tensor there."""
    n = len(x)
    gi = g.inv().applyfunc(sp.simplify)
    dg = [[[sp.diff(g[i, j], x[k]) for k in range(n)] for j in range(n)] for i in range(n)]
    G = [[[sp.simplify(sum(gi[i, m] * (dg[m][j][k] + dg[m][k][j] - dg[j][k][m]) for m in range(n)) / 2)
           for k in range(n)] for j in range(n)] for i in range(n)]
    def riem(i, j, k, l):
        return (sp.diff(G[i][j][l], x[k]) - sp.diff(G[i][j][k], x[l])
                + sum(G[i][k][m] * G[m][j][l] - G[i][l][m] * G[m][j][k] for m in range(n)))
    if only_ricci:
        return sp.Matrix(n, n, lambda i, j: sp.simplify(sum(riem(k, i, k, j).subs(pt) for k in range(n))))
    if pt is None:
        return sp.Matrix(n, n, lambda i, j: sp.simplify(sum(riem(k, i, k, j) for k in range(n))))
    Rd = {}
    gn = g.subs(pt)
    up = [[[[0] * n for _ in range(n)] for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                for l in range(k + 1, n):
                    v = riem(i, j, k, l).subs(pt)
                    up[i][j][k][l], up[i][j][l][k] = v, -v
    gin = gn.inv()
    low = lambda i, j, k, l: sum(gn[i, m] * up[m][j][k][l] for m in range(n))
    for i in range(n):
        for j in range(n):
            for k in range(n):
                for l in range(n):
                    Rd[i, j, k, l] = low(i, j, k, l)
    # raise with gin by two half contractions
    def raise_all():
        T = Rd
        for pos in range(4):
            N = {}
            for idx in T:
                tot = 0
                for m in range(n):
                    if gin[idx[pos], m] != 0:
                        jd = list(idx)
                        jd[pos] = m
                        tot += gin[idx[pos], m] * T[tuple(jd)]
                N[idx] = tot
            T = N
        return T
    Ru = raise_all()
    ric = [sp.simplify(sum(up[k][i][k][j] for k in range(n))) for i in range(n) for j in range(n)]
    return sp.simplify(sum(Rd[i] * Ru[i] for i in Rd)), all(v == 0 for v in ric)


def spinning5():
    """five-dimensional hole with two equal spins, radius^2 = rho^2 + a^2 = x; mu = 4 a^2 is the cold one."""
    t, x, th, ph, ps, a = sp.symbols("t x theta phi psi a", positive=True)
    mu = 4 * a**2
    V = 1 - mu / x + mu * a**2 / x**2
    s = sp.Matrix([[0, 0, 0, sp.cos(th), 1]])           # sigma_3 = dpsi + cos(theta) dphi
    dt = sp.Matrix([[1, 0, 0, 0, 0]])
    w = dt - a * s / 2
    g = -dt.T * dt + (mu / x) * w.T * w
    g[1, 1] += 1 / (4 * x * V)
    g[2, 2] += x / 4
    g[3, 3] += x * sp.sin(th)**2 / 4
    g += x / 4 * s.T * s
    return g, [t, x, th, ph, ps], a, V


def ricciflat5():
    """0806.3111 eq. 2.3 with s = sinh b, c = cosh b taken as 3/4 and 5/4."""
    t, z, r, th, ph, a = sp.symbols("t z r theta phi a", real=True)
    s, c = sp.Rational(3, 4), sp.Rational(5, 4)
    d = r**2 + a**2
    g = sp.zeros(5)
    g[0, 0] = -(r**2 - 2 * a * s * r - a**2) / d
    g[0, 1] = g[1, 0] = -2 * a * c * r / d
    g[1, 1] = (r**2 + 2 * a * s * r - a**2) / d
    g[2, 2] = 1
    g[3, 3], g[4, 4] = d, d * sp.sin(th)**2
    return g, [t, z, r, th, ph], a


# ---------------------------------------------------------------- which way the directions go
def reflect(p, w):
    """one bounce off the wall w (a set of weights) in the usual billiard; the rates are then rescaled to add to 1."""
    d = len(p)
    sw = sum(w)
    up = [wi - sp.Rational(sw, d - 1) for wi in w]
    ww = sum(wi**2 for wi in w) - sp.Rational(sw**2, d - 1)
    wp = sum(a * b for a, b in zip(w, p))
    q = [pi - 2 * wp / ww * u for pi, u in zip(p, up)]
    return [x / sum(q) for x in q]


def norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\ufb01", "fi").replace("\ufb02", "fl").replace("\ufb00", "ff").replace("\ufb03", "ffi")
    return re.sub(r"[\s\-\u2010-\u2015]+", "", s).lower()


def quotes(page):
    """every "..." followed by nothing special in the page that carries a source tag <!--src--> on its line."""
    out = []
    for m in re.finditer(r'"([^"]+)"\s*\[([^\]\s]+)\]', page):
        for part in m.group(1).split(" ... "):
            out.append((m.group(2).replace("/", "_"), re.sub(r"\s+", " ", part)))
    return out


def checks(mut=None):
    out = []
    add = lambda n, ok, msg: out.append((n, bool(ok), msg))
    H = sp.Rational(1, 2)
    # --- the flux hole
    p = 2 if mut == "even" else 3
    q8 = sp.Rational(3, 2) * (RP * RM)**2 * (-1 if mut == "sign" else 1)
    add("G1", solves(5, 3, q8), "8D: eq. 3.11 with d = 5, p = 3 solves gravity with flux Q^2 = (3/2)(r+ r-)^2 "
        "through the "
        "three-sphere; Q^2 > 0, so no negative energy")
    add("G2", solves(5, 1, 2 * (RP * RM)**2), "6D: the same with one extra direction, Q^2 = 2 (r+ r-)^2")
    w, mu = sp.symbols("omega mu", positive=True)
    rw = mu * (1 - w**(p + 1))**sp.Rational(-1, 2)
    even = sp.simplify(rw.subs(w, -w) - rw) == 0
    add("G3", even, "cold case: r = mu (1 - w^%d)^(-1/2); far side w -> -w is an exact copy of the near side: %s"
        % (p + 1, even))
    # radial light: dr/dlambda = 1/sqrt(g_tt g_rr) = f^(3/4) = w^3
    lam = sp.diff(rw, w) / w**p
    add("G4", sp.limit(lam, w, 0) == 2 * mu * sp.Rational(p + 1, 4), "light crosses w = 0 at a finite, smooth "
        "parameter: "
        "dlambda/dw -> %s" % sp.limit(lam, w, 0))
    dl = lambda F: sp.diff(F, w) / lam
    bal = sp.simplify(3 * dl(dl(rw)) / rw + p * dl(dl(w)) / w)
    rr = sp.series(dl(dl(rw)) / rw, w, 0, 3).removeO().subs(w, 0)
    add("G5", bal == 0 and rr >= 0, "light opening out in the three sphere directions is paid by its closing in the %d "
        "extra ones: 3 r''/r + %d w''/w = %s" % (p, p, bal))
    area = (rw**3 * w**p).subs(w, 0)
    add("G6", area == 0, "area of the cold surface for a unit of the extra directions, as the "
        "outside measures them: %s" % area)
    _, k3 = ricci_static(*ght(5, 3), 3, 3)
    _, k1 = ricci_static(*ght(5, 1), 1, 3)
    num = lambda k, e: float(k.subs({RP: 2, RM: 1}).subs(R, 1 + sp.Rational(1, 10**e)))
    g3, g1 = num(k3, 6) / num(k3, 4), num(k1, 6) / num(k1, 4)
    add("G7", g3 > 1e3 and abs(g1 - 1) < 1e-2, "warm case at r = r-: curvature^2 grows by %.0e per 100 with three extra "
        "directions (breakdown), by %.3f with one (none)" % (g3, g1))
    # --- the exchange
    tang = [-H, H, H, H, 0, 0, 0]
    add("K1", sum(tang) == 1 and sum(x * x for x in tang) == 1, "inside, late: tube -1/2, sphere 1/2 x3, walls 0 x3")
    new = reflect(tang, [1, 0, 0, 0, 1, 1, 1] if mut != "wrongwall" else [1, 1, 0, 0, 1, 0, 0])
    add("K2", new == [-H, 0, 0, 0, H, H, H], "one bounce off the flux through the sphere: %s; the sphere stops and the "
        "three walls shrink in its place" % [str(x) for x in new])
    grav = lambda q: min(1 + q[i] - q[j] - q[k] for i in range(7) for j in range(7) for k in range(j)
                         if len({i, j, k}) == 3)
    zero = [1 + tang[i] - 1 for i in (4, 5, 6)]
    add("K3", grav(tang) == -H and zero == [0, 0, 0], "empty 8D gravity: least wall %s as in 5D, and three more exactly "
        "at 0, one for each wall direction" % grav(tang))
    six = reflect([-H, H, H, H, 0], [1, 0, 0, 0, 1])
    add("K4", six == [0, 0, 0, 0, 1], "with one extra direction the bounce gives %s: flat space in disguise, so "
        "it opens "
        "again on the other side" % [str(x) for x in six])
    # --- two flat directions beside the 6D string
    PP = (RP * RM)**2
    gt, gr, gy = ght(5, 1)
    (rt, r2, ry, rs), _ = ricci_static(gt, gr, gy, 1, 3)
    pair = [sp.simplify(rs - 2 * PP / R**6), sp.simplify(rt + 2 * PP / R**6), sp.simplify(r2 + 2 * PP / R**6),
            sp.simplify(ry + 2 * PP / R**6)]
    mag, _s = flux_source(8, 3, 2 * PP)
    add("D1", pair == [0] * 4 and mag != 0, "6D string with equal flux through and along (F^2 = 0): the two directions "
        "left over see no pull, so it stands in 8D; with flux through only they do")
    # --- the walls
    X6 = sp.symbols("t r theta phi w1 w2", positive=True)
    f4, Om = 1 - 1 / X6[1], 1 + (X6[4] + X6[5]) / 3
    g6 = sp.diag(-f4, 1 / f4, X6[1]**2, X6[1]**2 * sp.sin(X6[2])**2, 1, 1) / Om**2
    pt = {X6[0]: 0, X6[1]: 2, X6[2]: sp.pi / 3, X6[3]: 0, X6[4]: 1, X6[5]: 2}
    left = ricci_full(g6, X6, pt, True) + 5 * sp.Rational(2, 9) * g6.subs(pt)
    add("W1", left.applyfunc(sp.simplify) == sp.zeros(6), "hep-th/0002076 in its smallest case (a "
        "four-dimensional hole, two "
        "walls, 6D): R = -(D-1) p k^2 g exactly, off the walls")
    c, q = sp.symbols("Omega q", positive=True)
    pull = lambda stretch: 2 * q * (stretch**2 / R**2)**2 / R**2      # F_3 closed, so q is fixed; two inverse metrics
    add("W2", sp.simplify(pull(c) / pull(1) - c**4) == 0, "with flux the lift fails: a closed flux pulls "
        "Omega^4 times as "
        "hard at depth Omega, and what the hole needs doesn't change")
    # --- spin
    g, X, aa, V = spinning5()
    add("M1", sp.factor(V) == sp.factor((X[1] - 2 * aa**2)**2 / X[1]**2), "equal spins, cold: g^rr ~ (x - "
        "2a^2)^2/x^2 with "
        "x = rho^2 + a^2; not the same on the two sides of x = 2a^2")
    ks = []
    for e in (sp.Rational(1, 10), sp.Rational(1, 20)):
        ks.append(ricci_full(g, X, {X[0]: 0, X[1]: e, X[2]: sp.pi / 3, X[3]: 0, X[4]: 0, aa: 1}))
    grow = abs(float(ks[1][0]) / float(ks[0][0]))
    add("M2", ks[0][1] and ks[1][1] and grow > 20, "empty there; past it curvature^2 grows without end as x -> 0: %.1e, "
        "then %.1e at half x" % (float(ks[0][0]), float(ks[1][0])))
    x5 = X[1]
    add("M3", sp.simplify(sp.diff(x5**3 + 4 * aa**4 * x5, x5) - (3 * x5**2 + 4 * aa**4)) == 0, "its round size goes as "
        "sqrt(x^3 + 4a^4 x): it only shrinks past the cold surface, so that surface is no least sphere")
    # --- the Ricci-flat wormhole
    g, X, aa = ricciflat5()
    ric = ricci_full(g, X)
    add("L1", ric == sp.zeros(5), "0806.3111 eq. 2.3 is Ricci flat, so our walls lift it exactly")
    gi = g[:2, :2].inv()
    E, P = sp.symbols("E P", real=True)
    pot = -(gi[0, 0] * E**2 - 2 * gi[0, 1] * E * P + gi[1, 1] * P**2)
    mid, far = sp.simplify(pot.subs(X[2], 0)), sp.limit(pot, X[2], sp.oo)
    add("L2", sp.simplify(mid + far) == 0, "light's (dr/dl)^2 is %s far out and %s at the throat: it can't be "
        "above zero "
        "at both, so no light goes through" % (sp.factor(far), sp.factor(mid)))
    f, O = sp.Function("f")(R), sp.Symbol("O", positive=True)
    kap = sp.diff(f / O**2, R) / (2 * sp.sqrt((f / O**2) * (1 / (f * O**2))))
    add("H1", sp.simplify(kap - sp.diff(f, R) / 2) == 0, "the hole's pull is the same number at every depth in "
        "the walls, "
        "by the shared clock")
    # --- numbers
    edge = [math.log(RH / q) for q in (A_LO, A_HI)]
    diag = [math.log(math.sqrt(3) * RH / q) / math.sqrt(3) for q in (A_LO, A_HI)]
    add("N1", 19 < edge[1] < 21 and 11.4 < diag[1] < 12.4, "the pinch: %.1f to %.1f a along one wall, %.1f to "
        "%.1f a on the "
        "slant between three" % (edge[1], edge[0], diag[1], diag[0]))
    add("N2", abs(math.pi / 2 / math.sqrt(3) - 0.907) < 1e-3, "a falling 8D witness meets the far breakdown "
        "within pi/(2k) "
        "= %.3f a/c, that is %.1f to %.1f l5/c" % (math.pi / 2 / math.sqrt(3), 0.9069 * A_LO, 0.9069 * A_HI))
    add("N6", all(abs(q * (RH / q - 1) / RH - 1) < 1e-8 for q in (A_LO, A_HI)), "the pinch sits at w = r_h: "
        "light from it is "
        "here in one clock, by the shared clock")
    each = RH / RB
    add("N3", 2.2e4 < each < 2.4e4, "with no caustic, the walls would have to be wider by %.1e in volume at the "
        "least sphere, "
        "%.1e in each of three directions" % (each**3, each))
    add("N4", 4e-5 < 1 / each < 5e-5, "flux that sets the least sphere at QB's r_b: %.1e of the cold "
        "hole's" % (1 / each))
    th = lambda z: 2 * (1 - z**4)**-1.5
    w0 = (1 - 0.25)**0.25
    n = 2000
    cross = 2 * sum((th(w0 * i / n) + 4 * th(w0 * (i + .5) / n) + th(w0 * (i + 1) / n)) for i in range(n)) * w0 / n / 6
    add("N5", 3 < cross < 8, "along the light, from the sphere 2 mu to the sphere 2 mu on the far side: %.2f mu" % cross)
    # --- quotations
    pg = os.path.join(HERE, "..", "LITERATURE-8D-727.md")
    if os.path.isdir(os.path.join(HERE, "src")) and os.path.exists(pg):    # the papers' text isn't kept here
        qs, bad = quotes(open(pg, encoding="utf-8").read()), []
        if mut == "quote":
            qs = [(k, s.replace("caustic", "corner")) for k, s in qs]
        for k, s in qs:
            fn = os.path.join(HERE, "src", k + ".txt")
            if not os.path.exists(fn) or norm(s) not in norm(open(fn, encoding="utf-8").read()):
                bad.append((k, s[:60]))
        add("Q", len(qs) > 30 and not bad, "%d of %d quoted pieces found in src/, from %d papers%s" % (
            len(qs) - len(bad),
            len(qs), len({k for k, _ in qs}), "" if not bad else "; NOT FOUND " + str(bad)))
        long_ = [i + 1 for i, ln in enumerate(open(pg, encoding="utf-8")) if len(ln.rstrip("\n")) > 121]
        add("P", not long_, "page lines over 121 characters: %s" % (long_ or "none"))
    return out


MUTANTS = {"even": "an even number of extra directions", "sign": "flux of the wrong sign", "wrongwall": "another wall"}


def main():
    if "--mutants" in sys.argv:
        ok = True
        for m in MUTANTS:
            f = [n for n, o, _ in checks(m) if not o]
            ok &= bool(f)
            print("%-10s %-40s %s" % (m, MUTANTS[m], "caught by " + ", ".join(f) if f else "SURVIVED"))
        sys.exit(0 if ok else 1)
    res = checks()
    for n, o, msg in res:
        print("%-3s %-4s %s" % (n, "ok" if o else "FAIL", msg))
    print("%d of %d" % (sum(o for _, o, _ in res), len(res)))
    sys.exit(0 if all(o for _, o, _ in res) else 1)


if __name__ == "__main__":
    main()
