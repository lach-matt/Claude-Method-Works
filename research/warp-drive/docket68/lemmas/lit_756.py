"""lit_756.py -- the formulas and numbers quoted in LITERATURE-756.md, checked (item 756, white holes, the reading part).
Units G = c = 1 unless said.  READ: the formulas and numbers, from the papers named at each check.
COMPUTED: everything the checks do with them.  ASSUMED: thin shells of light (K1 to K4); the usual wave equation for a
still hole's bending waves (K9); a flat, even universe (K7, K8).
  K1  thin shells: what gets out of a white hole is xi/(xi + a) (the record's rule), from Dray and 't Hooft's relation
  K2  the last moment a white hole can still burst: U V = -(a) e^(1 + a) (1511.00633 eq. 6)
  K3  Redmount 1985: his one relation is Dray and 't Hooft's; M1 = M0 (1 + a^2/e) (eq. 3.41) is its limit; 400 M is 2 ms
  K4  4 M ln(M/dM) there and back, 2 M ln(M/dM) one way (Frolov and Novikov 15.2.3); 1974's exp(-T/2rg) is the same beat
  K5  a white hole that shines: its anti-trapped edge is space-like and shrinks (4D, 5D); its past horizon lies outside
  K6  1974, eq. 10: the part of the mass that is left, sqrt(ln g / g), from the paper's own equations, within 3 %
  K7  Hubble's length is where 2M/r = 1 in a flat universe (math-ph/0302036)
  K8  the past screen of a radiation universe grows as 32 pi t (1510.02099 eqs. 16, 17)
  K9  the ringing claimed for a white hole (0907.1882): with the usual equation there is no such tone
  K10 the ghost-held hole whose horizon is its least sphere (1205.2224): A(0) = 0 = R'(0), it glows, kappa b = 2/pi,
      the far side swells for ever, and the table's high tones follow from it
  K11 ripples at a white horizon: log t cold, t warm, and a stop when sideways waves cost energy (1206.2658 eqs. 100-105)
  K12 the ring in the sink that beats (2302.06193): 3.83, 7.02, ratio 0.54, and the speed from 3.9 mm of water
  K13 the outgoing glow with a stirred start: coth law (2210.15186 eq. 92)
  K14 the Moon-mass burst (2605.25709): its share of the mass; its two sizes do not agree
  K15 the 5D white-hole start of the world against the sky (1703.00954): 2.7 sigma from the two chi-squares
  K16 which sort of horizon a swelling flat universe has: the sign turns at pressure = density/3 (1505.07371, note 5)
  K17 the page: every quote of its table stands in LITERATURE-756.tsv, no line over 121 characters, at most 200 lines
  K18 how thinly the README feeds the white mouth, a share per clock (the write's length from the record)
Run: python3 lit_756.py --selftest ; python3 lit_756.py --mutants.  Needs numpy, scipy, sympy.  Under a minute, one
    process.
"""
import cmath
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.special import jnp_zeros
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

SUN = 4.925490947e-6                     # G Msun / c^3 in seconds


def k1(drop=False):
    """escaping mass from the relation (1-2mt/r)(1-2mb/r) = (1-2ml/r)(1-2mr/r) at the crossing."""
    M, d, r = sp.symbols("M d r", positive=True)
    mt = sp.symbols("m_t", real=True)
    top = sp.solve(sp.Eq((1 - 2*mt/r)*(1 - 2*M/r), 1 - 2*(M + (0 if drop else d))/r), mt)[0]
    out = sp.simplify((M + d - top)/M)
    xi = (r - 2*(M + d))/(2*M)
    return sp.simplify(out - xi/(xi + d/M)) == 0


def k2(power=1):
    a = sp.symbols("a", positive=True)
    r = 2*(1 + a)                        # joint radius, M = 1
    mUV = (r/2 - 1)*sp.exp(r/2)          # Kruskal: -U V
    return sp.simplify(mUV - a**power*sp.exp(1 + a)) == 0


def k3(e_power=1, clocks=400):
    d1, d2, a, M = sp.symbols("d1 d2 a M", positive=True)
    e = sp.E
    r4 = -2*M*d1*d2/e                    # r0 - 2M in the first region, near the crossing of the two horizons
    r1 = r4 - 2*a*d1*M/e                 # each shell adds mu = a d M / e
    r3 = r4 - 2*a*d2*M/e
    rtop = sp.simplify(r1*r3/r4)         # eq. 3.44
    M1 = sp.limit(sp.limit(sp.simplify(M - rtop/2), d1, 0), d2, 0)
    ok = sp.simplify(M1 - M*(1 + a**2/e**e_power)) == 0
    ms = clocks*SUN*1e3
    return ok and abs(ms - 2.0) < 0.05   # "2 milliseconds per solar mass"


