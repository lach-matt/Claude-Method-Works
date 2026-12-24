#!/usr/bin/env python3
"""mouth_light.py -- item 720, brief 6 of OPEN-702: what knocks a body's hole about along our plane, and what holds it.

READ from the record, imported by path and never copied: write_massless.py (the glow, the light's heat, the waves),
trip_702.py (2.5e28 bits, the write's times), alike_sides.py (our plane's push off it).
  A1 (computed) The waves of light at the hole again, now with their phases: S_j(w) on 1 - r_h^2/r^2.  The share that
     goes in has to come out as write_massless has it.
  A2 (computed) The kicks: D, the momentum's spread per second along one axis, from the glow of every kind and from the
     light fed in, taken in and scattered, with light's own bunching.  Control: a hole in a bath at its own heat has to
     obey D = 2 z T, z the drag; and one that only glows, a third of the squares of what it sends out.
  A3 (estimate) The hole left to itself: how far it gets, and when it is off by its own radius; no hold, drag counted.
  A4 (computed) THE FEED'S OWN PULL.  Light that is focused on a point and nearly goes in is bent by the hole, and pulls
     the hole back to the point.  K, the spring, by a small-step formula and by the whole force curve; the drag beside
     it, with the light's delay in the hole counted against it.
  A5 (computed) How the intake falls when the hole is off the point: the right width of the aim.
  A6 (computed; estimate) How long that spring keeps the hole against the kicks.
  A7 (computed) Delay: how far off a source may stand if the feed has to follow; and with the spring.
  A8 (computed) Gravity, tides, a lopsided feed.   A9 (computed) Magnets on the charges.   A10 (computed) Off our plane.
  A11 (estimate) Seeing the hole by the tracks of its glow: the least error a watcher can reach,
     x^2 = sqrt2 (D/M^2)^(1/4) S^(3/4), with S = (10 um)^2 over the tracks a second (a fifth of the glow, 3 T_H each:
     ASSUMED), and at quantum mechanics' best, S = hbar^2/(4 D).
  A12 (computed; estimate) The start: how fast the hole may move, against the light's point, and still be caught; how
     lopsided the opening may be; the graininess of an opening whose quanta have 2.7 T_H; how often the swings must be
     bled off to stay within a tenth of r_h; the glow at 100 km and at the distance A7 asks.
ASSUMED: a feed that comes from all sides alike, thermal in each wave it fills and empty in the others (as W3 has it);
the thin plane, the plain four-dimensional slice of the hole; with charges, light's plain waves, without what the lines'
field does to light; every kick independent.  Nothing here says how such a feed is made.
python3 mouth_light.py [--selftest | --mutants]      (about 40 s)
"""
import math
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from scipy.special import spherical_jn, spherical_yn  # noqa: E402
import alike_sides as al  # noqa: E402
import trip_702 as tr  # noqa: E402
import write_massless as wm  # noqa: E402

HB, C, G, EV = wm.HB, wm.C, wm.G, wm.EV
N, TH, PI2, CH = 2.5e28, 1 / (2 * math.pi), 2 * math.pi, 1.51e4
MUT = {}


def area(y, x):
    return float(np.trapezoid(y, x))


