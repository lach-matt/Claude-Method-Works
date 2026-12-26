#!/usr/bin/env python3
"""cold_sums_748.py -- what keeps both faces of a corridor cold (item 748, the sums behind COLD-SUMS-748.md).

COMPUTED here, from scratch: Einstein's tensor of ds2 = -f e^(2h) dt2 + dx2/f + R(x)^2 dO3 and what it asks for on a
face (K1); the need and the force in numbers (K2); which materials can make a cold face (K3); the still shell and thick
matter off the face (K4); the empty still face of any shape (K5); a cold face held by lines that lie on our plane only
(K6); the amounts (K7); how much energy a small pull is (K8); light's own power through the hill (K9); the cooling (K10);
a cold face that moves (K11); the README's weight on the two faces (K12); how heavy a magnetic pole has to be (K13).
READ in the record: Kaus and Reall's three small-hole numbers (0.244, 0.657, 0.558; witness in K6), light's share of the
glow of an empty hole (1.7 per cent of 5.1e-29 E a clock; witness in K9), the write in clocks (WHICH-742), a pole's
454 TeV (WEIGHT-677), 64 clocks for a pull of 1 before the light is off twofold (WHICH-742).
ASSUMED: Einstein's equations in five dimensions; light in the mouth's shape as a test field; cE k^2 for the energy of
a small pull with c between 1/4 (lines in the bulk) and 1 (strings), also for lines on the plane.
Units: hbar = c = 1, the mouth's radius r_h = 1, k in c^2/r_h, energies in hbar c/r_h.
Run: python3 cold_sums_748.py            the numbers
     python3 cold_sums_748.py --selftest the checks and the mutants (each mutant changes the math and must make its
     check fail;
                                a mutant that crashes counts as NOT caught)
"""
import math
import sys
import time

import numpy as np
import sympy as sp

HBARC = 3.16152677e-26   # J m
HBARC_GEV = 1.97326980e-16  # GeV m
ALPHA = 7.2973525693e-3
E0 = 4.14e27             # E in hbar c / r_h
CASES = (("small", 8.5e-18, 0.667e-9), ("large", 2.1e-16, 10.607e-6))
WRITES = {"small": (2.2e28,), "large": (3.7e25, 9.3e28)}
ME = 0.51099895e-3       # GeV

MUT = {}                 # the mutants set entries here; empty in an honest run


def m(key, default):
    return MUT.get(key, default)


# ---------------------------------------------------------------- geometry
def einstein_mixed(g, xs, rows):
    """Mixed Einstein tensor of a diagonal metric; only the diagonal rows asked for."""
    n = len(xs)
    gi = [1 / a for a in g]

    def gam(a, b, c):    # Gamma^a_bc, diagonal metric
        if b == c:
            return (gi[a] / 2) * ((2 if a == b else 0) * sp.diff(g[a], xs[c]) - sp.diff(g[b], xs[a])) if a != b \
                else gi[a] * sp.diff(g[a], xs[a]) / 2
        if a == b:
            return gi[a] * sp.diff(g[a], xs[c]) / 2
        if a == c:
            return gi[a] * sp.diff(g[a], xs[b]) / 2
        return sp.Integer(0)
    G = [[[gam(a, b, c) for c in range(n)] for b in range(n)] for a in range(n)]
    ric = []
    for b in range(n):
        r = 0
        for a in range(n):
            r += sp.diff(G[a][b][b], xs[a]) - sp.diff(G[a][b][a], xs[b])
            for d in range(n):
                r += G[a][a][d] * G[d][b][b] - G[a][b][d] * G[d][b][a]
        ric.append(sp.simplify(r * gi[b]))
    s = sum(ric)
    return [sp.simplify(ric[i] - s / 2) for i in rows], ric


_CACHE = {}


def corridor_tensor():
    if "G" not in _CACHE:
        t, x, a, b, c = sp.symbols("t x a b c", positive=True)
        f, h, R = (sp.Function(q)(x) for q in "fhR")
        g = [-f * sp.exp(2 * h), 1 / f, R**2, R**2 * sp.sin(a)**2, R**2 * sp.sin(a)**2 * sp.sin(b)**2]
        (gt, gx, ga), _ = einstein_mixed(g, [t, x, a, b, c], (0, 1, 2))
        _CACHE["G"] = (x, f, h, R, gt, gx, ga)
    return _CACHE["G"]


def at_face(expr, f, x, cold):
    f1, f2 = sp.symbols("f1 f2")
    e = expr.doit().subs(sp.diff(f, x, 2), f2).subs(sp.diff(f, x), 0 if cold else f1).subs(f, 0)
    return sp.simplify(e), f1, f2


