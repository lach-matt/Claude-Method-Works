#!/usr/bin/env python3
"""early_object.py -- item 726: the record's own one-object corridor (Bronnikov-Kim eq. (17) at r0 = 2m), checked again,
and set beside today's.  The page is EARLY-OBJECT-726.md.  It imports nothing from the record: it is a second hand on
bulk/stability.py S1-S5b, copy/current.py X6-X7, copy/coin.py, bulk/passage5d.py P3 and lemmas/o1c_complete.py.

READ: the family, as copy/plane.py transcribes it: ds^2 = -(1 - 2m/r) dt^2 + (1 - 3m/2r) dr^2/((1 - 2m/r)(1 - r0/r))
+ r^2 dOmega^2, r = r0 + x^2 (x > 0 our side, x < 0 position 2's).  READ from the record's pages: a body's N, r_h, E,
l5, clocks, the 66 clocks of white in empty space, the example's r_h.  ASSUMED: nothing else, but where said.

  A1 (exact) In the chart that goes in with the light, ds^2 = -D dv^2 + 2h dv dx + r^2 dOmega^2, D = (x^2 + r0 - 2m)/r.
     At r0 = 2m: D = x^2/(2m + x^2), h^2 = 2(m + 2x^2): regular everywhere, one null surface, at x = 0.
  A2 (exact) One way.  Where D = 0 a path into the future has 2h v' x' <= 0 and v' > 0, so x' <= 0: from us to 2.
  A3 (exact) No inside.  The growth of a sphere of light going out times that of one going in has the sign of
     -D r'^2.  It is above zero only where D < 0 and r' is not 0.  At r0 = 2m: nowhere.  At r0 = 1.8m: between the two
     horizons, trapped on our half and anti-trapped on the other.  At r0 = 2.2m: nowhere, and no horizon either: two-way.
  A4 (exact) Surface gravity D'/(2h) at the horizon: 0 at r0 = 2m; sqrt(10)/(20m) at r0 = 1.8m.
  A5 (exact, and a sum by quadrature) What the README's light meets on the plane, G_kk summed over the whole way:
     -(8/3 - (4/(3 sqrt3)) artanh(sqrt3/2)) E/m = -1.652872 E/m.
  A6 (exact) 0 <= D < 1, so in this one chart the future of any p and the past of any q meet in a bounded set, and v
     never falls along a path into the future (where v stands still, x falls): our side, the one surface and side 2
     together are globally hyperbolic.  No Cauchy horizon lies between them.  The same goes for every member, since
     1 - 2m/r0 <= D < 1.  It answers COIN.md's open point 5 for this piece.  (The chart can be continued, past and
     future, into further copies.)
  A7 (exact) Nothing in A1 depends on v, so what goes in a time d later comes out a time d later.
  A8 (computed) Sizes.  A horizon and a throat that both hold N bits, 4 pi r^2 = N 4 l_P^2 ln2, are one sphere.  Today's
     least sphere (x_b = 1, r_b^4 = sqrt72 r_h^2 l5^2) holds 2e15 of a body's 2.5e28 bits.
  A9 (estimate) Today's clocks on the early object: the law of S4 (second derivative grows by T/4 of its natural size
     over T clocks) and of S5b (a ray hugging the white side from a size of order m: blueshift (1 + T/8)^2).
  A10 (exact, and an estimate) The five-dimensional neighbour f = 1 - r_h^2/(p^2 + a^2) (assumed form, Simpson and
     Visser's; lemmas/one_surface.py U2): surface gravity sqrt(1 - a^2/r_h^2)/r_h.  For a white face to outlast T clocks
     at some 66 e-folds, 1 - a/r_h <= (66/T)^2/2.
  A11 (exact) A round throat needs less than nothing on its ray in any dimension: for a sphere of n dimensions
     R_kk = -n r''/r, and r'' > 0 at a least sphere.  Charge alone gives no throat: at extremal charge r'' = 0.
  A12 (estimate) The field of n magnetic charges outside a hole of radius r holds n^2 hbar c/(8 alpha r).  A body's
     15,500 hold 0.6 J of 6e17; to bring the surface gravity to nought takes of the order of 1e13.
  Q  (read) M's words on the page, each inside its own item of the rulings file.

Run: python3 early_object.py | --selftest | --mutants     (some seconds; sympy, mpmath)
"""
import math
import os
import re
import sys

