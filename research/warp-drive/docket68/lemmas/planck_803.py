#!/usr/bin/env python3
"""planck_803.py: the Planck length and time of all ten places, from their gravity and their magnetism (item 803).

Beside PLANCK-803.md and PLANCK-803.tsv.  Units where nothing is said: ours = 1 for G, the electric step e, the magnetic
step g = hbar c/(2 e), hbar, masses and the metre.  Light's speed is one everywhere (328).
  exact:    P1 (the identity, two unit systems), P2 (the whole-charge rule), P3 (two halves), P4 (the bulk), P5 (steps
            that aren't the least), P6 (which readings are one), P7 (one bulk, one Planck length), P9, P10, P15, P17
  computed: P8 (own atom sum, Gaussian waves), P11, P13, P14 (waves between two hbars), P16 (clocks)
  estimate: P12 (nuclei by the record's drop, stars by scale rules), P20
  READ:     a, l, writes (WHITE-OURS-756), 43.7 and 65.5 clocks (NEAR-793, 3), the sheets of item 800 (lines 13, 15)
  recalled: nature's constants; light's share of neutron less proton, 0.76 to 1.0 MeV; dry ice's 194.7 K
  assumed:  G = G5/l and light on a plane = bulk light over its thickness (656, 675, 689)
  imported: lemmas/eight_positions.py (EIGHT), lemmas/three_tables.py (Drop)
Closed here, not used: how anything is read, decoded or sorted at position n; coupled sides; quiet states at a face.
Run: python3 planck_803.py [--selftest | --mutants | --write]      (--write makes the table)
"""
import math
import os
import sys
import time
from fractions import Fraction as F

import numpy as np

sys.dont_write_bytecode = True                                  # the record is read only
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # docket68, where the pages are
C, H, QE, G = 299792458.0, 6.62607015e-34, 1.602176634e-19, 6.67430e-11
HB = H / (2 * math.pi)
LP, TP, MP = math.sqrt(HB * G / C**3), math.sqrt(HB * G / C**5), math.sqrt(HB * C / G)
ALPHA = 7.2973525693e-3
A, ELL = (8.5e-18, 2.13e-16), (0.667e-9, 10.607e-6)
WRITE = (2.2e28, 9.3e28)
R2 = math.sqrt(0.5)
MUT, CACHE = None, {}


def mu(name):
    return MUT == name


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


def record():
    if "ep" not in CACHE:
        for d in [HERE]:
            if d and os.path.exists(os.path.join(d, "lemmas", "eight_positions.py")):
                sys.path.insert(0, os.path.join(d, "lemmas"))
                break
        import eight_positions
        import three_tables
        CACHE["ep"], CACHE["tt"] = eight_positions, three_tables
        CACHE["drop"] = three_tables.Drop(three_tables.table()[0])
    return CACHE["ep"], CACHE["tt"], CACHE["drop"]


# ---------------------------------------------------------------------------------------------------- P1 the identity
def p1():
    """l_P^2 = hbar G/c^3 is a definition; e g = hbar c/2 is the rule; together l_P^2 = 2 G e g/c^4"""
    cc, hb, gg, e = C * 100, HB * 1e7, G * 1e3, QE * C * 10          # centimetre, gram, second
    g = hb * cc / (2 * e)
    gauss = math.sqrt((2 if not mu("P1") else 1) * gg * e * g / cc**4) / 100
    line = H / QE                                                    # one line of ours, in weber
    si = math.sqrt(G * QE * line / (2 * math.pi * C**3))
    pair = 2.067833848e-15                                           # the flux step of a superconductor (recalled)
    lab = math.sqrt(G * QE * pair / (math.pi * C**3))
    dim = dict(G=(3, -1, -2), eg=(3, 1, -2), c=(1, 0, -1))           # length, mass, time
    unit = [dim["G"][i] + dim["eg"][i] - 4 * dim["c"][i] for i in range(3)]
    ok = all(near(x, LP, 1e-8) for x in (gauss, si, lab)) and unit == [2, 0, 0] and near(LP, 1.616255e-35, 1e-6)
    return ok, ("2 G e g/c^4 with e = %.4e, g = %.4e: %.6e m; in SI G e x line/(2 pi c^3): %.6e m; with the flux step "
                "seen in superconductors %.6e m; l_P %.6e m, t_P %.6e s, m_P %.6e kg; units (length, mass, time) %s" % (
                    e, g, gauss, si, lab, LP, TP, MP, unit))


