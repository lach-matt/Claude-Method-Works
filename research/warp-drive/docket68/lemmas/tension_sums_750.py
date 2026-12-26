#!/usr/bin/env python3
"""tension_sums_750.py -- item 750: where does the tension of a cold mouth come from?

The sums behind TENSION-SUMS-750.md.

COMPUTED here, from scratch: the balance of pulls at a still face, with the hole's own heat in it (T1); the pull for each
shared bit and how it goes with size (T2); the same ratio for a pair of opposite charges on one string, any number of
dimensions (T3); what bits one more string brings to our mouth, by the area law and by the probe method (T4); sharing
without a coupling (T5); an electric line in the bulk of 676: its tension e sqrt(sigma), by a bound and by profiles (T6);
how many, how dense, how thick (T7); a bundle that grows: the first face is cold and has a size at once (T8); magnetic
lines on our plane by the plane's own law (T9); poles made in pairs (T10); who pays (T11); the other sources (T12); how
far our plane is drawn out by such a pull (T13).
READ in the record: E = 4.14e27 hbar c/r_h and the two l (COLD-SUMS-748); the push of our plane 3c^4/(4 pi G l^2); the
heavy field's law V = F^2 M^2/2 cos^2 u, sigma = 2 F^2 M, strength g = 2 M^4/sigma, light's strength D = cos^2 u
(FIELD-PROOF H4, H6); 454 TeV a pole, barrier 65 at 1.39 sigma against 69 to 87 (WEIGHT-677); 1.8e8 poles left by one
squeezed bundle on a body's hole at the largest l (ORIGIN-679); a write in clocks (WHICH-742).
RECALLED: a horizon's room is its area/4G5; entropy sqrt(lambda)/3 and tension sqrt(lambda)/(2 pi L^2) of the pair (the
first is worked again in T3); exp(-pi m^2/tension) for a line that snaps; pi m^2/force for a pair born in a field.
ASSUMED: Einstein's law in five dimensions; a round, still mouth; light and heavy field as in 676.
CLOSED here and not read: coupling two entangled sides, the state of light that keeps a face quiet, finding one's half.
Units: hbar = c = 1, lengths in metres or in the mouth's radius r_h, as said.
Run: python3 tension_sums_750.py             the numbers
     python3 tension_sums_750.py --selftest  the checks and the mutants (a mutant that crashes counts as NOT caught)
"""
import math
import sys
import time

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import minimize, minimize_scalar

HBARC = 3.16152677e-26            # J m
GEV = 1.97326980e-16              # GeV m
ALPHA = 7.2973525693e-3
LP2 = 2.612e-70                   # m^2
E0 = 4.14e27                      # E in hbar c/r_h
ELLS = {"small": 0.667e-9, "large": 10.607e-6}
WRITES = {"small": (2.2e28,), "large": (3.7e25, 9.3e28)}
EE = math.sqrt(4 * math.pi * ALPHA)   # one electric step
GG = 2 * math.pi / EE                 # one magnetic step, h/e
MUT = {}


def m(key, default):
    return MUT.get(key, default)


def scales(name, strength=1.0):
    """r_h, G5, l5, our plane's push sigma (1/m^4), the heavy field's mass M (1/m), its size F^2, light's e5^2"""
    ell = ELLS[name]
    g5 = LP2 * ell
    rh = (8 * E0 * g5 / (3 * math.pi))**(1 / 3)
    sig = 3 / (4 * math.pi * LP2 * ell**2)
    mm = (strength * sig / 2)**0.25
    f2 = sig / (2 * mm)
    return {"ell": ell, "G5": g5, "rh": rh, "l5": g5**(1 / 3), "sig": sig, "M": mm, "F2": f2, "e52": 2 * EE**2 / mm,
            "F": 2 * E0 / rh**2, "A": 2 * math.pi**2 * rh**3}


# ---------------------------------------------------------------- the face
def mixed_einstein(gd, xs, want):
    """mixed diagonal Einstein tensor of a diagonal metric"""
    n = len(xs)

    def ch(a, b, c):
        s = 0
        if a == c:
            s += sp.diff(gd[a], xs[b])
        if a == b:
            s += sp.diff(gd[a], xs[c])
        if b == c:
            s -= sp.diff(gd[b], xs[a])
        return s / (2 * gd[a])
    c3 = [[[ch(a, b, c) for c in range(n)] for b in range(n)] for a in range(n)]
    ric = []
    for b in range(n):
        r = 0
        for a in range(n):
            r += sp.diff(c3[a][b][b], xs[a]) - sp.diff(c3[a][b][a], xs[b])
            r += sum(c3[a][a][d] * c3[d][b][b] - c3[a][b][d] * c3[d][b][a] for d in range(n))
        ric.append(sp.simplify(r / gd[b]))
    tot = sum(ric)
    return [sp.simplify(ric[i] - tot / 2) for i in want]