import mpmath as mp
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "..", "EARLY-OBJECT-726.md")
RULINGS = os.path.join(HERE, "..", "M-RULINGS-2026-10-03.md")
HB, C, G, ALPHA = 1.054571817e-34, 299792458.0, 6.67430e-11, 7.2973525693e-3
LP2 = HB * G / C ** 3
BODY = dict(N=2.5e28, r_h=(8.489e-18, 2.135e-16), E=(1.5e19, 6.1e17), ell=(0.667e-9, 10.607e-6), r_over_l5=1.520e9)
CLOCKS = (4e25, 9e28)        # a body's write, least and most, in clocks of r_h/c (CROSSING-725, section 4)
N_EX = 2742570311524972
x, m, r0, v, E = sp.symbols("x m r_0 v E", positive=True)
X = sp.Symbol("X", real=True)
MUT = {}


def member(ratio):
    """D and h^2 of eq. (17) at r0 = ratio m, as functions of X"""
    rr = sp.nsimplify(ratio) * m
    r = rr + X ** 2
    D = sp.simplify((r - 2 * m) / r)
    bk = 1 - sp.Rational(3, 2) * m / r if not MUT.get("no_bk") else sp.Integer(1)
    grr = bk / ((1 - 2 * m / r) * (1 - rr / r))
    h2 = sp.factor(sp.simplify(D * grr * sp.diff(r, X) ** 2))
    return r, D, h2


def expansions(ratio):
    """largest (out-growth)(in-growth) over a grid at m = 1: above zero means a trapped or anti-trapped sphere"""
    r, D, h2 = member(ratio)
    f = sp.lambdify(X, (-2 * D * sp.diff(r, X) ** 2 / (r ** 2 * sp.sqrt(h2))).subs(m, 1))
    g = [f(i / 50.0) for i in range(-300, 301) if i]
    out = sp.lambdify(X, (D * sp.diff(r, X) / r).subs(m, 1))
    trapped = [i / 50.0 for i, q in zip([j for j in range(-300, 301) if j], g) if q > 1e-15]
    ours = [t for t in trapped if t > 0 and out(t) < 0]
    theirs = [t for t in trapped if t < 0 and out(t) > 0]
    return max(g), len(ours), len(theirs)


def kappa(ratio):
    """at the outer horizon X_h = sqrt(2m - r0), or at the throat when r0 = 2m"""
    r, D, h2 = member(ratio)
    q = sp.nsimplify(ratio)
    xh = sp.sqrt((2 - q) * m)
    return sp.simplify((sp.diff(D, X) / (2 * sp.sqrt(h2))).subs(X, xh))


def one_way():
    """the largest and least slope x'/v' of a path into the future across x = 0, from 2h v' x' <= D v'^2"""
    r, D, h2 = member(2 if not MUT.get("two_way") else sp.Rational(11, 5))
    return sp.simplify((D / (2 * sp.sqrt(h2))).subs(X, 0))


def leg():
    r, D, h2 = member(2)
    rho_r2 = sp.simplify(sp.diff(sp.diff(r, X) / sp.sqrt(h2), X) / sp.sqrt(h2))        # r'' in the affine length
    f = sp.lambdify(X, (-2 * rho_r2 / r * sp.sqrt(h2)).subs(m, 1), "mpmath")
    num = mp.quad(f, [-mp.inf, -1, 0, 1, mp.inf])
    exact = -(mp.mpf(8) / 3 - 4 / (3 * mp.sqrt(3)) * mp.atanh(mp.sqrt(3) / 2))
    return num, exact


def bounds():
    r, D, h2 = member(2)
    ok = sp.simplify(1 - D - 2 * m / (2 * m + X ** 2)) == 0 and D.subs(X, 0) == 0 and v not in D.free_symbols
    for q in (sp.Rational(8, 5), sp.Rational(9, 5), sp.Rational(11, 5)):      # 1 - D = 2m/r, r >= r0
        r, D, h2 = member(q)
        ok = ok and sp.simplify(1 - D - 2 * m / r) == 0
    return ok