# ------------------------------------------------------------------------------------------ P2 where the rule needs hbar
def p2():
    """a wave of charge q carried round a circle gains q/(hbar c) x the lines through a cap on it.  The cap above and the
    cap below have to say the same, but for whole turns.  Field of a pole g: g/r^2, summed here over rings"""
    half = 0.5 if not mu("P2") else 1.0                              # e g in hbar c, one step

    def turns(q, lines, hb, circle):
        def cap(lo, hi, n=20000):
            th = lo + (np.arange(n) + 0.5) * (hi - lo) / n
            return lines * half * 2 * math.pi * np.sin(th).sum() * (hi - lo) / n
        return q / hb * (cap(0, circle) + cap(circle, math.pi)) / (2 * math.pi)
    t = [turns(1, 1, 1, 0.7), turns(0.5, 1, 1, 1.1), turns(0.5, 2, 1, 2.0), turns(0.5, 1, 0.5, 2.9)]
    ok = all(near(x, y, 1e-6) for x, y in zip(t, (1, 0.5, 1, 1)))
    return ok, ("turns round one line: our electron %.4f; half a charge %.4f (not allowed); round two lines %.4f; round "
                "one line with half of hbar %.4f" % tuple(t))


# ---------------------------------------------------------------------------------------------------- P3 the two halves
def p3():
    """the coldest hole of one charge has radius sqrt(G) e/c^2, of one pole sqrt(G) g/c^2; no hbar in either"""
    cc, hb, gg, e = C * 100, HB * 1e7, G * 1e3, QE * C * 10
    g = hb * cc / (2 * e)
    le, lg = math.sqrt(gg) * e / cc**2 / 100, math.sqrt(gg) * g / cc**2 / 100
    rng, keep = np.random.default_rng(3), []
    for k in np.exp(rng.uniform(-3, 3, 50)):                         # light k times as strong: e up, g down
        eg = (math.sqrt(k), 1 / math.sqrt(k) if not mu("P3") else 1.0)
        keep.append(math.sqrt(2 * le * eg[0] * lg * eg[1]))
    bits = math.pi * lg**2 / LP**2 / math.log(2)
    ok = near(2 * le * lg, LP**2, 1e-9) and np.ptp(keep) < 1e-12 * LP and near(bits, 155, 0.01)
    ok &= near(le / LP, math.sqrt(ALPHA), 1e-6) and near(lg / LP, 0.5 / math.sqrt(ALPHA), 1e-6)
    return ok, ("from gravity and charge %.4e m = %.4f l_P; from gravity and pole %.4e m = %.3f l_P; root of twice "
                "their product %.6e m; fifty strengths of light leave it alone to %.0e; a coldest hole of one pole "
                "holds %.1f bits (the record's 155)" % (
                    le, le / LP, lg, lg / LP, math.sqrt(2 * le * lg), np.ptp(keep) / LP, bits))


# ------------------------------------------------------------------------------------------------------- P4 the bulk
def p4():
    """bulk: l5^3 = 2 G5 e5 g5/c^4.  A plane with bend l and thickness T: G = G5/l, e = e5/sqrt T, g = g5 sqrt T"""
    rng, out = np.random.default_rng(4), []
    for _ in range(200):
        g5n, e5, m5, ell, t = np.exp(rng.uniform(-2, 2, 5))
        l53 = 2 * g5n * e5 * m5
        lp2 = 2 * (g5n / ell) * (e5 / math.sqrt(t)) * (m5 * math.sqrt(t) if not mu("P4") else m5)
        out.append(abs(lp2 * ell / l53 - 1))
    l5 = [(LP**2 * x) ** (1 / 3) for x in ELL]
    push = math.sqrt(0.5)                                            # sigma ~ 1/l, l_P^2 = l5^3/l
    ok = max(out) < 1e-12 and near(l5[0] / A[0], 6.6e-10, 0.02) and near(l5[1] / A[1], 6.6e-10, 0.02)
    return ok, ("200 made-up bulks and planes: l_P^2 = l5^3/l to %.0e, thickness gone; l5 = %.3e, %.3e m = %.2e, %.2e "
                "of the hole; half the push alone in a bulk: l_P %.4f" % (
                    max(out), *l5, l5[0] / A[0], l5[1] / A[1], push))