def k4(factor=2.0):
    """share dM/M = s, both rays cross at the joint radius; delay between their passing r = R0, one way and both."""
    ok = True
    for s in (1e-20, 1e-40, 1e-60):
        ln = math.log(1/s)
        # r* = r + 2 ln(r/2 - 1): from R0 = 6 down to 2(1+s), one way (M = 1)
        one = (6 + 2*math.log(2)) - (2 + 2*math.log(s))
        ok &= abs(one/(2*ln) - 1) < 5/ln and abs(factor*one/(4*ln) - 1) < 5/ln
    rg = 2.0
    return ok and abs(1/(2*rg) - 1/4) < 1e-15      # 1974: exp(-T/2 rg) = exp(-T/4M)


def k5(sign=-1):
    u, L = sp.symbols("u L", positive=True)
    m = 1 + sign*u/10
    ok = True
    for f_r in ("4D", "5D"):
        rh = 2*m if f_r == "4D" else sp.sqrt(m)
        # on r = rh(u): ds^2 = -f du^2 - 2 du dr = -2 rh'(u) du^2
        ds2 = -2*sp.diff(rh, u)
        ok &= bool(ds2.subs(u, 1) > 0) and bool(sp.diff(rh, u).subs(u, 1) < 0)
    # step: mass 1 before u = 0, 1/2 after; the last in-going ray that never came from outside sits at r = 2 before
    m2 = 1 + sign*0.5
    sol = solve_ivp(lambda t, y: [-(1 - 2*m2/y[0])/2], [0, 12], [2.0], rtol=1e-10, atol=1e-12)
    r = sol.y[0]
    ok &= bool(np.all(r[:-1] > 2*m2)) and r[-1] < r[0] and abs(r[-1] - 2*m2) < 0.1
    return ok


def k6(p=0.5):
    """integrate 1974's own two-stream equations from an empty start; compare the widest sphere with (ln g / g)^p."""
    for g in (1e4, 1e6, 1e8, 1e12):
        r0 = 1e-3/math.sqrt(g)

        def rhs(t, y):
            r, v, la = y                                           # radius, its speed, log of the length along R
            e = g*math.exp(-2*la)/r**2                             # 8 pi G times the two streams' energy
            return [v, -0.5*r*(e + (v*v + 1)/r**2), (e - (v*v + 1)/r**2)*r/(2*v)]

        def stop(t, y):
            return y[1] - 1e-4
        stop.terminal, stop.direction = True, -1
        sol = solve_ivp(rhs, [0, 1e3], [r0, math.sqrt(1/r0 - 1), 0.5*math.log(1/r0)], events=stop,
                        rtol=1e-9, atol=1e-13, method="LSODA")
        if abs(sol.y[0, -1]/(math.log(g)/g)**p - 1) > 0.03:
            return False
    return True


def k7(mult=1):
    H, r = sp.symbols("H r", positive=True)
    rho = 3*H**2/(8*sp.pi)
    M = sp.Rational(4, 3)*sp.pi*rho*r**3
    return sp.simplify((2*M/r).subs(r, mult/H) - 1) == 0


def k8(coef=32):
    a, a0, t = sp.symbols("a a0 t", positive=True)
    A = 16*sp.pi*a**2*(a0 - a)**2
    top = [s for s in sp.solve(sp.diff(A, a), a) if s != a0][0]
    At = A.subs(a, top).subs(a0, 2*sp.sqrt(t))                     # a = sqrt(t) on the screen
    return sp.simplify(top - a0/2) == 0 and sp.simplify(sp.diff(At, t) - coef*sp.pi*t) == 0


# K9: Regge-Wheeler for l = 2, M = 1; psi ~ e^{i sgn w r*} at the two ends
def _hor(w, sgn, r1, N=60):
    rho = 2j*sgn*w
    A = np.zeros(N, complex)
    A[0] = 1
    P = [16*w*w, 32*w*w - 6, 24*w*w - 6, 8*w*w, w*w]
    q2, q1 = {0: 4, 1: 4, 2: 1}, {0: 4, 1: 2}

    def T(k, j):
        e = rho + k
        return P[j] + q2.get(j, 0)*e*(e - 1) + q1.get(j, 0)*e
    for n in range(1, N):
        A[n] = -sum(T(n - j, j)*A[n - j] for j in range(1, min(n, 4) + 1))/T(n, 0)
    z = r1 - 2
    p = z**np.arange(N)
    return (1 - 2/r1)*np.sum((rho + np.arange(N))*A*p)/z/np.sum(A*p)