def sizes():
    a_bit = 4 * LP2 * math.log(2) * (2 if MUT.get("bit_area") else 1)
    r = lambda N: math.sqrt(N * a_bit / (4 * math.pi))
    rb = 72 ** 0.125 * math.sqrt(BODY["r_over_l5"])                                      # in l5
    bits = 2 * math.pi ** 2 * rb ** 3 / (4 * math.log(2))
    whole = 2 * math.pi ** 2 * BODY["r_over_l5"] ** 3 / (4 * math.log(2))
    return dict(per=r(1), example=r(N_EX), body=r(BODY["N"]), kg=r(N_EX) / 2 * C ** 2 / G, over_ell=[r(BODY["N"]) / q
                for q in BODY["ell"]], waist_bits=bits, mouth_bits=whole,
                E_ex=r(N_EX) * C ** 4 / (2 * G))


def long_hold():
    return dict(aretakis=[t / 4 for t in CLOCKS], white=[(1 + t / 8) ** 2 for t in CLOCKS],
                close=[(66 / t) ** 2 / 2 for t in CLOCKS])


def neighbour():
    p, a, rh = sp.symbols("p a r_h", positive=True)
    f = 1 - rh ** 2 / (p ** 2 + a ** 2)
    k = sp.simplify(sp.diff(f, p).subs(p, sp.sqrt(rh ** 2 - a ** 2)) / 2)
    return sp.simplify(k - sp.sqrt(rh ** 2 - a ** 2) / rh ** 2) == 0, k.subs(a, rh)


def throat_any_dim():
    """R_kk of -D dv^2 + 2 dv dq + R(q)^2 dOmega_n along k = d_q, worked out for n = 2, 3, against -n R''/R"""
    ok = []
    for n in (2, 3):
        V, q = sp.symbols("V q")
        ang = sp.symbols("a1:%d" % (n + 1))
        D, R = sp.Function("D")(q), sp.Function("R")(q)
        g = sp.zeros(n + 2)
        g[0, 0], g[0, 1], g[1, 0] = -D, 1, 1
        s = R ** 2
        for i, th in enumerate(ang):
            g[i + 2, i + 2] = s
            s = s * sp.sin(th) ** 2
        xs = (V, q) + tuple(ang)
        gi = g.inv()
        Ga = [[[sum(gi[a, e] * (sp.diff(g[e, b], xs[c]) + sp.diff(g[e, c], xs[b]) - sp.diff(g[b, c], xs[e]))
                    for e in range(n + 2)) / 2 for c in range(n + 2)] for b in range(n + 2)] for a in range(n + 2)]
        N = range(n + 2)
        Rqq = sum(sp.diff(Ga[a][1][1], xs[a]) - sp.diff(Ga[a][1][a], q) for a in N) + \
            sum(Ga[a][a][b] * Ga[b][1][1] - Ga[a][1][b] * Ga[b][1][a] for a in N for b in N)
        ok.append(sp.simplify(Rqq + n * sp.diff(R, q, 2) / R) == 0)
    return ok


def charges():
    n = 15500
    U = n ** 2 * HB * C / (8 * ALPHA * BODY["r_h"][1])
    return U, n * math.sqrt(0.5 * BODY["E"][1] / U)


def quotes():
    """each entry "- **N** (quoted words)" of the page's first section: the words inside item N"""
    t = open(RULINGS, encoding="utf-8").read().split("\n")
    items, cur = {}, None
    for l in t:
        a = re.match(r"^(\d+)\. ", l)
        if a and (cur is None or cur - 3 < int(a.group(1)) < cur + 30):
            cur = int(a.group(1))
        if cur is not None:
            items[cur] = items.get(cur, "") + " " + l
    norm = lambda s: re.sub(r"\s+", " ", s).strip()
    page = norm(open(PAGE, encoding="utf-8").read().split("## 2.")[0]) if os.path.exists(PAGE) else ""
    bad, n = [], 0
    for chunk in re.split(r" (?=- \*\*\d+\*\* )", page):
        a = re.match(r"- \*\*(\d+)\*\*", chunk)
        if not a:
            continue
        k = int(a.group(1)) if not MUT.get("wrong_item") else int(a.group(1)) + 1
        for q in re.findall(r"“([^”]+)”", chunk):
            for part in q.split(" … "):
                n += 1
                if norm(part) not in norm(items.get(k, "")):
                    bad.append((k, part))
    return n, bad


