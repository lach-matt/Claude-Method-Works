#!/usr/bin/env python3
"""check_planck_803.py: second reader's sums on PLANCK-803 and HBAR-803 (item 803).  Own code, own road.

Units where nothing is said: ours = 1 for G, hbar, light's speed, masses, the metre; charges in our electron's steps.
  exact:    K1 (least hole of one step and one line), K3 (four ways to a whole line), K4's rule, K5 (one gravity beside
            us), K6 (what one clock keeps), K7's two coins, K8's one cone, K9, K10 (charge books), K12, K13
  computed: K2, K4 (a plane with real thickness, solved), K7's heats, K8's two faces
  estimate: K11 (nuclei by the record's drop, light put on every nucleon)
  READ:     hep-th/0603158, eq. 12 (heat goes as speed cubed in four dimensions); N = 2.5e28 bits, l (record)
  recalled: nature's constants; the flux step of a superconductor; a body's atoms; beryllium-8's 0.092 MeV
  imported: lemmas/three_tables.py (Drop's fit), places800/compare/compare_800.py (K14: where the hole sits)
Closed here, not used: how anything is read or sorted at position n; coupled sides; quiet states at a face.
Run: --selftest, --mutants (each check with one thing broken has to fail), or no argument (both).
"""
import math
import os
import sys
import time
from fractions import Fraction as F

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad, solve_ivp
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

sys.dont_write_bytecode = True                                  # the record is read only
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # docket68, where the pages are
C, HB, QE, G = 299792458.0, 1.054571817e-34, 1.602176634e-19, 6.67430e-11
ALPHA, ELL, NBITS = 7.2973525693e-3, (0.667e-9, 10.607e-6), 2.5e28
LP = math.sqrt(HB * G / C**3)
MUT = None


def mu(k):
    return MUT == k


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


# ------------------------------------------------------------------- K1 a meaning of its own for l_P^2 = 2 G e g/c^4
def k1():
    """coldest hole with charge e and pole g: r^2 = G (e^2 + g^2)/c^4.  Never under 2 G e g/c^4, since (e - g)^2 >= 0"""
    def least(prod):                                             # e g fixed by the rule, light's strength free
        e = np.exp(np.linspace(-6, 6, 200001)) * math.sqrt(prod)
        g = prod / e
        r = np.sqrt(e * e + (g * g if not mu("K1") else 0))
        i = int(np.argmin(r))
        return r[i], e[i] * e[i] / (2 * prod)                    # hbar c = 2 e g: light's strength there
    ours, at = least(0.5)
    a_n, _ = least(0.25)
    here = math.sqrt(ALPHA + 1 / (4 * ALPHA))
    e, g = QE * C * 10, HB * 1e7 * C * 100 / (2 * QE * C * 10)
    speed = (2 * G * 1e3 * e * g / (LP * 100) ** 2) ** 0.25 / 100
    ok = near(ours, 1, 1e-6) and near(at, 0.5, 1e-3) and near(a_n, math.sqrt(0.5), 1e-6) and near(here, 5.854, 1e-3)
    ok &= near(speed, C, 1e-6)
    return ok, ("least radius over all strengths of light %.6f l_P, at strength %.3f; with half the product %.4f; at "
                "our strength %.3f l_P; light's speed from G, e, g, l_P: %.6e m/s" % (ours, at, a_n, here, speed))


# ------------------------------------------------------------------------------------------- K2 the line is measured
def k2():
    """field times area of one step of a superconductor, in weber: a magnet's reading, no quantum put in"""
    step = 2.067833848e-15                                       # recalled; it is half a line of ours
    line = 2 * step if not mu("K2") else step
    lp = math.sqrt(G * QE * line / (2 * math.pi * C**3))
    rough = math.sqrt(1.2)                                       # a line known to 20 in 100, as in 1961 (recalled)
    ok = near(lp, LP, 1e-6) and rough < 1.1
    return ok, "Planck length from G, e and a flux in weber: %.6e m (%.6e); 20 in 100 off in the line is %.0f in 100 " \
        "off in it" % (lp, LP, 100 * (rough - 1))