def ball_metric(dim):
    """-f dt^2 + dx^2/f + R(x)^2 (round sphere)"""
    t, x = sp.symbols("t x", positive=True)
    an = sp.symbols("a1:%d" % (dim - 1), positive=True)
    f, rr = sp.Function("f")(x), sp.Function("R")(x)
    gd, w = [-f, 1 / f], rr**2
    for a in an:
        gd.append(w)
        w = w * sp.sin(a)**2
    return gd, (t, x) + an, x, f, rr


def T1():
    """still face: (matter's pull along) + (heat) x d(room)/dx = 3 pi R/(4 G5) = 2E/R; an empty hole: all is heat"""
    gd, xs, x, f, rr = ball_metric(5)
    gt, gx = mixed_einstein(gd, xs, (0, 1))
    G5, f1, rad, r1 = sp.symbols("G5 f1 R R1", positive=True)

    def face(e):
        e = e.doit().subs(sp.diff(rr, x, 2), 0).subs(sp.diff(rr, x), r1)
        return e.subs(sp.diff(f, x), f1).subs(f, 0).subs(rr, rad)
    area = 2 * sp.pi**2 * rad**3
    pull = -face(gx) / (8 * sp.pi * G5) * area                 # minus the push along x, over the whole face
    heat = f1 / (4 * sp.pi)
    room = sp.diff(area / (4 * G5), rad) * r1                  # d(room)/dx
    need = m("need", 3) * sp.pi * rad / (4 * G5)
    ok = sp.simplify(pull + heat * room - need) == 0
    dens = sp.simplify(face(gt) - face(gx)) == 0               # weight = pull on any still face
    rh = sp.Symbol("r", positive=True)                         # the empty hole: f = 1 - r_h^2/x^2, R = x
    empty = (sp.Rational(2) / rh / (4 * sp.pi)) * sp.diff(2 * sp.pi**2 * rh**3 / (4 * G5), rh)
    E = 3 * sp.pi * rh**2 / (8 * G5)
    all_heat = sp.simplify(empty - 2 * E / rh) == 0
    throat = sp.simplify((pull - need).subs(r1, 0)) == 0       # least sphere: no room gained, so all from matter
    return ok and dens and all_heat and throat, \
        "pull + T dS/dx = 3 pi R/(4 G5): %s; empty hole all heat: %s; at a throat all matter: %s" % (
            ok, all_heat, throat)


def T2():
    """2E/r_h over the shared bits; and bits against pull: S goes as F^3 at a cold mouth"""
    bits = 4 * math.pi * E0 / 3 / math.log(2)
    each = 2 * E0 / bits
    exact = sp.Rational(3) * sp.log(2) / (2 * sp.pi)
    r, G5 = sp.symbols("r G5", positive=True)
    S = 2 * sp.pi**2 * r**3 / (4 * G5)
    F = 3 * sp.pi * r / (4 * G5)
    ok = sp.simplify(F / S - m("ratio", 3) / (2 * sp.pi * r**2)) == 0
    ok = ok and abs(each - float(exact)) < 1e-12 and abs(bits / 2.5e28 - 1) < 0.01
    power = sp.simplify(sp.diff(sp.log(S), r) / sp.diff(sp.log(F), r))
    return ok and power == 3, "%.3g bits, %.4f hbar c/r_h^2 a bit (3 ln2/2pi), %.4f a nat; bits go as pull^%s" % (
        bits, each, each / math.log(2), power)