def smat(w, top, far=45.0):
    """A1: S_j(w), j = 1..top, light on f = 1 - 1/r^2, only going in at the hole.  S = 1 with no hole"""
    j = np.arange(1, top + 1)
    jj, h = (j * (j + 1)).astype(float), min(0.02, 0.12 / w.max())
    y = 2 * math.exp(-20.0)                                        # r - 1
    x = 1 + y + 0.5 * math.log(y / (2 + y))
    n = int((far - x) / h) + 1
    h = (far - x) / n
    u = np.ones((len(w), top), complex)
    v, w2 = -1j * w[:, None] * u, (w ** 2)[:, None]

    def f(y):
        return y * (y + 2) / (1 + y) ** 2

    def pot(y):
        return f(y) / (1 + y) ** 2 * jj - w2
    for _ in range(n):
        k1 = f(y)
        k2 = f(y + h / 2 * k1)
        k3 = f(y + h / 2 * k2)
        k4 = f(y + h * k3)
        ym, y1 = y + h / 2 * k2, y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        p0, pm, p1 = pot(y), pot(ym), pot(y1)
        b1 = p0 * u
        a2, b2 = v + h / 2 * b1, pm * (u + h / 2 * v)
        a3, b3 = v + h / 2 * b2, pm * (u + h / 2 * a2)
        a4, b4 = v + h * b3, p1 * (u + h * a3)
        u, v, y = u + h / 6 * (v + 2 * a2 + 2 * a3 + a4), v + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4), y1
    out = np.zeros((len(w), top), complex)
    for i, ww in enumerate(w):
        z = ww * far
        a, b = spherical_jn(j, z), spherical_yn(j, z)
        da, db = spherical_jn(j, z, True), spherical_yn(j, z, True)
        h1, h2 = z * (a + 1j * b), z * (a - 1j * b)
        d1, d2 = ww * ((a + 1j * b) + z * (da + 1j * db)), ww * ((a - 1j * b) + z * (da - 1j * db))
        out[i] = (u[i] * d2 - h2 * v[i]) / (h1 * v[i] - d1 * u[i])
    return np.conj(out) if MUT.get("repels") else out              # a hole that pushes light away


def fill(w, gam, t, share):
    """the feed: quanta in each wave, a bath at t in the waves of which more than `share` goes in, and none elsewhere"""
    n = 1 / np.expm1(np.minimum(w / t, 600))[:, None] * np.ones_like(gam)
    return n if share == 0 or MUT.get("wide") else n * (gam > share)


def tune(w, gam, p, share):
    """the heat at which this feed brings in the power p"""
    j, lo, hi = np.arange(1, gam.shape[1] + 1.0), 0.1, 8.0
    for _ in range(36):
        t = math.sqrt(lo * hi)
        got = 2 * area(((2 * j + 1) * gam * fill(w, gam, t, share)).sum(1) * w, w) / PI2
        lo, hi = (t, hi) if got < p else (lo, t)
    return lo


def spring(w, s, n):
    """A2, A4: K (hbar c/r_h^3), drag z (hbar/r_h^2), kicks by light, its own glow in it, D (hbar^2 c/r_h^4)"""
    top = s.shape[1]
    j = np.arange(1, top + 1.0)
    c = (j * (j + 2) / (3 * (j + 1)))[:-1]
    s2, s1, edge, ww = s[:, :-1], s[:, 1:], n[:, :-1] - n[:, 1:], w[:, None]
    x = s1 * np.conj(s2)
    k = -4 * area((c * edge * x.imag).sum(1) * w ** 2, w) / PI2
    dn, ds = np.gradient(n, w, axis=0), np.gradient(s, w, axis=0)
    g = 0.5 * ww * (dn[:, :-1] + dn[:, 1:]) - (j[:-1] + 1) * edge
    late = -0.5 * ww * edge * (s1 * np.conj(ds[:, :-1]) - ds[:, 1:] * np.conj(s2)).real
    z = -4 * area((c * (g * (1 - x.real) + late)).sum(1) * w, w) / PI2
    gam = 1 - abs(s) ** 2
    own = 1 / np.expm1(np.minimum(w / TH, 600))[:, None] * np.ones_like(n)

    def q(a, b):
        return a * (1 + b) + b * (1 + a)
    v = (abs(1 - x) ** 2 * q(n[:, :-1], n[:, 1:]) + abs(s1) ** 2 * gam[:, :-1] * q(own[:, :-1], n[:, 1:])
         + gam[:, 1:] * abs(s2) ** 2 * q(n[:, :-1], own[:, 1:])
         + gam[:, :-1] * gam[:, 1:] * q(own[:, :-1], own[:, 1:]))
    d = 2 * area((c * v).sum(1) * w ** 2, w) / PI2
    # the direction's part along one line also joins each wave to itself, by m/(j (j + 1)); left out until a skeptic
    # held the glow alone against a third of what it sends out (A2b)
    dj = 0 if MUT.get("no self") else 2 * (2 * j + 1) / (3 * j * (j + 1))
    s0 = abs(s) ** 2
    d += area((dj * (gam ** 2 * n * (1 + n) + s0 * gam * q(own, n) + gam ** 2 * own * (1 + own))).sum(1) * w ** 2,
              w) / PI2
    z += area((dj * n * 2 * (gam - (np.conj(s) * ww * ds).real)).sum(1) * w, w) / PI2
    sent = 2 * area(((2 * j + 1) * n).sum(1) * w, w) / PI2
    return {"K": k, "z": z, "D": d, "sent": sent}


