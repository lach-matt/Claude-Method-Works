#!/usr/bin/env python3
"""glow_743.py -- item 743: what "the glow" is, part by part, with amounts for a body's two holes.

Own code. Nothing of the record is imported; its figures stand here as READ numbers to be compared with.
Shape: five dimensions, ds^2 = -f dt^2 + dx^2/f + R^2 dOmega_3^2, our plane cutting it through the middle. Empty hole:
f = 1 - 1/r^2. Units: r_h = c = hbar = 1, so a clock is 1, an energy is in hbar c/r_h, the pull k is 1 for an empty hole
and the heat is T = k/(2 pi).

  G1  (computed) How much of each wave gets past the hill round the hole: spin 0, 1/2, 1 on our plane (Numerov), and the
      bulk's gravity waves (three Kodama-Ishibashi walls, recalled). Against the record's 1.003, 0.999, 0.687, 0.61.
  G2  (computed) Kinds with rest mass, solved with their mass (scalar; Dirac, two first-order equations). The classical
      law for a heavy kind, sum (2l+1) Gamma = (w + p)^2 (exact in the classical limit), used for t, W, Z, H.
  G3  (computed; estimate for the strong force) Who is in the glow at 3.7 and 0.15 GeV.
  G4  (computed) Power, quanta a clock, mean energy, against the record's 6.4e-29 E a clock.
  G5  (computed) One bit, and how thermal it is.
  G6  (computed; estimate) The bulk: like sides, one more field there, gravity's waves on our plane.
  G7  (exact in two dimensions) The two halves of the vacuum's stress on five shapes: shape part D(x), state part s.
  G8  (exact in two dimensions) How the shine grows after a face forms from a falling shell.
  G9  (computed) The write: light must match the glow. Clocks and energy against E.
  G10 (computed; deduced for the far mouth) Wave by wave: shine, debt at our face, debt and shine at position n's face.
      Assumed: a passage that stands still, mixes no waves inside, has k = 1 and a like hill at both ends, and an empty
      sky at both. What our own hill turns back goes in as warm as it left our face.
  G11 (computed) With magnetic charges: one straight channel for each line and each charged kind.
  G12 (exact; run) The stretch at a face, with no light in it: e^(kt), t^2 or t^1.5.
  G13 (computed) When lengths below l5 come in.
  G14 (computed) How lumpy it is.

python3 glow_743.py [--selftest | --mutants]
"""
import math
import sys

import numpy as np
from scipy.special import hankel1

PI, LN2 = math.pi, math.log(2)
MUT = set()
T0 = 1 / (2 * PI)
HB, C, GN, EV = 1.054571817e-34, 299792458.0, 6.6743e-11, 1.602176634e-19
N_BITS, N_EX, ELLS, RH_L5 = 2.5e28, 2742570311524972, (6.671e-10, 1.0607e-5), 1.5e9
E_H = 1.5 * N_BITS * LN2 / (2 * PI)                                      # the hole's energy in hbar c/r_h (exact)
C0 = 4 / math.e ** 2


# ---------------------------------------------------------------------------------------------- the waves
def rgrid(xs):
    """r and r - 1 from the light coordinate x = r + ln((r-1)/(r+1))/2"""
    y = np.where(xs < 0, 2 * (xs - 1) + LN2, np.log(np.maximum(xs, .3)))
    for _ in range(60):
        e = np.exp(y)
        y = y - np.clip((1 + e + .5 * (y - np.log(2 + e)) - xs) / (e + .5 * (1 - e / (2 + e))), -1.5, 1.5)
    return 1 + np.exp(y), np.exp(y)


def far_in(a, b, p, nu, x1, x2):
    """the ingoing amplitude from two far values"""
    H = lambda x: np.sqrt(PI * p * x / 2) * hankel1(nu, p * x)
    h1, h2 = H(x1), H(x2)
    return (a * h2 - b * h1) / (np.conj(h1) * h2 - np.conj(h2) * h1)