def K1():
    """The face: density = pull along it whatever k is; k e^-h R' r_h = 1 - rho/rho_c; rho_c = 3/(8 pi G5 r_h^2)."""
    x, f, h, R, gt, gx, ga = corridor_tensor()
    et, f1, _ = at_face(gt, f, x, False)
    ex, f1, _ = at_face(gx, f, x, False)
    R1 = sp.diff(R, x)
    same = sp.simplify(et - ex) == 0                     # -8piG rho = 8piG p_x : rho = -p_x
    rho8 = -et                                           # 8 pi G5 rho
    need = m("need", 3) / R**2
    k = f1 / 2                                           # pull, in the clock at the face (e^h = 1 there)
    law = sp.simplify(k * R1 * R - (1 - rho8 / need)) == 0
    eth, _, f2 = at_face(ga, f, x, True)                 # cold: 8 pi G5 p_side
    side = sp.simplify(eth - (f2 / 2 - 1 / R**2)) == 0
    ray = sp.simplify(gx - gt - 3 * f * (sp.diff(h, x) * R1 - sp.diff(R, x, 2)) / R) == 0
    keep = sp.simplify(sp.diff(gx, x) + (sp.diff(f, x) / (2 * f) + sp.diff(h, x)) * (gx - gt)
                       + 3 * R1 / R * (gx - ga)) == 0    # energy kept; for a plain field it gives the no-weight rule
    return same and law and side and ray and keep, \
        "rho=-p_x at any face %s; k law %s; cold side push %s; ray %s; energy kept %s" % (same, law, side, ray, keep)


def need_numbers(rh):
    dens = E0 / math.pi**2                               # rho_c in hbar c / r_h^5
    force = 2 * E0                                       # hbar c / r_h^2
    return dens, force, force * HBARC / rh**2, E0 * HBARC / rh


def K2():
    """rho_c = E/(pi^2 r_h^4), force = 2 E/r_h = 3 pi r_h/(4 G5)."""
    G5, r = sp.symbols("G5 r", positive=True)
    E = 3 * sp.pi * r**2 / (8 * G5)
    rho = 3 / (8 * sp.pi * G5 * r**2)
    F = rho * m("area", 2) * sp.pi**2 * r**3
    ok = sp.simplify(rho - E / (sp.pi**2 * r**4)) == 0 and sp.simplify(F - 2 * E / r) == 0
    ok = ok and sp.simplify(F - 3 * sp.pi * r / (4 * G5)) == 0
    n = [need_numbers(c[1])[2] for c in CASES]
    ok = ok and abs(n[0] / 3.62e36 - 1) < .01 and abs(n[1] / 5.94e33 - 1) < .01
    return ok, "F = 2E/r_h = %.3g N and %.3g N" % tuple(n)


def K3():
    """Cold face by material: side push p_s = q rho gives r^2 f'' = 2 + 6 q. Checked on three exact shapes."""
    x, f, h, R, gt, gx, ga = corridor_tensor()
    X = sp.Symbol("X", positive=True)

    def shape(ff, RR, x0):
        def put(e):
            e = e.subs(h, 0).doit().subs(f, ff.subs(X, x)).subs(R, RR.subs(X, x)).doit()
            return sp.simplify(e.subs(x, X))
        rho, px, ps = -put(gt), put(gx), put(ga)
        lim = [sp.limit(q, X, x0) for q in (rho, px, ps, sp.diff(ff, X), sp.diff(ff, X, 2))]
        return rho, px, ps, lim
    out = {}
    rho, px, ps, L = shape((1 - 1 / X**2)**2, X, 1)       # lines of force in the bulk
    out["lines"] = sp.simplify(px + rho) == 0 and sp.simplify(ps - rho) == 0 and L[4] == 8 and L[0] == 3
    rho, px, ps, L = shape((1 - 1 / X)**2, X, 1)          # a cloud of strings, no push sideways
    out["strings"] = sp.simplify(px + rho) == 0 and sp.simplify(ps) == 0 and L[4] == 2 and L[0] == 3
    w2 = sp.Rational(9, 25)
    y = X**2 + w2 - 1
    x0 = sp.Rational(4, 5)
    RR = sp.sqrt(X**2 + w2)
    _, _, _, L = shape(y**3 / ((1 + y) * (1 + y**2)), RR, x0)   # the cold bounce of 742, w = 0.6
    out["cold bounce"] = L[0] == 3 and L[1] == -3 and L[2] == -1 and L[3] == 0 and L[4] == 0
    _, _, _, L = shape(y**2 / (1 + y + y**2), RR, x0)           # the cold room of 742
    out["cold room"] = L[0] == 3 and L[3] == 0 and L[4] > 0
    # hand rule: p_s = q rho, rho = 3/(8 pi G5 r^2): f'' r^2 = 2(1 + 3 q)
    rule = {n: 2 * (1 + m("rule", 3) * q) for n, q in (("lines", 1), ("strings", 0), ("sheets", sp.Rational(-1, 3)),
            ("planes", sp.Rational(-2, 3)), ("vacuum energy", -1))}
    ok = all(out.values()) and rule["lines"] == 8 and rule["strings"] == 2 and rule["sheets"] == 0
    ok = ok and rule["planes"] < 0 and rule["vacuum energy"] == -4
    return ok, "%s; r^2 f'' = %s" % (out, {a: str(b) for a, b in rule.items()})