def T3():
    """the pair: string through the sheet horizon of an accelerated pair = string in the hyperbolic hole of AdS_(D).
    room = tension dr/dT at r = L; F/room = (D-2)/(2 pi L^2).  Our round mouth, empty: (D-2)(D-3)/(4 pi r_h^2)"""
    r, D, mu, lam = sp.symbols("r D mu lam", positive=True)
    T = ((D - 1) * r - (D - 3) / r) / (4 * sp.pi)              # f = r^2 - 1 - c/r^(D-3), L = 1
    # check the heat from f itself for D = 5
    c = sp.Symbol("c")
    f5 = r**2 - 1 - c / r**2
    x = sp.Symbol("x", positive=True)
    hot = sp.simplify((sp.diff(f5, r) / (4 * sp.pi)).subs(c, r**2 * (r**2 - 1)) - T.subs(D, 5)) == 0
    room = mu / sp.diff(T, r).subs(r, 1)
    pair = sp.simplify(mu / room)
    five = sp.simplify(room.subs(D, 5).subs(mu, sp.sqrt(lam) / (2 * sp.pi)) - sp.sqrt(lam) / m("third", 3)) == 0
    # our mouth, any D: f = 1 - x^(3-D)
    Tm = sp.diff(1 - x**(3 - D), x).subs(x, 1) / (4 * sp.pi)
    mouth = sp.simplify(Tm * (D - 2))                          # T dS/dr over S
    same = sp.solve(sp.Eq(sp.simplify(mouth / pair), 1), D)
    vals = {d: (float(mouth.subs(D, d)), float(pair.subs(D, d))) for d in (4, 5, 6, 7)}
    return hot and five and same == [5], "pair 3/(2 pi) and mouth 3/(2 pi) at D = 5 only: %s; %s" % (
        same, "; ".join("D=%d: %.3f, %.3f" % (d, *v) for d, v in vals.items()))


def T4():
    """a mouth with strings of whole pull F: f = 1 - c/r^2 - 2b/r, b = 4 G5 F/(3 pi). Room for each unit of pull"""
    r, b, G5, F, c = sp.symbols("r b G5 F c", positive=True)
    # the shape solves the rule: density F/(2 pi^2 r^3), 8 pi G5 density = 3/(2 r^3) d[r^2 (1-f)]/dr
    f = 1 - c / r**2 - 2 * b / r
    law = sp.simplify(sp.Rational(3, 2) / r**3 * sp.diff(r**2 * (1 - f), r)
                      - 8 * sp.pi * G5 * (3 * sp.pi * b / (4 * G5)) / (2 * sp.pi**2 * r**3)) == 0
    gd, xs, x, ff, rr = ball_metric(5)
    gt = mixed_einstein(gd, xs, (0,))[0].subs(ff, f.subs(r, x)).subs(rr, x).doit()
    law = law and sp.simplify(-gt - 8 * sp.pi * G5 * (3 * sp.pi * b / (4 * G5)) / (2 * sp.pi**2 * x**3)) == 0
    S = sp.pi**2 * r**3 / (2 * G5)
    T = sp.simplify((sp.diff(f, r) / (4 * sp.pi)).subs(c, r**2 - 2 * b * r))     # (r-b)/(2 pi r^2)
    dbdF = 4 * G5 / (3 * sp.pi)
    # at the same heat
    drdb = -sp.diff(T, b) / sp.diff(T, r)
    same_T = sp.simplify(sp.diff(S, r) * drdb * dbdF)
    # at the same weight of the hole: r^2 - 2br = c
    same_M = sp.simplify(sp.diff(S, r) * (r / (r - b)) * dbdF)
    # the probe: free energy -tau r_h(T), room = tau dr_h/dT
    probe = sp.simplify(1 / sp.diff(T, r))
    a = [sp.simplify(q.subs(b, v)) for q in (same_T, probe) for v in (0, r)]
    ok = a == [-m("sign", 2) * sp.pi * r**2, 2 * sp.pi * r**2] * 2
    ok = ok and sp.simplify(same_M.subs(b, 0) - 2 * sp.pi * r**2) == 0 and sp.simplify(same_T - probe) == 0
    aver = sp.simplify(S / (3 * sp.pi * r / (4 * G5)))         # cold: all F gives all S
    ok = ok and sp.simplify(aver - 2 * sp.pi * r**2 / 3) == 0
    x5 = (8 * E0 / (3 * math.pi))**(1 / 3)
    return ok and law, "nats for one unit of pull, in r_h^2: same heat empty %s, cold %s; same weight, empty +2 pi; \
average %s; the pair would be 2 pi/3.  One string 1/l5^2: %.2g nats at the margin" % (
        a[0] / r**2, a[1] / r**2, aver / r**2, 2 * math.pi * x5**2)