# -------------------------------------------------------------------------------------------- P5 which steps are meant
def p5():
    """2 G e g/c^4 is n l_P^2, n = how often the found charge goes round the found line"""
    got = {}
    for name, e, g in (("x(n), one line", F(1), F(1)), ("x(n) where the bulk's least line is two", F(1), F(2)),
                       ("a(n), two lines", F(1, 2), F(2)), ("a(n), one line, our hbar", F(1, 2), F(1))):
        got[name] = e * g
    least = min(F(1), F(1, 2)) * F(2)                                # least charge anywhere x least line anywhere
    if mu("P5"):
        least = F(1) * F(2)
    ok = list(got.values()) == [1, 2, 1, F(1, 2)] and least == 1
    return ok, "n: " + "; ".join("%s %s" % x for x in got.items()) + "; least of all charges x least line: %s" % least


# ----------------------------------------------------------------------------- P6 what is told apart: the pure numbers
def pure(hb, g, qe, qp, m, light=1):
    """squares and ratios only: light's three strengths, turns round one of our lines, gravity's strength.  qe, qp in
    our electron's charge.  light: strength of the field that qe, qp count steps of (its line is 1/sqrt light)"""
    k = F(light)
    return (qe * qe * k / hb, qe * qp * k / hb, qp * qp * k / hb, qe / hb, qp / hb, F(g) * m * m / hb)


def cases():
    h = F(1, 2)
    return {"our hbar, half charge (A-800)": pure(1, 1, h, 1, 1),
            "hbar half, own gravity ours": pure(h, 1, h, 1, 1),
            "our hbar: steps 1 and 2, light half, all twice as heavy, gravity half": pure(1, h, 1, 2, 2, h),
            "hbar half, one bulk with us": pure(h, 2, h, 1, 1),
            "our hbar: steps 1 and 2, light half, all twice as heavy, our gravity": pure(1, 1, 1, 2, 2, h),
            "our hbar: steps 1 and 2, light a quarter": pure(1, 1, 1, 2, 1, F(1, 4) if not mu("P6") else 1)}


def p6():
    c = list(cases().values())
    ok = c[1] == c[2] and c[3] == c[4] and c[0][:3] == c[5][:3] and c[0][5] == c[5][5]
    ok &= c[0][3:5] == (F(1, 2), 1) and all(x[3:5] == (1, 2) for x in c[1:])
    return ok, "electron-electron, electron-proton, proton-proton; turns round our line; gravity: " + "; ".join(
        "%s: %s" % (k, " ".join(map(str, v))) for k, v in cases().items())


# ---------------------------------------------------------------------------------- P7 one bulk has one Planck length
def p7():
    """the turns (phase) of all fields together: gravity's part over hbar, their matter's over hbar'.  What stands
    still is the law.  Fields weak, one direction"""
    import sympy as sp
    from sympy.calculus.euler import euler_equations
    x, gn, h, h2, r = sp.symbols("x G hbar hbar2 rho", positive=True)
    f = sp.Function("f")
    part = r * f(x) / (h2 if not mu("P7") else h)
    turn = -f(x).diff(x)**2 / (8 * sp.pi * gn * h) - part
    law = sp.solve(euler_equations(turn, f(x), x)[0], f(x).diff(x, 2))[0]
    own = sp.simplify(law / (4 * sp.pi * r))                         # their gravity by their own kilograms
    lp2 = sp.simplify(own * h2)
    half = own.subs({h: 1, h2: sp.Rational(1, 2), gn: 1})
    ok = sp.simplify(own - gn * h / h2) == 0 and lp2 == gn * h and half == 2
    return ok, "their gravity by own measure = %s; own gravity x own hbar = %s; hbar half: gravity %s" % (own, lp2, half)


# --------------------------------------------------------------------------------- P8 an atom of theirs, worked out
def helium(hb, pull, push):
    """two electrons, mean field, in our atomic units but with hbar = hb: energy and mean distance"""
    a = 0.004 * 1.9 ** np.arange(20)
    p = a[:, None] + a[None, :]
    s = (math.pi / p) ** 1.5
    kin = hb * hb * 3 * a[:, None] * a[None, :] / p * s
    core = kin - pull * 2 * math.pi / p
    rad = 2 * math.pi / p**2
    pq = p[:, :, None, None] + p[None, None, :, :]
    two = 2 * math.pi**2.5 / (p[:, :, None, None] * p[None, None, :, :] * np.sqrt(pq)) * push
    w, u = np.linalg.eigh(s)
    x = u / np.sqrt(w)
    c = np.zeros(len(a))
    e = last = 1.0
    for _ in range(200):
        fock = core + np.einsum("ijkl,k,l->ij", two, c, c)
        ev, v = np.linalg.eigh(x.T @ fock @ x)
        c = x @ v[:, 0]
        e = 2 * c @ core @ c + np.einsum("ijkl,i,j,k,l", two, c, c, c, c)
        if abs(e - last) < 1e-11:
            break
        last = e
    return e, c @ rad @ c