# ---------------------------------------------------------------- off the face
def shell(a, b):
    """8 pi G5 R times density and push of a still shell; a, b the roots of f just inside and outside. f = 1 - M/R^2."""
    return 3 * (a - b), (1 / b + b) - (1 / a + a)


def K4():
    """A still shell: slowing N = b/a. With 0 <= push <= density: N >= 1/(4a^2) > 1/4. Thick matter: no floor."""
    # the shell's push from its density by keeping energy: d(S A)/dR = -P dA/dR with A ~ R^3, at fixed masses
    r, m1, m2 = sp.symbols("r m1 m2", positive=True)
    fa, fb = sp.sqrt(1 - m1 / r**2), sp.sqrt(1 - m2 / r**2)
    S = 3 * (fa - fb) / r
    P = ((m2 / r**3) / fb + 2 * fb / r) - ((m1 / r**3) / fa + 2 * fa / r)
    kept = sp.simplify(sp.diff(S * r**3, r) + 3 * r**2 * P) == 0
    lo, worst = 9.0, 0.0
    cap = m("cap", 1.0)
    for a in np.linspace(0.03, 0.9999, 400):
        for b in np.linspace(0.02, a, 400)[:-1]:
            s, p = shell(a, b)
            if p <= cap * s:
                lo = min(lo, b / a)
                worst = max(worst, 1 / (4 * a * a) - b / a)
    floor = lo > 0.25 and worst < 1e-9 and lo < 0.26
    # thick matter with f = const = F and clock ~ R^s: 8 pi G5 R^2 times (density, push along, push sideways)
    thick = []
    for s in (1, 2, 10, 100):
        F = 4 / (s * s + s + 4)
        rho, pr, pt = 3 * (1 - F), 3 * (F * (s + 1) - 1), F * (s * s + s + 1) - 1
        thick.append(rho > 0 and abs(pr) <= rho * (1 + 1e-12) and abs(pt) <= rho * (1 + 1e-12))
    x, f, h, R, gt, gx, ga = corridor_tensor()     # the same three from Einstein's tensor, R = sqrt(F) x
    s, Fs = sp.symbols("s F", positive=True)
    sub = [e.subs(h, 0).doit().subs(f, Fs).subs(R, x).doit() for e in (gt,)]
    e_t = sp.simplify(-sub[0] * x**2 - 3 * (1 - Fs)) == 0
    hh = s * sp.log(x)
    g2 = [sp.simplify(e.subs(h, hh).doit().subs(R, x).doit().subs(f, Fs).doit() * x**2) for e in (gx, ga)]
    e_x = sp.simplify(g2[0] - 3 * (Fs * (s + 1) - 1)) == 0
    e_s = sp.simplify(g2[1] - (Fs * (s**2 + s + 1) - 1)) == 0
    return kept and floor and all(thick) and e_t and e_x and e_s, \
        "least slowing by one shell %.4f; thick matter allowed %s; tensors %s" % (lo, thick, (e_t, e_x, e_s))


def K5():
    """Empty and still just outside a cold face: u^2 AdS2 + (face). R_tt = 0 asks lap(u^2) = -2 all over a closed face,
    whose mean is nought. Checked: the equation, on u(y), and that a closed smooth face can't do it."""
    t, r, y, a, c = sp.symbols("t r y a c", positive=True)
    u, B = sp.Function("u")(y), sp.Function("B")(y)
    g = [-u**2 * r**2, u**2 / r**2, sp.Integer(1), B**2, B**2 * sp.sin(a)**2]
    _, ric = einstein_mixed(g, [t, r, y, a, c], (0,))
    lap = sp.diff(B**2 * sp.diff(u**2, y), y) / B**2
    eq = sp.simplify(ric[0] + (2 * m("ads", 1) + lap) / (2 * u**2)) == 0
    # any smooth trial on a round closed face (y from 0 to pi, B = sin y): the mean of lap(u^2) is nought
    mean = []
    for q in (1 + sp.cos(y) / 3, (2 + sp.cos(y) + sp.cos(y)**2)**2):
        val = sp.integrate(sp.diff(sp.sin(y)**2 * sp.diff(q, y), y), (y, 0, sp.pi))
        mean.append(sp.simplify(val) == 0)
    return eq and all(mean), "R_tt law %s; mean of lap(u^2) nought %s, and it has to be -2" % (eq, mean)