def gam(V, w, nu, far=60., h=.03, x0=-10., m=0.):
    w = np.asarray(w, float)[:, None]
    n = int((far - x0) / h) + 1
    xs = x0 + h * np.arange(n + 1)
    r, e = rgrid(xs)
    f = e * (e + 2) / r ** 2
    c, w2, one = h * h / 12, w * w, np.ones(len(nu))
    a, b = np.exp(-1j * w * xs[0]) * one, np.exp(-1j * w * xs[1]) * one
    q0, q1 = w2 - V(r[0], f[0]), w2 - V(r[1], f[1])
    for i in range(2, n + 1):
        q2 = w2 - V(r[i], f[i])
        a, b, q0, q1 = b, (2 * (1 - 5 * c * q1) * b - (1 + c * q0) * a) / (1 + c * q2), q1, q2
    p = np.sqrt(w2 - m * m)
    return np.minimum(w / p / np.abs(far_in(a, b, p, np.asarray(nu)[None, :], xs[-2], xs[-1])) ** 2, 1.)


def seq(a, b):
    return np.arange(a, b + 1).astype(float)


def modes(kind, w, lm, m=0., **k):
    """(how many waves for each l, Gamma), and for the bulk how many are even across our plane"""
    if kind == "s":
        l = seq(0, lm)
        return 2 * l + 1, gam(lambda r, f: f * (l * (l + 1) / r ** 2 + 2 / r ** 4 + m * m), w, l + .5, m=m, **k)
    if kind == "v":
        l = seq(1, lm)
        return 2 * l + 1, gam(lambda r, f: f * l * (l + 1) / r ** 2, w, l + .5, **k)
    if kind == "f":
        j = seq(1, lm)
        return 2 * j, gam(lambda r, f: j * j * f / r ** 2 + j * math.sqrt(f) * (f / r ** 2 - 1 / r ** 4), w, j + .5, **k)
    l = seq(0 if kind == "B0" else 2, lm)
    K = l * (l + 2)
    if kind in ("B0", "Bt"):
        V = lambda r, f: f / r ** 2 * (K + .75 + 2.25 / r ** 2)
    elif kind == "Bv":
        V = lambda r, f: f / r ** 2 * (K + .75 - 6.75 / r ** 2)
    else:
        q = K - 3

        def V(r, f):
            x = 1 / r ** 2
            top = 1296 * x ** 3 + 12 * (52 * q - 12) * x * x - 36 * (12 - q) * q * x + 16 * q ** 3 + 60 * q * q
            return f * top / (16 * r * r * (q + 6 * x) ** 2)
    many, even = {"B0": ((l + 1) ** 2, (l + 1) * (l + 2) / 2), "Bs": ((l + 1) ** 2, (l + 1) * (l + 2) / 2),
                  "Bt": (2 * (l - 1) * (l + 3), (l - 1) * (l + 3)), "Bv": (2 * K, K)}[kind]
    return np.stack([many, even]), gam(V, w, l + 1, **k)


def dirac(w, m, jm=5, far=60., h=.04, x0=-9.):
    """Gamma for a spin-1/2 kind of rest mass m: G' = -K G + (w + m sqrt f) F, F' = K F - (w - m sqrt f) G"""
    kap = np.concatenate([seq(1, jm), -seq(1, jm)])[None, :]
    w = np.asarray(w, float)[:, None]
    n = int((far - x0) / h) + 1
    xs = x0 + h / 2 * np.arange(2 * n + 1)
    r, e = rgrid(xs)
    s = np.sqrt(e * (e + 2)) / r
    G = np.exp(-1j * w * x0) * np.ones(kap.shape)
    F = -1j * G

    def d(i, G, F):
        K = kap * s[i] / r[i]
        return -K * G + (w + m * s[i]) * F, K * F - (w - m * s[i]) * G
    for i in range(0, 2 * n, 2):
        last = G
        a = d(i, G, F)
        b = d(i + 1, G + h / 2 * a[0], F + h / 2 * a[1])
        c = d(i + 1, G + h / 2 * b[0], F + h / 2 * b[1])
        g = d(i + 2, G + h * c[0], F + h * c[1])
        G, F = G + h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + g[0]), F + h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + g[1])
    p = np.sqrt(w * w - m * m)
    A = far_in(last, G, p, np.abs(kap + .5), xs[-3], xs[-1])
    return np.abs(kap[0]), np.minimum((w + m) / p / np.abs(A) ** 2, 1.)  # half of 2|kap| for each sign: mean of the two