def p8():
    ours, a800, half = helium(1, 2, 1), helium(1, 0.5, 0.25), helium(0.5 if not mu("P8") else 1, 0.5, 0.25)
    one = [(-0.5 * q * q / h**2, h * h / q) for h, q in ((1, 1), (1, 0.5), (0.5, 0.5))]     # one electron, one proton
    ok = near(ours[0], -2.8617, 2e-4) and near(ours[0] / half[0], 4, 2e-3) and near(half[1], ours[1], 2e-3)
    ok &= near(ours[0] / a800[0], 16, 2e-3) and near(a800[1] / ours[1], 4, 2e-3) and one[2] == (one[0][0], 0.5)
    return ok, ("element 1 with two electrons: helium %.4f, %.4f wide; hbar ours 1/%.2f, %.2f times as wide; hbar half "
                "1/%.2f, %.3f as wide; one electron round a proton, hbar half: energy %.2f, size %.2f of ours" % (
                    ours[0], ours[1], ours[0] / a800[0], a800[1] / ours[1], ours[0] / half[0], half[1] / ours[1],
                    one[2][0] / one[0][0], one[2][1]))


# ---------------------------------------------------------------------------------------------- P9 all 120, exactly
def p9():
    """motion hbar^2, pull n x 1/2, push 1/4, nuclei n w.  Stretch lengths by s: all over motion/s^2 must be 2n's"""
    def reading(hb, s, n, w):
        motion = hb * hb / s**2
        return tuple(x / s / motion for x in (n * F(1, 2), F(1, 4), F(n * w))), motion
    h, bad = F(1, 2), 0
    for n in range(1, 121):
        for w in (1, 6, 7, 8, 120):
            t, motion = reading(h, F(1), n, w)
            bad += t != (2 * n, 1, 4 * n * w) or motion != F(1, 4)
            t, motion = reading(1, F(4) if not mu("P9") else F(1), n, w)
            bad += t != (2 * n, 1, 4 * n * w) or motion != F(1, 16)
    slow = h / F(1, 4), 1 / F(1, 16)
    return bad == 0, ("element n = our element 2n for all 120 and their bonds, misfits %d; hbar half: size 1, bonds "
                      "1/4, beats %s times slower; hbar ours: size 4, bonds 1/16, %s times slower" % (bad, *slow))


# ------------------------------------------------------------------------------------------- P10 hydrogen is a count
def p10():
    need = {}
    for hb in (F(1), F(1, 2), F(1, 7)):
        step = F(1, 2)
        lone = [n for n in range(1, 121) if F(n) / step == (1 if not mu("P10") else 2)]
        need[hb] = (step, lone)
    ok = all(v == (F(1, 2), []) for v in need.values())
    return ok, ("nucleus that one electron makes whole: charge 1/2; nuclei have 1, 2, 3 ...; whole atoms with one "
                "electron at hbar 1, 1/2, 1/7: %s" % [v[1] or "none" for v in need.values()])


# ------------------------------------------------------------------------- P11 warmth, light's grip, what is measured
def stop(z, ne, lam, ee, pe, wide):
    """hard light making pairs, per nucleus, up to one factor: lam the electron's wavelength, ee, pe light's strengths,
    wide the atom's size over lam against ours"""
    core = (z * pe) ** 2 * math.log(184.15 * wide / ne ** (1 / 3))
    return lam**2 * ee * (core + ne * ee**2 * math.log(1194 * wide / ne ** (2 / 3)))


def p11():
    k = 4 if not mu("P11") else 1
    warm, ice = 310 / k, 194.7 / k
    out = {}
    for name, a in (("hbar ours", (1.0, 0.25, 0.5, 4.0)), ("hbar half", (0.5, 0.5, 1.0, 2.0))):
        out[name] = [stop(z, z, 1.0, 1.0, 1.0, 1.0) / stop(z, 2 * z, *a) for z in (6, 8, 26)]
    ok = near(warm, 77.5, 1e-9) and near(ice, 48.7, 0.01) and all(12 < x < 16 for x in out["hbar ours"])
    ok &= all(7 < x < 8.1 for x in out["hbar half"])
    return ok, ("310 K works at %.1f K, dry ice goes at %.1f K, first electron of element 1 %.2f eV; to stop hard light "
                "takes %s times the weight with hbar ours, %s with hbar half; their electron's wavelength 0.5" % (
                    warm, ice, 24.587 / k, " ".join("%.1f" % x for x in out["hbar ours"]),
                    " ".join("%.1f" % x for x in out["hbar half"])))