# ---------------------------------------------------------------- lines on our plane only
def plane_lines(step=1e-3):
    """Cold face in an empty bulk with lines on the plane: A^2 AdS2 + dr^2 + B^2 dO2, round cap at r = 0, the plane
    where A'/A = -B'/B (lines push sideways as they pull along, no trace). 4 pi G5 u = B'/B there."""
    def rhs(q):
        A, a, B, b = q[:4]
        bb = m("s2", 1) / B - b * b / B - 2 * a * b / A
        bend = -4 * bb / B + 2 * (1 - b * b) / B**2      # of the face itself
        return np.array([a, -(1 / A + a * a / A + 2 * a * b / B), b, bb, B * B, B * B * (bend / 2 - (a / A)**2)])
    e = 1e-2
    q, r, top = np.array([1 - e * e / 6, -e / 3, e + e**3 / 18, 1 + e * e / 6, e**3 / 3, -e**3 / 3]), e, -9.0
    for _ in range(20000):
        k1 = rhs(q)
        k2 = rhs(q + step / 2 * k1)
        k3 = rhs(q + step / 2 * k2)
        k4 = rhs(q + step * k3)
        p = q + step / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        g0, g1 = q[1] * q[2] + q[0] * q[3], p[1] * p[2] + p[0] * p[3]
        if g1 < 0:
            z = g0 / (g0 - g1)
            q, r = q + z * (p - q), r + z * step
            break
        q, r, top = p, r + step, max(top, p[1] / p[0])
    A, a, B, b, vol, book = q
    rh = (4 * vol / math.pi)**(1 / 3)                    # 2 * 4 pi vol = 2 pi^2 rh^3
    return {"A/B": A / B, "cap/B": r / B, "wide": float(B / rh), "force": float(B * b / (3 * math.pi * rh / 4)),
            "A falls": top < 0, "book": float((8 * book + 16 * B * b) / (8 * B * b))}


def K6():
    """Against Kaus and Reall's printed small-hole numbers (READ); and the force against the round face's 2E/r_h."""
    p = plane_lines()
    ok = abs(p["A/B"] / (0.244 / 0.657) - 1) < .004 and abs(p["cap/B"] / (0.558 / 0.657) - 1) < .004
    ok = ok and abs(p["force"] - 1.1073) < .002 and abs(p["wide"] - 1.4766) < .002
    ok = ok and p["A falls"]                             # a bare tension on the plane would need A to rise to it
    # second route: 8 pi G5 rho = (bend of the face)/2 - (u'/u)^2 + a slope, summed over the face with its crease
    ok = ok and abs(p["book"] - 1) < 1e-3
    return ok, "A/B %.4f (print 0.371), cap/B %.4f (print 0.849), plane radius %.4f r_h, force %.4f x 2E/r_h, by the \
other route x %.5f" % (p["A/B"], p["cap/B"], p["wide"], p["force"], p["book"])


# ---------------------------------------------------------------- amounts
def steps_on_plane():
    p = plane_lines()
    plain = math.sqrt(16 * ALPHA * E0)                   # n^2/(8 alpha) = 2E : all lines, round mouth
    n = plain * p["wide"] * math.sqrt(p["force"])        # n^2/(8 alpha B^2) = force
    return plain, n, 2 * p["wide"] * p["force"], p


def amounts():
    out = {}
    plain, n, w, p = steps_on_plane()
    out["steps plain, true"] = (plain, n)
    out["lines' weight outside, in E"] = (2.0, w)
    x5 = (8 * E0 / (3 * math.pi))**(1 / 3)               # r_h / l5
    out["r_h/l5"] = x5
    F5 = 2 * E0 / x5**2                                  # force in 1/l5^2
    out["force in 1/l5^2 = strings of 1/l5^2 = tension of one"] = F5
    out["string spacing over r_h, over l5"] = ((2 * math.pi**2 / F5)**(1 / 3), (2 * math.pi**2 / F5)**(1 / 3) * x5)
    out["density needed in 1/l5^5"] = 3 / (8 * math.pi * x5**2)
    out["its scale (fifth root) in 1/l5"] = (3 / (8 * math.pi * x5**2))**.2
    out["need over hbar c/r_h^5"] = E0 / math.pi**2
    out["electric steps"] = math.sqrt(2 * 2 * E0 / ALPHA)
    for name, rh, ell in CASES:
        F = need_numbers(rh)[2]
        u = p["force"] * F / (4 * math.pi * (p["wide"] * rh)**2)
        c = {"plane's share": 4 * rh / (math.pi * ell), "bulk bend, wrong sign": 2 * (rh / ell)**2}
        c["planes needed"] = 1 / c["plane's share"]
        c["their spacing in l5"] = 2 * x5 / c["planes needed"]
        c["field at the mouth, T"] = math.sqrt(2 * 4e-7 * math.pi * u)
        sig = 3 * (2.99792458e8)**4 / (6.6743e-11 * 4 * math.pi * ell**2)
        c["lines' energy over the plane's own"] = u / sig
        c["force N"] = F
        c["E kg"] = need_numbers(rh)[3] / 2.99792458e8**2
        out[name] = c
    return out


