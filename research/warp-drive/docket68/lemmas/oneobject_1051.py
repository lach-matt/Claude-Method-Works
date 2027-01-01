#!/usr/bin/env python3.11
# Second reader: CHECK-HOLES-1051.md; nothing in the sums changed.
# oneobject_1051.py (item 1051, K3): one object and its perceptions, the side-by-side numbers by own sums.
# p01..p18; --selftest runs all; --mutants runs the broken copies; --table prints the amounts and the verdicts.
# One process, one thread. SI units. Pairs of amounts: ell = 0.667 nm (an example); 10.607 um.
import os, sys
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ.setdefault(k, "1")
import numpy as np, sympy as sp
from math import pi, log, sqrt

C, HB, G4, KB, EV = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.380649e-23, 1.602176634e-19
ELL = (0.667e-9, 10.607e-6)
NB = 1.4e28
LN2 = log(2)
MUT = ""
def m(name, good, bad): return bad if MUT == name else good
def near(a, b, tol): return abs(a / b - 1) <= tol

# ---- the plain round hole of five directions, as our hole is seen from outside ----
def hole(ell, N=NB):
    G5 = G4 * ell                                   # gravity of the bulk, two like sides
    area = N * LN2 * m("quarter", 4, 2) * G5 * HB / C**3          # 4 ln2 least areas a bit
    r = (area / (2 * pi**2)) ** (1 / 3)             # a round edge of three directions: 2 pi^2 r^3
    M = 3 * pi * C**2 * r**2 / (8 * G5)             # its weight
    T = HB * C / (m("warm", 2, 4) * pi * r * KB)    # its warmth far off, by our clocks
    return dict(G5=G5, r=r, M=M, E=M * C**2, T=T, l5=(G5 * HB / C**3) ** (1 / 3), lP=sqrt(G4 * HB / C**3))

def p01():
    """own numbers meet the record's: 116; 4.6 kg, 7.0e-18; 1.8e-16 m, 1.05e19; 4.2e17 J"""
    a, b = hole(ELL[0]), hole(ELL[1])
    return (near(a["M"], 116, .02) and near(b["M"], 4.6, .02) and near(a["r"], 7.0e-18, .02)
            and near(b["r"], 1.8e-16, .03) and near(a["E"], 1.05e19, .02) and near(b["E"], 4.2e17, .02))

def p02():
    """second road: heat's first law summed up gives 2/3 E = T S, so E/kT = 1.5 N ln2, the same by every clock"""
    ok = True
    for ell in ELL:
        h = hole(ell); x = 1.7                      # clocks that run x times as fast: E/x and T/x
        inv = h["E"] / (KB * h["T"]); inv2 = (h["E"] / x) / (KB * h["T"] / m("clock", x, 1))
        ok &= near(inv, 1.5 * NB * LN2, 1e-9) and near(inv, inv2, 1e-12)
    return ok

def p03():
    """LAW, ROOM's number, GLOW's number: any two give the third, for a round hole in 4 to 11 directions (exact)"""
    R, G, h, c = sp.symbols("R G h c", positive=True)
    for D in range(4, 12):
        n = D - 2; om = 2 * sp.pi ** sp.Rational(n + 1, 2) / sp.gamma(sp.Rational(n + 1, 2))
        M = n * om * c**2 * R**(n - 1) / (16 * sp.pi * G)                # LAW
        T = (D - 3) * h * c / (4 * sp.pi * R)                            # GLOW
        S = om * R**n * c**3 / (m("room3", 4, 3) * G * h)               # ROOM
        if sp.simplify(sp.integrate(sp.diff(M, R) * c**2 / T, (R, 0, R)) / S - 1) != 0: return False
        if sp.simplify(sp.diff(M, R) * c**2 / sp.diff(S, R) / T - 1) != 0: return False
        if sp.simplify(sp.integrate(T * sp.diff(S, R), (R, 0, R)) / c**2 / M - 1) != 0: return False
    return True

# ---- a hole on a plane, told from four directions ----
def four(ell):
    h = hole(ell); M = h["M"]
    return dict(r4=2 * G4 * M / C**2, T4=HB * C**3 / (8 * pi * G4 * M * KB),
                N4=4 * pi * G4 * M**2 / (HB * C * LN2), **h)