W = np.concatenate([np.linspace(.02, .5, 25), np.linspace(.55, 2.6, 42)])
CACHE = {}


def table(kind):
    if kind not in CACHE:
        CACHE[kind] = modes(kind, W, 8 if kind in "sfv" else 7)
    return CACHE[kind]


def flow(w, many, g, sign, T=T0):
    """power, quanta and entropy (nats) a clock, and the variance of the count, for one state of a kind"""
    if "statistics" in MUT:
        sign = -sign
    n = 1 / (np.exp(np.minimum(w / T, 600)) + sign)[:, None]
    x = np.maximum(g * n, 1e-300)
    if sign < 0:
        ent = (1 + x) * np.log1p(x) - x * np.log(x)
    else:
        ent = -x * np.log(x) - (1 - x) * np.log1p(-np.minimum(x, 1 - 1e-15))
    tot = lambda y: float(np.trapezoid((many * y).sum(1), w)) / (2 * PI)
    return np.array([tot(x * w[:, None]), tot(x), tot(ent), tot(x * (1 - sign * x))])


def one(kind, m=0.):
    """one state of a kind of rest mass m (in hbar c/r_h): flow() from the solved waves; the classical law when heavy"""
    key = (kind, round(m, 5), "statistics" in MUT, "no mass" in MUT)
    if key in CACHE:
        return CACHE[key]
    s = 1 if kind == "f" else -1
    if "no mass" in MUT or m < .006:
        out = flow(W, *table(kind), s)
    elif m > 1.2:
        w = m + np.linspace(1e-6, 3., 3000)
        out = flow(w, (w + np.sqrt(w * w - m * m))[:, None] ** 2, np.ones((len(w), 1)), s)
    else:
        w = m + np.concatenate([np.geomspace(.004, .3, 22), np.linspace(.35, 2.2, 28)])
        out = flow(w, *(dirac(w, m) if kind == "f" else modes("s", w, 6, m=m)), s)
    CACHE[key] = out
    return out


def bulk(even=False):
    return sum(flow(W, table(k)[0][1 if even else 0], table(k)[1], -1) for k in ("Bt", "Bv", "Bs"))


# ---------------------------------------------------------------------------------------------- the two holes
def hole(ell):
    rh = (2 * N_BITS * LN2 / PI ** 2 * HB * GN / C ** 3 * ell) ** (1 / 3)
    u = HB * C / rh / EV / 1e9                                           # GeV in one hbar c/r_h
    return dict(rh=rh, clock=rh / C, unit=u, T=u * T0, E=E_H * HB * C / rh, ell=ell)


BASE = [("light", "v", 2, 0.), ("neutrinos", "f", 6, 0.), ("electrons", "f", 4, .000511), ("muons", "f", 4, .10566),
        ("taus", "f", 4, 1.777)]
FREE = [("gluons", "v", 16, 0.), ("u, d, s", "f", 24, 0.), ("u, d, s", "f", 12, .0935), ("c, b", "f", 12, 1.273),
        ("c, b", "f", 12, 4.183)]
BOUND = [("pions, kaons", "s", 2, .13957), ("pions, kaons", "s", 1, .13498), ("pions, kaons", "s", 4, .4956),
         ("pions, kaons", "s", 1, .5479)]
HEAVY = [("W, Z, H, t", "v", 4, 80.37), ("W, Z, H, t", "s", 2, 80.37), ("W, Z, H, t", "v", 2, 91.19),
         ("W, Z, H, t", "s", 1, 91.19), ("W, Z, H, t", "s", 1, 125.2), ("W, Z, H, t", "f", 12, 172.6)]


def makeup(ell, strong="free"):
    h, d = hole(ell), {}
    for name, kind, dof, m in BASE + (FREE if strong == "free" else BOUND) + HEAVY:
        if m / h["T"] < 500:
            d[name] = d.get(name, 0) + dof * one(kind, m / h["unit"])
    d["bulk gravity"] = bulk()
    return h, d, sum(d.values())


CASES = (("3.7 GeV", ELLS[0], "free"), ("0.15 GeV, quarks free", ELLS[1], "free"), ("0.15 GeV, bound", ELLS[1], "bound"))