def K7():
    """The plane's share of the force, the lines' steps and weight, the strings, the need against natural size."""
    G, l, r = sp.symbols("G l r", positive=True)
    sigma = 3 / (4 * sp.pi * G * l**2)
    G5 = G * l
    share = sigma * m("cut", 4) * sp.pi * r**2 / (3 * sp.pi * r / (4 * G5))
    ok = sp.simplify(share - 4 * r / (sp.pi * l)) == 0
    a = amounts()
    n0, n1 = a["steps plain, true"]
    ok = ok and abs(n0 / 2.199e13 - 1) < .002 and abs(n1 / 3.417e13 - 1) < .003
    ok = ok and 1.4e9 < a["r_h/l5"] < 1.6e9 and abs(a["lines' weight outside, in E"][1] - 3.27) < .01
    f5 = a["force in 1/l5^2 = strings of 1/l5^2 = tension of one"]
    ok = ok and abs(f5 / (3 * math.pi / 4 * a["r_h/l5"]) - 1) < 1e-9
    return ok, "plane 4r/(pi l) ok; steps %.3g, %.3g; strings %.3g" % (*a["steps plain, true"], f5)


def K8():
    """Energy above cold: lines in the bulk E k^2/4, strings E k^2 (same holder, small k)."""
    e = sp.Symbol("e", positive=True)
    # lines: f = (1-p/R^2)(1-q/R^2), pq = 1, p = 1+e ; weight (p+q) E ; k = 1 - q/p over sqrt(p) times r_h = 1
    p = 1 + e
    k = (1 - 1 / p**m("root", 2)) / sp.sqrt(p)
    c1 = sp.limit((p + 1 / p - 2) / k**2, e, 0)
    # strings: f = (1-p/R)(1-q/R), p+q = 2 ; weight -pq E ; k = (p-q)/(2 p^2) p
    p, q = 1 + e, 1 - e
    k = (p - q) / (2 * p**2)
    c2 = sp.limit((1 - p * q) / k**2, e, 0)
    return c1 == sp.Rational(1, 4) and c2 == 1, "c = %s, %s" % (c1, c2)


# ---------------------------------------------------------------- light alone
def light_power(k, shape="lines", ells=(1,), ds=0.06, c=0.16):
    """hbar c^2/r_h^2 a clock... in units hbar = c = r_h = 1: power of light on our plane from a mouth of pull k."""
    if shape == "lines":
        b = 1 - k

        def f(y):
            R = 1 + y
            return (y * (2 + y) / R**2) * ((R * R - b) / R**2)
    else:
        b = 1 - 2 * k

        def f(y):
            R = 1 + y
            return (y / R) * ((R - b) / R)
    s = np.arange(0.05, 3.0, ds)
    w = k * s
    tot = 0.0
    for ell in ells:
        L = m("hill", ell * (ell + 1))
        y = 1e-5 * w[0]**2 / (2 * k * L)
        psi, d = np.ones_like(w) + 0j, -1j * w
        while (1 + y) * w[0] < 12:
            fy = f(y)
            h = c * min(2 / w[-1], (1 + y) / (fy + 1e-300) * 1.0, 1 / (abs(f(y * 1.001) - fy) / (y * .001) + 1e-30))

            def q(z):
                return L * f(z) / (1 + z)**2 - w * w
            k1, p1, d1 = fy, d, q(y) * psi
            y2 = y + h / 2 * k1
            k2, p2, d2 = f(y2), d + h / 2 * d1, q(y2) * (psi + h / 2 * p1)
            y3 = y + h / 2 * k2
            k3, p3, d3 = f(y3), d + h / 2 * d2, q(y3) * (psi + h / 2 * p2)
            y4 = y + h * k3
            k4, p4, d4 = f(y4), d + h * d3, q(y4) * (psi + h * p3)
            y += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            psi = psi + h / 6 * (p1 + 2 * p2 + 2 * p3 + p4)
            d = d + h / 6 * (d1 + 2 * d2 + 2 * d3 + d4)
        loc = np.sqrt(w * w - L * f(y) / (1 + y)**2)
        gam = w / (np.abs(1j * loc * psi - d)**2 / 4 / loc)
        z = w * gam / np.expm1(2 * math.pi * s)
        tot += 2 * (2 * ell + 1) / (2 * math.pi) * float(np.sum((z[1:] + z[:-1]) / 2 * np.diff(w)))
    return tot


