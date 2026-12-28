#!/usr/bin/env python3
"""check_walks_828.py -- the second reader's own sums on the four walks of item 828 and the merged list (828 to 832).

Own code, own road: the tube round the hole in flat-looking (isotropic) coordinates, as a line that makes the least of
W = (1 - u) sqrt(rho^4 + Q^2), and the same line let go and followed in time.  Nothing is imported from the walks; the
register is imported and only read.  Units of k2 to k4: c = radius of a hole of weight E, light speed 1, a clock is c.
exact:     k1 (books, sizes from the hole's law), k8's shares of a hole, k9 (counts over the register), k10
computed:  k2, k3, k4 (thin plane, 676's lines, round motion only), k5, k6 (free lanes, both signs, rest mass far out)
estimate:  k7, k8's light
READ:      waists, lines and ring weights of the wide tube (CHECK-TURN-823, c9) and its distances 9.68, 8.83, 8.53 to
           test mine by; the pressed spot 0.7 (OPEN-HOLDER-784); 1.14 for the kinds of light (the same); bits 2.5e28;
           lines 1.6e9; 6.2e7 of a README-wide tube; a white face's 64 clocks, a hole's 4.5 min; 3 h (map); the
           lightest hole that centres, 4.4e-3; 1.7e-4 E (CHECK-CORE-792)
assumed:   k3: the ring is gone at a stroke, its own weight left out; k4: the ring keeps its place, the start is drawn
           by hand; k7: 5 J for a kilogram kills
Pairs: smallest; largest ell.  Closed here: how shares are found, sorted or read; coupled sides.
Run: --selftest, --mutants, or nothing for the first.  Under 40 s each.
"""
import math
import os
import sys
import time

sys.dont_write_bytecode = True
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np                                                                # noqa: E402
from scipy.integrate import quad, solve_ivp                                       # noqa: E402
from scipy.optimize import brentq                                                 # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
REC = os.environ.get("DOCKET68", os.path.dirname(HERE))
WIDE = ((1.531, 1.4, 150), (1.6, 1.25, 100), (1.72, 1.25, 60))                    # waist, lines b, ring
HBAR, LIGHT, G, QE = 1.054571817e-34, 299792458.0, 6.6743e-11, 1.602176634e-19
ELL, BITS, LN2, PI = (0.667e-9, 10.607e-6), 2.5e28, math.log(2), math.pi
MEC2 = 8.1871058e-14
OWN, COLLAR = (1.6e9, 6.2e7), (5.4e9, 2.1e8)                                      # lines: README-wide; the wide tube


def hole(bits, ell):
    """radius and energy of a five-dimensional hole whose edge holds `bits`"""
    r = (2 * bits * LN2 * HBAR * G * ell / (PI**2 * LIGHT**3)) ** (1 / 3)
    return r, 3 * PI * r * r * LIGHT**4 / (8 * G * ell)


C, E = zip(*(hole(BITS, l) for l in ELL))


def just_e(i, n):
    """seconds in which all bits run over on n lines with just E, rest mass left out"""
    return 3 * HBAR * (BITS * LN2) ** 2 / (PI * n[i]) / E[i]


WRITE = [just_e(i, OWN) * LIGHT / C[i] for i in (0, 1)]                            # in clocks


def near(a, b, t):
    return abs(a - b) <= t * abs(b)


# ------------------------------------------------------------------------------------------ the tube round the hole
def iso(r):
    return (r + math.sqrt(r * r - 1)) / 2


def field(x, z, Q):
    e2 = x * x + z * z
    u = 1 / (4 * e2)
    ux, uz, om = -2 * u * x / e2, -2 * u * z / e2, 1 + u
    rho = om * x
    w = np.sqrt(rho**4 + Q * Q)
    g = (1 - u) * 2 * rho**3 / w
    return rho, (1 - u) * w, -ux * w + g * (om + ux * x), -uz * w + g * uz * x, (1 - u) / om, -2 * ux / om**2, \
        -2 * uz / om**2, om, ux, uz


def bump(rho, ring):
    if not ring:
        return 0 * rho
    m, a, b = ring
    return m * rho**2 * np.sin(PI * np.clip((rho - a) / (b - a), 0, 1)) ** 2