# ---------------------------------------------------------------------------------------------- the vacuum in two halves
def stress_D(f, x, h=1e-3):
    """the shape's part, (2 f f'' - f'^2)/(192 pi)"""
    f0, a, b, c, d = f(x), f(x - h), f(x + h), f(x - 2 * h), f(x + 2 * h)
    f1, f2 = (8 * (b - a) - (d - c)) / (12 * h), (16 * (a + b) - (c + d) - 30 * f0) / (12 * h * h)
    return ((1 if "stress" in MUT else 2) * f0 * f2 - f1 * f1) / (192 * PI), f1 / 2


SHAPES = {                                                               # f(R), w, pull expected
    "today's bounce": (lambda R2: 1 - 1 / R2, .3),
    "the one face": (lambda R2: 1 - 1 / R2, 1.),
    "cold bounce": (lambda R2: (R2 - 1) ** 3 / (R2 * (1 + (R2 - 1) ** 2)), .6),
    "cold room": (lambda R2: (R2 - 1) ** 2 / (1 + (R2 - 1) + (R2 - 1) ** 2), .6)}


def shapes():
    out = {}
    for name, (g, w) in SHAPES.items():
        f, xf = (lambda x, g=g, w=w: g(x * x + w * w)), math.sqrt(1 - w * w)
        D, k = stress_D(f, xf)
        far = stress_D(f, 60., .05)[0]
        trapped = min(f(x) for x in np.linspace(-xf, xf, 2001)) < -1e-9
        out[name] = dict(k=k, debt=D, far=far, trapped=trapped)
    return out


def growth():
    """a round shell of light falls; light that leaves as it passes r feels p' = f(r): shine x 48 pi, by p's bend"""
    f = lambda r: 1 - 1 / r ** 2
    g = lambda r: (2 / r ** 3) ** 2 - (-1 if "bend" in MUT else 1) * 2 * f(r) * (-6 / r ** 4)
    share = lambda r: g(r) / 4
    X = lambda r: r + .5 * math.log((r - 1) / (r + 1))
    rs = {}
    for q in (.5, .9, .99, .999):
        lo, hi = 1 + 1e-9, 50.
        for _ in range(200):
            mid = math.sqrt((lo - 1) * (hi - 1)) + 1
            lo, hi = (mid, hi) if share(mid) > q else (lo, mid)
        rs[q] = lo
    t = {q: 2 * (X(2.) - X(r)) for q, r in rs.items()}                   # clocks after the shell passes 2 r_h, as seen
    r = 1 + np.geomspace(1e-9, 1., 4000)
    lack = float(np.trapezoid(2 * (1 - (3 / r ** 4 - 2 / r ** 6)) / (1 - 1 / r ** 2), r))
    ident = max(abs(share(x) - (3 / x ** 4 - 2 / x ** 6)) for x in (1.01, 1.3, 2., 5.))
    return dict(t=t, lack=lack, ident=ident, at=share(1 + 1e-12))


def stretch(name, t):
    """light of age t still waits at a face: 1/f where it meets what comes in, against age 0 (it starts at y = .01, with
    y = R^2 - 1 and dy/dt = -x f). No light, no hbar: only the shape"""
    g, w = SHAPES[name]
    F = lambda y: 1 - 1 / (1 + y) if w in (.3, 1.) else (y ** 3 / (1 + y) / (1 + y * y) if "bounce" in name
                                                      else y * y / (1 + y + y * y))
    d = lambda y: -math.sqrt(max(1 + y - w * w, 0)) * F(y) * (0 if "no pull" in MUT and w == .3 else 1)
    y, u, h = .01, 0., .01
    while u < t - 1e-9:
        h = min(max(.01, u / 300 if w != .3 else .01), t - u)
        a = d(y)
        b = d(y + h / 2 * a)
        c = d(y + h / 2 * b)
        y, u = y + h / 6 * (a + 2 * b + 2 * c + d(y + h * c)), u + h
    return 1 / F(y)