def K9():
    """Light of an empty hole against the record's 1.7 per cent of 5.1e-29 E; and its fall with k: 4 + 2 D,
    D(D-1) = l(l+1)/4 for lines in the bulk (6.73), 2 for strings (8)."""
    p1 = light_power(1.0, ells=(1, 2))
    a = [light_power(k) for k in (.03, .01)]
    b = [light_power(k, "strings") for k in (.01, .004)]
    s1 = math.log(a[0] / a[1]) / math.log(3)
    s2 = math.log(b[0] / b[1]) / math.log(2.5)
    want = 0.017 * 5.1e-29 * E0
    ok = abs(p1 / want - 1) < .06 and abs(s1 - (5 + math.sqrt(3))) < .15 and abs(s2 - 8) < .25
    return ok, "P(1) = %.3g (record %.3g); powers %.2f, %.2f" % (p1, want, s1, s2)


# ---------------------------------------------------------------- cooling
def efold(n, c):
    """Clocks for the pull to fall by e: n weightless charges in one line of motion each carry k^2/(48 pi)."""
    return 2 * c * E0 * m("two_d", 48) * math.pi / n


def share_above(y):
    """Of a two-dimensional glow, what is carried by quanta above y heats (particles that weigh y heats)."""
    if y > 600:
        return 0.0
    z = np.linspace(y, y + 40, 1601)
    v = z / (np.exp(z) + 1)
    return 12 / math.pi**2 * float(np.sum((v[1:] + v[:-1]) / 2) * (z[1] - z[0]))


def cool_electrons(rh, T, n, c):
    """Pull after T clocks, starting at 1, with electrons of 0.511 MeV alone (light's own power is nothing here)."""
    y1 = m("mass", ME) * 2 * math.pi * rh / HBARC_GEV     # m / heat at k = 1
    t, lk, d, te = 0.0, 0.0, 0.01, efold(n, c)
    while t < T:
        g = share_above(y1 * math.exp(-lk))
        if g <= 0:
            break
        t += te * d / g
        lk -= d
    return math.exp(lk)


def light_alone(T):
    """Pull after T clocks by light alone from k = 0.5, and the clocks from 0.5 to 0.1, 0.01 and (by its power) 1e-25."""
    ks = np.array([.5, .4, .3, .2, .1, .05, .02, .01])
    P = np.array([light_power(k, ells=(1, 2) if k > .2 else (1,)) for k in ks])
    lk, lp = np.log(ks[::-1]), np.log(P[::-1])
    g = np.linspace(math.log(.5), math.log(.01), 4000)
    p = np.exp(np.interp(g, lk, lp))
    rate = 2 * .25 * E0 * np.exp(2 * g) / p
    t = np.concatenate([[0], np.cumsum((rate[1:] + rate[:-1]) / 2 * -np.diff(g))])
    kT = float(np.exp(np.interp(T, t, g)))
    ex = 5 + math.sqrt(3)
    far = math.log10(2 * .25 * E0 / (P[-1] * (ex - 2)) * .01**ex) + 25 * (ex - 2)
    return kT, float(np.interp(-math.log(.1), -g, t)), t[-1], far


def quantum_floor(c):
    """c E k^2 = k/(2 pi): the energy above cold is one quantum of heat."""
    return 1 / (2 * math.pi * c * E0)


def K10():
    """Weightless charges: exponential, 57.6 e-folds to 1e-25. Electrons stop it near the pull whose heat is some
    20 to 30 times below their weight. The least pull hangs on c only."""
    n = steps_on_plane()[1]
    t = [57.56 * efold(n, c) for c in (.25, 1)]
    ok = abs(t[0] / 5.24e17 - 1) < .02 and abs(share_above(0) - 1) < 1e-3
    # the exponential law against a step-by-step sum of the books: d(c E k^2) = -n k^2/(48 pi) dt
    k, X, dt = 1.0, .25 * E0, efold(n, .25) / 2000
    for _ in range(2000):
        X -= n * k * k / (48 * math.pi) * dt
        k = math.sqrt(X / (.25 * E0))
    ok = ok and abs(k - math.exp(-1)) < 2e-3
    e = [cool_electrons(8.5e-18, 2.2e28, n, c) for c in (.25, 1)]
    ok = ok and all(3e-6 < q < 1e-5 for q in e) and abs(quantum_floor(1) / 3.84e-29 - 1) < .01
    return ok, "to 1e-25: %.2g to %.2g clocks; electrons stop at %.2g, %.2g; floor %.2g" % (*t, *e, quantum_floor(1))