# ----------------------------------------------------------------------------- K3 what makes our line whole for them
def seen(qe, qp, eps, mag, hb, grav=F(1)):
    """a plane whose light has stiffness eps and magnetic ease mag: light's speed^2 = 1/(eps mag); q in steps.  Turns
    round one line = q x flux/hbar, no speed in it.  Pushes over hbar x speed, squared where a root would come"""
    c2 = 1 / (eps * mag)
    f = lambda a, b: a * b / eps
    line2 = 1 / mag / mag * mag                                  # force of one line of ours, squared
    return dict(turn=(qe / hb, qp / hb), push2=tuple((f(*x) / hb) ** 2 / c2 for x in ((qe, qe), (qe, qp), (qp, qp))),
                felt2=f(qe, qe), line2=line2, pull2=(grav / hb) ** 2 / c2, c2=c2)


def k3():
    h = F(1, 2)
    way = {"691, our hbar": seen(h, F(1), F(1), F(1), F(1)),
           "hbar half": seen(h, F(1), F(1), F(1), h),
           "light a quarter": seen(F(1), F(2), F(4), F(1, 4), F(1)),
           "light's speed half": seen(F(1), F(2), F(4), F(1), F(1))}
    if mu("K3"):
        way["light a quarter"] = seen(F(1), F(2), F(2), h, F(1))
    push = {k: v["push2"] for k, v in way.items()}
    turn = {k: v["turn"] for k, v in way.items()}
    ok = turn["691, our hbar"] == (h, 1) and all(turn[k] == (1, 2) for k in turn if k != "691, our hbar")
    ok &= push["light a quarter"] == push["691, our hbar"] == (F(1, 16), F(1, 4), 1)
    ok &= push["hbar half"] == push["light's speed half"] == (F(1, 4), 1, 4)
    slow = way["light's speed half"]
    ok &= way["hbar half"]["pull2"] == slow["pull2"] == 4 and slow["c2"] == F(1, 4)
    ok &= slow["felt2"] == F(1, 4) and slow["line2"] == 1
    root = lambda t: "/".join("%g" % math.sqrt(x) for x in t)
    return ok, "turns round our line (electron, proton); pushes ee, ep, pp: " + "; ".join(
        "%s: %s, %s; %s" % (k, *turn[k], root(push[k])) for k in way)


# --------------------------------------------------------------------------- K4 the law of one number, plane solved
def plane(q, f2=1.0, thin=1e-3):
    """u' = q cos u, A' = -(k/3) q f2 sin u (729's law, 659's at q = 1); k f2/3 = thin.  Light spread as cos^2 u"""
    k3 = thin * f2
    s = solve_ivp(lambda y, v: [q * math.cos(v[0]), -k3 * q * math.sin(v[0]), math.exp(2 * v[1]), math.cos(v[0]) ** 2],
                  (0, 14 / (k3 * q)), [0, 0, 0, 0], rtol=1e-9, atol=1e-11, method="LSODA")
    return 1 / s.y[3, -1], 1 / s.y[2, -1]                        # light's strength, gravity


def k4():
    l0, g0 = plane(1.0)
    rows = {}
    for n, q in (("d", 0.5), ("a", 0.25), ("y, e", 0.31), ("b", 0.2)):
        li, g = plane(q)
        rows[n] = (li / l0, g / g0, math.sqrt(g / g0))
    li, g = plane(0.5, 2.0 if not mu("K4") else 1.0)             # d(n) with our light: the field's size as well
    two = (li / l0, g / g0)
    line = [v[1] / v[0] for v in rows.values()]                  # G x (one line's strength)^2, ours 1
    ok = all(near(v[0], v[1], 1e-5) for v in rows.values()) and max(abs(x - 1) for x in line) < 1e-5
    ok &= near(rows["a"][2], 0.5, 1e-4) and near(rows["y, e"][2], 0.557, 2e-3) and near(rows["b"][2], 0.447, 2e-3)
    ok &= near(two[0], 0.5, 1e-3) and near(two[1], 1, 5e-3)
    text = ", ".join("%s light %.3f, gravity %.3f, l_P %.3f" % (k, *v) for k, v in rows.items())
    return ok, "one number: %s; G x line^2 stays at one to %.0e, so l_P goes as 1/line; field's size changed too: " \
        "light %.2f, gravity %.2f" % (text, max(abs(x - 1) for x in line), *two)


