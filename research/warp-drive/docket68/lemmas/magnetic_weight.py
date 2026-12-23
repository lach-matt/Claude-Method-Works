#!/usr/bin/env python3
"""magnetic_weight.py -- item 677.  M: "Yes, work out how heavy a magnetic charge is. Look at the madelung rule with
its exceptions, positive geometry, and look to the lowdin spectra work."
Labels: computed, READ, deduced, estimate, AGENT (a blind or reading agent of this session).  No register row changes.
Lengths are in r0, where the charge's own field is as dense as our plane's push: g/(4 pi r0^2) = sqrt(sigma).
Energies are in 4 pi sigma r0^3.  a = r0/t, t our plane's thickness.

  W0 (read) M's words 677 and 678.
  W1 (computed, exact) A magnetic charge is a line through our plane (675). Its field g/(4 pi r^2), alike at every
     depth, solves light's equation whatever our plane does. So one field is left to find, our plane's own shape, and
     its energy is a sum of squares over a floor.
  W2 (computed, exact) The floor is Born and Infeld's: Gamma(1/4)^2/(6 sqrt(pi)) = 1.23605, 384 TeV at the largest l.
     Our plane's thickness only adds. 676 had the floor. It is no longer free: it hangs on l and on the heavy field's
     strength.
  W3 (computed; AGENT, blind: the same to four digits) At strength one 1.4601, 454 TeV. 559, 410 and 393 TeV at
     strengths 0.1, 10 and 100.
  W4 (computed, numerical; AGENT, blind) What tears a hole's charge out is a pair, Affleck and Manton's ring. Their
     formula takes the charges as points, and is out of its range here. Solved with our plane's answer: on a thin plane
     74 stands in the way at a resting body's hole; with our plane's thickness 113. Thickness can only raise it (AGENT,
     proved), and it never vanishes.
  W5 (estimate) A body's write asks for 69 to 87. So the charge is kept. A hole with too much sheds until the field is
     1.0 to 1.3 sigma.
  W6 (computed; READ) The smallest charge the known particles allow has weak and colour parts too. At 10 TeV it is
     1.047 of the simple one. How the three forces share our plane's energy could add up to 31 percent (AGENT).
  W7 (computed) Madelung's rows, n + l, are level in Demkov and Ostrovsky's potential. A magnetic charge at the centre
     breaks every tie, and always for the smaller l; Madelung's own rule breaks ties for the larger.
  W8 (computed, exact) Positive geometry: n steps of flux are a segment of length n. Its whole points count the lowest
     states. Its form does not know n.
  W9 (computed, numerical; AGENT, blind) A small hole and our plane solved together. One step holds a README of about 4
     x 10^15 bits or more. The example, 2.74 x 10^15, falls just short: 30 of its heat against 32.5 (AGENT: 29 against
     34). For larger holes the figures here are upper values.

python3 magnetic_weight.py [--selftest | --mutants]
"""
import json
import math
import os
import sys

import numpy as np
import scipy.sparse as sps
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.sparse.linalg import splu

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402
import hold_charge as hc  # noqa: E402
import magnetic_rows as mr  # noqa: E402

MUT = {}
WORDS = ("Yes, work out how heavy a magnetic charge is.",
         "Look at the madelung rule with its exceptions, positive geometry",
         "Madelung's work along side the lowdin solution may hold the method")
ALPHA, HB, C, EV = hc.ALPHA, hc.HB, hc.C, hc.EV
THIN = math.gamma(0.25) ** 2 / (6 * math.sqrt(math.pi))          # Int s^2 (sqrt(1 + 1/s^4) - 1) ds
MORE = math.pi ** 2 / 6 * math.gamma(0.75) ** 2 / (4 * math.sqrt(math.pi))
LOOP = 4 * math.pi ** 2 / (16 * math.pi * ALPHA)                 # 4 pi^2 sigma r0^4 = g^2/4 = pi/(4 alpha)
GP = np.array([-1, 1]) / math.sqrt(3)


def ratio(strength=1.0):
    """a = M r0 for the heavy field's strength 2 M^4/sigma (659): no l in it"""
    return (strength / 2) ** 0.25 * math.sqrt(math.sqrt(math.pi / ALPHA) / (4 * math.pi))


def tev(value):
    """an energy in 4 pi sigma r0^3, in TeV, at the largest l"""
    sigma = hc.SIGMA / (HB * C)
    r0 = math.sqrt(math.sqrt(math.pi / ALPHA) / (4 * math.pi * math.sqrt(sigma)))
    return value * 4 * math.pi * sigma * r0 ** 3 * HB * C / EV / 1e12