def curve(w, s, n, dist):
    """A4, A5: the whole force on a hole at `dist` from the point, and what goes in there, over what goes in at it"""
    top, gam = s.shape[1], 1 - abs(s) ** 2
    force, inn = np.zeros((len(dist), len(w))), np.zeros((len(dist), len(w)))
    used = int(np.nonzero(n.sum(0))[0][-1]) + 1
    for m in range(-used, used + 1):
        j = np.arange(max(1, abs(m)), top + 1.0)
        i = j.astype(int) - 1
        off = np.sqrt(((j[:-1] + 1) ** 2 - m * m) * ((j[:-1] + 1) ** 2 - 1)
                      / ((2 * j[:-1] + 1) * (2 * j[:-1] + 3))) / (j[:-1] + 1)
        val, vec = np.linalg.eigh(np.diag(m / (j * (j + 1))) + np.diag(off, 1) + np.diag(off, -1))
        nz, cut = (vec * val) @ vec.T, max(used - i[0], 0)
        if not cut:
            continue
        for a, d in enumerate(dist):
            for b, ww in enumerate(w):
                move = (vec * np.exp(1j * ww * d * val)) @ vec[:cut].T
                out = s[b, i][:, None] * move
                occ = n[b, i[:cut]]
                force[a, b] -= ww * float(((np.conj(out) * (nz @ out)).real.sum(0) * occ).sum())
                inn[a, b] += ww * float(((abs(move) ** 2 * gam[b, i][:, None]).sum(0) * occ).sum())
    f = [2 * area(x, w) / PI2 for x in force]
    g = [2 * area(x, w) / PI2 for x in inn]
    return np.array(f), np.array(g)


def kicks(h, power_only=False):
    """A2: the kicks of the glow's other kinds, D in hbar^2 c/r_h^4, one axis"""
    d = 0.0
    for name, kind, dof, m in wm.kinds(h["heat"]):
        if name == "light" or m / h["heat"] > 40:
            continue
        w, many, gam = wm.table(kind)
        nn = 1 / (np.exp(np.minimum(w / TH, 700)) + (1 if kind == "spinor" else -1))
        d += dof * area((many * gam).sum(1) * nn * w * w * (w > m / h["unit"]), w) / PI2 / 3
    return d


def cases():
    out = {}
    for tag, ell, lines in (("small l", wm.LOW, 0), ("large l, no charges", wm.TOP, 0),
                            ("large l, charges, 1 a line", wm.TOP, 1), ("large l, charges, 12 a line", wm.TOP, 12)):
        h, glow = wm.hole(N, ell), wm.glow(N, ell)["p"]
        p = glow + lines * CH * math.pi / 12 * TH ** 2
        d = kicks(h) + lines * CH * 2 * 1.8030853 * TH ** 3 / PI2 / 3   # electrons out along the lines
        out[tag] = {"h": h, "p": p, "d": d, "lines": lines, "M": h["E"] * h["rh"] / (HB * C), "ell": ell}
    return out


def grid(t):
    top = min(13 * t + 1, 42.0)
    return np.linspace(0.05 if t < 1 else 0.35, top, 150), min(int(2.1 * top) + 9, 92)


def walk(d, z, m, t):
    """A3: the spread along one axis after t with drag (Ornstein and Uhlenbeck), all in the hole's own units"""
    g = z / m
    if g * t < 1e-3:
        return math.sqrt(d * t ** 3 / 3) / m
    return math.sqrt(d) / (g * m) * math.sqrt(t - 2 * (1 - math.exp(-g * t)) / g + (1 - math.exp(-2 * g * t)) / 2 / g)