# -------------------------------------------------------------------------------- K5 beside us: one gravity, whose?
def k5():
    """bound wave over both planes: G = G5 over the depth's weight e^(-2y/l), one half from each side's bend"""
    def grav(l1, l2):
        w = quad(lambda y: math.exp(-2 * y / l1), 0, 40 * l1)[0] + quad(lambda y: math.exp(-2 * y / l2), 0, 40 * l2)[0]
        return 1 / w
    alone = grav(1, 1)
    out = {}
    for n, q in (("d", 0.5), ("a", 0.25), ("y, e", 0.31), ("b", 0.2)):
        out[n] = grav(1, 1 / q if not mu("K5") else 1) / alone
    ok = near(alone, 1, 1e-9) and near(out["d"], 2 / 3, 1e-6) and near(out["a"], 0.4, 1e-6)
    # a hole much wider than l over both: area = 4 pi r^2 x that weight; over 4 G5 it is 4 pi r^2 over 4 G: one count
    return ok, "both planes read one strength, G5 x 2/(l1 + l2); against our plane alone: " + ", ".join(
        "%s %.3f" % kv for kv in out.items())


# ---------------------------------------------------------------------------- K6 two hbars on one clock: what is kept
def k6():
    """two swings that touch; each alone runs by its own hbar.  One clock for the whole: K = H1/h1 + H2/h2 + touch"""
    n, h2, g = 12, 0.5 if not mu("K6") else 1.0, 0.05
    a = np.diag(np.sqrt(np.arange(1, n)), 1)
    one = np.eye(n)
    a1, a2 = np.kron(a, one), np.kron(one, a)
    n1, n2 = a1.T @ a1, a2.T @ a2
    k = n1 + n2 + g * (a1.T @ a2 + a2.T @ a1)                    # both beats 1: H1 = n1, H2 = h2 n2
    psi = np.zeros(n * n)
    psi[3 * n] = 1                                               # three quanta here, none there
    w, v = np.linalg.eigh(k)
    at = lambda t: v @ (np.exp(-1j * w * t) * (v.T @ psi))
    end = at(math.pi / (2 * g))
    mean = lambda o, p: float(np.real(p.conj() @ o @ p))
    joule = [mean(n1 + h2 * n2, p) for p in (psi, end)]
    beat = [mean(k, p) for p in (psi, end)]
    coin = [mean(n1 + (h2 * n2) / h2, p) for p in (psi, end)]    # their joule counted at hbar/hbar2 of ours
    ok = near(joule[0], 3, 1e-9) and near(joule[1], 1.5, 1e-6) and near(*beat, 1e-9) and near(*coin, 1e-9)
    return ok, ("three quanta over: joules %.2f to %.2f; beat %.4f to %.4f; joules with theirs counted at two of ours "
                "%.2f to %.2f: nothing missing" % (*joule, *beat, *coin))


# ------------------------------------------------------------------------------ K7 one face, two heats: in which coin?
def k7():
    """face: quanta of beat w come as 1/(e^(2 pi w) - 1) for every light.  Bath i at heat T_i: 1/(e^(h_i w/T_i) - 1)"""
    h = (1.0, 0.5)
    face = 1 / (2 * math.pi)                                     # our light's heat
    t = (0.95 * face, 0.55 * face)                               # ours a little under it, theirs a little over half
    flow = [quad(lambda w: w**3 * (1 / math.expm1(w / face) - 1 / math.expm1(hi * w / ti)), 1e-9, 12)[0]
            for hi, ti in zip(h, t)]                             # quanta x beat into each bath; before weighting
    coin = {}
    for name, rate in (("joules", (h[0] * flow[0], h[1] * flow[1])), ("beats", (flow[0], flow[1]))):
        size = -rate[0] / rate[1]                                # the second bath's patch: the hole keeps its own
        heat = (h[0] * flow[0], size * h[1] * flow[1])
        coin[name] = heat[0] / t[0] + heat[1] / t[1]             # what the count of states gains
    if mu("K7"):
        coin["joules"] = coin["beats"]
    into = flow[1] < 0                                           # the engine drinks at n's door
    ok = coin["joules"] < 0 < coin["beats"] and into and flow[0] > 0
    return ok, ("joules common: the count falls (%.2e), heat runs from %.2f to %.2f of our face's heat; beats common: "
                "it grows (%.2e).  Both ways heat has to go IN at n's face: %s" % (
                    coin["joules"], t[1] / face, t[0] / face, coin["beats"], into))