def T5():
    """sharing without a coupling: the pull at A is -tr(rho_A dH_A/dx). A full pair and a plain mixture give the same.
    With a field between them the same two differ. And a fixed count of lines: a full pull, nothing shared"""
    z, x, y = np.diag([1., -1]), np.array([[0, 1.], [1, 0]]), np.array([[0, -1j], [1j, 0]])
    one = np.eye(2)
    pair = np.zeros(4)
    pair[1], pair[2] = math.cos(0.7), -math.sin(0.7)           # nearly a full bit
    full = np.outer(pair, pair)
    mix = np.kron(np.diag([math.cos(.7)**2, math.sin(.7)**2]), np.diag([math.sin(.7)**2, math.cos(.7)**2]))
    dHA = 0.7 * z + 0.4 * x                                    # any change of A's own energy
    join = sum(np.kron(q, q) for q in (x, y, z)).real
    lone = [float(np.trace(rho @ np.kron(dHA, one)).real) for rho in (full, mix)]
    if m("joined", 0):
        lone = [float(np.trace(rho @ (np.kron(dHA, one) + join)).real) for rho in (full, mix)]
    tied = [float(np.trace(rho @ join).real) for rho in (full, mix)]
    vals = np.linalg.eigvalsh(full.reshape(2, 2, 2, 2).trace(axis1=1, axis2=3))
    shared = -sum(v * math.log2(v) for v in vals if v > 1e-12)
    steps = 3.4e13
    return abs(lone[0] - lone[1]) < 1e-12 and abs(tied[0] - tied[1]) > 1.9 and shared > 0.97, \
        "own energies only: %.3f, %.3f (shared %.2f bit, 0); with a field between: %.1f, %.1f; a count known only to \
lie under 3.4e13 shares at most %.0f bits" % (*lone, shared, *tied, math.log2(2 * steps + 1))


# ---------------------------------------------------------------- lines in the bulk of 676
def tube(power, width, amp, bend, strength=1.0):
    """tension in M^2 of one electric step for u = pi/2 - v(r), v = amp exp(-(r/width)^bend), r in 1/M; light's strength
    cos^(2 power) u, e5^2 = e^2 I/M with I the same strength summed across our plane"""
    if not (0.05 < width < 1e4 and 0 < amp <= math.pi and 0.3 < bend < 12):
        return 1e9
    s = np.linspace(1e-6, 1, 1500)
    r = s * width * max(6.0, 40**(1 / bend))
    v = amp * np.exp(-(r / width)**bend)
    dv = np.gradient(v, r)
    w = 4 * math.pi * r * r

    def integ(q):
        return float(np.sum((q[1:] + q[:-1]) / 2 * np.diff(r)))
    own = integ(w * (dv**2 + np.sin(v)**2) / 2) / strength
    across = {1: 2.0, 2: 4 / 3, 3: 16 / 15}[power]
    return own + across * EE**2 / 2 / max(integ(w * np.sin(v)**(2 * power)), 1e-300)


def best_tube(power, strength=1.0, top=1e4):
    out = None
    for w0 in (1.0, 5.0):
        for a0 in (0.5, 1.4):
            q = minimize(lambda p: tube(power, min(math.exp(p[0]), top), p[1], p[2], strength),
                         [math.log(w0), a0, 1.5], method="Nelder-Mead",
                         options={"maxiter": 500, "xatol": 1e-4, "fatol": 1e-8})
            if out is None or q.fun < out[0]:
                out = (float(q.fun), math.exp(q.x[0]), float(q.x[1]))
    return out


