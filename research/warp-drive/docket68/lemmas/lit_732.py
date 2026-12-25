#!/usr/bin/env python3
"""lit_732.py -- arithmetic and formulas quoted in LITERATURE-732.md (item 732).

WHAT IS COMPUTED: identities (sympy, exact), special functions (mpmath, precision pinned with workdps), a few sums.
WHAT IS READ: the formulas marked READ below were read in the papers named, through alphaXiv; this script re-derives or
tests them. It doesn't look the papers up.
WHAT IS ASSUMED: QB's own formulas, as the record has them (BOUNCE-PROOF.md L4 to L8, BOUNCE-CLOCK-725.md section 4):
  mass mu = xi0 k^2/9 ; joint alpha(-k) = e^{i chi(k)} alpha(k) ; xi0_in + xi0_out = chi'(k).
Usage: lit_732.py | --selftest | --mutants
"""
import sys
import sympy as sp
import mpmath as mp

RES = []


def ck(name, ok, note=""):
    RES.append((name, bool(ok), note))
    return bool(ok)


def wedge(f, g, x, y):
    """coefficient of dx^dy in df^dg"""
    return sp.simplify(sp.diff(f, x) * sp.diff(g, y) - sp.diff(f, y) * sp.diff(g, x))


# ---------------------------------------------------------------- A: one pair for a hole with two ends
def a1(mut=False):
    """READ (Harlow and Jafferis eqs 2.32, 2.33, 2.35): (L, P) and (time shift, energy) are one pair."""
    d, E, b = sp.symbols('delta E phi_b', positive=True)
    a = sp.sqrt(E / (2 * b))
    L = 2 * sp.log(sp.cosh(a * d)) - sp.log(b * E / 2)
    P = sp.sqrt(2 * b * E) * sp.tanh(a * d)
    H = P**2 / (2 * b) + (2 / b) * sp.exp(-L) * (2 if mut else 1)
    pts = [(sp.Rational(7, 10), sp.Rational(13, 10), sp.Rational(9, 10)), (sp.Rational(1, 5), 2, 3)]
    ok = True
    w = sp.diff(L, d) * sp.diff(P, E) - sp.diff(L, E) * sp.diff(P, d)
    for p in pts:
        s = dict(zip((d, E, b), p))
        ok &= abs(sp.N((H - E).subs(s), 25)) < 1e-20 and abs(sp.N(w.subs(s) - 1, 25)) < 1e-20
    return ck("A1 length pair = (time shift, energy); H = E", ok)


def a2(mut=False):
    """Gluing two one-sided pairs on M_L = M_R leaves (M, t_L + t_R). Exact; the 'fusion' rule of 1601.04744."""
    ML, MR, tL, tR = sp.symbols('M_L M_R t_L t_R')
    f = lambda o, c: sum(sp.diff(o, q) * sp.diff(c, p) - sp.diff(o, p) * sp.diff(c, q)
                         for q, p in ((tL, ML), (tR, MR)))
    con = ML - MR
    T = tL + tR if not mut else tL - tR
    ok = f(ML, con) == 0 and sp.simplify(f(T, con)) == 0 and f(tL, con) != 0
    return ck("A2 only M and t_L + t_R survive the gluing", ok)


def a3():
    """READ (Kuchar eqs 191, 192): phi(m) exp(-i m (tau+ - tau-)) solves both end equations."""
    m, tp, tm = sp.symbols('m tau_p tau_m', real=True)
    psi = sp.Function('phi')(m) * sp.exp(-sp.I * m * (tp - tm))
    e1 = sp.simplify(-sp.I * sp.diff(psi, tp) + m * psi)
    e2 = sp.simplify(sp.I * sp.diff(psi, tm) + m * psi)
    return ck("A3 Kuchar's two end equations", e1 == 0 and e2 == 0)