# ---------------------------------------------------------------------------------------------- the write, the far face
def light_in():
    """light's waves up to w = 7, for a bath hotter than the hole"""
    if "vin" not in CACHE:
        w = np.linspace(2.65, 7., 60)
        many, g = modes("v", w, 17, far=25., h=.02)
        g0 = np.pad(table("v")[1], ((0, 0), (0, g.shape[1] - table("v")[1].shape[1])))
        CACHE["vin"] = np.concatenate([W, w]), many, np.vstack([g0, g])
    return CACHE["vin"]


def write(P):
    """light at the heat that brings in the power P: heat over T, clocks for N bits, energy over E"""
    w, many, g = light_in()
    lo, hi = T0, 6 * T0
    for _ in range(45):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if 2 * flow(w, many, g, -1, mid)[0] < P else (lo, mid)
    a = 2 * flow(w, many, g, -1, lo)
    clocks = N_BITS * LN2 / a[2]
    back = flow(w, many, g * (1 - g), -1, lo)[0] * 2 / a[0] if "statistics" not in MUT else 0
    return lo / T0, clocks, P * clocks / E_H, back


def faces(d):
    """wave by wave, a still passage with no mixing inside: over our shine, the debt at our face, the far mouth's own
    shine, and the debt at the far face. In: our sky is empty; what our hill turns back goes in as warm as it left"""
    tot = np.zeros(4)
    for name, kind, dof, m in d:
        many, g = table(kind)
        s = 1 if kind == "f" else -1
        for i, y in enumerate((g, g if "hill" not in MUT else np.ones_like(g), g * (1 - g), 1 - (1 - g) ** 2)):
            tot[i] += dof * flow(W, many, y, s)[0]
    return tot / tot[0]


def channels(unit, q, strong):
    """power of one straight channel for each charged kind on each line, particles and antiparticles, no hill"""
    got = {}
    kinds = [("electrons", 1, .000511), ("muons", 1, .10566), ("taus", 1, 1.777)]
    kinds += [("quarks", 3, .0047), ("quarks", 1, .0935), ("quarks", 2, 1.273)] if strong == "free" else []
    for name, tracks, m in kinds:
        mu = m / unit
        w = mu + np.linspace(1e-9, 5, 40001)
        got[name] = got.get(name, 0) + q * tracks * 2 * np.trapezoid(w / (np.exp(w / T0) + 1), w) / (2 * PI)
    return got