# ------------------------------------------------------------------------------- K8 if light's speed differs instead
def k8():
    """space falls in at speed (a/r)^((D-3)/2); a light of speed s has its face where the fall is s, its heat is the
    fall's slope there.  Then: one metric, two planes through the face at unlike slants"""
    def face(s, dim):
        p = (dim - 3) / 2
        r = s ** (-1 / p)
        eps = 1e-6 * r
        return r, ((r - eps) ** -p - (r + eps) ** -p) / (2 * eps)
    r4, k4 = face(0.5, 4)
    r5, k5_ = face(0.5, 5)
    base = face(1, 5)[1], face(1, 4)[1]
    slant = []
    for m in (0.0, 0.8):                                         # plane r -> angle m x way along: rate at the face
        r = 1 + 1e-8
        f = 1 - 1 / r**2
        way = quad(lambda x: 2 * x / math.sqrt((1 - 1 / (1 + x * x) ** 2) if x else 1) * math.sqrt(
            1 + (1 - 1 / (1 + x * x) ** 2) * m * m), 0, 1e-4)[0]
        slant.append(math.sqrt(f) / way if not mu("K8") else math.sqrt(f) / way * (1 + m))
    ok = near(k4 / base[1], 0.125, 1e-4) and near(k5_ / base[0], 0.25, 1e-4) and near(r5, 2, 1e-9) and near(r4, 4, 1e-9)
    ok &= near(slant[0], slant[1], 1e-3) and near(slant[0], 1, 1e-3)
    return ok, ("a light at half speed of its own: face %.0f times as wide, heat %.3f of ours in five dimensions; "
                "%.0f, %.3f in four (print: speed cubed); a speed that belongs to the place: rate %.4f and %.4f on two "
                "slants, one heat" % (r5, k5_ / base[0], r4, k4 / base[1], *slant))


# --------------------------------------------------------------------------- K9 'one long wave' with twice the quanta
def k9():
    """two waves with a sure swing, 1 apart: how alike.  Twice the quanta, swing kept: root two as strong, so farther
    apart, and no law of quanta changes that.  Joules kept by n -> 2n: likeness kept, swing gone"""
    n = np.arange(60)
    lg = np.array([math.lgamma(i + 1) for i in n])
    wave = lambda a: np.exp(-a * a / 2 + n * math.log(a) - lg / 2)
    like = lambda x, y: float(x @ y) ** 2
    a, b = 1.5, 2.5
    before = like(wave(a), wave(b))
    r2 = math.sqrt(2) if not mu("K9") else 1.0
    kept = like(wave(a * r2), wave(b * r2))
    two = np.zeros(120)
    two[2 * n] = wave(a)
    oth = np.zeros(120)
    oth[2 * n] = wave(b)
    swing = float((two[:-1] * two[1:] * np.sqrt(np.arange(119) + 1)).sum())
    ok = near(before, math.exp(-1), 1e-6) and near(kept, math.exp(-2), 1e-5) and near(like(two, oth), before, 1e-9)
    ok &= abs(swing) < 1e-12
    return ok, "likeness %.3f; twice the quanta with the swing kept %.3f (not allowed); n to 2n %.3f, swing %.1g" % (
        before, kept, like(two, oth), swing)


# ------------------------------------------------------------------- K10 hydrogen: which charges leave it one electron
def k10():
    """charges that known laws of light allow for our kinds: a x (ours) + b x (nucleons - leptons) + c x (one family of
    leptons less another).  Check the three sums, then ask: hydrogen-1 has one electron; N = Z has twice Z"""
    def sums(a, b, c):
        pair = cube = grav = F(0)
        for fam in range(3):
            y = c * (1, -1, 0)[fam]
            l, q = -a / 2 - b + y, a / 6 + b / 3
            e, nu, u, d = -a - b + y, -b + y, 2 * a / 3 + b / 3, -a / 3 + b / 3
            pair += 3 * q + l
            grav += 6 * q + 2 * l - 3 * u - 3 * d - e - nu
            cube += 6 * q**3 + 2 * l**3 - 3 * u**3 - 3 * d**3 - e**3 - nu**3
        return pair, grav, cube
    grid = [F(k, 2) for k in range(-4, 5)]
    clean = all(sums(a, b, c) == (0, 0, 0) for a in grid for b in grid for c in grid)
    hits = []
    for a in grid:
        for b in grid:
            for c in grid:
                p, n, e = a + b, b, a + b - c
                if e == 0 or p <= 0:
                    continue
                hyd, twice = p / e == 1, (p + n) / e == 2 * (1 if not mu("K10") else 2)
                if hyd and twice:
                    hits.append((a, b, c))
    only = bool(hits) and all(a == 0 and c == 0 for a, b, c in hits)
    old = (F(1), F(0), F(1, 2))                                  # 691's: proton 1, neutron 0, electron half
    p, n, e = old[0] + old[1], old[1], old[0] + old[1] - old[2]
    even = {int((z * p + k * n) / e) % 2 for z in range(1, 40) for k in range(50)}
    ok = clean and only and even == {0}
    return ok, ("all three sums nought: %s; hydrogen one electron and carbon-12 twelve: %d of 729, all of them light "
                "that acts on each nucleon alike: %s; with 691's charges every nucleus asks an even number: %s" % (
                    clean, len(hits), only, even == {0}))