def _inf(w, sgn, r1, th=1.2, R=40.0):
    v, k = cmath.exp(1j*th), 1j*sgn*w

    def V(r):
        return (1 - 2/r)*(6/r**2 - 6/r**3)
    r = r1 + v*R
    y0 = k + V(r)/(2*k)
    sol = solve_ivp(lambda s, y: [(V(r1 + v*s) - w*w - y[0]**2)/(1 - 2/(r1 + v*s))*v], [R, 0], [y0],
                    method="DOP853", rtol=1e-9, atol=1e-11)
    return sol.y[0, -1]


def _count(w0, half, sh, r1, n=20):
    """zeros minus poles of the mismatch inside a square, by the turning of its phase."""
    side = np.linspace(-1, 1, n, endpoint=False)
    path = [w0 + half*(s - 1j) for s in side] + [w0 + half*(1 + 1j*s) for s in side]
    path += [w0 + half*(-s + 1j) for s in side] + [w0 + half*(-1 - 1j*s) for s in side]
    g = np.array([_hor(w, sh, r1) - _inf(w, 1, r1) for w in path])
    step = np.angle(np.roll(g, -1)/g)
    return int(round(step.sum()/(2*math.pi))), abs(step).max()


def k9(claim=0.883 - 0.614j, want=0):
    good, s1 = _count(0.3737 - 0.0890j, 0.04, -1, 3.2)             # control: the black hole's own tone is found
    n1, s2 = _count(claim, 0.12, 1, 3.2)
    n2, s3 = _count(claim, 0.12, 1, 2.9)
    miss = abs(_hor(claim, 1, 3.2) - _inf(claim, 1, 3.2))
    return good == 1 and n1 == want and n2 == want and max(s1, s2, s3) < 2.5 and 1e-6 < miss < 6e-4


def k10(c=-1.0):
    b, m = 1.0, 2/(3*math.pi)*(-c)                                 # 2 b c = -3 pi m

    def A(r):
        return (r*r + b*b)*(c/b**2 + 1/(b*b + r*r) + 3*m/b**3*(b*r/(b*b + r*r) + math.atan(r/b)))
    ok = abs(A(0)) < 1e-14 and A(0.01) > 0 > A(-0.01)              # horizon at the least sphere
    h = 1e-5
    kap = (A(h) - A(-h))/(4*h)
    ok &= abs(kap*b - 2/math.pi) < 1e-6                            # it glows
    ok &= abs(A(1e5) - 1) < 1e-4 and A(-1e3) < -1e5                # flat outside; -A ~ R^2 far beyond: swelling
    r = np.linspace(0.05, 20, 400001)
    F = np.array([math.sqrt(max(A(s), 0)/(s*s + b*b)) for s in r[::40]])
    # table I, units m = 1/3 so b = pi/2: w -> 0.191226 (2 l + 1)
    return bool(ok and abs(F.max()/(math.pi/2)/2 - 0.191226) < 2e-5)


def k11(gap=0.01):
    kap = 1.0

    def grow(t, warm, wL):
        beta2 = (lambda w: kap/(2*math.pi)/math.sqrt(w*w + wL*wL))
        return quad(lambda x: beta2(math.exp(x))*(1/math.exp(x) if warm else 1)*math.exp(x),
                    math.log(2*math.pi/t), math.log(kap/(2*math.pi)), limit=200)[0]
    cold = [grow(t, False, 0.0) for t in (1e3, 1e4, 1e5)]
    warm = [grow(t, True, 0.0) for t in (1e4, 1e5)]
    ok = abs((cold[2] - cold[1])/(cold[1] - cold[0]) - 1) < 1e-6 and abs(warm[1]/warm[0] - 10) < 0.1
    late = [grow(t, False, gap) for t in (1e5, 1e6)]
    exact = kap/(2*math.pi)*math.asinh(kap/(2*math.pi*gap)) if gap else 0
    return ok and abs(late[1] - late[0]) < 1e-3 and abs(late[1] - exact) < 1e-3


def k12(depth=3.9e-3):
    z = jnp_zeros(0, 2)
    c = math.sqrt(9.81*depth)
    T = 2*math.pi*0.04/(z[0]*c)                                    # a disc of 4 cm
    ok = abs(z[0] - 3.83) < 0.01 and abs(z[1] - 7.02) < 0.01 and abs(z[0]/z[1] - 0.54) < 0.01
    return ok and abs(T - 0.335) < 0.003


def k13(s=1):
    x, C = sp.symbols("x C", positive=True)                        # x = 2 pi w/kappa, C = |C1|^2, |C2|^2 = 1 + C
    lhs = ((1 + s*C) + C*sp.exp(x))/(sp.exp(x) - 1)
    return sp.simplify((lhs - 1/(sp.exp(x) - 1) - C*sp.coth(x/2)).rewrite(sp.exp)) == 0