def still(r0, Q, ring=None, far=80.0):
    def f(s, v):
        rho, W, Wx, Wz, N, Nx, Nz = field(v[0], v[1], Q)[:7]
        m, tx, tz = bump(rho, ring), math.cos(v[2]), math.sin(v[2])
        return [tx, tz, (tx * (Wz + m * Nz) - tz * (Wx + m * Nx)) / W]

    def end(s, v):
        return math.hypot(v[0], v[1]) - far
    end.terminal = True
    return solve_ivp(f, (0, 30 * far), [iso(r0), 0, PI / 2], rtol=1e-8, atol=1e-10, events=end, dense_output=True,
                     max_step=0.3 if ring else np.inf, method="DOP853")


def gap(r0, Q, ring=None):
    x, z, p = still(r0, Q, ring).y[:, -1]
    return float(2 * (z + x * math.tan(p)))


def shape(w, b, m):
    return b * w * w, (m, 1.5 * w, 4 * w)


def curve(r0, Q, ring, n=150, far=45.0):
    so = still(r0, Q, ring, far)
    s = 0.35 * np.sinh(np.linspace(0, math.asinh(so.t[-1] / 0.35), n + 1))
    return so.sol(s)[0], so.sol(s)[1], s


class Run:
    """the line let go from rest: each bead keeps its energy, its push is what W and the bend ask"""

    def __init__(self, x, z, Q, ring=None, rest=None):
        self.Q, self.ring, self.bal = Q, ring, (0, 0)
        self.set(x, z)
        if rest is not None:                              # what the beads' coarseness does to the still shape, taken off
            self.bal = Run(rest[0], rest[1], Q, ring).push(rest[0], rest[1], 0 * x, 0 * z)

    def set(self, x, z):
        self.x, self.z = x.copy(), z.copy()
        self.Hm = field((x[1:] + x[:-1]) / 2, (z[1:] + z[:-1]) / 2, self.Q)[1] * np.hypot(np.diff(x), np.diff(z))
        self.H = np.zeros(len(x))
        self.H[1:] += self.Hm / 2
        self.H[:-1] += self.Hm / 2

    def push(self, x, z, vx, vz):
        dx, dz, Hm, H = np.diff(x), np.diff(z), self.Hm, self.H
        mid = field((x[1:] + x[:-1]) / 2, (z[1:] + z[:-1]) / 2, self.Q)
        T = mid[1] ** 2 / Hm
        rho, _, _, _, N, Nx, Nz, om, ux, uz = field(x, z, self.Q)
        K, kx, kz = (om / N) ** 2, 2 * (ux / om - Nx / N), 2 * (uz / om - Nz / N)
        vv = np.clip(K * (vx * vx + vz * vz), 0, 0.999999)
        out = []
        for d, g, k in ((dx, mid[2], kx), (dz, mid[3], kz)):
            F, h = np.zeros(len(x)), Hm * g / mid[1] / 2
            F[:-1] += T * d - h * (1 - vv[:-1])
            F[1:] -= T * d + h * (1 - vv[1:])
            out.append(F + H * vv * k / 2)
        if self.ring:
            tx, tz = np.gradient(x), np.gradient(z)
            tx[0], tz[0] = 0, z[1] - z[0]
            L = np.hypot(tx, tz)
            nx, nz = -tz / L, tx / L
            L[0] /= 2
            f = -bump(rho, self.ring) * L * (Nx * nx + Nz * nz) * np.sqrt(1 - vv)
            out = [out[0] + f * nx, out[1] + f * nz]
        turn = kx * vx + kz * vz
        a = [out[0] / H / K - vx * turn - self.bal[0], out[1] / H / K - vz * turn - self.bal[1]]
        a[1][0] = a[0][-1] = a[1][-1] = 0
        return a

    def go(self, T, stop=1.02):
        """waists by the clock; ends early once the waist is within `stop` of the face"""
        x, z, vx, vz, t, seen = self.x, self.z, 0 * self.x, 0 * self.z, 0.0, []
        h = 0.3 * np.hypot(np.diff(x), np.diff(z)).min()
        while t < T:
            seen.append((t, x[0] + 1 / (4 * x[0])))
            if seen[-1][1] < stop:
                break
            k1 = self.push(x, z, vx, vz)
            a = (x + h / 2 * vx, z + h / 2 * vz, vx + h / 2 * k1[0], vz + h / 2 * k1[1])
            k2 = self.push(*a)
            b = (x + h / 2 * a[2], z + h / 2 * a[3], vx + h / 2 * k2[0], vz + h / 2 * k2[1])
            k3 = self.push(*b)
            c = (x + h * b[2], z + h * b[3], vx + h * k3[0], vz + h * k3[1])
            k4 = self.push(*c)
            x, z = x + h / 6 * (vx + 2 * a[2] + 2 * b[2] + c[2]), z + h / 6 * (vz + 2 * a[3] + 2 * b[3] + c[3])
            vx, vz = (v + h / 6 * (p + 2 * q + 2 * r + s) for v, p, q, r, s in zip((vx, vz), k1, k2, k3, k4))
            t += h
        return seen


