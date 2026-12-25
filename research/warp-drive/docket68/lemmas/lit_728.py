#!/usr/bin/env python3
"""lit_728.py -- item 728, the arithmetic of LITERATURE-728.md ("by us" there), and a look-up of its quotations.

READ     : published formulas, each with its arXiv number beside it.
exact    : E1 (the stirred metal's law with B -> -B; E1b, the battery that breaks it), E2
           (Maxwell in any space: same energy and push for F and -F),
           E3 (a mouth's magnetic charge: no gravity in its law), E4 (the heavy field's valleys, 659's law), E5 (the
           charges a far mouth shows), F1, F2 (a frozen field's equation near the end, four and five dimensions).
computed : F3, F4, N1 to N7 (published formulas, and the record's numbers put into them).
estimate : F5 to F7 (QB's turn put on the classical clock; the four-dimensional ripple number used in five).
assumed  : the record's numbers: r_h = 1.52e9 l5, r_b = 6.6e4 l5, our plane 1e4 to 1e5 l5 thick,
           ell 0.667 nm to 10.607 um.
Q        : every quotation of the page was looked up in src/, 82 of 82.  Those files are the paper readers' own output,
           mostly extracts, so Q showed that the reader printed the words, and no more.  They aren't kept in the
           repository, so the Q checks and P run only where src/ is there.

python3 lit_728.py [--selftest | --mutants]
"""
import math
import os
import re
import sys

import sympy as sp
from mpmath import mp, mpf, diff as mdiff, sqrt as msqrt, sin as msin, atan as matan, pi as mpi, besselj, findroot

HERE = os.path.dirname(os.path.abspath(__file__))
RH, RB, T_LO, T_HI = 1.52e9, 6.6e4, 1e4, 1e5            # all in l5
HBARG_C3 = 2.6121e-70                                   # Planck length squared, m^2
X, Y, Z = sp.symbols("x y z", real=True)


# ---------------------------------------------------------------- vectors
def curl(v):
    return sp.Matrix([sp.diff(v[2], Y) - sp.diff(v[1], Z), sp.diff(v[0], Z) - sp.diff(v[2], X),
                      sp.diff(v[1], X) - sp.diff(v[0], Y)])


def grad(f):
    return sp.Matrix([sp.diff(f, c) for c in (X, Y, Z)])


def fields(names):
    return sp.Matrix([sp.Function(n)(X, Y, Z) for n in names])


def dynamo_rates(u, B, g, extra=0):
    """du/dt (up to pressure and viscosity, which hold no B) and dB/dt of a stirred metal under any pull g."""
    eta, mu = sp.symbols("eta mu", positive=True)
    lap = sp.Matrix([sum(sp.diff(b, c, 2) for c in (X, Y, Z)) for b in B])
    adv = sp.Matrix([sum(u[j] * sp.diff(u[i], c) for j, c in enumerate((X, Y, Z))) for i in range(3)])
    return -adv + curl(B).cross(B) / mu + g, curl(u.cross(B)) + eta * lap + extra * g


def stress(F, ginv, gdn):
    """Maxwell's energy and push (up to 1/mu0) for a lower-index field F in a space with inverse metric ginv."""
    Fup = ginv * F * ginv.T
    s = sum(F[a, b] * Fup[a, b] for a in range(4) for b in range(4))
    return F * ginv * F.T - gdn * s / 4


def mouth(q, p, time_turned=False, swapped=False):
    """charges the far mouth shows for near-mouth charges (q, p), both counted along the outward direction there.
    The lines run straight through.  Outward is the other way round there: one sign for both.  The electric field is
    F(direction, clock's direction), so a turned clock flips it.  The magnetic one needs a handedness, so a swapped
    left and right flips it."""
    n, u, s = -1, (-1 if time_turned else 1), (-1 if swapped else 1)
    return n * u * q, n * s * p


def norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\ufb01", "fi").replace("\ufb02", "fl").replace("\ufb00", "ff").replace("\ufb03", "ffi")
    s = re.sub(r"[\u25e6\u25cb\u00b0*_]", "", s)        # degree signs and the readers' markdown stars
    return re.sub(r"[\s\-\u2010-\u2015\u2212]+", "", s).lower()