def checks():
    out = []
    add = lambda name, ok, det="": out.append((name, bool(ok), det))
    r, D, h2 = member(2)
    add("A1 D = x^2/(2m + x^2), h^2 = 2(m + 2x^2): one null surface, regular",
        sp.simplify(D - X ** 2 / (2 * m + X ** 2)) == 0 and sp.simplify(h2 - 2 * (m + 2 * X ** 2)) == 0,
        "%s; %s" % (D, h2))
    add("A2 one way at the one surface: the slope of the freest path is 0", one_way() == 0, str(one_way()))
    a, b, c = expansions(2 if not MUT.get("inside") else sp.Rational(19, 10)), expansions(sp.Rational(9, 5)), \
        expansions(sp.Rational(11, 5))
    add("A3 no trapped sphere anywhere at r0 = 2m; at 1.8m both kinds; at 2.2m none", a[1:] == (0, 0) and b[1] > 0
        and b[2] > 0 and c[1:] == (0, 0), str((a, b, c)))
    k0, k1 = kappa(2), kappa(sp.Rational(9, 5))
    add("A4 surface gravity 0 at r0 = 2m, sqrt(10)/(20m) at 1.8m",
        k0 == 0 and sp.simplify(k1 - sp.sqrt(10) / (20 * m)) == 0,
        "%s, %s" % (k0, k1))
    n_, e_ = leg()
    add("A5 the whole way's sum -1.652872 E/m, by quadrature and closed form", abs(n_ - e_) < 1e-10
        and abs(e_ + 1.652872) < 1e-6, "%s %s" % (mp.nstr(n_, 9), mp.nstr(e_, 9)))
    add("A6, A7 0 <= D < 1 and nothing depends on v", bounds())
    s = sizes()
    add("A8 the example's sphere 3.976e-28 m, 0.2677 kg, 2.406e16 J (CURRENT.md X1, PLANE.md)",
        abs(s["example"] / 3.97582e-28 - 1) < 1e-4 and abs(s["kg"] / 0.2676901 - 1) < 1e-4
        and abs(s["E_ex"] / 2.405878e16 - 1) < 1e-4, str(s))
    add("A8 today's waist holds 2e15 of a body's 2.5e28 bits", 1.9e15 < s["waist_bits"] < 2.2e15
        and 2.4e28 < s["mouth_bits"] < 2.6e28, "%.2e of %.2e" % (s["waist_bits"], s["mouth_bits"]))
    l = long_hold()
    add("A9, A10 the long hold", 1e25 <= l["aretakis"][0] < l["aretakis"][1] < 3e28 and l["white"][0] > 1e49
        and l["close"][0] < 2e-48, str(l))
    ok, end = neighbour()
    add("A10 kappa r_h = sqrt(1 - a^2/r_h^2), 0 at a = r_h", ok and end == 0)
    add("A11 R_kk = -n R''/R for spheres of 2 and 3 dimensions", all(throat_any_dim()))
    U, nx = charges()
    add("A12 15,500 charges hold 0.6 J; of the order of 1e13 needed", 0.55 < U < 0.68 and 5e12 < nx < 5e13,
        "%.2f J, %.1e" % (U, nx))
    n, bad = quotes()
    add("Q every quoted ruling inside its own item", n >= 40 and not bad, "%d quotes; not found: %s" % (n, bad[:4]))
    return out


def run(show=True):
    res = checks()
    if show:
        for name, ok, det in res:
            print("  [%s] %s%s" % ("ok" if ok else "FAIL", name, ("\n         " + det[:420]) if det else ""))
    good = sum(1 for q in res if q[1])
    print("selftest: %d/%d" % (good, len(res)))
    return good == len(res)


def mutants():
    dead = 0
    names = ("no_bk", "two_way", "inside", "bit_area", "wrong_item")
    for k in names:
        MUT.clear()
        MUT[k] = 1
        res = checks()
        caught = [q[0][:3] for q in res if not q[1]]
        dead += bool(caught)
        print("  mutant %-10s %s" % (k, "caught by " + ", ".join(caught) if caught else "NOT CAUGHT"))
    MUT.clear()
    print("mutants: %d/%d" % (dead, len(names)))
    return dead == len(names)


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else run()) else 1)