# ------------------------------------------------------------------------------------------------------- the checks
def k1(mut=False):
    """E twice: the books of the shape of 823, at any moment"""
    there = [10 / w for w in WRITE]                                               # of the README near the hole at once
    part = [1 / w**2 for w, _, _ in WIDE]                                         # the hole's weight, tube README-wide
    whole = [1 + 1, 1 + min(part), 1 + max(part)] if not mut else [1, 1, 1]
    ok = near(E[0], 1.54e19, 0.01) and near(E[1], 6.13e17, 0.01) and max(there) < 1e-17
    ok = ok and whole[0] == 2 and 1.33 < whole[1] < whole[2] < 1.44
    return ok, "E = %.2e; %.2e J, c = %.1e; %.1e m.  Of the README %.0e; %.0e is near the hole at any time, so the " \
        "hole's E isn't the README's.  In all 2 E; with the tube README-wide %.2f to %.2f E; with the lightest hole " \
        "that centres 1.004; 1.0002 E" % (*E, *C, *there, *whole[1:])


def k2(mut=False):
    """the shape by my road, and what stands once the ring is gone"""
    ok, out = True, []
    for (w, b, m), rec in zip(WIDE, (9.68, 8.83, 8.53)):
        Q, ring = shape(w, b, m)
        d = gap(w, Q, ring)
        xs = (1.01, 1.03, 1.06, 1.1, 1.15, 1.2, 1.3, 1.4, 1.5, 1.6, 1.8, 2.0, 2.2)
        most = max(gap(x, Q, ring if mut else None) for x in xs)
        wide = brentq(lambda x: gap(x, Q) - d, 2.4, 4.5, xtol=1e-3)
        ok = ok and near(d, rec, 0.005) and most < d - 1.4 and wide > 1.7 * w
        out.append("%.2f c, %.2f at the most, the next still shape at %.1f c" % (d, most, wide))
    return ok, "planes' distance with the ring; what a waist of 1.01 to 2.2 c spans without it: " + "; ".join(out)


def k3(mut=False):
    """the ring let go, followed in time (round): is the tube drawn onto the hole, also the widest one?"""
    out, ok = [], True
    for w, b, m in WIDE:
        Q, ring = shape(w, b, m)
        x, z, _ = curve(w, Q, ring)
        seen = Run(x, z, Q, ring if mut else None, (x, z) if mut else None).go(12)
        t0 = next((t for t, v in seen if v < 0.98 * w), 99)
        ok = ok and seen[-1][1] < 1.02 and 6 < seen[-1][0] < 10
        out.append("%.2f c: moves after %.1f, at the face after %.1f clocks, its lines then at b = %.1f" % (
            w, t0, seen[-1][0], Q / seen[-1][1] ** 2))
    return ok, "; ".join(out)


def k4(mut=False):
    """a tube that starts in a rim round the hole: from where does it grow to the wide one?"""
    out, hills = [], []
    for w, b, m in WIDE:
        Q, ring = shape(w, b, m)
        d = gap(w, Q, ring)
        hills.append(brentq(lambda q: gap(q, Q, ring) - d, 1.05, 1.3, xtol=1e-4))
    w, b, m = WIDE[1]
    Q, ring = shape(w, b, m)
    x, z, s = curve(w, Q, ring)
    for r1 in (1.08, 1.28):
        y = x - (iso(w) - iso(r1)) * np.exp(-((s / 0.8) ** 2))
        seen = Run(y, z, Q, ring, (x, z)).go(14)
        out.append((r1, seen[-1][0], seen[-1][1]))
    ok = out[0][2] < 1.02 and out[1][2] > 1.45 and all(1.16 < h < 1.19 for h in hills)
    spot = [(0.7 if not mut else 0.95) * v[0] for v in WIDE]
    ok = ok and spot[0] < hills[0] and spot[1] < hills[1] and spot[2] > hills[2]
    return ok, "0.7 of the waist is %.2f, %.2f, %.2f c; the watershed lies at %.2f c, at %.2f, %.2f, %.2f of " \
        "the waist.  Started at %.2f c it is on the hole after %.0f clocks; at %.2f c (0.8 of the waist) it stands at " \
        "%.2f c after %.0f" % (*spot, hills[0], *(h / v[0] for h, v in zip(hills, WIDE)), out[0][0], out[0][1],
                               out[1][0], out[1][2], out[1][1])


