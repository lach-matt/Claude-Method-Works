#!/usr/bin/env python3
"""Can two Planck constants, or two Planck lengths, meet in one bulk? (item 803).  Own code; numpy, scipy, sympy.

Units: ours = 1 for charge step e, hbar, G, light's strength (alpha), unless said; hole: radius a, a clock = a over c.
exact:    H1, H2 (by numbers), H4 to H11, H13, H16 (given their laws); H12's shape
computed: H3 (two swings, solved)
estimate: H12's size at the README's hole, H14
READ:     N = 2.5e28 bits, l = 0.667 nm and 10.607 um, 15,800 to 1.7e9 lines (record); the strong force's fall by the
          record's own rule (open_copy_761); the charged hole of 2203.11122, eq. 3; drifts in H15 (abstracts)
recalled: heat of a face (a quantum of beat w comes with e^(-2 pi w)); atoms' recoil against the electron's magnet
assumed:  planes made by the record's heavy field, light spread as cos^2 of its angle (659, 675)
Closed here: how shares are found or read; coupled sides; states of light that keep a face quiet.
Run: --selftest (one line a check), --mutants (each check with one thing broken must fail), or no argument (both).
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from fractions import Fraction as F
from scipy.integrate import quad
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # docket68, where the pages are
PI, HB, C, G, QE = math.pi, 1.054571817e-34, 299792458.0, 6.6743e-11, 1.602176634e-19
ALPHA = 1 / 137.035999
ELL, NBITS, LINES = (0.667e-9, 10.607e-6), 2.5e28, (15800, 1.7e9)
LP = math.sqrt(HB * G / C**3)
L5 = [(LP**2 * x) ** (1 / 3) for x in ELL]
OVER = (4 * NBITS * math.log(2) / (2 * PI**2)) ** (1 / 3)                       # the hole's radius in l5
A = [OVER * x for x in L5]
EN = [3 * PI * a * a * C**4 / (8 * G * x) for a, x in zip(A, ELL)]              # J
HALF = F(1, 2)
MUT = None


def mu(name):
    return MUT == name


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


# ------------------------------------------------------------------------------------------- H1 what 'whole' counts
def turns(q, hb):
    """turns of a wave of charge q round one line of ours: the phase is charge x field over hbar"""
    return q / hb if not mu("H1") else q


def h1():
    ours, old, new, proton = turns(F(1), F(1)), turns(HALF, F(1)), turns(HALF, HALF), turns(F(1), HALF)
    pe, ee, pp = F(1) * HALF / HALF, HALF * HALF / HALF, F(1) / HALF                # light's strength, q q'/hbar
    step = HALF                                                                    # one hbar: steps 1 and 2, light 1/2
    size, energy = HALF**2 / HALF, HALF**2 / HALF**2
    ok = (ours, old, new, proton) == (1, HALF, 1, 2) and (pe, ee, pp) == (2 * step, step, 4 * step) == (1, HALF, 2)
    ok &= size == HALF and energy == 1
    return ok, ("one line of ours turns our electron's wave %s time, a half-charged one's %s, with hbar halved too %s, "
                "its proton's %s; light between proton and electron %s, two electrons %s, two protons %s; atom %s as "
                "wide, bound %s as firmly" % (ours, old, new, proton, pe, ee, pp, size, energy))


# ------------------------------------------------------------------------------------ H2 a thing made of both
SIG = [np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]),
       np.diag([1.0 + 0j, -1])]


def parts(op):
    """op(s_i, s_j) in the basis s_k"""
    t = np.zeros((4, 4, 4), complex)
    for i in range(4):
        for j in range(4):
            m = op(SIG[i], SIG[j])
            t[i, j] = [np.trace(s @ m) / 2 for s in SIG]
    return t


COM, SYM = parts(lambda x, y: (x @ y - y @ x) / 1j), parts(lambda x, y: (x @ y + y @ x) / 2)


def bracket(x, y, w1, w2):
    f = lambda a, b: np.einsum("ab,cd,ace,bdf->ef", x, y, a, b)
    return w1 * f(COM, SYM) + w2 * f(SYM, COM)


def jacobi(w1, w2):
    rng = np.random.default_rng(3)
    x, y, z = (rng.normal(size=(4, 4)) for _ in range(3))
    b = lambda p, q: bracket(p, q, w1, w2)
    t = [b(b(x, y), z), b(b(y, z), x), b(b(z, x), y)]
    return np.abs(sum(t)).max() / np.abs(t[0]).max()


def h2():
    same, near_, half = jacobi(1, 1), jacobi(1, 1 / 0.9), jacobi(1, 2 if not mu("H2") else 1)
    h12 = 1.0
    common = jacobi(1 / h12, 1 / h12)                         # one hbar for the whole: 1/h12 in front of both parts
    pace = [h / h12 for h in (1.0, 0.5)]                      # then each part alone runs at hbar_i / hbar_12 of its own
    ok = same < 1e-12 and near_ > 1e-3 and half > 1e-2 and common < 1e-12 and pace == [1.0, 0.5]
    return ok, ("each part by its own hbar: the law's rule (Jacobi) is off by %.0e if alike, %.2f at 0.9, %.2f at a "
                "half; one hbar for the whole %.0e, and then the second part alone runs at %.1f of its own beat" % (
                    same, near_, half, common, pace[1]))


# ------------------------------------------------------------------------ H3 one event: the beat's book or the energy's
def h3():
    """two swings of one beat w = 1, hbar 1 and 1/2.  One quantum here, none there; what gets over, and its energy"""
    hb2, g = 0.5 if not mu("H3") else 1.0, 0.01
    out = []
    for n2 in (1, 2):                                           # one for one; one for two
        k = np.array([[1.0, g], [g, float(n2)]])                # beats of 'one here' and 'n2 there', and what couples
        w, v = np.linalg.eigh(k)
        t = np.linspace(0, 2 * PI / g, 40001)
        amp = (v[1] * v[0].conj()) @ np.exp(-1j * np.outer(w, t))
        out.append((np.abs(amp).max() ** 2, n2 * hb2))
    ok = near(out[0][0], 1, 1e-6) and out[0][1] == 0.5 and out[1][0] < 5e-4 and out[1][1] == 1.0
    return ok, ("one for one, in beat: %.3f gets over, with %.1f of its energy; one for two, energy kept (%.1f): off "
                "beat, never more than %.0e gets over at a pull of 0.01" % (*out[0], out[1][1], out[1][0]))


# ----------------------------------------------------------------------------- H4 one light field carries one hbar over
def h4():
    """a chain whose stiffness falls to a quarter half way: i(x* p - p* x) is quanta x hbar.  It is carried whole"""
    n, m = 400, 200
    k = np.where(np.arange(n + 1) < m, 1.0, 0.25)
    K = np.diag(k[:-1] + k[1:]) - np.diag(k[1:-1], 1) - np.diag(k[1:-1], -1)
    w2, v = np.linalg.eigh(K)
    w = np.sqrt(w2)
    s, q = np.arange(n), 0.35
    beat = 2 * math.sin(q / 2)
    x = np.exp(-((s - 100) / 14.0) ** 2 / 2 + 1j * q * s)
    X = v.T @ x
    P = -1j * w * X * (v.T @ np.ones(n) * 0 + 1)               # the part that turns one way only
    norm = lambda x, p, r: float(np.real(1j * (x[r].conj() * p[r] - p[r].conj() * x[r])).sum())
    a0 = norm(x, v @ P, slice(None))
    t = 260.0
    xt, pt = v @ (X * np.exp(-1j * w * t)), v @ (P * np.exp(-1j * w * t))
    back, over = norm(xt, pt, slice(0, m)) / a0, norm(xt, pt, slice(m, n)) / a0
    if mu("H4"):
        over /= 2                                               # hbar halved on the far side: half the amount is gone
    ok = near(back + over, 1, 1e-9) and over > 0.8 and near(beat, 0.3483, 1e-3)
    return ok, "stiffness down to a quarter: %.4f turned back, %.4f over, sum %.10f: the amount, quanta times " \
        "hbar, is one all along" % (back, over, back + over)


# --------------------------------------------------------------------------------- H5 beside 787: which reading turns
def h5():
    E, w, hb2, pace = 1.0, 1.0, 0.5, 0.71
    clocks = (E / pace, w / pace)
    quanta_clocks = clocks[0] / clocks[1] if not mu("H5") else clocks[0]
    quanta_half = E / (hb2 * w)
    ways = lambda n, slots: math.comb(n + slots - 1, n)
    room = [ways(2 * n, 8) >= ways(n, 8) for n in range(1, 30)]
    broken = [(1 / r) % 1 for r in (0.5, 0.7, 1 / 3)]
    bit = math.log2(1 / hb2)
    ok = near(quanta_clocks, 1, 1e-12) and quanta_half == 2 and all(room) and bit == 1 and broken[0] == 0 != broken[1]
    return ok, ("own clocks: energy %.2f, beat %.2f, quanta %.0f; hbar halved: energy 1, beat 1, quanta %.0f. Ours fit "
                "in among theirs: %s; theirs have %.0f bit more for each way of moving; at 0.7 one quantum is %.2f" %
                (*clocks, quanta_clocks, quanta_half, all(room), bit, 1 / 0.7))


# ------------------------------------------------------------------------ H6 an own hbar is other weights and gravity
def words(p):
    """the same plane said with one hbar: its kilogram changed by k = 1/hbar.  Lengths and seconds stay"""
    k = 1 / p["hb"]
    return dict(hb=1.0, G=p["G"] / k, m=p["m"] * k, ee=p["ee"] * k, g2=p["g2"] * k)


def pure(p):
    """what anyone can find out: Planck area, electron's length, light's strength, turns round one line, 2 e g / hbar"""
    return (p["hb"] * p["G"], p["hb"] / p["m"], p["ee"] / p["hb"], math.sqrt(p["ee"] * p["g2"]) * 2 / p["hb"],
            2 * p["G"] * math.sqrt(p["ee"] * p["g2"]))


def h6():
    half = dict(hb=0.5, G=1.0, m=1.0, ee=0.25, g2=0.25)           # a(n) by hbar: G the same number, our own line
    w = words(half)
    if mu("H6"):
        w["G"] = 1.0
    one = dict(half, G=2.0)                                      # one gravity for both, said in their kilogram
    same = np.allclose(pure(half), pure(w))
    ok = same and near(w["G"], 0.5, 1e-12) and near(w["m"], 2, 1e-12) and near(pure(half)[0] ** 0.5, 0.7071, 1e-4)
    ok &= near(pure(one)[0], 1, 1e-12) and near(words(one)["G"], 1, 1e-12) and near(pure(half)[4], 0.5, 1e-12)
    return ok, ("hbar half, G the same = one hbar, weights x %.0f, gravity x %.1f, light x %.1f: Planck length %.3f; "
                "with one gravity for both it is %.3f" % (
                    w["m"], w["G"], w["ee"], pure(half)[0] ** 0.5, pure(one)[0] ** 0.5))


# ------------------------------------------------------------------------------------------- H7 one hole, two heats
def h7():
    w = 0.7
    skip = abs(complex(-1, 1e-300) ** (1j * w)) ** 2               # a wave r^(iw) carried round to the other side
    heat = lambda hb: hb * w / (-math.log(min(skip, 1 / skip)))    # e^(-hb w/T) = that share
    t = [heat(h) for h in (1.0, 0.5)]
    bits = [1 / (4 * h) for h in (1.0, 0.5)]
    prod = [x * y for x, y in zip(t, bits)]
    if mu("H7"):
        t[1] = t[0]
    gain = 1 - t[1] / t[0]
    grain = [HB * C / a / QE / 1e9 for a in A]
    ok = near(t[0], 1 / (2 * PI), 1e-9) and near(gain, 0.5, 1e-12) and near(prod[0], prod[1], 1e-9)
    ok &= bits[1] == 2 * bits[0] and near(prod[0], 1 / (8 * PI), 1e-9)
    return ok, ("heat of one face: %.3f for our light, %.3f for theirs: an engine between them gets %.0f in 100 out of "
                "nothing; bits %.2f and %.2f; heat x bits %.4f both.  README: %.1f, %.2f GeV hot, grains %.0f, %.2f" % (
                    *t, 100 * gain, *bits, prod[0], *(g / 2 / PI for g in grain), *grain))


# -------------------------------------------------------------------------------------------------- H8 one hole's count
def h8():
    small = lambda g5, hb: 2 * PI**2 / (4 * g5 * hb) / math.log(2)              # bits of radius 1
    same = small(1, 1) / small(1, 1)                                            # d(n): own l, one G5
    twice = small(1, 0.5) / small(1, 1)
    size = twice ** (-1 / 3) if not mu("H8") else 1.0
    lp = math.sqrt(0.5)
    large = (lp, lp / 0.5)                                                      # r ~ l_P, E ~ r/G
    ok = same == 1 and twice == 2 and near(size, 0.7937, 1e-3) and near(size**2, 0.63, 2e-3)
    ok &= near(large[0], 0.7071, 1e-3) and near(large[1], 1.4142, 1e-3) and near(A[0], 8.5e-18, 0.01)
    ok &= near(EN[0] / C**2, 172, 0.01) and near(EN[1] / C**2, 6.8, 0.02)
    return ok, ("small hole, Planck lengths unlike by gravity: count x %.0f; hbar halved: x %.0f, for the same bits a "
                "hole %.3f as wide, %.2f the energy.  Large hole, half our gravity: %.2f as wide, %.2f the energy" % (
                    same, twice, size, size**2, *large))


# --------------------------------------------------------------------------------- H9 push, bill, height of the turn
def h9():
    push = lambda g5, hb, rho=0.1: (hb / (2 * PI * rho)) / (4 * g5 * hb) * 2     # both faces: heat x bits
    p = [push(1, h) for h in (1, 0.5)]
    go = lambda q: 2 * math.log(2 / q) - 2
    q = 1 / OVER
    more = go(q * 0.5 ** (1 / 3)) - go(q) if not mu("H9") else 0
    ok = near(p[0], p[1], 1e-12) and near(p[0], 1 / (4 * PI * 0.1), 1e-12) and near(go(q), 41.7, 0.01)
    ok &= near(more, 0.462, 0.01)
    return ok, ("the push is 1/(4 pi G5 rho) whatever hbar is; the turn one l5 up takes %.1f clocks, with l5 at 0.794 "
                "%.2f more; with unlike Planck lengths by gravity nothing changes" % (go(q), more))


# ------------------------------------------------------------------------- H10 what a plane's thickness and bend do
def plane(c, f2):
    """u' = c cos u, light spread as cos^2 u: light's strength, G and one line's weight, against c = f2 = 1"""
    room = quad(lambda u: math.cos(u) / c, -PI / 2, PI / 2)[0] / 2
    push = quad(lambda u: f2 * c * math.cos(u), -PI / 2, PI / 2)[0] / 2
    return 1 / room, push