def T6():
    """one electric step in the bulk of 676: tension >= e sqrt(sigma), exact, whatever M and the strength; no width of
    its own.  The same number is the largest pull a field can have on one charge on our plane"""
    F2, M, e, d, c = sp.symbols("F2 M e d c", positive=True)
    sig = 2 * F2 * M
    e52 = m("two", 2) * e**2 / M
    dens = F2 * M**2 * c**2 / 2 + e52 * d**2 / (2 * c**2)
    c0 = [q for q in sp.solve(sp.diff(dens, c), c) if q.is_positive]
    line = sp.simplify(dens.subs(c, c0[0]) / d)                # energy for each step and length: no d left
    ok = sp.simplify(line - e * sp.sqrt(sig)) == 0
    # our plane in an electric field: V0 (1 - Ee^2/Ec^2): push sigma sqrt(1 - ..), gone at Ec = F M e5 = the same
    Ec = sp.sqrt(F2 * M**2 * e52)
    ok = ok and sp.simplify(Ec - e * sp.sqrt(sig)) == 0
    bound = EE * math.sqrt(2)                                  # in M^2 at strength one
    row = []
    for w in (1, 3, 10, 100):                                  # the best height at each width
        q = minimize_scalar(lambda a: tube(1, w, math.exp(a), 1.5), bounds=(-14, 1), method="bounded")
        row.append((w, q.fun / bound))
    ok = ok and all(q[1] >= 1 for q in row) and row[-1][1] < 1.002 and row[0][1] > row[1][1] > row[2][1] > row[3][1]
    p2, p3 = best_tube(2), best_tube(3)
    ok = ok and 0.5 < p2[1] < 30 and p2[0] > bound
    s = {k: scales(k) for k in ELLS}
    tw = {k: EE * math.sqrt(v["sig"]) for k, v in s.items()}
    return ok, "tension e sqrt(sigma) = %.3g N, %.3g N (small, large), (%.1f TeV)^2, (%.1f TeV)^2; by width, over the \
bound: %s; if light fades faster (cos^4, cos^6): %.2f, %.2f times that, %.1f and %.1f/M wide; many lines together: \
%.2f, %.2f" % (
        tw["small"] * HBARC, tw["large"] * HBARC, math.sqrt(tw["small"]) * GEV / 1e3, math.sqrt(tw["large"]) * GEV / 1e3,
        ", ".join("%g/M %.3f" % q for q in row), p2[0] / bound, p3[0] / bound, p2[1], p3[1],
        math.sqrt(4 / 3 / 2), math.sqrt(16 / 15 / 2))          # many: cos u = 1 inside, least of (1 + k d^2)/2d


def T7():
    """how many, how dense, how thick"""
    out, ok = {}, True
    for k in ELLS:
        s = scales(k)
        one = EE * math.sqrt(s["sig"])
        cap = m("cap", 1) * s["F2"] * s["M"]**2                # densest the loose lines get: V0 + as much field
        need = 3 / (8 * math.pi * s["G5"] * s["rh"]**2)
        ratio = need / cap
        ok = ok and abs(ratio / (s["ell"] / (s["M"] * s["rh"]**2)) - 1) < 1e-9
        v0 = cap / 2
        q = math.sqrt(2 * s["A"] * (s["F"] - s["A"] * v0) / s["e52"])
        thick = (3 * s["F"] / cap / (4 * math.pi))**(1 / 3)
        rr = np.geomspace(1, 1000, 20001) * s["rh"]            # weight outside, lines gone out evenly all round
        area = 2 * math.pi**2 * rr**3
        dq = q / area
        full = dq * math.sqrt(s["e52"]) > s["M"] * math.sqrt(s["F2"])
        dens = np.where(full, v0 + s["e52"] * dq**2 / 2, one * dq)
        step = (dens * area)[1:] / 2 + (dens * area)[:-1] / 2
        run = np.concatenate([[0], np.cumsum(step * np.diff(rr))]) * s["rh"] / E0
        far = [float(np.interp(w * s["rh"], rr, run)) for w in (10, 100, 1000)]
        ok = ok and abs(dens[0] * area[0] / s["F"] - 1) < 1e-9
        out[k] = {"loose": s["F"] / one, "need/cap": ratio, "squeezed": q, "bundle/r_h": thick / s["rh"],
                  "own size, m": math.sqrt(s["ell"] / s["M"]), "own size/r_h": math.sqrt(s["ell"] / s["M"]) / s["rh"],
                  "natural": s["F"] * s["l5"]**2, "one l5^2": one * s["l5"]**2,
                  "weight outside to 10, 100, 1000 r_h, in E": far,
                  "snap mass TeV": math.sqrt(70 * one / math.pi) * GEV / 1e3, "M TeV": s["M"] * GEV / 1e3,
                  "weight J a metre": one * HBARC, "pole pull N": GG * math.sqrt(s["sig"]) * HBARC, "r_h": s["rh"]}
        ok = ok and out[k]["need/cap"] > 1e3 and abs(out[k]["natural"] / 3.6e9 - 1) < .02
    ok = ok and 7e18 < out["small"]["loose"] < 1e19 and 1.9e20 < out["large"]["loose"] < 2.5e20
    return ok, out