def exact():
    """W1: the field g/(4 pi r^2) at every depth solves light's equation whatever our plane does, and what is left for
    our plane, as y(r, z) with sin u = tanh z, is a sum of squares over a floor"""
    r, th = sp.symbols("r theta", positive=True)
    dd = sp.Function("D")(r, sp.Symbol("y"))
    eq = sp.simplify(sp.diff(dd * r ** 2 * sp.sin(th) * (sp.sin(th) / (r ** 4 * sp.sin(th) ** 2)), th))
    p, w = sp.symbols("p w", positive=True)
    return eq, sp.simplify((1 / p + p) / w - 2 / w - (1 - p) ** 2 / (p * w))


class Grid:
    """bilinear cells on x by z; an energy from its density at four points a cell"""
    def __init__(self, x, z, fields=1):
        nx, nz = len(x), len(z)
        i, j = [q.ravel() for q in np.meshgrid(np.arange(nx - 1), np.arange(nz - 1), indexing="ij")]
        cell = np.stack([i * nz + j, (i + 1) * nz + j, i * nz + j + 1, (i + 1) * nz + j + 1], 1)
        self.n, self.nx, self.nz, self.cell = nx * nz, nx, nz, cell
        self.all = np.concatenate([cell + k * self.n for k in range(fields)], 1)
        hx, hz, self.pts = np.diff(x)[i], np.diff(z)[j], []
        for a in GP:
            for b in GP:
                f = np.array([(1 - a) * (1 - b), (1 + a) * (1 - b), (1 - a) * (1 + b), (1 + a) * (1 + b)]) / 4
                fx = np.array([b - 1, 1 - b, -1 - b, 1 + b]) / 4 * (2 / hx)[:, None]
                fz = np.array([a - 1, -1 - a, 1 - a, 1 + a]) / 4 * (2 / hz)[:, None]
                self.pts.append((x[i] + hx * (1 + a) / 2, z[j] + hz * (1 + b) / 2, f, fx, fz, hx * hz / 4))

    def add(self, parts, size):
        """(gradient, Hessian) from [(weight, d1 (e, k), d2 (e, k, k), B (e, k, a))]"""
        g, h = np.zeros(size), 0
        for w, d1, d2, b in parts:
            np.add.at(g, self.all, w[:, None] * np.einsum("ek,eka->ea", d1, b))
            h = h + np.einsum("e,eka,ekl,elb->eab", w, b, d2, b, optimize=True)
        m = self.all.shape[1]
        rows, cols = np.repeat(self.all, m, 1).ravel(), np.tile(self.all, (1, m)).ravel()
        return g, sps.csc_matrix((h.ravel(), (rows, cols)), shape=(size, size))


def step(h, g, free):
    d = np.zeros(len(g))
    d[free] = -splu(h[free][:, free]).solve(g[free])
    return d, float(-g @ d)