def h10():
    rows = {}
    for name, c in (("d", 0.5), ("a", 0.25), ("y, e", 0.31), ("b", 0.20)):
        al, g = plane(c, 1.0)
        rows[name] = (al, g, math.sqrt(g))
    al, g = plane(0.5, 1.0 if mu("H10") else 2.0)                  # the second number holds gravity up
    e, gg = math.sqrt(al), 1 / math.sqrt(al)
    ok = all(near(v[0], v[1], 1e-9) and near(v[2] ** 2, v[0], 1e-9) for v in rows.values())
    ok &= near(rows["d"][2], 0.7071, 1e-3) and near(rows["a"][2], 0.5, 1e-9) and near(e * gg, 1, 1e-12)
    ok &= near(g, 1, 1e-9) and near(al, 0.5, 1e-9)
    return ok, ("one number: Planck area goes as light's strength: %s; two numbers: light %.2f, gravity %.2f; electric "
                "step %.3f x magnetic step %.3f = 1" % (", ".join("%s light %.2f, length %.2f" % (k, v[0], v[2])
                                                                for k, v in rows.items()), al, g, e, gg))


# --------------------------------------------------------------------------- H11 a(n) with one hbar and our single line
def strong(light, scale=2000.0):
    inv = 1 / .118 + 23 / 3 / (2 * PI) * math.log(173 / 91.19) + 7 / (2 * PI) * math.log(scale / 173)
    return (light * math.exp(-2 * PI / 7 * inv * (1 / light - 1))) ** (7 / 9)