def work(tag, c, times, whole=True):
    h, p, m = c["h"], c["p"], c["M"]
    sec, rh = h["clock"], h["rh"]
    w, top = grid(1.0 * (p / 4.0) ** 0.25)
    s = smat(w, top)
    gam = 1 - abs(s) ** 2
    o = {"p": p, "M": m, "feeds": {}, "sec": sec, "rh": rh, "kg": h["E"] / C ** 2, "W": p * HB * C ** 2 / rh ** 2}
    for share in (0.5, 0.1, 0.01, 0):
        t = tune(w, gam, p, share)
        q = spring(w, s, fill(w, gam, t, share))
        q.update({"t": t, "D": q["D"] + c["d"]})
        o["feeds"][share] = q
    bath, b = o["feeds"][0], o["feeds"][0.1]
    if MUT.get("one way"):                                         # every kick the same way
        bath["D"] *= times[0] / sec * p
    o["far"] = [walk(bath["D"], bath["z"], m, x / sec) * rh * math.sqrt(3) for x in times]
    o["lost"] = (m * m / bath["D"]) ** (1 / 3) * sec
    one = spring(w, s, 0 * gam)["D"] + c["d"]                      # the glow alone, for the closing
    life = m / (2 * p)
    v0 = math.sqrt(bath["D"] / (2 * bath["z"] * m) * (1 - math.exp(-2 * bath["z"] / m * times[1] / sec)))
    o["end"] = math.sqrt(3) * rh * math.sqrt((v0 * life) ** 2 + one / m ** 2 * life ** 3 / 1.25)
    o["life"] = life * sec
    o["push"] = o["W"] / C
    o["even"] = [2 * rh * m / (p * (x / sec) ** 2) / rh for x in times]
    o["far off"] = C * o["lost"] / 2
    if b["K"] != 0:
        o["omega"] = math.sqrt(abs(b["K"]) / m) / sec
        o["sag"] = 9.81 / o["omega"] ** 2 / rh
    if whole:
        coarse = np.linspace(w[0] + 0.1, w[-1] * 0.85, 34)
        jj = int(min(top, 2.0 * coarse[-1] + 8))
        sc = np.stack([np.interp(coarse, w, s[:, k].real) + 1j * np.interp(coarse, w, s[:, k].imag)
                       for k in range(jj)], 1)
        sc = smat(coarse, jj)
        x = np.array([0.0, 0.1, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0])
        f, g = curve(coarse, sc, fill(coarse, 1 - abs(sc) ** 2, b["t"], 0.1), x)
        depth = [0.0]
        for a in range(1, len(x)):
            depth.append(depth[-1] - (f[a] + f[a - 1]) / 2 * (x[a] - x[a - 1]))
        o["curve"] = {"x": x, "F/p": f / p, "in": g / g[0], "deep": max(depth),
                      "slope": -f[1] / x[1] / b["K"] if b["K"] else 0}
        o["heat"] = b["D"] / 2 / b["z"]
        o["keeps"] = o["curve"]["deep"] * 2 * m / 3 / b["D"] * sec          # no drag, no cooling
        o["rms"] = math.sqrt(b["D"] / (2 * abs(b["K"]) * b["z"])) if b["K"] and b["z"] > 0 else float("inf")
        o["see"] = b["D"] / (b["K"] * 0.1) ** 2 * sec if b["K"] else float("inf")
        o["max"] = float(max(-f)) / p
    return o