def T8():
    """a bundle of width d whose pull grows: f = 1 - 2b r^2/(r^3 + d^3). The first face is a double nought (cold), at
    r = 2^(1/3) d, at once. For any smooth f = 1 - F j(r) the same: the first nought sits at the top of j"""
    r, d, b, G5 = sp.symbols("r d b G5", positive=True)
    j = r**2 / (r**3 + d**3) if m("core", 1) else r / (r**2 + d**2)
    f = 1 - 2 * b * j
    top = [q for q in sp.solve(sp.numer(sp.together(sp.diff(j, r))), r) if q.is_positive]
    r0 = top[0]
    b0 = sp.simplify(1 / (2 * j.subs(r, r0)))
    f0, f1 = sp.simplify(f.subs(b, b0).subs(r, r0)), sp.simplify(sp.diff(f, r).subs(b, b0).subs(r, r0))
    f2 = float(sp.diff(f, r, 2).subs(b, b0).subs(r, r0).subs(d, 1))
    dens = sp.Rational(3, 2) / r**3 * sp.diff(r**2 * (1 - f), r) / (8 * sp.pi * G5)
    pull = sp.simplify((dens * 2 * sp.pi**2 * r**3).subs(b, b0).subs(r, r0))
    rule = sp.simplify(pull - 3 * sp.pi * r0 / (4 * G5)) == 0
    core = sp.limit((1 - f) / r**2, r, 0)                      # smooth middle
    ok = f0 == 0 and f1 == 0 and f2 > 0 and rule and sp.simplify(r0 - 2**sp.Rational(1, 3) * d) == 0
    ok = ok and core.is_finite and all(f.subs({b: b0 * .999, d: 1, r: q}) > 0 for q in (.5, 1, 1.26, 2, 9))
    return ok, "first face at r = %.3f d, no pull there (%s, %s), f'' > 0; 4 G5 F/(3 pi) with F on the face gives its \
size: %s; far pull then %.3f of that" % (float(r0 / d), f0, f1, rule,
                                          float((3 * sp.pi * b0 / (4 * G5) / pull).subs(d, 1)))


# ---------------------------------------------------------------- lines on our plane
def plane_face(kind):
    """cold face in an empty bulk, A^2 AdS2 + dr^2 + B^2 dO2, round cap at r = 0, our plane at the edge. kind 'stiff':
    lines push sideways as they pull along; 'own': our plane's own law far above sigma, no push sideways"""
    want = {"stiff": 1.0, "own": m("own", 0.5)}[kind]          # -A'/A over B'/B at our plane

    def rhs(_, q):
        A, a, B, b, vol = q
        return [a, -(1 / A + a * a / A + 2 * a * b / B), b, 1 / B - b * b / B - 2 * a * b / A, B * B]

    def edge(_, q):
        return q[1] * q[2] + want * q[0] * q[3]
    edge.terminal, edge.direction = True, -1
    e = 1e-3
    s = solve_ivp(rhs, (e, 9), [1 - e * e / 6, -e / 3, e + e**3 / 18, 1 + e * e / 6, e**3 / 3], events=edge,
                  rtol=1e-11, atol=1e-13)
    A, a, B, b, vol = s.y_events[0][0]
    rh = (4 * vol / math.pi)**(1 / 3)
    con = (a / A)**2 + 4 * a * b / (A * B) + (b / B)**2 + 1 / A**2 - 1 / B**2
    flux = B * B * A * a / vol + 1                             # (A^2)' over the edge against -2 inside
    pull = {"stiff": B * b, "own": 1.5 * B * b}[kind]          # times 1/G5: 4 pi B^2 x tension of the lines
    return {"wide": B / rh, "force": pull / (3 * math.pi * rh / 4), "con": con, "flux": flux}