# ---------------------------------------------------------------------------------------------- the checks
def checks(only=None):
    out, info = [], {}

    def add(tag, ok, text):
        out.append((tag, bool(ok), text))
    black = 2 * PI ** 3 / 15 * T0 ** 4
    want = lambda t: only is None or t in only
    if want("G1"):
        a = [one("s")[0] / black, one("f")[0] / black / .875, one("v")[0] / black, bulk()[0] / black]
        b0 = flow(W, table("B0")[0][0], table("B0")[1], -1)[0] / black
        add("G1", max(abs(x - y) for x, y in zip(a, (1.003, .999, .687, .61))) < .04 and abs(a[2] - .687) < .003
            and abs(a[1] - .999) < .003, "past the hill, against a black disc of radius 2: spin 0 %.3f, spin 1/2 %.3f, "
            "light %.3f; the bulk's gravity waves as %.2f of one spin-0 kind; one plain bulk field %.2f" % (*a, b0))
    if want("G2"):
        m = .18
        solved, cut = one("f", m)[0], None
        w = np.concatenate([np.linspace(m, .5, 200), W[W > .5]])
        many, g = table("f")
        cut = flow(w, many, np.stack([np.interp(w, W, g[:, j]) for j in range(g.shape[1])], 1), 1)[0]
        w1 = np.array([.9, 1.4])
        many, g = modes("s", w1, 9, m=.6)
        cl = (many * g).sum(1) / (w1 + np.sqrt(w1 ** 2 - .36)) ** 2
        add("G2", .89 < solved / one("f")[0] < .93 and 1.05 < cut / solved < 1.12 and max(abs(cl - 1)) < .05,
            "bottom quarks at 3.7 GeV: %.2f of a massless kind, solved; the record's cut at the mass gives %.2f; the "
            "classical (w + p)^2 to %.0f%%" % (solved / one("f")[0], cut / one("f")[0], 100 * max(abs(cl - 1))))
    if want("G3"):
        for name, ell, st in CASES:
            info[name] = makeup(ell, st)
        t = "; ".join("%s: %s" % (n, ", ".join("%s %.3g" % (k, 100 * v[0] / tot[0]) for k, v in d.items()))
                      for n, (h, d, tot) in info.items())
        a, b, c = (info[n] for n, *_ in CASES)
        q = lambda s: sum(v[0] for k, v in s[1].items() if k in ("gluons", "u, d, s", "c, b")) / s[2][0]
        add("G3", .7 < q(a) < .8 and .02 > a[1]["light"][0] / a[2][0] > .01 and a[1]["W, Z, H, t"][0] / a[2][0] < 1e-5
            and c[1]["light"][0] / c[2][0] < .12 and abs(a[0]["T"] - 3.7) < .05 and abs(b[0]["T"] - .147) < .002,
            "percent of the energy. " + t + ". Quarks and gluons %.3f, %.3f" % (q(a), q(b)))
    if want("G4"):
        ex = {"light": 2 * one("v"), "leptons": 18 * one("f"), "gluons": 16 * one("v"), "quarks": 72 * one("f"),
              "W, Z, H": 6 * one("v") + 4 * one("s"), "bulk": bulk()}
        ep, en = sum(v[0] for v in ex.values()), sum(v[1] for v in ex.values())
        t = []
        for name, ell, st in CASES:
            h, d, tot = makeup(ell, st)
            watt = tot[0] * HB * C ** 2 / h["rh"] ** 2
            t.append((tot[0] / E_H, tot[1], tot[0] / tot[1] / T0, tot[0] / tot[1] * h["unit"], watt, E_H / 2 / tot[0]
                      * h["clock"], h["rh"], h["E"], d["light"][1]))
        full = (24 * one("v")[0] + 90 * one("f")[0] + 4 * one("s")[0] + bulk()[0]) / E_H
        info["G4"] = t
        add("G4", abs(full / 6.4e-29 - 1) < .02 and .7 < t[0][0] / full < .95 and t[2][0] < .5 * full
            and 200 < t[0][5] < 400,
            "all 107 kinds %.3g E a clock (record 6.4e-29). By heat: " % full + "; ".join(
                "%.3g E a clock, %.3g quanta (%.3g of light), %.2f heats or %.3g GeV each, %.2g W, E/2P = %.3g s" % (
                    x[0], x[1], x[8], x[2], x[3], x[4], x[5]) for x in t)
            + ". Example README, every kind: %.3g E a clock, %.2f quanta; %s percent" % (
                ep / E_H * N_BITS / N_EX, en, ", ".join("%s %.3g" % (k, 100 * v[0] / ep) for k, v in ex.items())))
    if want("G5"):
        r, t = [], []
        for name, ell, st in CASES:
            h, d, tot = makeup(ell, st)
            t.append((h["T"] * LN2, tot[2] / tot[1] / LN2, tot[0] / tot[1] / T0 / LN2, tot[2] * T0 / tot[0]))
        for k in "sfv":
            a = one(k)
            r.append(a[2] * T0 / a[0])
        add("G5", all(1.5 < x < 1.85 for x in r) and all(abs(x[1] / x[2] / x[3] - 1) < 1e-9 for x in t),
            "one bit = heat x ln 2 = %.3g and %.3g GeV; a quantum holds %.2f, %.2f, %.2f bits and takes %.2f, "
            "%.2f, %.2f from the hole; bits out over bits lost: %.2f, %.2f, %.2f (free gas 4/3; "
            "spin 0, 1/2, 1: %.2f, %.2f, %.2f)" % (
                t[0][0], t[1][0], *(x[1] for x in t), *(x[2] for x in t), *(x[3] for x in t), *r))
    if want("G6"):
        al, ev = bulk()[0], bulk("mirror" not in MUT)[0]
        b0 = flow(W, table("B0")[0][1], table("B0")[1], -1)[0]
        P = [makeup(e, s)[2][0] for _, e, s in CASES]
        z = [hole(e)["rh"] / e for e in ELLS]
        add("G6", .45 < ev / al < .6 and .002 < al / P[0] < .01 and z[0] < 2e-8,
            "bulk gravity %.2f, %.2f, %.2f%% of the glow; with mirrored sides %.2f of that; one more plain field in the "
            "bulk, mirrored, %.2f, %.2f, %.2f%%; gravity's waves on our plane at most about r_h/l = %.1e, %.1e"
            % (*(100 * al / p for p in P), ev / al, *(100 * b0 / (p + b0) for p in P), *z))
    if want("G7"):
        s = shapes()
        u = 1 / (48 * PI)
        ok = all(abs(v["debt"] + v["k"] ** 2 * u) < 1e-7 and abs(v["far"]) < 1e-7 for v in s.values())
        ok &= abs(s["today's bounce"]["k"] - math.sqrt(1 - .09)) < 1e-6 and all(
            abs(s[n]["k"]) < 1e-6 for n in s if n != "today's bounce")
        x = math.sqrt(.5)                                                    # one face, R^2 = 1.5: -f^2/(16 pi R^4)
        ok &= abs(stress_D(lambda x: 1 - 1 / (x * x + 1), x)[0] * 16 * PI * 2.25 * 9 + 1) < 1e-6
        ok &= s["cold bounce"]["trapped"] and not s["cold room"]["trapped"] and s["today's bounce"]["trapped"]
        add("G7", ok, "debt at the face is -k^2/(48 pi) on each, nought far off; " + "; ".join(
            "%s: k %.3f, debt %.2g, trapped inside %s" % (n, abs(v["k"]), abs(v["debt"]), v["trapped"])
            for n, v in s.items()))
    if want("G8"):
        g = growth()
        add("G8", g["ident"] < 1e-12 and abs(g["at"] - 1) < 1e-9 and 2 < g["t"][.99] < 6,
            "shine over its full strength = 3/r^4 - 2/r^6; 50, 90, 99, 99.9%% of it %.1f, %.1f, %.1f, %.1f clocks "
            "after the shell is seen at 2 mouths; what is missing in all is %.1f clocks' worth" % (
                *g["t"].values(), g["lack"]))
    if want("G9"):
        t = [write(makeup(e, s)[2][0]) for _, e, s in CASES]
        sec = [x[1] * hole(e)["clock"] for x, (_, e, _) in zip(t, CASES)]
        add("G9", all(1.5 < x[0] < 3 and .6 < x[2] < 1.6 for x in t) and 9 < sec[0] / 60 < 16,
            "light at %.2f, %.2f, %.2f heats; %.2g, %.2g, %.2g clocks (%.1f min, %.1f h, %.1f h); the glow takes %.2f, "
            "%.2f, %.2f E over the write; an equal hill at position n turns back %.2f, %.2f, %.2f of it" % (
                *(x[0] for x in t), *(x[1] for x in t), sec[0] / 60, sec[1] / 3600,
                                            sec[2] / 3600, *(x[2] for x in t), *(x[3] for x in t)))
    if want("G10"):
        a = faces(BASE[:4] + FREE)
        l = faces(BASE[:1])
        P = [makeup(e, s)[2][0] for _, e, s in CASES]
        t2 = [math.log(C0 * E_H / (p * (a[3]))) for p in P]
        ok = abs(a[1] - 1) < 1e-12 and abs(a[3] - 1 - a[2]) < 1e-9 and 0 < a[2] < .5
        add("G10", ok and all(63 < x < 67 for x in t2),
            "over our shine: debt at our face %.3f; the far mouth's own shine %.2f (light alone %.2f); debt at the far "
            "face %.2f; colours off twofold there after %.1f, %.1f, %.1f clocks" % (a[1], a[2], l[2], a[3], *t2))
    if want("G11"):
        h = hole(ELLS[1])
        r = {}
        for st in ("bound", "free"):
            c = channels(h["unit"], 15100, st)
            r[st] = c, sum(c.values()), makeup(ELLS[1], st)[2][0]
        c, tot, pl = r["bound"]
        ideal = PI * T0 ** 2 / 12
        ok = abs(c["electrons"] / 15100 / ideal - 1) < 1e-3 and abs(ideal * 48 * PI - 1) < 1e-12
        add("G11", ok and tot > 300 * pl,
            "one line, one kind: 1/(48 pi) a clock, a quantum every %.0f clocks. 15,100 lines: %.3g E a clock with "
            "bound quarks (electrons %.0f%%, muons %.0f%%), %.3g with free (electrons %.0f%%, quarks %.0f%%); %.0f "
            "and %.0f times the plain glow" % (1 / (2 * LN2 * T0 / (2 * PI)),
                tot / E_H, 100 * c["electrons"] / tot, 100 * c["muons"] / tot, r["free"][1] / E_H,
                100 * r["free"][0]["electrons"] / r["free"][1], 100 * r["free"][0]["quarks"] / r["free"][1], tot / pl,
                r["free"][1] / r["free"][2]))
    if want("G12"):
        k = math.sqrt(1 - .09)
        a = math.log(stretch("today's bounce", 9.) / stretch("today's bounce", 6.)) / 3
        c = [math.log(stretch(n, 4e7) / stretch(n, 1e7)) / math.log(4)
             for n in ("the one face", "cold room", "cold bounce")]
        add("G12", abs(a / k - 1) < .01 and max(abs(x - y) for x, y in zip(c, (2, 2, 1.5))) < .03,
            "no light in it: what light of age t meets at the face is made larger as e^(%.3f t) where the pull is %.3f; "
            "as t to the power %.2f at the one face, %.2f at a cold room, %.2f at a cold bounce" % (a, k, *c))
    if want("G13"):
        t = math.log(RH_L5)
        add("G13", abs(t - 21.1) < .1 and abs(2 * t - 42.3) < .2, "a wave of the glow, traced back, is under l5 after "
            "%.1f clocks; light at a white face is within l5 of it after %.1f" % (t, 2 * t))
    if want("G14"):
        t = []
        for name, ell, st in CASES:
            h, d, tot = makeup(ell, st)
            t.append((1 / tot[1], tot[3] / tot[1], 2 * PI / (tot[0] / tot[1]), 1 / d["light"][1]))
        occ = max(float((table(k)[1] / (np.exp(W / T0) + s)[:, None]).max())
                  for k, s in (("s", -1), ("f", 1), ("v", -1)))
        n = [2e28 * makeup(CASES[0][1])[2][1]]
        add("G14", all(1 < x[0] < 20 for x in t) and occ < .3 and all(.9 < x[1] < 1.05 for x in t),
            "a quantum every %.1f, %.1f, %.1f clocks; its wave is %.0f, %.0f, %.0f clocks long; a quantum of light "
            "every %.0f, %.0f, %.0f; spread of the count over a chance count %.3f, %.3f, %.3f; at most %.2f quanta in "
            "any one wave; over a write even to %.0e" % (*(x[0] for x in t), *(x[2] for x in t), *(x[3] for x in t),
                                                *(x[1] for x in t), occ, 1.2 / math.sqrt(n[0])))
    return out