# ---------------------------------------------------------------------------------------------- P12 nuclei and stars
def lasting(q, zs, sign=-1, lead=False):
    """the record's drop (three_tables.Drop) with light q; sign -1: weaker light makes the neutron the heavier"""
    _, tt, d = record()
    out = []
    for z in zs:
        n = np.arange(int(0.8 * z), int(2.8 * z) + 6, dtype=float)
        m = [k * (tt.HYD - tt.NEU + sign * (1 - q)) - d.bind(z + k, n - k, q) for k in (0, 1, -1)]
        bar = d.split(82, 126) if lead else 9.0
        if any(d.life(z, x, q) > 17.5 and d.split(z, x, q) <= bar for x in n[(m[0] <= m[1]) & (m[0] <= m[2])]):
            out.append(z)
    return out


def p12():
    q = 2.0 if not mu("P12") else 1.0                                # two protons' push over hbar
    last = max(lasting(q, range(3, 121)))
    gap = [1.293 - (q - 1) * w for w in (0.76, 1.0)]                 # neutron less proton, MeV
    eats = [0.511 - x for x in gap]                                  # a proton and an electron make a neutron: gain
    dead = [(h / g) ** 1.5 * 4 for h, g in ((1, 1), (0.5, 1), (0.5, 2))]
    ok = 20 <= last <= 32 and eats[0] < 0 < eats[1] and near(dead[1], math.sqrt(2), 1e-9) and near(dead[2], 0.5, 1e-9)
    return ok, ("protons push %.0f times as hard over hbar: last element that lasts ten billion years %d (90 with our "
                "hbar); neutron less proton %.2f to %.2f MeV, so element 1 turning into a neutron gains %.2f to %.2f; "
                "wall between two protons asks %.0f times the warmth; heaviest dead star %.1f, %.2f, %.2f of ours "
                "(hbar ours; half; half beside us)" % (q, last, *gap, *eats, q * q, *dead))