def a4(mut=False):
    """(area/8 pi G, rapidity eta) -> (M, T = eta/kappa) keeps the pair, for any first law dM = kappa(a) da."""
    a, eta = sp.symbols('a eta', positive=True)
    kap = 1 / (4 * sp.sqrt(a))                      # a sample law; only dM = kappa da matters
    M = sp.integrate(kap, a)
    T = eta / kap if not mut else eta * kap
    return ck("A4 area and rapidity = mass and clock setting", sp.simplify(wedge(M, T, a, eta) - 1) == 0)


# ---------------------------------------------------------------- B: a bounce with a phase that depends on the energy
def b1(mut=False):
    """From READ eq 3.4 (K Bessel): the reflected wave is R(E) = Gamma(i nu)/Gamma(-i nu) 2^(-2 i nu), nu = 2 sqrt(2E).
    |R| = 1, so every energy comes back as it went in; the delay d(arg R)/dE is the classical one."""
    with mp.workdps(40):
        b = mp.mpf(1)

        def R(E):
            nu = 2 * mp.sqrt(2 * E * b)
            r = mp.gamma(1j * nu) / mp.gamma(-1j * nu)
            return r if mut else r * mp.power(2, -2j * nu)
        E = mp.mpf('1.7')
        s = mp.sqrt(2 * E * b)
        Lb = mp.mpf(60)
        wave = mp.besselk(2j * s, 4 * mp.exp(-Lb / 2))
        asym = (mp.gamma(-2j * s) * mp.power(2, 2j * s) / 2) * (mp.exp(-1j * s * Lb) + R(E) * mp.exp(1j * s * Lb))
        ok = abs(abs(R(E)) - 1) < mp.mpf(10)**-30 and abs(wave - asym) < mp.mpf(10)**-12
        # delay at high energy against the classical 2 s'(ln(2 phi_b E))
        E = mp.mpf(4000)
        arg = lambda e: 2 * mp.im(mp.loggamma(2j * mp.sqrt(2 * e * b))) - 4 * mp.sqrt(2 * e * b) * mp.log(2) * \
            (0 if mut else 1)
        q = mp.diff(arg, E)
        cl = 2 * mp.sqrt(b / (2 * E)) * mp.log(2 * b * E)
        ok &= abs(q / cl - 1) < 1e-3
    return ck("B1 a bounce that keeps every energy, with its delay", ok)


def b2():
    """READ (Hajicek and Kiefer eq 11): the shell's wave is zero at r = 0 for all t."""
    lam, t, r = sp.symbols('lam t r', positive=True)
    k = 3
    psi = (sp.I / (lam + sp.I * t + sp.I * r))**(k + 1) - (sp.I / (lam + sp.I * t - sp.I * r))**(k + 1)
    return ck("B2 the light shell's wave vanishes at r = 0", sp.simplify(psi.subs(r, 0)) == 0)


def b3():
    """READ (Ambrus and Hajicek, section 7.2): second maximum of the scattering time, q = 0.133071, F = 2.32658."""
    with mp.workdps(30):
        q = mp.findroot(lambda x: mp.log((1 - x) / x) - 3 / (2 - 3 * x), 0.13)
        F = 4 * mp.sqrt(1 - q) / (2 - 3 * q)
        F2 = 2 * mp.sqrt(1 - q) * (1 + q * mp.log((1 - q) / q))
        ok = abs(q - mp.mpf('0.133071')) < 1e-6 and abs(F - mp.mpf('2.32658')) < 1e-5 and abs(F - F2) < 1e-20
    return ck("B3 the shell's time is about light's crossing time", ok, "F = %s; flat: 2" % mp.nstr(F, 6))


def b4(mut=False):
    """By us. The map 'same energy, clock shifted' keeps the area form; 'same mass and length, k -> -k' reverses it."""
    m, p, x, k = sp.symbols('m p xi0 k')
    phi = sp.Function('phi')(m)
    keep = wedge(m, p + sp.diff(phi, m), m, p)
    flip = wedge(x, (k if mut else -k), x, k)
    return ck("B4 outside pair can keep every mass, inside pair can't", keep == 1 and flip == -1)