def T9():
    """our plane's own law (FIELD-PROOF P3): pull along sigma sqrt(1+2x). Far above sigma every whole step pulls
    g sqrt(sigma), no more. So the count is F/(g sqrt(sigma)), and the lines weigh like strings out to R_Q"""
    st, ow = plane_face("stiff"), plane_face("own")
    ok = abs(st["force"] - 1.1073) < 1e-3 and abs(st["wide"] - 1.4766) < 1e-3          # COLD-SUMS' K6
    ok = ok and max(abs(st["con"]), abs(ow["con"]), abs(st["flux"]), abs(ow["flux"])) < 1e-5
    out = {}
    whole = quad(lambda t: 1 / (math.sqrt(1 + t**4) + t * t), 0, np.inf)[0]
    ok = ok and abs(whole - 1.23605) < 1e-4                    # Born and Infeld's number, as in WEIGHT-677
    for k in ELLS:
        s = scales(k)
        F = ow["force"] * s["F"]
        n = F / (GG * math.sqrt(s["sig"]))
        tight = F / (4 * math.pi * (ow["wide"] * s["rh"])**2) / s["sig"]
        rq = math.sqrt(F / (4 * math.pi * s["sig"]))
        lo = ow["wide"] * s["rh"] / rq
        out_e = 4 * math.pi * s["sig"] * rq**3 * quad(lambda t: 1 / (math.sqrt(1 + t**4) + t * t), lo, np.inf)[0]
        most = s["l5"] * s["M"]                                # thinner than l5 beyond a tension sigma/most
        out[k] = {"steps": n, "tension/sigma": tight, "R_Q/r_h": rq / s["rh"], "weight outside/E": out_e * s["rh"] / E0,
                  "law ends at/sigma": 1 / most, "short by": tight * most}
        ok = ok and n > 1e17 and out[k]["weight outside/E"] > 1e3
    out["stiff steps"] = math.sqrt(16 * ALPHA * E0) * st["wide"] * math.sqrt(st["force"])
    ok = ok and abs(out["stiff steps"] / 3.417e13 - 1) < 3e-3 and 0.9 < ow["force"] < 1.4
    out["faces"] = (st, ow)
    return ok, out


def T10():
    """poles made in pairs: what one squeezed bundle leaves on the mouth, as a share of the pull; a leap in one act"""
    big, sm = scales("large"), scales("small")
    left = {"large": 1.8e8, "small": 1.8e8 * (sm["rh"] / big["rh"])**2 * math.sqrt(sm["sig"] / big["sig"])}
    ow = plane_face("own")["force"]
    share = {k: left[k] * GG * math.sqrt(scales(k)["sig"]) / (ow * scales(k)["F"]) for k in ELLS}
    rest = {k: 2 * 454e3 * math.sqrt(ELLS["large"] / ELLS[k]) / GEV for k in ELLS}       # a pair, 1/m
    n = {k: ow * scales(k)["F"] / (GG * math.sqrt(scales(k)["sig"])) for k in ELLS}
    bill = {k: n[k] * rest[k] * scales(k)["rh"] / E0 for k in ELLS}
    act = math.pi * m("mass", 2)**2 * E0**2 / (2 * E0)          # pi M^2/force, M = 2E, force 2E/r_h
    ok = all(v < 1e-6 for v in share.values()) and abs(act / (2 * math.pi * E0) - 1) < 1e-9
    ok = ok and all(1e-6 < v < 1 for v in bill.values())
    return ok, {"left": left, "share of the pull": share, "needed": n, "rest energy of them all / E": bill,
                "leap: one in 10^": act / math.log(10), "ways to share, nats": 4 * math.pi * E0 / 3}


def T11():
    """who pays. Holder with pull = weight along, side push q x weight: outside weight 2E/(3q-1); so at least E for
    q <= 1. Strings: E (2R/r_h - 1) out to R. At one E a cold mouth with lines has 2^(-3/2) of the room"""
    q, R, r, b, G5 = sp.symbols("q R r b G5", positive=True)
    rho = R**(-3 * (1 + q))                                    # from energy kept with p_x = -rho
    kept = sp.simplify(sp.diff(rho, R) + 3 * (rho + q * rho) / R) == 0
    out = 2 * sp.integrate(sp.simplify(rho * R**3), (R, 1, sp.oo), conds="none")     # in E, since rho_c A = 2E/r_h
    ok = kept and sp.simplify(out - 2 / (3 * q - 1)) == 0 and out.subs(q, 1) == 1
    E = 3 * sp.pi * b**2 / (8 * G5)
    f = (1 - b / r)**2
    ok = ok and sp.simplify(3 * sp.pi * r**2 * (1 - f) / (8 * G5) / E - (2 * r / b - m("string", 1))) == 0
    ok = ok and sp.simplify((1 / (8 * sp.pi * G5) * sp.Rational(3, 2) / r**3 * sp.diff(r**2 * (1 - f), r)
                             * 2 * sp.pi**2 * r**3) - 2 * E / b) == 0
    room = 2**-1.5
    far = {k: 2 * ELLS[k] / scales(k)["rh"] for k in ELLS}
    return ok, "outside weight 2E/(3q-1): %s for lines (q = 1), no end for q <= 1/3; strings to R: E(2R/r_h - 1), out \
to l %.2g E (small), %.2g E (large); room at one E: %.3f" % (out.subs(q, 1), far["small"], far["large"], room)