# ------------------------------------------------------------------- P13 a wave from hbar to hbar': what stays the same
def p13():
    """light on a line of places, hbar on the left, hbar' on the right.  One clock for both: the turns per second add up.
    Then joules can't be kept as well"""
    n = 240
    k = np.zeros((n, n))
    for i in range(n - 1):
        k[i, i + 1] = k[i + 1, i] = -0.5
    k += np.eye(n) * 1.2
    hb = np.where(np.arange(n) < n // 2, 1.0, 0.5 if not mu("P13") else 1.0)
    joule = (hb[:, None] + hb[None, :]) / 2 * k
    x = np.arange(n)
    psi = np.exp(-((x - 60) / 12.0) ** 2 / 2 + 1j * 1.3 * x)
    psi /= np.linalg.norm(psi)
    w, v = np.linalg.eigh(k)
    end = v @ (np.exp(-1j * w * 125) * (v.T @ psi))
    beat = [(p.conj() @ k @ p).real for p in (psi, end)]
    work = [(p.conj() @ joule @ p).real for p in (psi, end)]
    over = (abs(end[n // 2:]) ** 2).sum()
    ok = near(*beat, 1e-9) and near(work[1] / work[0], 0.5, 1e-3) and over > 0.999
    return ok, ("%.4f of the wave is over; its beat %.6f, then %.6f; its energy by the count of the side it is on %.4f, "
                "then %.4f: half; the two sums don't go together (%.2f)" % (
                    over, *beat, *work, np.linalg.norm(k @ joule - joule @ k)))


# ------------------------------------------------------------------- P14 if joules are kept instead: one quantum to two
def p14():
    mean, n = 4.0, np.arange(80)
    logs = np.array([math.lgamma(i + 1) for i in n])
    c = np.exp(-mean / 2 + n * math.log(mean) / 2 - logs / 2)        # a wave of ours with a sure swing
    two = np.zeros(160)
    two[2 * n if not mu("P14") else n] = c                           # n quanta to 2n: energy, push and spin kept
    m = np.arange(159)
    swing = (two[:-1] * two[1:] * np.sqrt(m + 1)).sum()
    square = (two[:-2] * two[2:] * np.sqrt((np.arange(158) + 1) * (np.arange(158) + 2))).sum()
    before, after = math.exp(-1.0), math.exp(-2.0)                   # likeness of two waves one apart; root two apart
    ok = near((two**2).sum(), 1, 1e-9) and abs(swing) < 1e-12 and square > 6 and after < before
    return ok, ("4 quanta on average become %.1f; swing 2.0 becomes %.1e, its square %.2f: strength kept, up or down "
                "lost; to keep the swing two waves %.3f alike would have to become %.3f alike, which no law of quanta "
                "does" % ((two**2 * np.arange(160)).sum(), swing, square, before, after))


# ------------------------------------------------------------------------------------------------- P15 d(n) once more
def p15():
    """gravity's strength as a pure number, G m^2/hbar, has to be half.  Beside us own G x own hbar = 1 (P7)"""
    ways = {"own bend": (0.5, 1.0, 1.0), "deeper": (0.5, 1.0, 1.0), "lighter matter": (1.0, 1.0, R2),
            "hbar twice, beside us": (0.5, 2.0, 1.0)}
    num = {k: g * m * m / h for k, (g, h, m) in ways.items()}
    beside = {k: ways[k][0] * ways[k][1] for k in ways}
    mend = 2.0 if not mu("P15") else 1.0                             # hbar' that gives half with own m ours: G/h^2 = 1/2
    root = math.sqrt(mend)
    same = near((1 / root) / root, 0.5, 1e-12), near(1 / root, R2, 1e-12)
    ok = near(num["own bend"], 0.5, 1e-12) and near(num["lighter matter"], 0.5, 1e-12) and all(same)
    ok &= near(num["hbar twice, beside us"], 0.25, 1e-12) and beside["own bend"] == 0.5
    return ok, ("G m^2/hbar: %s; own G x own hbar (1 beside us): %s; hbar %.3f times ours gives half beside us, and by "
                "our count that is matter of %.3f our weight: the third way again" % (
                    ", ".join("%s %.2f" % x for x in num.items()), ", ".join("%s %.1f" % x for x in beside.items()),
                    root, 1 / root))


# ---------------------------------------------------------------------------------------------------------- P16 clocks
def p16():
    out = []
    for i in (0, 1):
        t = A[i] / C
        out.append((t, t / TP, 44 * t / TP, 64 * t / TP, WRITE[i] * t / TP))
    r = math.sqrt(2) if not mu("P16") else 1.5
    best, near_miss = 1.0, []
    for n in range(1, 100001):
        off = abs(n * r - round(n * r))
        if off < best:
            best = off
            near_miss.append((n, round(n * r), off))
    shift = [2 * math.log(2) / 3, math.log(2)]                       # least length 2^(-1/3), one quantum half
    ok = near(out[0][1], 5.26e17, 0.01) and best > 1e-6 and [x[1] for x in near_miss[:6]] == [1, 3, 7, 17, 41, 99]
    ok &= near(shift[0], 0.462, 0.01)
    text = "; ".join("clock %.2e s = %.2e Planck times; 44: %.1e; 64: %.1e; write %.1e; there times 1.414: %.2e, %.1e, "
                     "%.1e, %.1e" % (*x, *(y * math.sqrt(2) for y in x[1:])) for x in out)
    return ok, text + ("; ticks of 1 and 1.414 never meet twice, nearest %s, at best %.0e off in 1e5; the 43.7 clocks "
                       "grow by %.2f, the 65.5 by %.2f" % (
                           ", ".join("%d:%d" % x[:2] for x in near_miss[1:6]), best, *shift))


# ----------------------------------------------------------------------------------- P17 the one hole, counted twice
def p17():
    """bits = area/(4 l5^3 ln 2); own bulk: l5'^3 = hbar' G5'; one bulk: the same l5 (P7)"""
    def bits(i, l53):
        return 2 * math.pi**2 * A[i] ** 3 / (4 * LP**2 * ELL[i] * l53) / math.log(2)
    n = [bits(i, 1.0) for i in (0, 1)]
    own_a, own_d, one = [bits(0, x) / n[0] for x in (0.5, 1.0, 1.0 if not mu("P17") else 0.5)]
    ok = near(n[0], 2.5e28, 0.03) and near(own_a, 2, 1e-12) and own_d == 1 and one == 1
    return ok, ("our count %.2e, %.2e bits; a(n) with a least length of its own %.0f times as many; d(n) with an own "
                "bend %.0f (small hole); any plane in one bulk with us %.0f" % (*n, own_a, own_d, one))


# --------------------------------------------------------------------------------------------- P18 the table of ten
LIGHT = {"y": 0.31, "e": 0.31, "b": 0.20}                            # TABLES-689, POSITIONS-691
SHEETS = {"x": "cx/SHEET-x", "y": "ye/SHEET-y", "z": "z/SHEET-z", "a": "a/SHEET-a", "b": "b/SHEET-b", "c": "cx/SHEET-c",
          "d": "d/SHEET-d", "e": "ye/SHEET-e", "other side": "cx/SHEET-OTHERSIDE", "own far place": "cx/SHEET-OWNPLACE"}
READ15 = {"x": ("not known", 0), "y": ("barred", 0), "z": ("not known", 0), "a": ("barred", 1), "b": ("not known", 0),
          "c": ("not known", 0), "d": ("barred", 1), "e": ("not known", 0), "other side": ("barred", 1),
          "own far place": ("needs a change", 1)}                    # line 15: verdict; does it name a law


def bars():
    """line 15 of the sheets of item 800, or what was read of them if they aren't there"""
    root, got = os.path.join(HERE, "places800"), {}
    for k, f in SHEETS.items():
        path = os.path.join(root, f + ".tsv")
        if not os.path.exists(path):
            return READ15, "as read"
        row = next(x.rstrip("\n").split("\t") for x in open(path, encoding="utf-8") if x.startswith("15\t"))
        first = row[2].split(".")[0].split(":")[0].lower()
        got[k] = (row[5], int(first.startswith(("a law", "two laws")) or first.endswith("a law")))
    return got, "from the sheets"


HEAD = ("place case gravity light e_step g_step hbar lP lP_by_our_metre tP_s lP_m mP mP_kg lP_over_electron "
        "gravity_number differs bar_of_800 choice label").split()


def table():
    """own measure = their kilogram, our metre carried over, their seconds by light; lP_over_electron is a pure number"""
    ep, _, _ = record()
    b, _ = bars()
    rows = []

    def add(place, case, choice, label, g=1.0, k=1.0, e=None, m=None, hb=1.0, ours=None, mass=1.0, metre=1.0):
        e = math.sqrt(k) if e is None else e
        m = 1 / math.sqrt(k) if m is None else m
        assert near(e * m, hb, 1e-12), place + case                  # the rule holds on every row
        lp, mp = math.sqrt(2 * g * (e * m / 2)), math.sqrt(hb / g)
        ours = lp if ours is None else ours
        num = g * mass * mass / hb
        rows.append([place, case, g, e * e / hb, e, m, hb, lp, ours, TP * lp, LP * lp, mp, MP * mp, math.sqrt(num), num,
                     "yes" if not near(ours, 1, 1e-9) else ("by own metre only" if not near(lp, 1, 1e-9) else "no"),
                     b[place][0] + (", a law" if b[place][1] else ""), choice, label])
    for p in ep.EIGHT:
        if p == "a":
            add(p, "1 our hbar", "the bulk's least line is two of ours", "exact, A-800", e=0.5, m=2.0)
            add(p, "2 hbar half, a bulk of its own", "gravity ours by their kilogram", "exact if two hbars can be",
                k=0.5, e=0.5, m=1.0, hb=0.5 if not mu("P18") else 0.5 * 1.0000001)
            add(p, "3 hbar half, one bulk with us", "one gravity, so theirs reads twice", "exact if two hbars can be",
                g=2.0, k=0.5, e=0.5, m=1.0, hb=0.5)
            add(p, "4 our hbar, electron one step, proton two", "light a quarter on their plane",
                "exact; carrier unknown", k=0.25)
        elif p == "d":
            add(p, "1 a bend of its own", "light ours: two numbers changed", "exact, D-800", g=0.5)
            add(p, "2 a bend of its own, light half", "one number changed", "exact, D-800", g=0.5, k=0.5)
            add(p, "3 deeper in our bulk", "their metre is 0.707 of ours carried down", "exact, D-800", g=0.5, ours=1.0)
            add(p, "4 beside us, matter 0.707 as heavy", "their metre, by atoms, 1.414 of ours", "exact, D-800", g=0.5,
                ours=1.0)
        else:
            k = LIGHT.get(p, 1.0)
            add(p, "-", "light held to their plane at %.2f" % k if k < 1 else
                {"x": "ourselves", "z": "the weak force is in none of these", "c": "a turned sign; sizes only"}[p],
                "exact", k=k)
    add("other side", "-", "one plane, one bend, one light", "exact")
    add("own far place", "-", "our own space", "exact; measured alike by us all over our sky (recalled)")
    return rows


def show(rows):
    def cell(v):
        return v if isinstance(v, str) else "%.4g" % v
    return "\t".join(HEAD) + "\n" + "".join("\t".join(map(cell, r)) + "\n" for r in rows)


def p18():
    b, how = bars()
    rows = table()
    ten = list(dict.fromkeys(r[0] for r in rows))
    unlike = [r[0] + " " + r[1][:1] for r in rows if r[15] == "yes"]
    law = [k for k, v in b.items() if v[1]]
    path = os.path.join(HERE, "PLANCK-803.tsv")
    same = os.path.exists(path) and open(path, encoding="utf-8").read() == show(rows)
    ok = len(ten) == 10 and unlike == ["a 2", "d 1", "d 2"] and law == ["a", "d", "other side", "own far place"]
    ok &= b == READ15 and same and all(near(r[7] ** 2, r[2] * r[6], 1e-9) for r in rows)
    ok &= [round(r[13], 3) for r in rows if r[0] == "a"] == [1.0, 1.414, 2.0, 1.0]
    ok &= all(r[6] in (1.0, 0.5) for r in rows)
    return ok, ("%d places, %d rows, file as computed: %s; Planck length unlike ours by a shared metre: %s; line 15 "
                "names a law (%s): %s" % (len(ten), len(rows), same, ", ".join(unlike), how, ", ".join(law)))


# ------------------------------------------------------------------------------ P20 a sign in the record's own drop
def p20():
    """three_tables.Drop.steady adds (1 - q) to hydrogen less neutron; weaker light makes the neutron heavier (d_800 D8,
    TABLES-689, 2), so it has to be taken off.  What that does to the light at which a table lasts whole"""
    def whole(zs, sign, q):
        while len(lasting(q, zs, sign, True)) < len(zs):
            q -= 0.001
        return round(q, 3)
    got = {n: [whole(range(*r), s, q) for s in (1, -1)] for n, r, q in (
        ("y(n)", (121, 241), 0.32), ("b(n)", (241, 361), 0.21), ("ours", (3, 121), 0.67))}
    if mu("P20"):
        got["y(n)"][1] = got["y(n)"][0]
    ok = got["y(n)"] == [0.310, 0.305] and got["b(n)"] == [0.202, 0.198] and got["ours"] == [0.655, 0.650]
    return ok, "light at which all last, as the record has it and with the sign turned: " + "; ".join(
        "%s %.3f, %.3f" % (k, *v) for k, v in got.items())


# ------------------------------------------------------------------------------------------------- P19 the page itself
def p19():
    path = os.path.join(HERE, "PLANCK-803.md")
    if not os.path.exists(path):
        return False, "page missing"
    text = open(path, encoding="utf-8").read().rstrip("\n").split("\n")
    wide = [i + 1 for i, x in enumerate(text) if x[:1] != "|" and len(x) > (120 if not mu("P19") else 60)]
    start = [i for i, x in enumerate(text) if x.startswith("**For M, in plain words.**")]
    last = len(text) - start[0] if start else 99
    ok = len(text) <= 134 and not wide and last <= 10
    return ok, "%d lines, too wide: %s; the last part %d lines" % (len(text), wide or "none", last)


CHECKS = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12, p13, p14, p15, p16, p17, p18, p19, p20]


def main():
    global MUT
    t0 = time.time()
    if "--write" in sys.argv:
        with open(os.path.join(HERE, "PLANCK-803.tsv"), "w", encoding="utf-8") as f:
            f.write(show(table()))
        print("written")
        return 0
    if "--mutants" in sys.argv:
        missed = 0
        for f in CHECKS:
            MUT = f.__name__.upper()
            try:
                caught = not f()[0]
            except (ValueError, ZeroDivisionError, OverflowError, IndexError, TypeError, AssertionError):
                caught = True
            missed += not caught
            print("%-4s mutant %s" % (MUT, "caught" if caught else "MISSED"))
        MUT = None
        print("%d of %d mutants caught, %.0f s" % (len(CHECKS) - missed, len(CHECKS), time.time() - t0))
        return 1 if missed else 0
    bad = 0
    for f in CHECKS:
        ok, text = f()
        bad += not ok
        print("%-4s%s  %s" % (f.__name__.upper(), "ok " if ok else "BAD", text))
    print("%d of %d checks pass, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