# --------------------------------------------------------------------------- K11 do such atoms last, and what is a body
def record():
    for d in [HERE]:
        if d and os.path.exists(os.path.join(d, "lemmas", "three_tables.py")):
            sys.path.insert(0, os.path.join(d, "lemmas"))
            import three_tables
            return three_tables
    raise OSError("record not found")


def k11():
    tt = record()
    d = tt.Drop(tt.table()[0])
    p = d.p

    def bind(z, a, q):
        n, pair = a - z, (z % 2 == 0) * 1.0 + ((a - z) % 2 == 0) - 1
        load = a * (a - 1) if not mu("K11") else 5 * a * (a - 1)
        return (p[0] * a - p[1] * a ** (2 / 3) - q * p[2] * load / a ** (1 / 3)
                - p[3] * (n - z) ** 2 / a / (1 + p[4] * a ** (-1 / 3)) + p[5] * pair / np.sqrt(a))

    def steady(a, q, heavier=2.2):                               # neutron less proton without light's share, MeV
        z = np.arange(1.0, a)
        m = lambda x: (a - x) * heavier - bind(x, a, q)
        return z[(m(z) - m(z + 1) <= 0.511) & (m(z) + 0.511 <= m(z - 1))]

    def lasts(a, z, q):
        he = tt.ALPHA + 0.76 * (1 - 6 * q)                       # six pushes in it, not one
        e = he + bind(z - 2, a - 4, q) - bind(z, a, q)
        if e <= 0:
            return True
        r, turn = 1.2 * ((a - 4) ** (1 / 3) + 4 ** (1 / 3)), 4 * (a - 4) * tt.E2 * q / e
        if turn <= r:
            return False
        m, x = 4 * (a - 4) / a * tt.AMU, r / turn
        g = math.sqrt(2 * m * e) / tt.HBARC * turn * (math.acos(math.sqrt(x)) - math.sqrt(x * (1 - x)))
        return math.log10(math.log(2) * 2 * r / (math.sqrt(2 * e / m) * 2.998e23)) + 2 * g / math.log(10) > 17.5
    lead, last = d.split(82, 126), {}
    for q in (0.135, 0.25, 0.5):
        good = [a for a in range(9, 241) if q * p[2] * (a - 1) / (2 * p[1]) <= lead
                and any(lasts(a, z, q) for z in steady(a, q))]
        last[q] = max(good) if good and len(good) == max(good) - 8 else 0
    ratio = [a / z for a in range(12, 241, 2) for z in steady(a, 0.135)]
    beryl = 0.25 * (1 - 0.092 / 1.3)                             # two heliums push 1.3 MeV here (estimate)
    atoms = {1: (62, 1), 6: (12, 12), 7: (1.1, 14), 8: (24, 16), 15: (0.22, 31), 20: (0.22, 40)}
    kilo = 70 * sum(n * z for z, (n, _) in atoms.items()) / sum(n * w for n, w in atoms.values())
    ok = last[0.135] == 240 and 100 < last[0.25] < 130 and 20 < last[0.5] < 35 and 0.22 < beryl < 0.24
    ok &= abs(np.mean(ratio) - 2) < 0.05 and max(abs(x - 2) for x in ratio) < 0.35 and near(kilo, 38.5, 0.02)
    return ok, ("light on every nucleon: electrons per proton %.2f on average (%.2f to %.2f); every count from 9 up "
                "lasts to 240, %d, %d at light 0.135, 0.25, 0.5; eight nucleons (their oxygen) hold under %.2f; a body "
                "%.0f kg, at %.0f K with light 0.23, %.1f K at 0.135" % (
                    np.mean(ratio), min(ratio), max(ratio), last[0.25], last[0.5], beryl, kilo, 310 * 0.23**2,
                    310 * 0.135**2))