def lines(bits, waist, b, kinds=1.14):
    """whole magnetic lines, from nature's constants: b = 1 is a field whose weight is half a plane's push"""
    out = []
    for l in ELL:
        r = hole(bits, l)[0]
        field1 = math.sqrt(4e-7 * PI * 3 * LIGHT**4 / (8 * PI * G * l * l))
        out.append(kinds * b * field1 * 4 * PI * (waist * r) ** 2 * QE / (2 * PI * HBAR))
    return out


def k5(mut=False):
    """the lines: how many, for the small README, and from how many bits on there is one at all"""
    wide = [lines(BITS, w, b, 1.14 if not mut else 0.57) for w, b, _ in WIDE]
    bare = lines(BITS, 1, 1, 1)
    small = lines(2742570311524972, 1, 1.25)
    least = [(1 / n) ** 1.5 for n in lines(1.0, 1, 1.25)]
    lw = [(1 / n) ** 1.5 for n in lines(1.0, 1.6, 1.25)]
    need = [math.sqrt(1 / n) for n in lines(7.12e9, 1, 1.25)]
    ok = near(bare[0], 1.4e9, 0.02) and near(bare[1], 5.4e7, 0.05) and near(small[0], 4.6, 0.05) and \
        near(small[1], 0.18, 0.05) and 5.0e9 < wide[1][0] < wide[2][0] < 6.0e9 and 1.9e8 < wide[1][1] < 2.4e8
    return ok, "README-wide at b = 1: %.2e; %.2e, as the record.  Wide tube %.1e to %.1e; %.1e to %.1e.  The small " \
        "example: %.1f; %.2f of a line.  One whole line needs %.0e; %.0e bits if the tube is README-wide, %.0e; %.0e " \
        "if 1.6 times that; at the statement's least, 7.12e9 bits, a tube %.0f; %.0f READMEs wide" % (
            *bare, wide[1][0], wide[2][0], wide[1][1], wide[2][1], *small, *least, *lw, *need)


def lane(T, m):
    """bits (in nats) and energy a second on one lane, both signs, at heat T, what is under the rest mass left out"""
    def f(e):
        return 1 / (math.exp(e / T) + 1)

    def s(e):
        p = f(e)
        return -(p * math.log(p) + (1 - p) * math.log1p(-p)) if 0 < p < 1 else 0.0
    return (quad(s, m, m + 60 * T, limit=200)[0] / (PI * HBAR),
            quad(lambda e: e * f(e), m, m + 60 * T, limit=200)[0] / (PI * HBAR))


def on_lines(i, t, n, m=MEC2):
    """energy that all bits need as charge on n lines in t seconds, in E"""
    need = BITS * LN2 / n / t
    q = brentq(lambda v: math.log(max(lane(math.exp(v), m)[0], 1e-300) / need), math.log(m / 270), math.log(1e2),
               xtol=1e-9)
    return lane(math.exp(q), m)[1] * n * t / E[i]