# ---------------------------------------------------------------- C: the two masses
def c1(mut=False):
    """READ (1912.00774 eq 4.45) gives (4.46): the cube roots of the two masses are partners."""
    B, W, lk, lj = sp.symbols('M_B M_W lambda_k lambda_j', positive=True)
    br = sp.Rational(3, 2) / lj * (lk * B**2 * W**2)**sp.Rational(1, 3)
    p = sp.Rational(1, 3) if not mut else sp.Rational(1, 2)
    out = sp.simplify(sp.diff(B**p, B) * sp.diff(W**p, W) * br - lk**sp.Rational(1, 3) / (6 * lj))
    return ck("C1 black and white mass, cube roots, are partners there", out == 0)


def c2(mut=False):
    """By us, exact. In QB {mu_in, mu_out} = (k^2/9) d/dk (k^2 chi'/9): zero for chi = -18 mu_p/k, not for beta k."""
    x, k, mp_, be = sp.symbols('xi0 k mu_p beta', positive=True)

    def br(chi):
        mi = x * k**2 / 9
        mo = k**2 * sp.diff(chi, k) / 9 - mi
        return wedge(mi, mo, x, k), sp.simplify(mo + mi)
    b_scale, sum_scale = br(-18 * mp_ / k if not mut else -18 * mp_ / k**2)
    b_beta, sum_beta = br(be * k)
    ok = b_scale == 0 and sp.simplify(sum_scale - 2 * mp_) == 0 and sp.simplify(b_beta - 2 * be * k**3 / 81) == 0
    return ck("C2 one pivot for all <=> the two masses can both be sharp", ok)


def c3():
    """READ (2502.10104 sections 3.2, 4.3), four dimensions, M = 4 pi k^2 xi0. By us: M_in + M_out = 4 pi k^2 chi'(k).
    chi = beta k gives M = 2 pi beta k^2 for both, their state; chi = 0 gives M_out = -M_in, their other one."""
    k, be, ga = sp.symbols('k beta gamma', positive=True)
    M = lambda xi0: 4 * sp.pi * k**2 * xi0
    s1 = sp.simplify(M(sp.diff(be * k, k)) - 2 * M(be / 2)) == 0
    s2 = sp.simplify(M(0) - (M(ga / 2) + M(-ga / 2))) == 0
    return ck("C3 the pivot rule gives both published states", s1 and s2)


def c4():
    """READ (1806.00648 p. 4): growth (m/m_Pl)^3 in an earlier model; 1 + O((m_Pl/m)^(2/3) ln) in theirs."""
    with mp.workdps(20):
        x = mp.mpf('1.98847e30') / mp.mpf('2.176434e-8')
        r = 3 * x**3 / mp.mpf('3.0857e22')               # km -> Gpc
        d = x**(-mp.mpf(2) / 3) * mp.log(x)
        ok = 1e90 < r < 1e94 and 1e-25 < d < 1e-23
    return ck("C4 the two published growths, size only", ok, "3 km -> %s Gpc (printed 10^93); shift %s"
              % (mp.nstr(r, 2), mp.nstr(d, 2)))


# ---------------------------------------------------------------- D: the bulk's constant and its clock
def d1(mut=False):
    """READ (2305.02349 eqs 26, 34, 36). A law quadratic in the kept number is the plain clock's law in new variables:
    Lam = c q^2, T_q = 2 c q T_Lam. Across a wall q steps by e, so Lam steps by c(2 q e - e^2)."""
    q, T, c, e = sp.symbols('q T_Lam c e', real=True)
    Lam = c * q**2
    # variables (q, T_q): T_Lam = T_q/(dLam/dq)
    Tq = sp.symbols('T_q', real=True)
    fac = sp.diff(Lam, q) if not mut else sp.Integer(1)
    ok = sp.simplify(wedge(Lam, Tq / fac, q, Tq) - 1) == 0
    ok &= sp.expand(Lam - Lam.subs(q, q - e) - c * (2 * q * e - e**2)) == 0
    return ck("D1 row B10's form and the bulk's clock are one pair", ok)