def h11():
    felt = lambda el, pr, li: (pr * pr * li, pr * el * li, el * el * li)
    old, new = (HALF, F(1), F(1)), (F(1), F(2), F(1, 4) if not mu("H11") else F(1))
    whole = [all(x.denominator == 1 for x in v[:2]) for v in (old, new)]
    li = float(new[2])
    back = ((1 - li) / (1 + li)) ** 2
    decay = 0 - 2 + 1                                               # neutron = proton 2, electron -1, and the neutrino
    ok = felt(*old) == felt(*new) and whole == [False, True] and near(back, 0.36, 1e-9) and decay == -1
    ok &= near(strong(0.25), 4.3e-12, 0.02) and near(strong(0.31), 3.3e-9, 0.02)
    return ok, ("pulls %s both ways; whole round one line: %s, then %s; a line weighs %.0f times as much; a sharp "
                "step turns %.0f in 100 of light back; neutrino %d step; strong force's scale, if thinned, %.0e" % (
                    [str(x) for x in felt(*new)], *whole, 1 / li, 100 * back, abs(decay), strong(0.25)))


# ------------------------------------------------------------------------- H12 a law in print where magnetism does it
def curve(p, q, s):
    """scalar bend of -F X^p dt^2 + dr^2/(F X^q) + r^2 X^s dO^2, times (r^2 X^s)^2, F = 1 - 1/r, X = 1 - m/r"""
    r, m = sp.symbols("r m", positive=True)
    f, x = 1 - 1 / r, 1 - m / r
    a, b, c = f * x**sp.Rational(*p), f * x**sp.Rational(*q), r * r * x**sp.Rational(*s)
    d = lambda y: sp.diff(y, r)
    root = sp.sqrt(a / b) * c
    lna, lnc = d(a) / a, d(c) / c
    box = d(sp.sqrt(a * b) * d(a) / a * c)                          # box of ln a, over 2, enters as -box
    bend = -box / root - 2 * d(sp.sqrt(a * b) * c * lnc) / root + b * (lnc**2 / 2 + 0) + 2 / c
    # R = -(1/root) d[(sqrt(ab) c)(a'/a + 2 c'/c)] + b (c'^2/(2 c^2) + a'c'/(a c)) + 2/c
    bend = bend + b * lna * lnc
    return sp.lambdify((r, m), bend * c * c, "mpmath")