def k6(mut=False):
    """what the bits need as charge on the lines, for how long a write"""
    m = MEC2 if not mut else 1e-22
    a = [on_lines(i, 1.0, OWN[i], m) for i in (0, 1)]
    ms = [on_lines(i, 1e-3, OWN[i], m) for i in (0, 1)]
    w = {t: [on_lines(i, t, COLLAR[i], m) for i in (0, 1)] for t in (1.0, 3600.0)}
    free = [just_e(i, COLLAR) for i in (0, 1)]                                    # in a second: as many E's
    ok = near(a[0], 2e-5, 0.1) and near(a[1], 1.7e-3, 0.2) and near(ms[0], 1.3e-3, 0.1) and near(ms[1], 0.8, 0.1)
    ok = ok and near(free[0], 4e-7, 0.12) and near(free[1], 2.4e-4, 0.1)
    return ok, "in a second, rest mass paid far out: README-wide %.1e; %.1e E, wide tube %.1e; %.1e; in a milli" \
        "second %.1e; %.1f; in an hour %.0e; %.0e.  Without the rest mass, wide, a second: %.0e; " \
        "%.0e: too little by %.0f; %.0f " \
        "times.  With just E all bits take %.0e; %.0e s, %.0e; %.0e clocks on the wide tube, README-wide %.0e; %.0e" % (
            *a, *w[1.0], *ms, *w[3600.0], *free, w[1.0][0] / free[0], w[1.0][1] / free[1], *free,
            *(t * LIGHT / c for t, c in zip(free, C)), *WRITE)


def k7(mut=False):
    """what a copy bears; its matter"""
    rays, warm = 70 * 5.0, 70 * 3500.0                                             # J: hard rays that kill; one degree
    dose, heat = [rays / e for e in E], [warm / e for e in E]
    rho = 70 / (4 / 3 * PI * 6000.0**3)
    ok = near(dose[0], 2.2e-17, 0.1) and near(dose[1], 5.7e-16, 0.1) and near(rho, 7.7e-11, 0.02)
    ok = ok and (heat[0] / dose[0] > 500 if not mut else heat[0] < dose[0])
    return ok, "hard rays: %.0e; %.0e of E kill; as plain warmth one degree is %.0e; %.0e, %.0f " \
        "times that.  70 kg in a " \
        "ball of 6 km: %.1e kg a cubic metre" % (*dose, *heat, heat[0] / dose[0], rho)


def light_room(e, c, t):
    """share of the bits that light of energy e has room for: in a ball of c (t = 0), or going out of it in t clocks"""
    if t == 0:
        T = (30 * e * (HBAR * LIGHT) ** 3 / (PI**2 * 2 * 4 / 3 * PI * c**3)) ** 0.25
    else:
        T = (60 * HBAR**3 * LIGHT**2 * e / (t * c / LIGHT) / (PI**2 * 4 * PI * c * c)) ** 0.25
    return 4 * e / (3 * T) / (BITS * LN2)


def k8(mut=False):
    """832: E there from the opening and let go at one stroke (M's); and beside it part by part, and a growing pile"""
    grain = [(HBAR * G * l / LIGHT**3) ** (1 / 3) for l in ELL]                    # the bulk's least length, five deep
    room = [2 * PI**2 * c**3 * LIGHT**3 / (4 * HBAR * G * l) / (BITS * LN2) for c, l in zip(C, ELL)]
    ball = [light_room(e, c, 0) for e, c in zip(E, C)]
    out = [light_room(e, c, 64) for e, c in zip(E, C)]
    track = [math.sqrt(64 / w) for w in WRITE]                                    # the same on the lines, with E
    extra = [on_lines(i, 1.0, OWN[i]) for i in (0, 1)]                            # what sets the bits in a second
    glow = [0.5 * 1.0 / t for t in (270.0, 10800.0)]            # lost in it: weight as root of time left
    once = [1 / w for w in WRITE]                       # part by part: share there in one clock
    size = [math.sqrt(s) * c for s, c in zip(once, C)]
    own = [w ** (1 / 3) for w in WRITE]
    sums = [w * hole(BITS / w, l)[1] / e for w, l, e in zip(WRITE, ELL, E)]
    half = 0.5 ** (1.5 if not mut else 0.5) / 0.5                                 # growing: room over bits, half way
    ok = all(near(r, 1, 1e-9) for r in room) and max(ball) < 1e-6 and max(out + track) < 1e-5
    ok = ok and max(extra + glow) < 0.01 and all(s < g for s, g in zip(size, grain)) and near(half, 0.707, 0.01)
    ok = ok and all(near(a, b, 1e-9) for a, b in zip(own, sums)) and 3e19 < WRITE[0] < 6e19
    return ok, "a hole of E has room for %.3f of the bits from the start; setting them on it in a " \
        "second adds %.0e; %.0e " \
        "E, its glow takes %.0e; %.0e; in the shortest write they add a whole E.  Let go at a stroke, light of E as " \
        "narrow as c holds %.0e; %.0e of the bits, in 64 clocks %.0e; %.0e, on the lines %.0e; %.0e.  Part by part: " \
        "%.0e; %.0e of E there in a clock, its hole %.0e; %.0e m, the bulk's least length %.0e; %.0e; " \
        "each clock's part " \
        "a hole of its own: %.1e; %.1e E.  Growing from nought: half way room for %.2f of the bits there" % (
            room[0], *extra, *glow, *ball, *out, *track, *once, *size, *grain, *own, half)