def compute(whole=True):
    trip = tr.trip(N)
    t = {"small l": trip["low"]["light"], "large l, no charges": trip["top"]["light"]}
    ln = wm.lines(count=CH, bits=N, ell=wm.TOP)
    for k in (1, 12):
        t["large l, charges, %d a line" % k] = (ln[k]["guided"], ln[k]["no echo"])
    cs = cases()
    o = {"t": t, "work": {k: work(k, c, t[k], whole and not k.endswith("12 a line")) for k, c in cs.items()}}
    w = np.array([0.3, 0.7, 1.0, 1.5, 3.0])
    o["gam"] = float(np.abs(1 - abs(smat(w, 7)) ** 2 - wm.goes_in("vector", w, 7, 40.0)[1]).max())
    w, top = grid(TH)
    s = smat(w, top)
    q = spring(w, s, fill(w, 1 - abs(s) ** 2, TH, 0))
    o["bath"] = q["D"] / (2 * q["z"] * TH)
    gam, j = 1 - abs(s) ** 2, np.arange(1, top + 1.0)
    sent = 2 * area(((2 * j + 1) * gam / np.expm1(np.minimum(w / TH, 600))[:, None]).sum(1) * w ** 2, w) / PI2 / 3
    o["glow"] = spring(w, s, 0 * gam)["D"] / sent
    h = wm.hole(N, wm.TOP)
    sigma = 3 * C ** 4 / (4 * math.pi * G * wm.TOP ** 2)
    o["off"] = 8 * math.pi / 15 * sigma * 15 * al.L_P * wm.TOP / h["rh"]
    o["newton"] = CH * (2 * math.pi * HB / EV) / (4e-7 * math.pi)
    o["souths"] = (CH * 2 * math.pi * HB / EV) ** 2 / (4 * math.pi * 4e-7 * math.pi)
    return o


def tides():
    """A8: the time in which a small offset between the hole and its device grows e-fold, s"""
    out = {}
    for k, gm, r in (("400 km up", 3.986e14, 6.771e6), ("100,000 km up", 3.986e14, 1.064e8),
                     ("round the Sun, far from Earth", 1.327e20, 1.496e11)):
        out[k] = 1 / math.sqrt(3 * gm / r ** 3)
    return out