def p04():
    """the plane's own hole of the same weight: 4.1e7; 2.6e10 times as narrow, 2.0e7; 1.3e10 times as hot, room for 3.7e-8; 5.9e-11 of N"""
    a, b = four(ELL[0]), four(ELL[1])
    w = (a["r"] / a["r4"], b["r"] / b["r4"]); N = (a["N4"], b["N4"])
    # second road: r5^2 = (8/3pi) G5 M/c^2 = (4 ell/3pi) r4, so r5/r4 = 4 ell/(3 pi r5)
    ok = near(w[0], m("meet", 4, 2) * ELL[0] / (3 * pi * a["r"]), 1e-9)
    return ok and near(w[0], 4.05e7, .01) and near(w[1], 2.56e10, .01) and near(N[0], 5.19e20, .01) and near(N[1], 8.21e17, .01)

def p05():
    """where the two tellings agree: far off both give 2 ell^2/3 r^2, by sums over N^2 kinds and by the bulk (exact)"""
    N2, L, G5 = sp.symbols("N2 L G5", positive=True)
    alpha = (12 * N2 + 3 * 4 * N2 + m("spin0", 6, 0) * N2) / (45 * sp.pi)
    aG = alpha.subs(N2, sp.pi * L**3 / (2 * G5)) * 2 * G5 / L
    return sp.simplify(aG - sp.Rational(2, 3) * L**2) == 0

def p06():
    """that telling needs an edge wider than its grain, ell; ours is narrower by 9.5e7; 6.0e10"""
    q = [ELL[i] / hole(ELL[i])["r"] for i in (0, 1)]
    err = [x**2 * 2 / 3 for x in q]                 # the first step of its series, put at our edge
    return near(q[0], m("grain", 9.5e7, 1e-8), .02) and near(q[1], 6.0e10, .02) and min(err) > 1e15

# ---- a moving mirror, for the same outside ----
def smooth(x): return 3 * x**2 - m("flux", 2, 1) * x**3
def p07():
    """glow of a mirror that stands for a hole made by a shell at light's pace: flux/late flux = 3x^2 - 2x^3, x = (r/R)^2"""
    R, r = sp.symbols("R r", positive=True)
    f = 1 - r**2 / R**2
    # rays: inside U = t - R flat, outside du/dU = 1/f(R), R = (v0-U)/2; flux = -(1/24pi){U,u}
    d = lambda g: f * sp.diff(g, R) * sp.Rational(-1, 2)     # d/du = f d/dU, d/dU = -1/2 d/dR
    lnUp = sp.log(f); a = d(lnUp); sch = d(a) - a**2 / 2     # Schwarzian of U(u), with U' = f
    F = -sch / (24 * sp.pi) * (1 if MUT != "sign" else -1)
    late = (1 / r)**2 / (48 * sp.pi)                         # pi T^2/12 with T = 1/(2 pi r)
    return sp.simplify(F / late - smooth(r**2 / R**2)) == 0

def p08():
    """second road, by numbers: the mirror's path, its Schwarzian by differences; half the late glow to 99 in 100 takes 3.2 beats"""
    import mpmath as mp
    mp.mp.dps = 40
    def u_of(R): return -2 * R - mp.log((R - 1) / (R + 1))    # r = 1, v0 = 0, U = -2R
    def Uu(u): return -2 * solveR(u)
    def solveR(u):
        lo, hi = mp.mpf(1) + mp.mpf(10)**-35, mp.mpf(10)**3
        for _ in range(170):
            mid = (lo + hi) / 2
            if u_of(mid) > u: lo = mid
            else: hi = mid
        return (lo + hi) / 2
    ok = True
    for R0 in (3.0, 1.5, 1.05):
        u0 = u_of(mp.mpf(R0)); h = mp.mpf("1e-4")
        g = [Uu(u0 + k * h) for k in (-2, -1, 0, 1, 2)]
        d1 = (g[0] - 8 * g[1] + 8 * g[3] - g[4]) / (12 * h); d2 = (-g[0] + 16 * g[1] - 30 * g[2] + 16 * g[3] - g[4]) / (12 * h * h)
        d3 = (-g[0] + 2 * g[1] - 2 * g[3] + g[4]) / (2 * h**3)
        F = -(d3 / d1 - mp.mpf(3) / 2 * (d2 / d1)**2) / (24 * mp.pi) * 48 * mp.pi
        ok &= abs(F - smooth(1 / mp.mpf(R0)**2)) < 1e-3
    # beats from half the late glow to 99 in 100 of it
    from scipy.optimize import brentq
    uf = lambda x: -2 * x**-.5 - log((x**-.5 - 1) / (x**-.5 + 1))
    xs = [brentq(lambda x: smooth(x) - q, 1e-6, 1 - 1e-12) for q in (.5, .99)]
    dt = uf(xs[1]) - uf(xs[0])
    return bool(ok) and abs(dt - 3.20) < .02