MUTANTS = (("statistics", "G1", "light kinds counted as matter kinds and the other way round"),
           ("no mass", "G2", "rest mass left out of the waves"), ("no mass", "G3", "the same, in the make-up"),
           ("stress", "G7", "the bend's half of the vacuum stress halved"),
           ("bend", "G8", "the sign of the bend's part in the growth turned"),
           ("no pull", "G12", "the shape's slope at the bounce's face left out"),
           ("mirror", "G6", "both sides counted as if not alike"),
           ("hill", "G10", "the debt at our face counted without the hill"))


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "--mutants":
        bad = 0
        for m, tag, what in MUTANTS:
            MUT.clear()
            MUT.add(m)
            r = checks({tag})
            hit = not all(ok for _, ok, _ in r)
            bad += not hit
            print("%-11s %-4s %s: %s" % (m, tag, "caught" if hit else "MISSED", what))
        MUT.clear()
        print("%d mutants, %d missed" % (len(MUTANTS), bad))
        return bool(bad)
    r = checks()
    for tag, ok, text in r:
        print("%-4s %s  %s" % (tag, "ok " if ok else "BAD", "" if mode == "--selftest" and ok else text))
    print("%d checks, %d bad" % (len(r), sum(not ok for _, ok, _ in r)))
    return not all(ok for _, ok, _ in r)


if __name__ == "__main__":
    sys.exit(main())