def quotes(page):
    """every "..." with a [source] behind it (a few words may stand between)."""
    out = []
    for m in re.finditer(r'"([^"]+)"\s*\[([^\]\s]+)\]', page):
        out.append((m.group(2).replace("/", "_"), re.sub(r"\s+", " ", m.group(1))))
    return out


def loose_quotes(page):
    """quotes with no source right behind them: they take the next [source] in the same paragraph."""
    body = re.sub(r'"([^"]+)"\s*\[([^\]\s]+)\]', lambda m: " " * 0 + "[" + m.group(2) + "]", page)
    out = []
    for par in re.split(r"\n(?=- |\n|\*\*|  \|)", body):
        for m in re.finditer(r'"([^"]+)"', par):
            t = re.search(r"\[([^\]\s]+\d[^\]\s]*)\]", par[m.end():])
            out.append((t.group(1).replace("/", "_") if t else None, re.sub(r"\s+", " ", m.group(1))))
    return out


def checks(mut=None):
    out = []
    add = lambda n, ok, msg: out.append((n, bool(ok), msg))
    zero = lambda M: all(sp.simplify(sp.expand(e)) == 0 for e in M)

    # --- E: exact, poles
    u, B, g1, g2 = (fields([a + c for c in "xyz"]) for a in ("u", "B", "g", "k"))
    ex = 1 if mut == "evenB" else 0                     # mutant: a pull that feeds the magnetic law directly
    du, dB = dynamo_rates(u, B, g1 + g2, ex)
    du2, dB2 = dynamo_rates(u, -B, g1 + g2, ex)
    add("E1", zero(du - du2) and zero(dB + dB2),
        "a stirred metal under any two pulls: B -> -B leaves the flow's law as it is and turns dB/dt over")
    batt = curl(sp.Function("Te")(X, Y, Z) * grad(sp.Function("s")(X, Y, Z)))       # light electrons: holds no B
    add("E1b", not zero((dB + batt) + (dB2 + batt)) and zero(dB + batt + dB2 - batt),
        "a battery term (charged gas) breaks that, and it comes back only if the charges are swapped as well")
    a = sp.symbols("a0:6")
    F = sp.Matrix([[0, a[0], a[1], a[2]], [-a[0], 0, a[3], a[4]], [-a[1], -a[3], 0, a[5]], [-a[2], -a[4], -a[5], 0]])
    gd = sp.Matrix([[-7, 1, 2, 1], [1, 5, 1, 0], [2, 1, 6, 1], [1, 0, 1, 4]])       # no symmetry, one time direction
    gi = gd.inv()
    add("E2", zero(stress(F, gi, gd) - stress(-F, gi, gd)) and not zero(stress(F, gi, gd)) and gd.det() < 0,
        "Maxwell in a space with no symmetry: F and -F weigh and push alike, so gravity can't tell them apart")
    tau, x, th = sp.symbols("tau x theta")
    N, A, b = (sp.Function(n)(tau, x) for n in ("N", "A", "b"))
    p0 = sp.symbols("p")
    P = sp.Function("P")(tau, x)
    Fm = P * sp.sin(th)                                 # F_theta,phi
    closed = [sp.diff(Fm, tau), sp.diff(Fm, x)]         # dF = 0 for a round field
    add("E3", not any(f.has(N) or f.has(A) or f.has(b) for f in closed)
        and all(sp.simplify(c.subs(P, p0).doit()) == 0 for c in closed),
        "a round hole of any changing shape: dF = 0 holds no metric, and it says the magnetic charge never changes")
    # the heavy field's law, HEAVY-659.md: V = (3/2k2 t l) cos^2 u - (6/k2 l^2) sin^2 u, f^2 = 3t/(k2 l), M = 1/t
    ph, k2, t, l = sp.symbols("u kappa2 t ell", positive=True)
    V = 3 / (2 * k2 * t * l) * sp.cos(ph)**2 - 6 / (k2 * l**2) * sp.sin(ph)**2
    if mut == "valleys":
        V += sp.Rational(1, 7) * sp.cos(ph / 3) / (k2 * l**2)
    v0 = [sp.simplify(V.subs(ph, sp.pi / 2 + n * sp.pi)) for n in range(-3, 4)]
    curv = sp.simplify(sp.diff(V, ph, 2).subs(ph, sp.pi / 2))
    f2, M = 3 * t / (k2 * l), 1 / t
    sig = sp.simplify(2 * f2 * M)
    add("E4", len(set(v0)) == 1 and v0[0] == -6 / (k2 * l**2) and curv.is_positive
        and sp.simplify(sig - 6 / (k2 * l)) == 0 and sp.simplify(k2 * sig / 6 - 1 / l) == 0,
        "the heavy field's valleys all lie at -6/(kappa^2 ell^2); its push gives 1/ell back, and with it "
        "G = G5/ell")
    add("E5", mouth(2, 3) == (-2, -3) and mouth(2, 3, time_turned=True) == (2, -3)
        and mouth(2, 3, swapped=True) == (-2, 3) and mouth(2, 3, True, True) == (2, 3)
        and [mouth(1, 1, tt, sw)[0] * mouth(1, 1, tt, sw)[1] for tt, sw in ((0, 0), (1, 0), (0, 1), (1, 1))]
        == [1, -1, -1, 1],
        "far mouth: plain (-q,-p); time turned (q,-p); left-right swapped (-q,p); both (q,p). "
        "Readable: the product's sign")

    # --- F: a field near the end (2611.21356), four and five dimensions
    s, r, rs, rh, xi, L, c = sp.symbols("s r r_s r_h xi L c", positive=True)      # s = time left
    K4 = 12 * rs**2 / r**6
    k4 = sp.simplify(K4.subs(r, (sp.Rational(9, 4) * rs * s**2)**sp.Rational(1, 3)) * s**4)
    c4 = sp.sqrt(2 * k4)
    bess = lambda C: sp.simplify((sp.diff(sp.besselj(0, C / s), s, 2) + sp.diff(sp.besselj(0, C / s), s) / s
                                  + C**2 / s**4 * sp.besselj(0, C / s)).rewrite(sp.besselj))
    bval = sp.N(bess(sp.Rational(7, 3)).subs(s, sp.Rational(11, 10)))
    add("F1", k4 == sp.Rational(64, 27) and abs(float(c4) - 2.18) < 0.005 and abs(bval) < 1e-10,
        "four dimensions: bend 64/(27 s^4), so x = %.3f sqrt(xi) l_P/s (the paper prints 2.18), and J0(x) "
        "solves it" % c4)
    fr = 1 - (rh / r)**2
    n = 3
    K5 = sp.simplify(sp.diff(fr, r, 2)**2 + 2 * n * sp.diff(fr, r)**2 / r**2 + 2 * n * (n - 1) * (1 - fr)**2 / r**4)
    if mut == "dims":
        K5 = K4.subs(rs, rh)
    k5 = sp.simplify(K5.subs(r, sp.sqrt(2 * rh * s)) * s**4)                        # near the end s = r^2/(2 r_h)
    vol = sp.simplify(((rh / r) * r**3).subs(r, sp.sqrt(2 * rh * s)) / s)           # room ~ s, as in four dimensions
    add("F2", k5 == sp.Rational(9, 2) and vol == 2 * rh**2,
        "five dimensions: bend 72 r_h^4/r^8 = 9/(2 s^4), room ~ s: the same equation, x = 3 sqrt(xi) L/s")
    sb = RB**2 / (2 * RH)
    xs = [3 * LL / sb for LL in (1, 1.75, T_LO, T_HI)]
    j0 = float(findroot(lambda z: besselj(0, z), 2.4))
    J = [float(besselj(0, z)) for z in xs[:2]]
    add("F3", abs(sb - 1.43) < 0.01 and xs[0] < j0 < xs[1] and 0.1 < J[0] < 0.2 and J[1] < -0.3
        and xs[2] / math.pi > 5e3,
        "QB turns %.2f l5 before the end: x = %.2f (field at %.2f), L = 1.75: %.2f (%.2f), L = our plane: %.0e; "
        "first zero %.3f"
        % (sb, xs[0], J[0], xs[1], J[1], xs[2], j0))
    add("F4", sb / T_LO < 1e-3, "the field's own weight can't act there either: time left over "
        "thickness is %.0e" % (sb / T_LO))
    C4 = 2 * 7.18e-4 / 9
    mu2 = 2.25 * 12 * (125.0**2 / (8 * 246.0**2)) * C4
    add("F5", abs(C4 - 1.6e-4) < 1e-6 and abs(mu2 - 1.4e-4) < 3e-6,
        "the paper's ripple number %.2e and its push %.2e come out again" % (C4, mu2))
    s6 = [1.5 * C4 * tt for tt in (T_LO, T_HI)]         # 1.5 g C /(M s) = 1, g = M^3/f^2 = 1, M = 1/thickness
    add("F6", 2 < s6[0] < 3 and 20 < s6[1] < 25 and s6[0] > sb,
        "five dimensions, strength one, the same number put in: ripples matter from %.1f to %.0f l5 "
        "before the end" % tuple(s6))
    add("F7", abs(1 / (2 * math.pi) - 0.16) < 0.005, "local heat hbar c/(2 pi d) reaches the field's weight at "
        "d = %.2f of the plane's thickness" % (1 / (2 * math.pi)))

    # --- N: numbers
    al = lambda y: (1 - 5 * y * y) / (1 + y * y)
    if mut == "gamma":
        al = lambda y: (1 - y * y) / (1 + 5 * y * y)
    add("N1", abs(al(0.2375) - 0.68) < 0.002 and abs(al(1 / math.sqrt(5))) < 1e-12 and al(0.45) < 0,
        "loop gravity's other side (1801.07313): %.4f G; it turns negative above %.3f" % (al(0.2375), 1 / math.sqrt(5)))
    tide = lambda GM, R, d, gs: 2 * GM * R / d**3 / gs
    ratio = tide(4.9028e12, 6.371e6, 3.844e8, 9.81) / tide(1.26687e17, 6.957e8, 7.785e11, 274.0)
    add("N2", 5e4 < ratio < 1.2e5, "the Moon's tide on the Earth over Jupiter's on the Sun, each against the body's own "
        "pull: %.0f" % ratio)
    add("N3", abs(360 / 2.234 - 161) < 1 and abs(360 / 5.0734 - 71) < 0.5, "once round: %.0f and %.0f years" % (
        360 / 2.234, 360 / 5.0734))
    T = lambda S: 2 * math.pi / (3 * S) * 1e9 * 1e8 * 4.92549e-6 / 3.15576e7
    add("N4", abs(T(1.0) / 32700 - 1) < 0.01 and abs(T(0.25) / 131000 - 1) < 0.01,
        "1410.3830 eq. 10: %.0f years with S = M^2, %.0f with a full-spin hole of half the pair's mass, S = M^2/4; "
        "the fall takes %.1e" % (T(1.0), T(0.25), 5 / 64 * 1e12 * 1e8 * 4.92549e-6 / 3.15576e7))
    pv = 2 * sum(math.comb(21, i) for i in range(0, 9)) / 2**21
    add("N4b", 0.36 < pv < 0.40, "8 against 13 flips of 21: a fair coin does that or worse %.0f "
        "times in 100" % (100 * pv))
    mp.dps = 25
    def phi(R, w0):                                     # 2612.34345 eq. 23, C = a = 1, carried smoothly through R = 0
        k = msqrt(2 * w0 + 3)
        return (msqrt(1 + R * R) * msin(k * (mpi / 2 - matan(R))) / k)**(1 / (1 + w0))
    S = lambda R: msqrt(1 + R * R)
    res = max(abs(mdiff(lambda y: phi(y, w0), R0, 2) + 2 * mdiff(S, R0, 2) * phi(R0, w0) / S(R0)
                  + w0 * mdiff(lambda y: phi(y, w0), R0)**2 / phi(R0, w0))
              for w0 in (mpf(1) / 3, mpf(-1) / 2, mpf(2)) for R0 in (mpf("0.7"), mpf(3)))
    zr = [round(1 / math.tan(math.pi / math.sqrt(2 * w0 + 3)), 12) + 0.0 for w0 in (0, -0.5, 0.5)]
    add("N5", res < 1e-15 and -0.26 < zr[0] < -0.23 and -0.78 < zr[1] < -0.74 and zr[2] == 0,
        "2612.34345: its field solves its equation, and is nought at r = %.2f, %.2f, %.2f of the least sphere's size "
        "(omega = 0, -1/2, 1/2)" % tuple(zr))
    f_pl = []
    for ell in (0.667e-9, 10.607e-6):
        l5 = (HBARG_C3 * ell)**(1 / 3)
        f_pl += [math.sqrt(3 * tt * l5 / ell) for tt in (T_LO, T_HI)]
    add("N6", 1e-8 < min(f_pl) < 3e-8 and 1e-6 < max(f_pl) < 3e-6, "the heavy field's size f is %.0e to %.0e in "
        "bulk Planck units; the bounce's usual throw of order 1 is %.0e to %.0e times that" % (
            min(f_pl), max(f_pl), 1 / max(f_pl), 1 / min(f_pl)))
    add("N7", RH / T_HI > 1.5e4 and RH / T_LO < 1.6e5, "the hole is %.1e to %.1e times our plane's thickness" % (
        RH / T_HI, RH / T_LO))

    # --- quotations
    pg, src = os.path.join(HERE, "..", "LITERATURE-728.md"), os.path.join(HERE, "src")
    if os.path.isdir(src) and os.path.exists(pg):            # the papers' text isn't kept here
        page = open(pg, encoding="utf-8").read()
        qs, bad = quotes(page), []
        if mut == "quote":
            qs = [(k, q.replace("frame-dragging", "tide")) for k, q in qs]
        lo = [(k, q) for k, q in loose_quotes(page) if k]
        have = {}
        for k, q in qs + lo:
            fn = os.path.join(src, k + ".txt")
            if k not in have:
                have[k] = norm(open(fn, encoding="utf-8").read()) if os.path.exists(fn) else ""
            if norm(q) not in have[k]:
                bad.append((k, q[:70]))
        add("Q", len(qs) > 60 and not bad, "%d of %d quoted pieces found in src/, from %d papers%s" % (
            len(qs) + len(lo) - len(bad), len(qs) + len(lo), len({k for k, _ in qs + lo}),
            "" if not bad else "; NOT FOUND " + str(bad)))
        orphan = [q for k, q in loose_quotes(page) if not k]
        add("Q2", all(len(q) < 90 for q in orphan), "quoted words without a source (ours, or titles): %s" % orphan)
        tags = set(re.findall(r"\[((?:\d{4}\.\d{4,5})|(?:[a-z\-]+/\d{7})|(?:[a-z]+(?:-[a-z]+)*-\d{4}))\]", page))
        miss = [k for k in tags if not os.path.exists(os.path.join(src, k.replace("/", "_") + ".txt"))]
        add("Q3", not miss, "%d sources named in brackets, each with its text in src/%s" % (len(tags), miss or ""))
        long_ = [i + 1 for i, ln in enumerate(page.split("\n")) if len(ln) > 121]
        add("P", not long_, "page lines over 121 characters: %s" % (long_ or "none"))
    return out


MUTANTS = {"evenB": "a pull that feeds the magnetic law", "valleys": "valleys of unlike depth",
           "dims": "the four-dimensional bend used in five", "gamma": "the loop ratio upside down"}


def main():
    if "--mutants" in sys.argv:
        ok = True
        for m in MUTANTS:
            f = [n for n, o, _ in checks(m) if not o]
            ok &= bool(f)
            print("%-8s %-42s %s" % (m, MUTANTS[m], "caught by " + ", ".join(f) if f else "SURVIVED"))
        sys.exit(0 if ok else 1)
    res = checks()
    for n, o, msg in res:
        print("%-3s %-4s %s" % (n, "ok" if o else "FAIL", msg))
    print("%d of %d" % (sum(o for _, o, _ in res), len(res)))
    sys.exit(0 if all(o for _, o, _ in res) else 1)


if __name__ == "__main__":
    main()