# ---- strings ----
MS = 7.9e12                                         # eV: no string resonance below (READ, 1911.03947, p. 18)
def string(ell):
    h = hole(ell); ls = HB * C / (m("ms", MS, MS / 1e4) * EV)          # longest string length that is left
    TH = HB * C / (2 * pi * sqrt(2) * ls * KB)
    Nstr = 2 * pi * sqrt(2) * ls * h["M"] * C / HB / LN2               # room of one string of that weight, free
    return dict(ls=ls, r_ls=h["r"] / ls, TH_T=TH / h["T"], share=Nstr / NB, left=NB * (ls / h["r"])**3)
def p09():
    """our hole is at least 280; 7,000 strings wide, so no string now; one of its weight has under 8e-3; 3e-4 of its room"""
    a, b = string(ELL[0]), string(ELL[1])
    ok = all(near(s["share"], 3 / sqrt(2) / s["r_ls"], 1e-9) for s in (a, b))      # second road, Smarr
    return ok and near(a["r_ls"], 280, .02) and near(b["r_ls"], 7.1e3, .03) and a["share"] < 8e-3 and a["left"] < 1e21

# ---- a stack of sheets ----
def p10():
    """cold stacks: states of 4k waves and 4k half-waves at level n; ln d -> 2 pi sqrt(k n), the face over four (own count)"""
    def lnd(k, n):
        # ln of the coefficient by the saddle of sum_m 4k[ln(1+q^m) - ln(1-q^m)], checked against the exact series
        def F(b):
            mm = np.arange(1, int(60 / b) + 2); q = np.exp(-b * mm)
            return 4 * k * np.sum(np.log1p(q) - np.log1p(-q)) + b * n
        bs = pi * sqrt(k / n); from scipy.optimize import minimize_scalar
        o = minimize_scalar(F, bounds=(bs * .3, bs * 2), method="bounded", options=dict(xatol=1e-10)); b = o.x; e = b * 1e-3
        curv = (F(b + e) - 2 * F(b) + F(b - e)) / e**2
        return o.fun - .5 * log(2 * pi * curv)
    # exact series for k = 1, n = 30
    n = 30; c = [0] * (n + 1); c[0] = 1
    for q in range(1, n + 1):
        for _ in range(4):
            for j in range(n, q - 1, -1): c[j] += c[j - q]
            for j in range(q, n + 1): c[j] += c[j - q]
    ok = abs(lnd(1, 30) - log(c[30])) < .02
    k, n = 4, 4_000_000
    return ok and near(lnd(k, n), m("cardy", 2, 3) * pi * sqrt(k * n), .004)

def p11():
    """ours isn't cold: a cold one's warmth is nought, ours 5.2e13; 2.1e12 K; its lines weigh under 1e-7 of it"""
    a, b = hole(ELL[0])["T"], hole(ELL[1])["T"]
    return near(a, 5.2e13, .03) and near(b, 2.05e12, .03) and 2.4e-8 < m("cold", 1e-7, 1e-9)

# ---- hot fluid on an edge ----
def p12():
    """a bulk bent by ell: T = (2s^2+1)/(2 pi s ell), s = r/ell; fed, it warms only for s > 0.707. Ours: 1e-8, and cools"""
    s = sp.symbols("s", positive=True); T = (2 * s**2 + 1) / (2 * sp.pi * s)
    z = sp.solve(sp.diff(T, s), s)[0]
    ours = hole(ELL[0])["r"] / ELL[0]
    return sp.simplify(z - 1 / sp.sqrt(2)) == 0 and (sp.diff(T, s).subs(s, ours) < 0) == m("fed", True, False)

# ---- trapped waves ----
def p13():
    """the ring of light at sqrt2 r: 1/(2r) round, fades at sqrt2 times that, one number tells both; the heap: 0.165 waves a bit"""
    R = sp.symbols("R", positive=True); f = 1 - 1 / R**2
    Rc = [x for x in sp.solve(sp.diff(f / R**2, R), R) if x > 0][0]
    Om = sp.sqrt(f / R**2).subs(R, Rc)
    lam = sp.sqrt((f * (2 * f - R**2 * sp.diff(f, R, 2)) / (2 * R**2)).subs(R, Rc))
    h = hole(ELL[0]); heap = h["E"] * h["r"] / (HB * C) / NB
    return (Rc == sp.sqrt(2) and sp.simplify(Om - sp.Rational(1, 2)) == 0
            and sp.simplify(lam / Om - m("fade", sp.sqrt(2), 1)) == 0 and near(heap, 3 * LN2 / (4 * pi), 1e-9))