def T12():
    """the other sources, as shares of 2E/r_h (plus = pulls)"""
    out = {}
    # the leak, read on our plane: our own law in four dimensions with f = 1 - r_h^2/r^2
    gd, xs, x, f, rr = ball_metric(4)
    gt, gx = mixed_einstein(gd, xs, (0, 1))
    dens = [sp.simplify(q.subs(f, 1 - 1 / x**2).subs(rr, x).doit().subs(x, 1)) for q in (gt, gx)]
    leak = float(-dens[0])                                     # 8 pi G r_h^2 x density of the leak at the face; 1 = need
    for k in ELLS:
        s = scales(k)
        own = s["sig"] * m("cut", 4) * math.pi * s["rh"]**2 / s["F"]
        out[k] = {"our plane": own, "the bulk's bend": -2 * (s["rh"] / s["ell"])**2,
                  "the README's light": [-1 / (2 * t) for t in WRITES[k]], "one hbar c/r_h^5": math.pi**2 / E0}
        if abs(own / (4 * s["rh"] / (math.pi * s["ell"])) - 1) > 1e-6:
            return False, "plane's share"
    out["the leak on our plane"] = leak
    ok = leak == -1.0 and dens[0] == dens[1] and out["small"]["our plane"] < 2e-8
    return ok, out


def T13():
    """a pull F that is tied to our plane draws it out: 4 pi R^2 sigma >= F asks for R = sqrt(F/(4 pi sigma))"""
    out = {}
    for k in ELLS:
        s = scales(k)
        rad = math.sqrt(s["F"] / (m("ring", 4) * math.pi * s["sig"]))
        out[k] = (rad, rad / s["rh"])
    a = scales("large")
    ok = abs(out["large"][1] / math.sqrt(math.pi * a["ell"] / (4 * a["rh"])) - 1) < 1e-6
    return ok, {k: "%.2g m, %.2g r_h" % v for k, v in out.items()}


CHECKS = (T1, T2, T3, T4, T5, T6, T7, T8, T9, T10, T11, T12, T13)
MUTANTS = (
    ("the need taken as 2 pi R/(4 G5)", {"need": 2}, T1),
    ("room for each pull off by 2/3", {"ratio": 2}, T2),
    ("the pair's entropy taken as a half", {"third": 2}, T3),
    ("one string at fixed heat brings bits to an empty mouth", {"sign": -2}, T4),
    ("a coupling slipped into 'sharing alone'", {"joined": 1}, T5),
    ("light's strength across our plane 1/M, not 2/M", {"two": 1}, T6),
    ("loose lines taken twice as dense", {"cap": 2}, T7),
    ("a core with a sharp middle", {"core": 0}, T8),
    ("our plane pushes sideways as if stiff", {"own": 1.0}, T9),
    ("a mouth in the leap weighs E, not 2E", {"mass": 1}, T10),
    ("strings weigh nothing outside", {"string": 0}, T11),
    ("our plane's edge taken as a disc", {"cut": 1}, T12),
    ("our plane drawn out on one side of a disc", {"ring": 1}, T13),
)


def show(v):
    if isinstance(v, dict):
        return "{" + "; ".join("%s: %s" % (a, show(b)) for a, b in v.items()) + "}"
    if isinstance(v, (list, tuple)):
        return "(" + ", ".join(show(q) for q in v) + ")"
    return "%.4g" % v if isinstance(v, float) else str(v)


def main():
    good, t0 = 0, time.time()
    for c in CHECKS:
        MUT.clear()
        ok, text = c()
        good += bool(ok)
        print("[%s] %s: %s" % ("ok" if ok else "FAIL", c.__name__, show(text)))
    print("checks: %d/%d (%.1f s)" % (good, len(CHECKS), time.time() - t0))
    if "--selftest" not in sys.argv:
        return good == len(CHECKS)
    caught = 0
    for name, change, c in MUTANTS:
        MUT.clear()
        MUT.update(change)
        try:
            hit = not c()[0]
            word = "caught" if hit else "MISSED"
        except Exception as x:
            hit, word = False, "CRASHED, not caught (%s: %s)" % (type(x).__name__, x)
        caught += hit
        print("  [%s] %s: %s" % (word, c.__name__, name))
    MUT.clear()
    print("mutants: %d/%d (%.1f s)" % (caught, len(MUTANTS), time.time() - t0))
    return good == len(CHECKS) and caught == len(MUTANTS)


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