def h12():
    import mpmath as mp
    mp.mp.dps = 30
    m, rs = mp.mpf("0.4"), [mp.mpf(x) for x in ("1.3", "2", "5", "20")]
    X = lambda r: 1 - m / r
    el = curve((15, 13), (7, 13), (6, 13))
    ma = curve((7, 13), (15, 13), (-2, 13)) if not mu("H12") else el
    e = [el(r, m) / X(r) ** (mp.mpf(6) / 13) for r in rs]           # electric: R rho^4 = - q^2 kappa^3 / 2
    g = [ma(r, m) / X(r) ** (-mp.mpf(2) / 13) for r in rs]          # magnetic: R rho^4 = + p^2 kappa / 2
    flat = lambda v: max(abs(x / v[0] - 1) for x in v) < 1e-15
    # the README's hole (four dimensions, estimate): the lines' weight over the hole's, W/M; r_-/r_+ = (13/12) W/M
    w = [LINES[j] ** 2 * HB * C / (8 * ALPHA * A[0]) / EN[0] for j in (0, 1)]
    dl = [x / 6 for x in w]
    ok = flat(e) and flat(g) and e[0] < 0 < g[0] and 1e-19 < dl[0] < 1e-18 and 1e-10 < dl[1] < 1e-8
    return ok, ("charged hole: hbar and G go as X^(2/13), magnetic as X^(-2/13), at four radii; so magnetism makes "
                "the Planck length longer near the face; at the README's hole by %.0e to %.0e of itself (lines %.0e, "
                "%.0e of E)" % (*dl, *w))