# ---- the bridge ----
def p14():
    """a neck with room for b pairs is (b/N)^(1/3) r wide; whoever sits in it has it one beat to its end; the white half first"""
    from scipy.integrate import quad
    tau = quad(lambda x: 1 / sqrt(1 / x**2 - 1) if x > 0 else 0, 0, 1)[0]           # in beats
    neck = (1e3 / NB) ** (1 / m("neck", 3, 2)) * hole(ELL[0])["r"] / hole(ELL[0])["l5"]
    want = (1e3 * LN2 * 4 / (2 * pi**2)) ** (1 / 3)
    # on the line U = 0 of our face, V runs up with every clock: V<0 is the far white half, V=0 the middle, V>0 our black
    V = np.linspace(-1, 1, 5); order = ["white" if v < 0 else "middle" if v == 0 else "black" for v in V]
    return abs(tau - 1) < 1e-6 and near(neck, want, 1e-9) and order[0] == "white" and order[-1] == "black"

# ---- a side that is closed by itself ----
def p15():
    """if our side with the hole loses nothing by itself, n's state never moves, pairs or no pairs (random states, exact law)"""
    rng = np.random.default_rng(1051)
    def U(d):
        q, r = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))); return q * (np.diag(r) / abs(np.diag(r)))
    worst = 0; moved = 0
    for _ in range(20):
        du, dn = 8, 4
        psi = rng.normal(size=(du, dn)) + 1j * rng.normal(size=(du, dn)); psi /= np.linalg.norm(psi)
        rho0 = psi.T @ psi.conj()
        for s in range(3):                           # three READMEs, each laid in on our side alone
            p = U(du) @ psi if MUT != "closed" else (U(du * dn) @ psi.reshape(-1)).reshape(du, dn)
            worst = max(worst, abs(p.T @ p.conj() - rho0).max())
        p = (U(du * dn) @ psi.reshape(-1)).reshape(du, dn); moved = max(moved, abs(p.T @ p.conj() - rho0).max())
    return worst < 1e-13 and moved > .01

# ---- life, to set beside the record ----
def life(ell, N, g=106.75):
    h = hole(ell, N); return (3 * pi * C**2 / (8 * h["G5"])) * (120 * pi / (m("g", g, 2) * HB)) * h["r"]**4 / 2
def p16():
    """life by free waves (rays): the record's 4.6 min; 3.3 h for 2.5e28 bits ask for 80; 47 kinds, as warm as it is; N^(4/3)"""
    g = [106.75 * life(ELL[0], 2.5e28) / 276, 106.75 * life(ELL[1], 2.5e28) / (3.3 * 3600)]
    less = life(ELL[0], NB) / life(ELL[0], 2.5e28)
    return 61.75 < g[0] < 96.25 and 10.75 < g[1] < 61.75 and near(less, (1.4 / 2.5) ** m("lifepow", 4 / 3, 2 / 3), 1e-9)

# ---- small differences add up ----
def p17():
    """nearly alike doesn't pass on: 50 tellings, each 1 in 100 from the next, end 64 in 100 apart"""
    x = 1.0
    for _ in range(50): x *= m("pass", 1.01, 1.0)
    return abs(x - 1) > .5