def register():
    sys.path.insert(1, REC)
    import warptheorem as w
    return [n.split()[0] for _, n, _, _ in w.LEMMAS_NOW], {k: v.split() for k, v in w.RESTS_ON_NOW.items()}


def k9(mut=False):
    """the register: what leans on Source; twenty rows sorted blind (seed 828) against the walk's table"""
    keys, rests = register()
    pairs = [(a, b) for a, v in rests.items() for b in v]
    src = [p for p in pairs if "SOURCE" in p[0] or "SOURCE" in p[1]]
    used = {b for _, b in pairs}
    alone = [k for k in keys if k not in used and k not in rests]
    blind = {"ANEW": "H2 O3s O3 Z3bs E1u E2u CLOSEs CLOSE",
             "WORD": "O1bs Z1t E4rs",
             "HOLE": "O2 O3g",
             "TRUE": "Z3d B1 B5cs B6' B8 RECON",
             "SILENT": "I3s"}
    mine = {k: v for v, ks in blind.items() for k in ks.split()}
    path = os.path.join(REC, "WALK-F2-828.tsv")
    rows = [l.rstrip("\n").split("\t") for l in open(path, encoding="utf-8")]
    i, j = rows[0].index("row_or_step"), rows[0].index("on_the_tube_round_the_hole")
    his = {r[i].split()[0]: r[j] for r in rows[1:]}
    if mut:
        his = {k: "TRUE" for k in his}
    same = [k for k in mine if his[k] == mine[k]]
    most = brentq(lambda p: (1 - p) ** 20 + 20 * p * (1 - p) ** 19 - 0.025, 0.01, 0.9)
    ok = len(keys) == 99 and len(pairs) == 126 and not src and len(alone) == 35 and len(mine) == 20 and len(same) == 19
    return ok, "%d rows, %d leanings, %d with Source, %d rows alone; blind %d of %d alike, apart: " \
        "%s; so at the most %.0f " \
        "in 100 of the sorting may differ" % (len(keys), len(pairs), len(src), len(alone), len(same), len(mine),
                                              sorted(set(mine) - set(same)), 100 * most)


def k10(mut=False):
    """loops in time: a way along the tube is a way in the bulk, and takes no less than the bulk's straight one"""
    ok, out = True, []
    for w, b, m in WIDE:
        Q, ring = shape(w, b, m)
        so = still(w, Q, ring, 30.0)
        x, z = so.sol(np.linspace(0, so.t[-1], 4001))[:2]

        def when(px, pz):
            u = 1 / ((px[1:] + px[:-1]) ** 2 + (pz[1:] + pz[:-1]) ** 2)
            return float(np.sum(np.hypot(np.diff(px), np.diff(pz)) * (1 + u) ** 2 / (1 - u)))
        along, line = 2 * when(x, z), np.linspace(-z[-1], z[-1], 4001)
        across = when(0 * line + x[-1], line)
        ok = ok and (along > across if not mut else along < across)
        out.append("%.0f against %.0f" % (along, across))
    return ok, "clocks from 30 c out on ours to the same place on theirs, along the tube and " \
        "straight across the bulk: " \
        + "; ".join(out) + ".  Every step runs on in the bulk's one time, so no number of tubes closes a loop"


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10]


def main():
    want, bad = sys.argv[1:] or ["--selftest"], 0
    for wrong in [w for w in ("--selftest", "--mutants") if w in want]:
        for f in CHECKS:
            t = time.time()
            ok, say = f(wrong == "--mutants")
            if wrong == "--selftest":
                bad += not ok
                print("%s %-3s %4.1fs %s: %s" % (f.__name__, "ok" if ok else "BAD", time.time() - t, f.__doc__, say))
            else:
                bad += ok
                print("%s wrong version %s (%.1fs)" % (f.__name__, "NOT CAUGHT" if ok else "caught", time.time() - t))
    print("all good" if not bad else "%d BAD" % bad)
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