# ------------------------------------------------------------------------ H13 the own look, the far look, short range
def h13():
    t5 = [x / C for x in L5]
    gate = 1 / OVER
    far = [t / gate for t in t5]
    clock = [a / C for a in A]
    rise = [x / LP for x in L5]
    meet = (4 / (3 * PI)) ** (1 / 3)                                # where l_P(r)^2 = l_P^2 x (4/3 pi) l/r equals r^2
    if mu("H13"):
        meet = 1 / rise[0]
    ok = all(near(x, y, 1e-12) for x, y in zip(far, clock)) and near(meet, 0.752, 2e-3) and near(rise[0], 3.5e8, 0.02)
    ok &= near(rise[1], 8.7e9, 0.01)
    return ok, ("the bulk's least time %.1e, %.1e s, one l5 off the face, takes %.1e, %.1e s from afar: one clock of "
                "the hole; gravity found over shorter ways makes the Planck length grow %.1e, %.1e times, and "
                "it meets the way itself at %.2f l5" % (*t5, *far, *rise, meet))


# ------------------------------------------------------------------------------------ H14 a strong field on the steps
FERM = ((.000511, 1, 1), (.1057, 1, 1), (1.777, 1, 1), (.3, 3, F(2, 3)), (.3, 3, F(1, 3)), (.5, 3, F(1, 3)),
        (1.5, 3, F(2, 3)), (4.7, 3, F(1, 3)), (173, 3, F(2, 3)))