def k14(mass_g=1e25):
    share = [E/(mass_g*(2.998e10)**2) for E in (5e43, 3e44)]
    size = (3*mass_g/(4*math.pi*1e14))**(1/3)/100                  # metres, at 1e14 g/cm^3
    return 0.005 < share[0] < 0.006 and 0.03 < share[1] < 0.035 and abs(size - 28.8) < 0.3 and 100/size > 3


def k15(chi=(11327.4, 11319.9)):
    return abs(math.sqrt(chi[0] - chi[1]) - 2.7) < 0.1


def k16(turn=sp.Rational(1, 3)):
    t, chi, w = sp.symbols("t chi w", positive=True)
    a = t**(2/(3*(1 + w)))
    R = a*chi
    box = -sp.diff(a*sp.diff(R, t), t)/a                            # half the 2D wave operator on R (flat: no chi part)
    H = sp.diff(a, t)/a
    kap = sp.simplify((box/2).subs(chi, 1/(a*H))/H)                 # at R = 1/H, in units of H
    ok = sp.simplify(kap + (1 - 3*w)/4) == 0
    return ok and kap.subs(w, turn) == 0 and kap.subs(w, 0) < 0 < kap.subs(w, 1)


def k17(spoil=False):
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(here, "LITERATURE-756.tsv"), encoding="utf-8") as f:
        rows = [ln.rstrip("\n").split("\t") for ln in f][1:]
    full = {r[0]: r[5] for r in rows}
    with open(os.path.join(here, "LITERATURE-756.md"), encoding="utf-8") as f:
        lines = unlit(f.read()).rstrip("\n").split("\n")
    n = 0
    for ln in lines:
        if ln.startswith("| L") and ln.count("|") == 6:
            c = [x.strip() for x in ln.split("|")[1:-1]]
            q = c[3][1:-1] + ("x" if spoil else "")
            if q not in full[c[0]]:
                return False
            n += 1
    return n == len(full) == 60 and len(lines) <= 200 and max(map(len, lines)) <= 121


def k18(slow=9.3e28):
    lo, hi = 1/slow, 1/3.7e25
    E = 4.14e27                                                    # the README's energy in hbar c / r_h
    ring = 2.5e-6/(math.pi*0.01**2*1.5e-4)*(0.01/math.sqrt(9.81*3.9e-3))   # refills a clock; film 0.15 mm recalled
    return 1e-29 < lo < 1.2e-29 and 2.6e-26 < hi < 2.8e-26 and 0.04 < E*lo < 0.05 and 100 < E*hi < 120 and 1 < ring < 4


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15,
          k16, k17, k18]
MUTANTS = [("K1 without the falling shell's mass", lambda: k1(drop=True)),
           ("K2 with a squared", lambda: k2(2)),
           ("K3 with e^2 for e", lambda: k3(e_power=2)), ("K3 with 100 M", lambda: k3(clocks=100)),
           ("K4 one way called both", lambda: k4(1.0)), ("K5 a hole that gains", lambda: k5(+1)),
           ("K6 the whole ratio, no root", lambda: k6(1.0)), ("K7 two Hubble lengths", lambda: k7(2)),
           ("K8 16 for 32", lambda: k8(16)), ("K9 one tone expected", lambda: k9(want=1)),
           ("K10 least sphere behind the horizon", lambda: k10(-1.1)), ("K11 no cost sideways", lambda: k11(0.0)),
           ("K12 1 mm of water", lambda: k12(1e-3)), ("K13 the wrong norm", lambda: k13(-1)),
           ("K14 with 1e26 g", lambda: k14(1e26)), ("K15 the other fit", lambda: k15((11327.4, 11326.4))),
           ("K16 the turn at half the density", lambda: k16(sp.Rational(1, 2))),
           ("K17 a quote with a letter too many", lambda: k17(True)), ("K18 a write a thousand times slower",
                                                                       lambda: k18(9.3e31))]


def main(argv):
    bad = 0
    if "--mutants" not in argv or "--selftest" in argv:
        for f in CHECKS:
            ok = bool(f())
            bad += not ok
            print("ok  " if ok else "FAIL", f.__name__.upper())
    if "--mutants" in argv or "--selftest" in argv:
        for name, f in MUTANTS:
            try:
                caught = not f()
            except (ValueError, ZeroDivisionError, OverflowError):
                caught = True
            bad += not caught
            print("caught" if caught else "MISSED", name)
    print("all good" if not bad else "%d bad" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