# --------------------------------------------------------------------------------------- K12 bits, counted three ways
def k12():
    out = []
    for ell in ELL:
        l53 = LP**2 * ell
        a = (4 * NBITS * math.log(2) * l53 / (2 * math.pi**2)) ** (1 / 3)      # H1, small end
        out.append((a, l53 ** (1 / 3)))
    small = lambda g5, hb: 1 / (g5 * hb)
    d_n, hb_own, hb_one = small(1, 1), small(1, 0.5), small(2 if not mu("K12") else 1, 0.5)
    ok = near(out[0][0], 8.5e-18, 0.01) and near(out[1][0], 2.13e-16, 0.01) and (d_n, hb_own, hb_one) == (1, 2, 1)
    ok &= near(out[0][1], 5.6e-27, 0.01) and near(out[1][1], 1.405e-25, 0.01)
    return ok, ("H1 gives radius %.2e, %.2e m with l5 %.2e, %.2e m; count beside ours: gravity unlike %.0f, hbar half "
                "in a bulk of its own %.0f, hbar half in one bulk (its G5 reads 2) %.0f" % (
                    out[0][0], out[1][0], out[0][1], out[1][1], d_n, hb_own, hb_one))


# ----------------------------------------------------------------------------------------- K13 a neighbour's dead star
def k13():
    """heaviest dead star = 1.4 Suns x (hbar/G)^1.5 x (electrons for each nucleon's weight)^2, by their kilogram; then
    by its pull on us: G there over G here"""
    def star(hb, g, per):
        own = 1.4 * (hb / g) ** 1.5 * per**2
        return own, own * g
    half_own, half_near, light = star(0.5, 1, 2), star(0.5, 2 if not mu("K13") else 1, 2), star(1, 1, 2)
    d_near = 1.4 / 0.5                                           # our gravity, matter 0.707 as heavy: 1/m^2
    ok = near(half_own[0], 1.98, 0.01) and near(half_near[0], 0.70, 0.01) and near(half_near[1], 1.4, 1e-9)
    ok &= near(light[1], 5.6, 1e-9) and near(d_near, 2.8, 1e-9)
    return ok, ("a(n), hbar half: %.2f Suns in a bulk of its own; beside us %.2f of theirs, which pull as %.2f of "
                "ours; light a quarter %.1f; d(n) beside us (lighter matter) pulls as %.1f" % (
                    half_own[0], *half_near, light[1], d_near))


# -------------------------------------------------------------------------------- K14 where the hole sits at light 1/4
def k14():
    path = os.path.join(HERE, "places800", "compare")
    sys.path.insert(0, path)
    import compare_800 as cp
    best = {}
    for name, push, light, ps in (("push ours", 1, 0.25, (0.6, 0.64, 0.68)),
                                  ("push 1/4 too", 0.25, 0.25, (0.2, 0.3, 0.34)), ("alike", 1, 1, (0.6, 1.0))):
        if mu("K14") and name == "push ours":
            light = 1
        got = [cp.widest(x, push, light) for x in ps]
        best[name] = max((g[:2] for g in got if g), default=(9, 9))
    ok = near(best["push ours"][0], 1.24, 0.02) and near(best["push ours"][1], 0.79, 0.02)
    ok &= best["push 1/4 too"][0] < 0.5 and best["push 1/4 too"][1] > 0.95 and near(best["alike"][0], 2.0, 0.02)
    return ok, "widest gap in radii, hole's place in it from our side (comparer's code): " + "; ".join(
        "%s %.2f at %.2f" % (k, *v) for k, v in best.items())


# ----------------------------------------------------------------------------------------------------- K15 the page
def k15():
    path = os.path.join(HERE, "CHECK-PLANCK-803.md")
    if not os.path.exists(path):
        return False, "page missing"
    text = unlit(open(path, encoding="utf-8").read()).rstrip("\n").split("\n")
    wide = [i + 1 for i, x in enumerate(text) if len(x) > (120 if not mu("K15") else 60)]
    at = [i for i, x in enumerate(text) if x.startswith("**For M, in plain words.")]
    ok = len(text) <= 118 and not wide and len(at) == 1 and len(text) - at[0] <= 8
    return ok, "%d lines, too wide: %s, last part %d lines" % (len(text), wide or "none", len(text) - (at or [0])[0])


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15]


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