def inverse(scale):
    return 1 / ALPHA - 2 / (3 * PI) * sum(n * float(q) ** 2 * math.log(scale / m) for m, n, q in FERM if scale > m)


def h14():
    out = []
    for a in A:
        B = LINES[0] * 2 * PI * HB / QE / (4 * PI * a * a)
        scale = math.sqrt(QE * B * HB) * C / QE / 1e9                # GeV
        x = math.sqrt(1 / ALPHA / inverse(scale))
        y = 1 / x if not mu("H14") else 1.0
        out.append((B, scale, x, y, x * y))
    ok = near(inverse(91.19), 128.5, 0.01) and all(near(o[4], 1, 1e-12) and 1.02 < o[2] < 1.08 for o in out)
    return ok, "; ".join("%.1e tesla, %.0f GeV: electric step x %.3f, magnetic x %.3f, product %.3f" % o for o in out)


# ------------------------------------------------------------------------------------------------- H15 what is measured
def h15():
    rb, cs, mag = 137.035999206, 137.035999046, 137.035999166       # recalled: two atoms' recoil; the electron's magnet
    worst = 2 * max(abs(rb - cs), abs(rb - mag), abs(cs - mag)) / mag
    drift, sun = 1.0e-18, 14e-9 * 3.3e-10                            # READ: a year; for the Sun's pull over a year
    law = {"Sun to Earth": 2.4e-12, "neutron star's skin": 0.015}    # READ: hbar's change by that law
    if mu("H15"):
        worst = 0.1
    ok = worst < 3e-9 and drift < 1e-17 and sun < 1e-17 and law["neutron star's skin"] > law["Sun to Earth"]
    return ok, ("hbar over an atom's weight, from its recoil, against the electron's own: alike to %.0e; light's "
                "strength drifts under %.0e a year" % (worst, 2 * drift))


# -------------------------------------------------------------------------------------------- H16 a neighbour's stars
def h16():
    top = lambda hb, g, per: 1.4 * (hb / g) ** 1.5 * per**2         # heaviest dead star, in Suns; electrons per nucleon
    r = {"d": top(1, .5, 1), "a, hbar half": top(.5, 1, 2), "a, light a quarter": top(1, 1, 2 if not mu("H16") else 1)}
    ok = near(r["d"], 3.96, 0.01) and near(r["a, hbar half"], 1.98, 0.01) and near(r["a, light a quarter"], 5.6, 0.01)
    return ok, "heaviest dead star, in Suns (ours 1.4): " + ", ".join("%s %.1f" % kv for kv in r.items())


# ------------------------------------------------------------------------------------------------------- H17 the page
def h17():
    path = os.path.join(HERE, "HBAR-803.md")
    if not os.path.exists(path):
        return False, "page missing"
    text = unlit(open(path, encoding="utf-8").read()).rstrip("\n").split("\n")
    wide = [i + 1 for i, x in enumerate(text) if x[:1] != "|" and len(x) > (120 if not mu("H17") else 60)]
    at = [i for i, x in enumerate(text) if x.startswith("**For M, in plain words.")]
    ok = len(text) <= 126 and not wide and len(at) == 1 and len(text) - at[0] <= 10
    return ok, "%d lines, too wide: %s, last part %d lines" % (len(text), wide or "none", len(text) - (at or [0])[0])


CHECKS = [h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14, h15, h16, h17]


def main():
    global MUT
    t0, bad, args = time.time(), 0, sys.argv[1:]
    if "--mutants" not in args:
        for f in CHECKS:
            ok, text = f()
            bad += not ok
            print("%-4s%s  %s" % (f.__name__.upper(), "ok " if ok else "BAD", text))
        print("%d of %d checks pass, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    if "--selftest" not in args:
        t0, missed = time.time(), 0
        for f in CHECKS:
            MUT = f.__name__.upper()
            try:
                caught = not f()[0]
            except (ValueError, ZeroDivisionError, OverflowError, IndexError, TypeError):
                caught = True
            missed += not caught
            print("%-4s mutant %s" % (MUT, "caught" if caught else "MISSED"))
        MUT = None
        bad += missed
        print("%d of %d mutants caught, %.0f s" % (len(CHECKS) - missed, len(CHECKS), time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