def d2(mut=False):
    """By us, exact counting. Two sides with q1 = q2 + e (e a fixed number of steps): one number and one clock are left,
    T1 + T2. So unlike sides still share one clock."""
    q1, q2, T1, T2, e = sp.symbols('q1 q2 T1 T2 e')
    con = q1 - q2 - e
    pb = lambda o: sum(sp.diff(o, t) * sp.diff(con, q) - sp.diff(o, q) * sp.diff(con, t)
                       for t, q in ((T1, q1), (T2, q2)))
    S = T1 + T2 if not mut else T1 - T2
    return ck("D2 two unlike sides, one clock", pb(S) == 0 and pb(T1) != 0 and pb(q2) == 0)


def d3(mut=False):
    """By us. QB counts a state by int |A(s)|^2 ds over the clock, A the transform of its spread in Lam (BOUNCE-PROOF
    L5). A smooth spread gives a finite count. Whole steps alone don't: the count grows with the range without end."""
    with mp.workdps(20):
        def cnt(Rg, steps):
            if steps:
                amp = lambda s: sum(mp.exp(-mp.mpf(n * n) / 8) * mp.exp(1j * n * s) for n in range(-6, 7))
            else:
                amp = lambda s: mp.exp(-2 * s * s)
            n = 400
            h = mp.mpf(Rg) / n
            return sum(abs(amp((j + mp.mpf(1) / 2) * h))**2 for j in range(n)) * h
        P = 2 * mp.pi
        a = cnt(8 * P, True) / cnt(4 * P, True)
        b = cnt(8 * P, False) / cnt(4 * P, False)
        amp0 = sum(mp.exp(-mp.mpf(n * n) / 8) * mp.exp(1j * n * mp.mpf('0.4')) for n in range(-6, 7))
        amp1 = sum(mp.exp(-mp.mpf(n * n) / 8) * mp.exp(1j * n * (mp.mpf('0.4') + P)) for n in range(-6, 7))
        ok = abs(a - 2) < 1e-6 and abs(b - (2 if mut else 1)) < 1e-6 and abs(amp0 - amp1) < 1e-12
    return ck("D3 whole steps: endless count, and the clock comes round", ok,
              "count ratio on doubling: steps %s, smooth %s" % (mp.nstr(a, 6), mp.nstr(b, 6)))


def d4():
    """READ (2611.32987 eqs 13, 18, 19). Patches that share one constant: only the sum of their clocks survives."""
    n = 4
    L = sp.symbols('L0:%d' % n)
    T = sp.symbols('T0:%d' % n)
    pb = lambda f, g: sum(sp.diff(f, t) * sp.diff(g, l) - sp.diff(f, l) * sp.diff(g, t) for t, l in zip(T, L))
    cons = [L[i] - L[i + 1] for i in range(n - 1)]
    ok = all(pb(sum(T), c) == 0 for c in cons) and any(pb(T[0], c) != 0 for c in cons)
    return ck("D4 patches with one constant have one clock between them", ok)


ALL = [a1, a2, a3, a4, b1, b2, b3, b4, c1, c2, c3, c4, d1, d2, d3, d4]
MUT = [a1, a2, a4, b1, b4, c1, c2, d1, d2, d3]


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "--mutants":
        bad = 0
        for f in MUT:
            caught = not f(True)
            bad += not caught
            print(("caught  " if caught else "MISSED  ") + f.__name__)
        print("%d mutants, %d caught" % (len(MUT), len(MUT) - bad))
        return 1 if bad else 0
    for f in ALL:
        f()
    for n, ok, note in RES:
        print(("ok    " if ok else "FAIL  ") + n + ("   [" + note + "]" if note else ""))
    f = sum(not r[1] for r in RES)
    print("%d checks, %d failed" % (len(RES), f))
    if mode == "--selftest" and not f:
        RES.clear()
        sys.argv[1] = "--mutants"
        return main()
    return 1 if f else 0


if __name__ == "__main__":
    sys.exit(main())