# ---------------------------------------------------------------- the README going through
def K11():
    """A cold face that moves at s has the pull sqrt(f'' s). Two nearby rays, dy/dv = f'' y^2/4 - s, by steps."""
    res = []
    for f2, s in ((8., 1e-4), (2., 1e-4), (8., 1e-6)):
        ys = math.sqrt(4 * s / f2)
        k = math.sqrt(f2 * s)
        dt = .002 / k
        y, z = ys * (1 + 1e-7), ys * (1 + 3e-7)
        d0 = z - y

        def g(q):
            return m("bend", f2) * q * q / 4 - s
        for _ in range(1500):                            # three e-folds
            for name in (0, 1):
                q = (y, z)[name]
                a = g(q)
                b = g(q + dt / 2 * a)
                q += dt * b
                y, z = (q, z) if name == 0 else (y, q)
        res.append(math.log((z - y) / d0) / (1500 * dt) / k)
    return all(abs(q - 1) < .01 for q in res), "rate over sqrt(f'' s): %s" % [round(q, 4) for q in res]


def feed(w):
    """W = w E put in at our mouth and taken out at n's, lines in the bulk, round, nothing else changed.
    Weight (2 +- w) E, p q = 1. Returns k at our face, least f on n's side (above 0: no face any more; 1 is reached
    far off only, once the weight there is nought or less)."""
    M = 2 + w
    p = (M + math.sqrt(M * M - 4)) / 2
    k1 = 1 - (1 / p) / p
    k1 *= 1 / math.sqrt(p)
    M = 2 - w                                            # f = 1 - M u + u^2, least at u = M/2
    return k1, 1 - max(M, 0)**2 / 4


def K12():
    """One quantum: 2/sqrt(E) (lines), 1/sqrt(E) (strings) at our face; n's face is gone. With one holder through both
    mouths the energies above cold differ by 2W, so both can't be nought. And the share of a write before 64 e-folds."""
    k1, gap = feed(1e20 / E0)                            # 1e20 quanta, so that floats can see it
    ok = abs(k1 / (2 * math.sqrt(1e20 / E0)) - 1) < 1e-3 and abs(gap / (1e20 / E0) - 1) < 1e-3
    M1, M2, Mc, W = sp.symbols("M1 M2 Mc W")
    ok = ok and sp.simplify(((M1 + W) - Mc) - ((M2 - m("out", 1) * W) - Mc) - (M1 - M2) - 2 * W) == 0
    return ok, "k at our face for 1e20 quanta %.4g; n's least f %.4g" % (k1, gap)


def moving(T, w, f2=8.0, chi=.5):
    """r^2 = 1 + chi w t/T: speed, pull, e-folds in the write, share of the write before 64 e-folds."""
    s = chi * w / (2 * T)
    k = math.sqrt(f2 * s)
    return k, k * T, 64 / (k * T)


def fed_until(T, w):
    """Clocks until 64 e-folds when k = 2 sqrt(w t/T) grows with the feed (lines in the bulk, nothing else changed)."""
    return (48 * math.sqrt(T / w))**(2 / 3)


def flat_order(T):
    """Least order p of a face y^p whose moving pull p s^((p-1)/p), s = 1/(4T), stays within 64 e-folds."""
    for p in range(2, 200):
        if p * T * (1 / (4 * T))**((p - 1) / p) <= 64:
            return p
    return None


def pole(rh, expo=130):
    """Least weight of a magnetic pole, GeV, so that exp(-pi m^2/(g B)) is under exp(-expo) at the mouth of K6; and the
    exponent for the record's 454 TeV. g B = n/(4 alpha B^2)."""
    n, p = steps_on_plane()[1], plane_lines()
    gB = n / (m("four", 4) * ALPHA * p["wide"]**2) * (HBARC_GEV / rh)**2
    return math.sqrt(expo * gB / math.pi), math.pi * 454e3**2 / gB, n


def K13():
    """g B in two ways: from the steps, and from the energy density u = B^2/2 with g = 2 pi/e."""
    rh = CASES[0][1]
    got = pole(rh)[1]
    u = K6u()
    e = math.sqrt(4 * math.pi * ALPHA)
    gB = 2 * math.pi / e * math.sqrt(2 * u) * (HBARC_GEV / rh)**2
    want = math.pi * 454e3**2 / gB
    return abs(got / want - 1) < 1e-6 and want < 1e-4, "exponent for 454 TeV: %.2g (two ways)" % got


def K6u():
    p = plane_lines()
    return p["force"] * 2 * E0 / (4 * math.pi * p["wide"]**2)


CHECKS = (K1, K2, K3, K4, K5, K6, K7, K8, K9, K10, K11, K12, K13)
MUTANTS = (
    ("the need counted with 6 in place of 3", {"need": 6}, K1),
    ("the mouth's area as pi^2 r^3", {"area": 1}, K2),
    ("side push counted once and not three times", {"rule": 1}, K3),
    ("a shell may push twice its energy", {"cap": 2.0}, K4),
    ("the near shape without AdS2's own bend", {"ads": 0}, K5),
    ("the plane's sphere with half its bend", {"s2": 0.5}, K6),
    ("our plane cuts a circle's worth, 2 pi r^2", {"cut": 2}, K7),
    ("lines' inner root taken as 1", {"root": 1}, K8),
    ("light's hill at a third of its height", {"hill": 2 / 3}, K9),
    ("a one-line glow of k^2/(24 pi)", {"two_d": 24}, K10),
    ("electrons a thousand times lighter", {"mass": ME / 1000}, K10),
    ("the moving face with a quarter of its bend", {"bend": 1.0}, K11),
    ("what leaves n isn't counted at n", {"out": 0}, K12),
    ("Dirac's step taken twice as big", {"four": 2}, K13),
)