def checks(o):
    r = [("A1", "computed", "the share that goes in, against write_massless: apart by %.1e at most" % o["gam"],
          o["gam"] < 2e-3),
         ("A2", "control", "in a bath at its own heat D/(2 z T) = %.4f" % o["bath"], abs(o["bath"] - 1) < 0.01)]
    r.append(("A2b", "control", "a hole that only glows is kicked by %.3f of a third of the squares of what it sends out"
              % o["glow"], abs(o["glow"] - 1) < 0.01))
    for k, v in o["work"].items():
        t, f = o["t"][k], v["feeds"]
        r.append(("A3", "estimate", "%s: %.3g kg, r_h %.2e m, %.1e W; left to itself %.1e to %.1e m off after a write "
                  "of %.3g to %.3g s, %.1e m by the end of its life (%.3g s more); off by its radius after %.1e s"
                  % (k, v["kg"], v["rh"], v["W"], *v["far"], *t, v["end"], v["life"], v["lost"]),
                  v["far"][0] > 1e8 * v["rh"] and 1e-9 < v["lost"] < 1e-4 and v["far"][1] < 1))
        r.append(("A4", "computed", "%s: K/p = %s for a feed cut at waves of which 1/2, 1/10, 1/100 goes in; drag/p %s; "
                  "light at %s T_H; sent over taken in %s" % (
                      k, *(", ".join("%.3g" % (f[s][q] / v["p"] if q != "t" else f[s][q] / TH) for s in (0.5, 0.1, 0.01))
                           for q in ("K", "z", "t")),
                      ", ".join("%.2f" % (f[s]["sent"] / v["p"]) for s in (0.5, 0.1, 0.01))),
                  all(f[s]["K"] > 0 and f[s]["z"] > 0 for s in (0.5, 0.1, 0.01)) and abs(f[0]["K"]) < 1e-9))
        r.append(("A7", "computed", "%s: a feed that has to follow must stand within %.3g m; a feed that doesn't may "
                  "push one way by %.1e to %.1e of itself; P/c = %.2g N, the weight at 1 g %.3g N" % (
                      k, v["far off"], *v["even"], v["push"], 9.81 * v["kg"]), 1 < v["far off"] < 1e4))
        if "curve" in v:
            c = v["curve"]
            r.append(("A5", "computed", "%s: off by %s r_h: goes in %s of it; pull %s of P/c" % (
                k, ", ".join("%g" % x for x in c["x"]), ", ".join("%.3f" % x for x in c["in"]),
                ", ".join("%.3f" % -x for x in c["F/p"])), 0.85 < c["slope"] < 1.15 and c["in"][-1] < 0.6))
            r.append(("A6", "computed; estimate", "%s: swings at %.2g a second, sags %.1e r_h at 1 g; well %.3g deep, "
                      "kicks' heat %.3g (hbar c/r_h); keeps the hole %.3g s with no drag and no cooling; settles at "
                      "%.2g r_h along each axis, its swings' energy damped in %.3g s; most pull %.2g of P/c; "
                      "0.1 r_h shows in %.1e s in all the light" % (
                          k, v["omega"], v["sag"], c["deep"], v["heat"], v["keeps"], v["rms"],
                          v["M"] / f[0.1]["z"] * v["sec"], v["max"], v["see"]),
                      c["deep"] > 0 and v["keeps"] > 1e4 * v["lost"]))
    for k, v in o["work"].items():
        d, rate = (v["rh"] ** 2 / v["lost"] ** 3), 0.2 * v["W"] / (3 * TH * HB * C / v["rh"])
        best = (HB / 2) ** 2 / (d * v["kg"] ** 2)
        x = [math.sqrt(math.sqrt(2) * d ** 0.25 * q ** 0.75) / v["rh"] for q in (1e-10 / rate, best)]
        r.append(("A11", "estimate", "%s: by tracks good to 10 um the hole is placed to %.2g r_h, at best to %.1e r_h; "
                  "the glow there is %.1e W/m2 at %.3g m and %.1e at 100 km" % (
                      k, *x, v["W"] / 4 / math.pi / v["far off"] ** 2, v["far off"], v["W"] / 4 / math.pi / 1e10),
                  x[0] > 1 > x[1]))
        if "curve" in v:
            deep = v["curve"]["deep"]
            speed = C * math.sqrt(2 * deep / v["M"])
            grain = 2.7 * TH / 2
            r.append(("A12", "computed; estimate", "%s: caught if slower than %.1e m/s, an opening lopsided by less "
                      "than %.1e; its own grain gives %.2g of the well; to stay within 0.1 r_h the swings are bled off "
                      "every %.2g s; an even push of 1 in 100 moves it %.2g r_h" % (
                          k, speed, speed / C, grain / deep, v["keeps"] * v["feeds"][0.1]["K"] * 0.01 / deep,
                          0.01 * v["p"] / v["feeds"][0.1]["K"]), True))
    r.append(("A8", "computed", "an offset grows e-fold in "
              + "; ".join("%.3g s %s" % (x, k) for k, x in tides().items()),
              True))
    r.append(("A9", "computed", "a tesla pulls the charges with %.1e N; the souths outside pull with %.1e N at 1 m" % (
        o["newton"], o["souths"]), 4e-5 < o["newton"] < 6e-5))
    q = o["work"]["large l, charges, 1 a line"]
    k = q["feeds"][0.1]["K"] * HB * C / q["rh"] ** 3
    r.append(("A10", "computed", "our plane pushes the hole off it with %.1e N/m; light's spring has %.1e at most" % (
        o["off"], 12 * k), o["off"] > 1e3 * k))
    return r


def selftest():
    """for the register's own run (722)"""
    return all(x[3] for x in checks(compute()))


def main():
    if "--mutants" in sys.argv:
        good = 0
        for m, want in (("repels", "A4"), ("wide", "A4"), ("one way", "A3"), ("no self", "A2b")):
            MUT.clear()
            MUT[m] = True
            bad = sorted({x[0] for x in checks(compute(whole=False)) if not x[3]})
            print("mutant %s fails %s: %s" % (m, ", ".join(bad) or "nothing", "CAUGHT" if want in bad else "MISSED"))
            good += want in bad
        print("mutants %d/4" % good)
        return 0 if good == 4 else 1
    rows = checks(compute())
    for tag, status, text, ok in rows:
        print("[%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in rows if x[3])
    print("selftest %d/%d" % (n, len(rows)))
    return 0 if n == len(rows) else 1


if __name__ == "__main__":
    sys.exit(main())