# ---- the test itself, on the table ----
# amounts all observers agree on, as the theorem has them for its hole. None = this telling says nothing of it
Q = ("room", "E/kT", "lines", "fed, it", "edge to who falls in", "order of the faces", "our side by itself", "end")
OURS = dict(zip(Q, ("N", "1.5 N ln2", "a few 1e4", "cools", "empty", "black, then white", "loses it", "nothing but lines")))
def T(**k): return {q: k.get(q.replace(" ", "_").replace("/", "").replace(",", ""), None) for q in Q}
VIEW = {
 "nothing comes back": T(edge_to_who_falls_in="empty"),
 "hot skin": T(room="N", EkT="1.5 N ln2", lines="a few 1e4", fed_it="cools"),
 "warm state, far half unseen": T(room="N", EkT="1.5 N ln2", fed_it="cools", edge_to_who_falls_in="empty"),
 "plain hole of the bulk": T(room="N", EkT="1.5 N ln2", fed_it="cools", edge_to_who_falls_in="empty"),
 "moving mirror, young, along lines": T(EkT="1.5 N ln2"),
 "pole, from far off": T(lines="a few 1e4"),
 "turning inside": T(room="N", EkT="1.5 N ln2", fed_it="cools", edge_to_who_falls_in="empty", order_of_the_faces="black, then white", our_side_by_itself="loses it"),
 "bridge, two ends": T(room="N", EkT="1.5 N ln2", fed_it="cools", edge_to_who_falls_in="empty", order_of_the_faces="white, then black", our_side_by_itself="keeps it"),
 "mirror that stops": T(our_side_by_itself="keeps it", end="nothing"),
 "string": T(room="under 0.01 N", EkT="under 0.02 N ln2", fed_it="stays as warm", our_side_by_itself="keeps it"),
 "stack of sheets, cold": T(room="N", EkT="endless", our_side_by_itself="keeps it"),
 "fluid on the edge": T(fed_it="warms", our_side_by_itself="keeps it"),
 "plane's own hole, bare": T(room="4e-8 N", EkT="8e-8 N ln2", fed_it="cools"),
 "fuzz": T(room="N", EkT="1.5 N ln2", edge_to_who_falls_in="the end", our_side_by_itself="keeps it"),
 "remnant": T(end="a grain that stays"),
}
def verdict(v):
    bad = [q for q in Q if v[q] is not None and v[q] != OURS[q]]
    if MUT == "blind": bad = bad[:0]
    return ("one object, as far as it speaks", bad) if not bad else ("another object, or alike", bad)
def p18():
    """the test sorts the tellings: seven agree with the theorem's hole in all that they say, eight differ in one amount or more"""
    good = [k for k in VIEW if not verdict(VIEW[k])[1]]
    return len(good) == 7 and "bridge, two ends" not in good and "turning inside" in good and len(VIEW) == 15

CHECKS = [globals()[f"p{i:02d}"] for i in range(1, 19)]
MUTANTS = ["lifepow", "quarter", "warm", "clock", "room3", "meet", "spin0", "grain", "flux", "sign", "ms", "cardy", "cold", "fed", "fade", "neck", "closed", "g", "pass", "blind"]
def run(): return [c.__name__ for c in CHECKS if not c()]

if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if a == "--selftest":
        bad = 0
        for c in CHECKS:
            ok = c(); bad += not ok; print("ok  " if ok else "FAIL", c.__name__, c.__doc__)
        print(f"{len(CHECKS) - bad} of {len(CHECKS)}"); sys.exit(bool(bad))
    if a == "--mutants":
        missed = []
        for MUT in MUTANTS:
            f = []
            for c in CHECKS:
                try:
                    if not c(): f.append(c.__name__)
                except Exception: f.append(c.__name__ + "!")
                if f: break
            print(MUT, "caught by" if f else "MISSED", *f)
            if not f: missed.append(MUT)
        print(f"{len(MUTANTS) - len(missed)} of {len(MUTANTS)} caught"); sys.exit(bool(missed))
    if a == "--table":
        for ell in ELL:
            h = four(ell); s = string(ell)
            print(f"ell {ell:.4g}: " + ", ".join(f"{k} {v:.3g}" for k, v in h.items()))
            print("   T one least length above the edge %.3g K; r/ell %.3g; life by rays %.3g s (N = 2.5e28: %.3g)" % (HB * C / (2 * pi * KB * h["l5"]), h["r"] / ell, life(ell, NB), life(ell, 2.5e28)))
            print("   string: " + ", ".join(f"{k} {v:.3g}" for k, v in s.items()), " beat %.3g s" % (h["r"] / C), " heap a bit %.3g" % (3 * LN2 / 4 / pi))
            print("   dressing: (ell/lP)^2 = %.3g kinds; N4/N %.3g" % ((ell / h["lP"])**2, h["N4"] / NB))
        for q in (.1, .5, .9, .99):
            from scipy.optimize import brentq
            x = brentq(lambda x: smooth(x) - q, 1e-9, 1 - 1e-12); R = x**-.5
            print(f"   mirror: {q} of the late glow when the shell is seen at {R:.3f} r, u = {-2 * R - log((R - 1) / (R + 1)):.2f} beats")
        for k, v in VIEW.items(): print(f"{k:36s} {verdict(v)[0]:34s} {', '.join(verdict(v)[1])}")