def selftest():
    t0, bad = time.time(), 0
    for c in CHECKS:
        t = time.time()
        ok, txt = c()
        bad += not ok
        print("%-4s %s  %s  [%.1f s]" % (c.__name__, "ok  " if ok else "FAIL", txt, time.time() - t))
    caught = 0
    for name, change, c in MUTANTS:
        MUT.clear()
        MUT.update(change)
        try:
            ok, _ = c()
            state = "caught" if not ok else "NOT CAUGHT"
        except Exception as err:                         # a crash is not a catch
            ok, state = True, "NOT CAUGHT (crashed: %s)" % type(err).__name__
        MUT.clear()
        caught += not ok
        print("mutant %-46s %-4s %s" % (name, c.__name__, state))
    print("%d checks, %d failed; %d mutants, %d caught; %.0f s" % (
        len(CHECKS), bad, len(MUTANTS), caught, time.time() - t0))
    return 0 if bad == 0 and caught == len(MUTANTS) else 1


def report():
    a = amounts()
    for key, v in a.items():
        print(key, ":", {q: "%.4g" % z for q, z in v.items()} if isinstance(v, dict) else v)
    n = steps_on_plane()[1]
    print("one e-fold, clocks:", ["%.3g" % efold(n, c) for c in (.25, 1)])
    for name, rh, ell in CASES:
        clock = rh / 2.99792458e8
        print(name, "clock %.3g s; to 1e-25 with weightless charges %s s" % (
            clock, ["%.2g" % (57.56 * efold(n, c) * clock) for c in (.25, 1)]))
        for T in WRITES[name]:
            print("  write %.3g: electrons leave k = %s; light alone (from 0.5) %.3g; k for 1, 64 e-folds %.2g %.2g"
                  % (T, ["%.3g" % cool_electrons(rh, T, n, c) for c in (.25, 1)], light_alone(T)[0], 1 / T, 64 / T))
            print("     floor times write: %s" % ["%.3g" % (quantum_floor(c) * T) for c in (.25, 1)])
            for w in (1, 5):
                print("     W = %d E: moving face k, e-folds, share out: lines %s; strings %s; no length %s" % (
                    w, *["%.2g %.2g %.2g" % moving(T, w, *q) for q in ((8., .5), (2., .5), (8., 1.))]))
            print("     nothing else changes, W = E: 64 e-folds after %.2g clocks" % fed_until(T, 1))
            print("     net weight allowed on average, in E and in quanta: %.2g %.2g" % (
                (64 / T)**2 / 4, (64 / T)**2 / 4 * E0))
            print("     steady k if the lines' weightless charges carry off the feed: %.2g" %
                  math.sqrt(48 * math.pi * E0 / T / n))
            print("     flat order needed:", flat_order(T))
            ns = a["force in 1/l5^2 = strings of 1/l5^2 = tension of one"]
            te, kl = efold(3 * ns, 1), 2 * math.pi * rh / ell
            print("     strings' own ripples: e-fold %.2g; bend stops it below k = %.2g; k after the write %.2g" % (
                te, kl, kl * math.sqrt(te / (2 * T))))
        q = pole(rh)
        print("  pole must weigh %.2g GeV; exponent at 454 TeV %.2g; k = m_e heat %.3g" % (
            q[0], q[1], ME * 2 * math.pi * rh / HBARC_GEV))
    la = light_alone(9.3e28)
    print("light alone, clocks 0.5 to 0.1: %.2g; to 0.01: %.2g; to 1e-25: 10^%.0f" % la[1:])
    print("least pull:", ["%.2g" % quantum_floor(c) for c in (.25, 1)])
    print("one quantum on a cold face: lines %.3g, strings %.3g" % (2 / math.sqrt(E0), 1 / math.sqrt(E0)))
    for w in (1, 2, 3, 5):
        print("W = %d E: fixed lines k1 = %.3f, n's least f = %.2f; in step: ours %.3f, n's %s; "
              "no length: ours %.3f, n's %s" % (
                  w, *feed(w), math.sqrt(1 + w / 2), "%.3f" % math.sqrt(1 - w / 2) if w <= 2 else "none",
                  math.sqrt(1 + w), "%.3f" % math.sqrt(1 - w) if w <= 1 else "none"))


if __name__ == "__main__":
    sys.exit(selftest() if "--selftest" in sys.argv else report())