def weight(a, n=60, top=8.0):
    """W3: the charge's weight on a plane of thickness 1/a. Our plane as y = w(s) p(s, z), w = s^2/sqrt(1 + s^4) the
    thin answer: the energy is THIN and a convex rest. Returns the weight and the rest's size at p = z, a bound from
    above"""
    x = np.linspace(0, 1, n + 1) * (1 - 2e-6) + 1e-6
    z = top * np.linspace(0, 1, n // 2 + 1) ** 1.5
    m = Grid(x, z)
    p = np.tile(z, n + 1).astype(float)
    fixed = np.unique(np.concatenate([np.arange(0, m.n, m.nz), n * m.nz + np.arange(m.nz)]))
    free = np.setdiff1d(np.arange(m.n), fixed)

    def energy(v, more=True):
        e, parts, q = 0.0, [], v[m.cell]
        for xi, zz, f, fx, fz, w in m.pts:
            s, j = xi / (1 - xi), 1 / (1 - xi) ** 2
            root = np.sqrt(1 + s ** 4)
            wide, slope = s * s / root, 2 * s / root ** 3
            k = s * s * j / 2 / wide / np.cosh(zz) ** 2
            v0, vx, vz = q @ f, (q * fx).sum(1), (q * fz).sum(1)
            if vz.min() <= 0:
                return np.inf, None
            t = slope * v0 + wide * vx / j
            o = 1 + (t / a) ** 2
            e += float((w * k * (o / vz + vz - 2)).sum())
            if more:
                b = np.stack([slope[:, None] * f + (wide / j)[:, None] * fx, fz], 1)
                d1 = np.stack([k * 2 * t / (a * a * vz), k * (1 - o / vz ** 2)], 1)
                c = -k * 2 * t / (a * a * vz ** 2)
                d2 = np.stack([k * 2 / (a * a * vz), c, c, k * 2 * o / vz ** 3], 1).reshape(-1, 2, 2)
                parts.append((w, d1, d2, b))
        return e, parts
    e, parts = energy(p)
    first = e
    for _ in range(40):
        g, h = m.add(parts, m.n)
        d, fall = step(h, g, free)
        if fall < 1e-12:
            break
        t = 1.0
        while energy(p + t * d, False)[0] > e and t > 1e-6:
            t /= 2
        p = p + t * d
        e, parts = energy(p)
    return THIN + e, THIN + first


class Loop:
    """W4: a ring of magnetic charge of radius R in a field b sqrt(sigma) held far away, the pair that a strong field
    tears out (Affleck and Manton's circle). On rings about it (toroidal, eta and cos theta). Free: the flux and our
    plane's width q^2"""
    def __init__(self, n):
        e = 8.0 * np.linspace(0, 1, n + 1) ** 1.6
        u = np.linspace(-1, 1, n + 1)
        c = np.sin(np.pi / 2 * u) / 2 + u / 2
        self.m, self.e, self.c = Grid(e, c, 2), e, c
        k = np.arange(n + 1) * (n + 1)
        self.out, self.disc, self.q = k, k + n, None
        self.d = np.tile(1 + c, n + 1).astype(float)
        fixed = np.unique(np.concatenate([[0], self.out + self.m.n, self.disc + self.m.n]))
        self.free = np.setdiff1d(np.arange(2 * self.m.n), fixed)

    def energy(self, v, b, big, a, more=True):
        m, flat = self.m, math.sqrt(1 + b * b)
        h0, e, parts, ql, dl = b / flat, 0.0, [], v[self.m.cell], v[self.m.cell + self.m.n]
        for eta, c, f, fx, fz, wt in m.pts:
            r = ring(eta, c, big)
            fz = r["st"][:, None] * fz
            q, qx, qt = ql @ f, (ql * fx).sum(1), (ql * fz).sum(1)
            dx, dt = (dl * fx).sum(1), (dl * fz).sum(1)
            if q.min() <= 0:
                return np.inf, None
            ax, at = b * r["s"] * r["sx"] + dx, b * r["s"] * r["sth"] + dt
            i, bend = 1 / (r["h"] * r["s"]) ** 2, r["rho"] * r["s"] / r["st"] * math.pi ** 2 / 6 / a ** 2
            al, p = r["al"], 1 + i * (ax * ax + at * at)
            lx, lt = r["rho"] * h0 * r["sx"] / r["st"], r["rho"] * h0 * r["sth"] / r["st"]
            dens = al * ((q ** -2 + q * q * p) / 2 - flat) + bend * (qx * qx + qt * qt) - lx * dx - lt * dt
            e += float((wt * dens).sum())
            if not more:
                continue
            o, one = np.zeros_like(fx), np.broadcast_to(f, fx.shape)
            bm = np.stack([np.concatenate(y, 1) for y in ((one, o), (fx, o), (fz, o), (o, fx), (o, fz))], 1)
            d1 = np.stack([al * (q * p - q ** -3), 2 * bend * qx, 2 * bend * qt, al * q * q * i * ax - lx,
                           al * q * q * i * at - lt], 1)
            d2 = np.zeros((len(q), 5, 5))
            d2[:, 0, 0], d2[:, 1, 1], d2[:, 2, 2] = al * (3 * q ** -4 + p), 2 * bend, 2 * bend
            d2[:, 3, 3] = d2[:, 4, 4] = al * q * q * i
            d2[:, 0, 3] = d2[:, 3, 0] = 2 * al * q * i * ax
            d2[:, 0, 4] = d2[:, 4, 0] = 2 * al * q * i * at
            parts.append((wt, d1, d2, bm))
        return e, parts

    def action(self, b, big, a):
        """the least action with the ring held at R, in units of g^2/4"""
        n, q0 = self.m.n, (1 + b * b) ** -0.25
        v = np.concatenate([np.full(n, q0) if self.q is None else self.q * q0 / self.q[0], self.d])
        v[0], v[n + self.out], v[n + self.disc] = q0, 0, 1 if MUT.get("half") else 2
        e, parts = self.energy(v, b, big, a)
        for _ in range(150):
            g, h = self.m.add(parts, 2 * n)
            d, fall = step(h, g, self.free)
            good = False
            if fall >= 0:
                if fall < 1e-9:
                    break
                for t in (1, 0.5, 0.25, 0.1):
                    if self.energy(v + t * d, b, big, a, False)[0] < e - 1e-4 * t * fall:
                        v, good = v + t * d, True
                        break
            if not good:                                          # the flux, then the width: each alone is convex
                for part in (self.free[self.free >= n], self.free[self.free < n]):
                    e, parts = self.energy(v, b, big, a)
                    g, h = self.m.add(parts, 2 * n)
                    d, t = step(h, g, part)[0], 1.0
                    while self.energy(v + t * d, b, big, a, False)[0] > e and t > 1e-4:
                        t /= 2
                    v = v + t * d
            e, parts = self.energy(v, b, big, a)
        self.q, self.d = v[:n], v[n:]
        return e - b / math.sqrt(1 + b * b) * big * big

    def barrier(self, b, a, part=0.1):
        """the top over R: what stands between the field and a torn-out pair, as a plain number; and that R"""
        r0 = 1.05 * math.sqrt(1 + b * b) / b
        r = [r0 * (1 - part), r0, r0 * (1 + part)]
        w = [self.action(b, x, a) for x in r]
        for _ in range(12):
            k = int(np.argmax(w))
            if k == 1:
                break
            if k == 0:
                r = [r[0] * (1 - part)] + r[:2]
                w = [self.action(b, r[0], a)] + w[:2]
            else:
                r = r[1:] + [r[2] * (1 + part)]
                w = w[1:] + [self.action(b, r[2], a)]
        p = np.polyfit(r, w, 2)
        best = -p[1] / 2 / p[0]
        return 4 * LOOP * float(np.polyval(p, best)) / 4, float(best)


def ring(eta, c, big):
    """the half plane (rho, s) by rings about the loop at rho = R: rho along the loop's own plane, s across it"""
    th, st, ch, sh = -c, np.sqrt(1 - c * c), np.cosh(eta), np.sinh(eta)
    q = ch - th
    h, rho, s = big / q, big * sh / q, big * st / q
    return {"st": st, "h": h, "rho": rho, "s": s, "sx": -big * st * sh / q ** 2, "sth": big * (ch * th - 1) / q ** 2,
            "al": rho * s * h * h / st}


def full_density():
    """the density with nothing left out: y and the flux A both free at every depth"""
    if "full" not in MUT.setdefault("cache", {}):
        v = sp.symbols("Yx Yt Yz Ax At Az")
        m, k, be = sp.symbols("m k be")
        yx, yt, yz, ax, at, az = v
        e = ((1 + k * (yx ** 2 + yt ** 2)) / yz + yz * (1 + m * ((ax - yx * az / yz) ** 2 + (at - yt * az / yz) ** 2)
                                                        + be * az ** 2 / yz ** 2)) / 2
        d1 = [sp.diff(e, q) for q in v]
        d2 = [sp.diff(e, v[i], v[j]) for i in range(6) for j in range(i, 6)]
        MUT["cache"]["full"] = (sp.lambdify(v + (m, k, be), e, "numpy"),
                                sp.lambdify(v + (m, k, be), [e] + d1 + d2, "numpy", cse=True))
    return MUT["cache"]["full"]


def full(b, big, a, n=12, nz=5, top=5.0):
    """W4: the least action at R with depth and all, from Loop's answer down.  (Loop's, this one)"""
    lp = Loop(n)
    first = lp.action(b, big, a)
    f0, f2 = full_density()
    w, u, z = n + 1, nz + 1, top * np.linspace(0, 1, nz + 1) ** 1.3
    size = w * w * u
    i, j, l = [q.ravel() for q in np.meshgrid(np.arange(n), np.arange(n), np.arange(nz), indexing="ij")]
    c8 = np.array([(p, q, r) for r in (0, 1) for q in (0, 1) for p in (0, 1)])
    cell = np.stack([((i + p) * w + j + q) * u + l + r for p, q, r in c8], 1)
    both = np.concatenate([cell, cell + size], 1)
    hx, ht, hz, sg = np.diff(lp.e)[i], np.diff(lp.c)[j], np.diff(z)[l], c8 * 2 - 1
    flat = math.sqrt(1 + b * b)
    h0 = b / flat
    v = np.concatenate([np.repeat(lp.q ** 2, u) * np.tile(z, w * w), np.repeat(lp.d, u)])
    edge = np.concatenate([np.arange(w * w) * u, np.arange(u)] + [
        (np.arange(w)[:, None] * w * u + k * u + np.arange(u)).ravel() + size for k in (0, n)])
    free = np.setdiff1d(np.arange(2 * size), edge)

    def energy(v, more=True):
        e, g, h, yl, dl = 0.0, np.zeros(2 * size), 0, v[cell], v[cell + size]
        for p in GP:
            for q in GP:
                for s in GP:
                    f = (1 + sg * np.array([p, q, s])) / 2
                    r = ring(lp.e[i] + hx * (1 + p) / 2, lp.c[j] + ht * (1 + q) / 2, big)
                    dd = [(sg[:, 0] / 2 * f[:, 1] * f[:, 2]) * (2 / hx)[:, None],
                          (sg[:, 1] / 2 * f[:, 0] * f[:, 2]) * (2 * r["st"] / ht)[:, None],
                          (sg[:, 2] / 2 * f[:, 0] * f[:, 1]) * (2 / hz)[:, None]]
                    wt = hx * ht * hz / 8 / np.cosh(z[l] + hz * (1 + s) / 2) ** 2 / math.tanh(top)
                    al, y, x = wt * r["al"], [(yl * k).sum(1) for k in dd], [(dl * k).sum(1) for k in dd]
                    if y[2].min() <= 0:
                        return np.inf, None, None
                    lx, lt = (wt * r["rho"] * h0 * r[k] / r["st"] for k in ("sx", "sth"))
                    ar = (*y, b * r["s"] * r["sx"] + x[0], b * r["s"] * r["sth"] + x[1], x[2],
                          1 / (r["h"] * r["s"]) ** 2, 1 / (a * r["h"]) ** 2, (a / r["s"]) ** 2)
                    if not more:
                        e += float((al * (f0(*ar) - flat) - lx * x[0] - lt * x[1]).sum())
                        continue
                    o = f2(*ar)
                    e += float((al * (o[0] - flat) - lx * x[0] - lt * x[1]).sum())
                    d1 = np.stack([al * np.broadcast_to(k, al.shape) for k in o[1:7]], 1)
                    d1[:, 3] -= lx
                    d1[:, 4] -= lt
                    zero, d2, t = np.zeros_like(dd[0]), np.zeros((len(al), 6, 6)), 7
                    bm = np.stack([np.concatenate([k, zero], 1) for k in dd]
                                  + [np.concatenate([zero, k], 1) for k in dd], 1)
                    for k in range(6):
                        for m in range(k, 6):
                            d2[:, k, m] = d2[:, m, k] = al * o[t]
                            t += 1
                    np.add.at(g, both, np.einsum("ek,eka->ea", d1, bm))
                    h = h + np.einsum("eka,ekl,elb->eab", bm, d2, bm, optimize=True)
        if not more:
            return e, None, None
        return e, g, sps.csc_matrix((h.ravel(), (np.repeat(both, 16, 1).ravel(), np.tile(both, (1, 16)).ravel())),
                                    shape=(2 * size,) * 2)
    lam = 0.0
    e, g, h = energy(v)
    for _ in range(60):
        good, dg = False, sps.diags(np.abs(h.diagonal()))
        for _ in range(14):
            d, fall = step((h + lam * dg).tocsc(), g, free)
            if fall > 0:
                if energy(v + d, False)[0] < e:
                    good = True
                    break
                if fall < 1e-8:
                    break
            lam = max(5 * lam, 1e-4)
        if not good:
            break
        v, lam = v + d, lam / 8 if lam > 1e-6 else 0.0
        e, g, h = energy(v)
        if fall < 1e-8 and lam == 0:
            break
    return LOOP * first, LOOP * (e - h0 * big * big)


def tries(b, seconds, n_bits=hc.BODY, lost=0.1, share=0.02):
    """W5: the ln of how often the field tries through a time, over the charges the hole can spare: (g H)^2/(8 pi^3) a
    volume and a time, in share of 4 pi r_h^3"""
    h = hc.hole(n_bits)
    pull = math.sqrt(math.pi / ALPHA) * b / math.sqrt(1 + b * b) * math.sqrt(hc.SIGMA / (HB * C))
    return math.log(pull ** 2 / (8 * math.pi ** 3) * 4 * math.pi * h["rh"] ** 3 * share * C * seconds
                    / (lost * mr.charge(0.5, n_bits)))


def unit():
    """W6: the smallest charge the known particles allow, weighed at 10 TeV: hypercharge 1, weak diag(1/2, -1/2),
    colour diag(1/3, 1/3, -2/3), over 1/(4 alpha). One loop from M_Z (AGENT; READ 1705.01853, 2405.18689)"""
    t = math.log(1e4 / 91.19) / (2 * math.pi)
    y = 127.93 * (1 - 0.2313) - 41 / 6 * t
    two = 127.93 * 0.2313 + 19 / 6 * t
    three = 1 / 0.118 + 7 * t
    return (y / 4 + two / 4 + three / 3) / (1 / ALPHA / 4)


def madelung(q, rows=4):
    """W7: Demkov and Ostrovsky's potential, U ~ -1/(r (r + 1)^2), opens its channels at zero energy at v = N (N +
    1)/2, N = nr + 2 L + 1: with L = l that is Madelung's n + l. A magnetic charge at the centre (q = eg/4 pi) makes L
    (L + 1) = l (l + 1) - q^2, l from q up. Returns the largest miss of the formula, and N less the row's n + l by
    l"""
    def strength(nr, big):
        def nodes(v):
            f = [big * (big + 1), 2 * v]
            s = solve_ivp(lambda t, y: [y[1], y[1] + (f[0] - f[1] * math.exp(t) / (math.exp(t) + 1) ** 2) * y[0]],
                          (-14, 14), [1e-30, 1e-30 * (big + 1)], rtol=1e-9, atol=1e-60,
                          method="LSODA", max_step=0.2).y[0]
            return int((np.sign(s[1:]) != np.sign(s[:-1])).sum())
        lo, hi = 0.0, 200.0
        for _ in range(40):
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if nodes(mid) > nr else (mid, hi)
        return (lo + hi) / 2
    miss, shift = 0.0, []
    for k in range(rows):
        ell = q + k
        big = math.sqrt((ell + 0.5) ** 2 - q * q) - 0.5
        shift.append(2 * (big - ell))
        if k < 2:
            for nr in (0, 1):
                n = nr + 2 * big + 1
                miss = max(miss, abs(strength(nr, big) - n * (n + 1) / 2))
    return miss, shift


def segment(n):
    """W8: n steps of flux on a sphere. The lowest states of a charge with no spin, counted from the sphere's own
    spectrum (l = n/2, 2 l + 1 of them), and the whole points of a segment of length n; the segment's form has
    residues 1 and -1 for any n"""
    x, a, b = sp.symbols("x a b")
    form = (b - a) / ((x - a) * (b - x))
    return n + 1, len(range(0, n + 1)), (sp.residue(form, x, a), sp.residue(form, x, b))


def near_density():
    """W9: our plane's energy beside a small hole at the origin (Schwarzschild in five dimensions), outside its
    horizon, less the flat plane's; our plane as y(r, z), sin u = tanh z. The horizon's edge is smoothed over 0.06
    r_h^2"""
    if "near" not in MUT.setdefault("cache", {}):
        y, p, q, r, z, a, rh, k, de = v = sp.symbols("y p q r z a rh k de")
        big = r * r + y * y
        x = (big - rh ** 2) / de
        out = []
        for far in (False, True):
            full_ = sp.Integer(1) if far else 1 / (1 + sp.exp(-x))
            red = rh ** 2 / big ** 2 if far else rh ** 2 / (rh ** 2 + de * sp.log(1 + sp.exp(x))) / (big + de / 20)
            e = r * r / sp.cosh(z) ** 2 / 4 * (full_ * ((1 + p * p - red * (y - r * p) ** 2) / (a * q)
                                                        + a * q * (1 + k * k / r ** 4)) - 2)
            w = (y, p, q)
            out.append(sp.lambdify(v, [e] + [sp.diff(e, i) for i in w] + [sp.diff(e, w[i], w[j]) for i in range(3)
                                                                          for j in range(i, 3)], "numpy", cse=True))
        MUT["cache"]["near"] = out
    return MUT["cache"]["near"]


def near(a, rh, steps, d, n=48, nz=20, far=12.0):
    """W9: the energy with the hole d off our plane, in 4 pi sigma r0^3, with position 2's share of the pull (671:
    pi/24 r_h^2)"""
    f, g = near_density()
    de, r = 0.06 * rh * rh, far * np.sinh(4.5 * np.linspace(0, 1, n + 1)) / math.sinh(4.5)
    r[0] = 1e-4
    z = 6 * np.sinh(1.5 * np.linspace(-1, 1, nz + 1)) / math.sinh(1.5)
    m = Grid(r, z)
    x, zz = [q.ravel() for q in np.meshgrid(r, z, indexing="ij")]
    v = d + (x * x + 1e-6) / np.sqrt(1 + x ** 4) * zz / a
    v[n * m.nz:] = d + z / a
    free = np.arange(n * m.nz)

    def energy(v, more=True):
        e, parts, l = 0.0, [], v[m.cell]
        for rr, zq, s, fx, fz, w in m.pts:
            y, p, q = l @ s, (l * fx).sum(1), (l * fz).sum(1)
            if q.min() <= 0:
                return np.inf, None
            out = (rr * rr + y * y - rh * rh) / de > 200
            near_, far_ = f(np.where(out, 0, y), p, q, np.where(out, rh, rr), zq, a, rh, steps, de), g(
                y, p, q, rr, zq, a, rh, steps, de)
            o = [np.where(out, i, j) for i, j in zip(far_, near_)]
            e += float((w * o[0]).sum())
            if more:
                d2 = np.stack([o[4], o[5], o[6], o[5], o[7], o[8], o[6], o[8], o[9]], 1).reshape(-1, 3, 3)
                parts.append((w, np.stack(o[1:4], 1), d2, np.stack([np.broadcast_to(s, fx.shape), fx, fz], 1)))
        return (e, parts) if np.isfinite(e) else (np.inf, None)
    lam = 0.0
    e, parts = energy(v)
    for _ in range(60):
        k, h = m.add(parts, m.n)
        dg, good = sps.diags(np.abs(h.diagonal()) + 1e-12), False
        for _ in range(16):
            s, fall = step((h + lam * dg).tocsc(), k, free)
            if fall > 0:
                for t in (1, 0.5, 0.2, 0.05):
                    if energy(v + t * s, False)[0] < e - 1e-4 * t * fall:
                        good = True
                        break
                if good or fall < 1e-9:
                    break
            lam = max(5 * lam, 1e-3)
        if not good:
            break
        v, lam = v + t * s, lam / 8 if lam > 1e-6 else 0.0
        e, parts = energy(v)
    return e + steps ** 2 / (2 * far) - math.pi / 24 * rh * rh * d


def hole(n_bits):
    """the hole of a README in r0, a unit of energy over its heat, and the ln of the tries its write gives it to
    leave"""
    sigma = hc.SIGMA / (HB * C)
    r0 = math.sqrt(math.sqrt(math.pi / ALPHA) / (4 * math.pi * math.sqrt(sigma)))
    h = hc.hole(n_bits)
    return h["rh"] / r0, tev(1.0) * 1e12 * EV / h["heat"], math.log(0.15 * hc.WRITE * n_bits)


def compute(live=True):
    text = " ".join((el._item(677) + el._item(678)).split())
    a, lp = ratio(), Loop(24)
    with open(os.path.join(HERE, "data", "magnetic_weight.json"), encoding="utf-8") as f:
        saved = json.load(f)
    o = {"words": all(w in text for w in WORDS), "exact": exact(), "a": a,
         "weight": {g: (ratio(g), *weight(ratio(g))) for g in (0.1, 1.0, 10.0, 100.0)}, "fine": weight(a, 100)[0],
         "thin": lp.barrier(1.15, 30.0), "thick": {b: lp.barrier(b, a) for b in (1.15, 1.3, 1.5, 1.67)}, "saved": saved,
         "tries": [tries(1.15, s) for s in (hc.hole(hc.BODY)["write"], *mr.writes(hc.BODY))],
         "swing": tries(1.67, 1e6 * hc.hole(hc.BODY)["clock"])}
    if live:
        rh, u, need = hole(hc.README)
        o.update({"full": full(1.15, 1.33, a), "unit": unit(), "order": {q: madelung(q) for q in (0.0, 0.5, 1.0)},
                  "segment": segment(3), "small": ([near(a, rh, 1, d, 36, 16) for d in (0.0, 1.2)], u, need),
                  "free": near(a, 0.02, 1, 1.0)})
    return o


def checks(o):
    r = [("W0", "read", "M's words 677 and 678", o["words"])]
    r.append(("W1", "computed, exact",
              "light's equation leaves %s, whatever our plane does; the energy over its floor leaves %s"
              % o["exact"], o["exact"] == (0, 0)))
    w = o["weight"]
    r.append(("W2", "computed, exact",
              "no charge weighs less than %.5f, or %.0f TeV at the largest l; none more than that and %.4f/a^2"
              % (THIN, tev(THIN), MORE), all(THIN < v[1] < v[2] and abs(v[2] - THIN - MORE / v[0] ** 2) < 2e-3
                                             for v in w.values()) and abs(tev(THIN) - 384.2) < 0.2))
    r.append(("W3", "computed", "with our plane's thickness: " + "; ".join("strength %g, a %.3f, %.4f = %.0f TeV" % (
        g, v[0], v[1], tev(v[1])) for g, v in w.items()) + "; finer %.4f (AGENT, blind: 1.4601)" % o["fine"],
              abs(o["fine"] - 1.4601) < 4e-4 and abs(tev(w[1.0][1]) - 454) < 1.5))
    t, k = o["thin"], o["thick"]
    r.append(("W4", "computed",
              "what holds back a torn-out pair at a resting body's hole: %.0f on a thin plane, %.0f with thickness if "
              "the flux is alike at every depth (AGENT, blind: 73; 124)" % (t[0], k[1.15][0]), abs(t[0] - 73.8) < 1
              and abs(k[1.15][0] - 124) < 1))
    s = o["saved"]["full"]
    best = max(x["full"] for x in s if x["b"] == 1.15 and x["n"] >= 18)
    r.append(("W4", "computed, numerical", "with nothing left out %.0f; at fields of %s sigma %s" % (best, ", ".join(
        "%.2f" % (x["b"] ** 2 / 2) for x in s if x["b"] > 1.15 and x["a"] < 1.5), ", ".join(
            "%.0f" % x["full"] for x in s if x["b"] > 1.15 and x["a"] < 1.5)),
              110 < best < 118 and t[0] < best < k[1.15][0]))
    n = o["tries"]
    r.append(("W5", "estimate",
              "a body's write asks for %.0f, or %.0f to %.0f if the lines carry its heat; one swing %.0f" % (
        n[0], min(n[1:]), max(n[1:]), o["swing"]), best > n[0] + 15 and k[1.67][0] * 0.85 > o["swing"]))
    if "full" not in o:
        return r
    r.append(("W4", "computed, numerical", "a coarse run now: %.1f, and %.1f with depth" % o["full"],
              o["full"][1] < o["full"][0] and abs(o["full"][1] - 117.0) < 1))
    r.append(("W6", "computed; READ",
              "the smallest charge the known particles allow, weighed at 10 TeV, is %.3f of the simple one"
              % o["unit"], abs(o["unit"] - 1.047) < 0.01))
    m = o["order"]
    r.append(("W7", "computed",
              "with no magnetic charge the rows n + l are level to %.0e; with half a unit the row's members move by "
              "%s, with one %s: the smallest l always first" % (m[0.0][0], ", ".join("%.3f" % q for q in m[0.5][1]),
                                                              ", ".join("%.3f" % q for q in m[1.0][1])),
              max(v[0] for v in m.values()) < 1e-4 and max(map(abs, m[0.0][1])) < 1e-12
              and all(list(v[1]) == sorted(v[1]) and v[1][0] < 0 for q, v in m.items() if q)))
    g = o["segment"]
    ends = [sp.simplify(q) for q in g[2]]
    r.append(("W8", "computed, exact",
              "3 steps: %d lowest states, %d whole points on the segment, its form's ends %s and %s" % (
        g[0], g[1], *ends), g[0] == g[1] and set(ends) == {1, -1}))
    (e0, e1), u, need = o["small"]
    r.append(("W9", "computed, numerical",
              "far from any hole the same solver gives %.4f; the example README's hole with one step is held "
              "by %.1f of its heat, and its write asks for %.1f" % (o["free"], (e1 - e0) * u, need),
              abs(o["free"] - 1.4603) < 2e-3 and abs((e1 - e0) * u - 30) < 0.6 and need > (e1 - e0) * u))
    rows = o["saved"]["near"]
    ok = [x for x in rows if x["held"] > x["asks"] + 2.5]
    r.append(("W9", "computed, numerical", "held: " + "; ".join("%.1e bits, %d step%s: %.0f against %.0f" % (
        x["bits"], x["steps"], "" if x["steps"] == 1 else "s", x["held"], x["asks"]) for x in rows)
              + " (AGENT, blind, for the example: 29 against 34)",
              len(ok) == len(rows) - 1
              and min(x["bits"] for x in ok) < 4.4e15))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """half a step on the ring: the barrier must then miss"""
    MUT["half"] = True
    try:
        bad = [x[0] for x in checks(compute(live=False)) if not x[3]]
    except Exception as x:
        bad = [type(x).__name__]
    MUT.pop("half")
    print("  [%s] half: %s" % ("caught" if bad else "MISSED", ", ".join(bad)))
    print("mutants: %d/1" % bool(bad))
    return bool(bad)


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
