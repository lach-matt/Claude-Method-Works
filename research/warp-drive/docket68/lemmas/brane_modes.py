#!/usr/bin/env python3
"""brane_modes.py -- item 698, the solver: disturbances at rest of a hole on our plane, alike and opposite on the two
sides, round on our plane (l = 0) or not (l = 1, 2, ...).  odd_motion.py uses its results.

The hole is Figueras and Wiseman's (1105.2558, READ) in their chart, solved here by corridor_p2's equations on a grid in
r^2 and x^2 that leaves out r = 0 and x = 0: smoothness in the squares does the work of the conditions there.  Units:
the bulk's bend l = 1, so R_ab = -4 g_ab.

A disturbance h_ab with the shape of a harmonic of degree l is put through Delta_L h = -box h - 2 R_acbd h^cd, the hole
being its own reference, with the metric's own Christoffel symbols and curvature at every node.  It can be given growth
in time at a set rate, and then a level at 0 would be a disturbance that grows so.  At our plane:
  alike on the two sides     the bend of each direction stays the metric (Israel), h_xa = 0 and xi^x = 0;
  opposite on the two sides  the plane's own metric does not change, h_ab = 0 along it, and xi = 0,
where xi_a = nabla^b h_ab - d_a h/2.  A level is a true one if its xi is next to nothing; the rest are artefacts of the
coordinates.  A level at 0 would be a disturbance that stays put, where a slide could begin.

  S1 (computed, to rounding) The curvature code on Tangherlini's hole in the same chart: R_ab = 0 and the known
     R_abcd R^abcd.
  S2 (computed, numerical) One hole solved now on a coarse grid, against the stored finer ones, at rest and with growth.
  S3 (computed, to rounding) A growing disturbance with a known answer: Delta_L (D_a D_b q) = D_a D_b (-box q).

data/brane_modes.json holds seven sizes at rest and data/brane_growth.json three sizes with growth, on the finer grids
(python3 brane_modes.py --write, some ten minutes).
python3 brane_modes.py [--selftest | --mutants | --write]
"""
import copy
import json
import math
import os
import sys

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import corridor_p2 as cp  # noqa: E402

MUT = {}
DATA = os.path.join(HERE, "data", "brane_modes.json")
GROWTH = os.path.join(HERE, "data", "brane_growth.json")
JOBS = ((0.12, 16, 13, 12), (0.25, 14, 13, 12), (0.5, 14, 13, 12), (1, 14, 14, 13), (2, 16, 12, 16), (4, 18, 11, 20),
        (8, 20, 11, 22))                                          # b, the first solve's grid, then the grid in r^2, x^2
GROW_JOBS = ((1, 12, 11, 10, 18), (0.25, 14, 13, 12), (1, 14, 14, 13), (4, 18, 11, 20))
rho, x, th = sp.symbols("rho x theta", positive=True)
b = sp.Symbol("b", positive=True)
COORD = (None, rho, x, th, None)
TH0 = 0.7                                                         # any angle will do: each harmonic is taken out exactly
PLACES = ((0, 0), (0, 1), (0, 2), (0, 3), (1, 1), (1, 2), (1, 3), (2, 2), (2, 3), (3, 3), (4, 4))


def radau(n):
    """n nodes on (0, 1] with 1 and without 0, and the derivative there"""
    y = (1 + np.cos(2 * np.pi * np.arange(n) / (2 * n - 1))) / 2
    c = np.array([np.prod([4 * (y[i] - y[j]) for j in range(n) if j != i]) for i in range(n)])
    d = np.array([[c[i] / c[j] / (y[i] - y[j]) if i != j else 0 for j in range(n)] for i in range(n)])
    return y, d - np.diag(d.sum(axis=1))


class Open(cp.Solver):
    """corridor_p2's equations on the open grid"""
    def __init__(self, nr, nx):
        (self.rh, dr), (self.y, dx) = radau(nr), radau(nx)
        i, j = np.eye(nr), np.eye(nx)
        rr, yy = np.meshgrid(self.rh, self.y, indexing="ij")
        self.rho, self.yg = rr.ravel(), yy.ravel()
        self.rg, self.xg, self.n = np.sqrt(self.rho), np.sqrt(self.yg), rr.size
        e = {"": np.kron(i, j), "r": np.kron(dr, j), "y": np.kron(i, dx), "rr": np.kron(dr @ dr, j),
             "ry": np.kron(dr, dx), "yy": np.kron(i, dx @ dx)}
        p, q = 2 * self.rg[:, None], 2 * self.xg[:, None]
        self.E = e
        self.D = {"": e[""], "_X": p * e["r"], "_u": q * e["y"], "_XX": 2 * e["r"] + p ** 2 * e["rr"],
                  "_Xu": p * q * e["ry"], "_uu": 2 * e["y"] + q ** 2 * e["yy"]}
        far, plane, no = self.rg > 1 - 1e-12, self.xg > 1 - 1e-12, np.zeros(self.n, bool)
        self.c = cp.compiled()
        self.mask = {"dir": far, "brane": plane & ~far, "inner": ~(far | plane), "horizon": no, "axis": no, "c_ha": no,
                     "c_hb": no}

    def start(self, s, u):
        """corridor_p2's own solution, taken over in even powers only"""
        n, ch = s.N, np.polynomial.chebyshev.chebvander
        m = [ch(2 * out - 1, n // 2 + 2) @ np.linalg.pinv(ch(2 * at ** 2 - 1, n // 2 + 2))
             for at, out in ((s.r, self.rh), (s.x, self.y))]
        return np.concatenate([(m[0] @ u[k * s.n:(k + 1) * s.n].reshape(n + 1, n + 1) @ m[1].T).ravel()
                               for k in range(6)])

    def settle(self, u, p, tol=1e-9, tries=12):
        """Newton without the field's row (no charge here)"""
        m = 5 * self.n
        for _ in range(tries):
            res, jac = self.residual(u, p)
            if np.abs(res[:m]).max() < tol:
                break
            u = u.copy()
            u[:m] -= np.linalg.solve(jac[:m, :m], res[:m])
        return u


def tensors(g, first=None):
    """a symbolic 5 by 5 matrix with its first and second derivatives, in one flat list"""
    d1 = [[[sp.diff(g[i, j], c) if c is not None else 0 for c in COORD] for j in range(5)] for i in range(5)]
    d2 = [[[[sp.diff(d1[i][j][c], e) if e is not None else 0 for e in COORD] for c in range(5)] for j in range(5)]
          for i in range(5)]
    r = range(5)
    flat = ([g[i, j] for i in r for j in r] + [d1[i][j][c] for i in r for j in r for c in r]
            + [d2[i][j][c][e] for i in r for j in r for c in r for e in r])
    return [sp.sympify(v).subs(first or []) for v in flat]


def fill(values, n):
    v = np.array([np.broadcast_to(np.asarray(q, float), (n,)) for q in values])
    return v[:25].reshape(5, 5, n), v[25:150].reshape(5, 5, 5, n), v[150:].reshape(5, 5, 5, 5, n)


def geometry(g, dg, ddg):
    """the inverse, Christoffel symbols, their derivatives, R^a_bcd and R_ab; the last index is the node"""
    es = np.einsum
    gi = np.moveaxis(np.linalg.inv(np.moveaxis(g, -1, 0)), 0, -1)
    low = 0.5 * (dg + np.transpose(dg, (0, 2, 1, 3)) - np.transpose(dg, (2, 0, 1, 3)))
    dlow = 0.5 * (ddg + np.transpose(ddg, (0, 2, 1, 3, 4)) - np.transpose(ddg, (2, 0, 1, 3, 4)))
    up = es("aen,ebcn->abcn", gi, low)
    dgi = -es("aen,efdn,fbn->abdn", gi, dg, gi)
    dup = es("aedn,ebcn->abcdn", dgi, low) + es("aen,ebcdn->abcdn", gi, dlow)
    rie = (es("adbcn->abcdn", dup) - es("acbdn->abcdn", dup) + es("acen,edbn->abcdn", up, up)
           - es("aden,ecbn->abcdn", up, up))
    return gi, up, dup, rie, es("abadn->bdn", rie)


def operator(geo, g, h, dh, ddh):
    """Delta_L h_ab and xi_a = nabla^b h_ab - d_a h/2, from h and its derivatives at the nodes"""
    es, (gi, up, dup, rie, _) = np.einsum, geo
    one = dh - es("edan,ebn->abdn", up, h) - es("edbn,aen->abdn", up, h)
    two = (ddh - es("edacn,ebn->abdcn", dup, h) - es("edan,ebcn->abdcn", up, dh) - es("edbcn,aen->abdcn", dup, h)
           - es("edbn,aecn->abdcn", up, dh) - es("ecdn,aben->abdcn", up, one) - es("ecan,ebdn->abdcn", up, one)
           - es("ecbn,aedn->abdcn", up, one))
    lifted = es("cen,dfn,efn->cdn", gi, gi, h)
    out = -es("cdn,abdcn->abn", gi, two) - 2 * es("aen,ecbdn,cdn->abn", g, rie, lifted)
    return out, es("bdn,abdn->an", gi, one) - 0.5 * es("bcn,bcan->an", gi, one)


def timed(z, dz, ddz, grow):
    """z exp(grow t) with its derivatives in time put in, at t = 0"""
    dh, ddh = dz.copy(), ddz.copy()
    dh[:, :, 0] += grow * z
    ddh[:, :, 0, 0] += 0 if MUT.get("frozen") else grow ** 2 * z
    ddh[:, :, 0] += grow * dz
    ddh[:, :, :, 0] += grow * dz
    return z, dh, ddh


def shapes(l, rate=0):
    """the pieces of a disturbance of degree l: name, tensor, and whether it lies along our plane.  Each has a weight
    that leaves a smooth function of r^2 and x^2.
    rate: growth like exp(rate t/2), t/2 being the hole's own time.  Near the
    hole r and t are like the two directions of a flat plane, and the pieces are taken along dw and its mirror, w =
    r exp(t/2)"""
    n, f, r = sp.nsimplify(rate), 1 - rho, sp.sqrt(rho)
    w = (b * f / (f + b * (1 - x ** 2))) ** 2
    y = sp.legendre(l, sp.cos(th))
    y1, y2 = sp.diff(y, th), sp.diff(y, th, 2) + sp.Rational(l * (l + 1), 2) * y
    p = {0: dict(s=0, sx=1, xx=0, trace=2), 1: dict(s=1, sx=0, xx=1, trace=3, sh=1, xh=2)}.get(
        l, dict(s=l, sx=l - 1, xx=l - 2, trace=l, sh=l, xh=l - 1, shear=l))
    dr, dx, dh = sp.Matrix([0, 1, 0, 0, 0]), sp.Matrix([0, 0, 1, 0, 0]), sp.Matrix([0, 0, 0, 1, 0])

    def both(u, v):
        return (u * v.T + v * u.T) / 2
    if n:
        e = {q: sp.Matrix([q * rho, 1 / f ** 2, 0, 0, 0]) / (2 * r) for q in (1, -1)}
        out = [("s%+d%+d" % (q, k), both(e[q], e[k]) * x ** p["s"] * r ** abs(n - q - k) * y * w, True)
               for q, k in ((1, 1), (1, -1), (-1, -1))]
        for q in (1, -1):
            c = w / f * r ** abs(n - q)
            out.append(("%+dx" % q, both(e[q], dx) * c * x ** p["sx"] * y, False))
            if l:
                out.append(("%+dh" % q, both(e[q], dh) * c * x ** p["sh"] * y1, True))
    else:
        out = [("tt", sp.diag(rho * w * x ** p["s"] * y, 0, 0, 0, 0), True),
               ("rr", both(dr, dr) * w / (rho * f ** 4) * x ** p["s"] * y, True),
               ("rx", both(dr, dx) * w / f ** 3 * x ** p["sx"] * y, False)]
        if l:
            out.append(("rh", both(dr, dh) * w / f ** 3 * x ** p["sh"] * y1, True))
    c, s2 = w / f ** 2 * r ** n, sp.sin(th) ** 2
    out += [("xx", both(dx, dx) * c * x ** p["xx"] * y, False),
            ("trace", sp.diag(0, 0, 0, 1, s2) * c * x ** p["trace"] * y, True)]
    if l:
        out.append(("xh", both(dx, dh) * c * x ** p["xh"] * y1, False))
    if l > 1:
        out.append(("shear", sp.diag(0, 0, 0, 1, -s2) * c * x ** p["shear"] * y2, True))
    at = {th: TH0}
    return out, (float(y.subs(at)), float(sp.sympify(y1).subs(at)))


def metric(exact=False):
    """the hole's metric with its five functions left open; exact: without the bulk's bend, for Tangherlini"""
    f, gx = 1 - rho, 2 - x ** 2
    w = sp.Integer(1) if exact else (b * f / (f + b * (1 - x ** 2))) ** 2
    t, a, bb, ff, s = fun = [sp.Function(k)(rho, x) for k in "TABFS"]
    g = sp.zeros(5, 5)
    g[0, 0], g[1, 1], g[2, 2] = -w * rho * t, w * a / (rho * f ** 4), 4 * w * bb / (f ** 2 * gx)
    g[1, 2] = g[2, 1] = w * x * ff / (2 * f ** 3)
    g[3, 3] = w * x ** 2 * gx * s / f ** 2
    g[4, 4] = g[3, 3] * sp.sin(th) ** 2
    swap = []
    for k, q in zip("TABFS", fun):
        swap += [(d, sp.Symbol(k + n)) for n, d in (
            ("xx", sp.diff(q, x, 2)), ("rx", sp.diff(q, rho, x)), ("rr", sp.diff(q, rho, 2)), ("x", sp.diff(q, x)),
            ("r", sp.diff(q, rho)), ("", q))]
    return sp.lambdify([rho, x, th, b] + [v for _, v in swap], tensors(g, swap), "numpy", cse=True)


class Hole:
    def __init__(self, bt, first, nr, nx, exact=False):
        o, p = Open(nr, nx), dict(bt=float(bt), mu=0.0, lam=0.0)
        if exact:                                                 # Tangherlini: T = (2 - r^2)/4, A = 1/(2 - r^2)
            fun = [(2 - o.rho) / 4, 1 / (2 - o.rho), 1 + 0 * o.rho, 0 * o.rho, 1 + 0 * o.rho]
        else:
            s = cp.Solver(first)
            u = s.guess(p)
            for q in ([] if bt <= 3 else np.geomspace(2, bt, 4)[:-1]):
                u, _ = s.solve(u, dict(p, bt=q), tol=1e-9)
            u = o.settle(o.start(s, s.solve(u, p, tol=1e-9)[0]), p)
            fun = [u[m * o.n:(m + 1) * o.n] for m in range(5)]
            fit = np.polynomial.chebyshev                         # the hole's radius along our plane, from S at r = 0
            self.wide = bt * math.sqrt(fit.chebval(-1, fit.chebfit(2 * o.rh - 1, fun[4].reshape(nr, nx)[:, 0],
                                                                   nr - 1)))
        self.b, self.o, self.exact = float(bt), o, exact
        self.jets = [[2 * o.E["y"] @ v + 4 * o.yg * (o.E["yy"] @ v), 2 * o.xg * (o.E["ry"] @ v), o.E["rr"] @ v,
                      2 * o.xg * (o.E["y"] @ v), o.E["r"] @ v, v] for v in fun]
        self.geometry()

    def geometry(self):
        o = self.o
        self.keep = k = np.where(o.rho < 1 - 1e-12)[0]
        self.g, self.dg, ddg = fill(metric(self.exact)(
            o.rho[k], o.xg[k], TH0, self.b, *[q[k] for jet in self.jets for q in jet]), len(k))
        self.geo = geometry(self.g, self.dg, ddg)

    def at(self, z):
        """a symbolic tensor and its derivatives at the nodes"""
        k = self.keep
        return fill(sp.lambdify([rho, x, th, b], tensors(z), "numpy", cse=True)(
            self.o.rho[k], self.o.xg[k], TH0, self.b), len(k))

    def fine(self, nr):
        """the same hole on a grid in r and not r^2, where growth in half steps is smooth as well"""
        old, new, fit = self.o, copy.copy(self.o), np.polynomial.chebyshev.chebvander
        r, dr = radau(nr)
        nx, m = len(old.y), len(old.rh)
        i, j, dr, dx = np.eye(nr), np.eye(nx), dr / (2 * r[:, None]), radau(nx)[1]
        carry = np.kron(fit(2 * r ** 2 - 1, m - 1) @ np.linalg.inv(fit(2 * old.rh - 1, m - 1)), j)
        rr, yy = np.meshgrid(r ** 2, old.y, indexing="ij")
        new.rho, new.yg, new.n = rr.ravel(), yy.ravel(), rr.size
        new.xg = np.sqrt(new.yg)
        new.E = {"": np.kron(i, j), "r": np.kron(dr, j), "y": np.kron(i, dx), "rr": np.kron(dr @ dr, j),
                 "ry": np.kron(dr, dx), "yy": np.kron(i, dx @ dx)}
        out = copy.copy(self)
        x_ratio = new.xg.reshape(nr, nx) / old.xg.reshape(m, nx)[0]
        assert np.allclose(x_ratio, 1)
        out.o, out.jets = new, [[carry @ q for q in jet] for jet in self.jets]
        out.geometry()
        return out

    def matrix(self, l, opposite, rate=0):
        """Delta_L on the inner nodes, the rows at our plane and far away solved for; keeps what is needed to judge"""
        o, keep, g, grow = self.o, self.keep, self.g, float(rate) / 2
        parts, (y0, y1) = shapes(l, rate)
        n, nk, x2 = o.n, len(keep), 2 * o.xg[:, None]
        big = np.zeros((len(parts) * n,) * 2)
        self.xi, self.h = np.zeros((4, nk, len(big))), np.zeros((5, 5, nk, len(big)))
        e = o.E
        slope = {(): e[""], (1,): e["r"], (2,): x2 * e["y"], (1, 1): e["rr"], (1, 2): x2 * e["ry"],
                 (2, 2): 2 * e["y"] + x2 ** 2 * e["yy"]}
        plane, out = np.abs(o.yg[keep] - 1) < 1e-12, 1 / np.sqrt(g[2, 2])
        field = [self.at(z) for _, z, _ in parts]
        size = np.sqrt(np.abs(g[range(5), range(5)]))             # a tensor is read back into the pieces by its entries
        size = size[:, None] * size[None]
        read = np.array([[q[0][i, k] / size[i, k] for q in field] for i, k in PLACES]).transpose(2, 0, 1)
        most = np.abs(read).max(axis=1, keepdims=True)
        read = np.linalg.pinv(read / most) / most.transpose(0, 2, 1)

        def split(t):
            return np.einsum("npk,kn->pn", read, np.array([t[i, k] / size[i, k] for i, k in PLACES]))
        gauge = {"rx": (1, y0), "+1x": (1, y0), "-1x": (0, y0), "xx": (2, y0), "xh": (3, y1)}
        for m, (z, dz, ddz) in enumerate(field):
            col = slice(m * n, (m + 1) * n)
            for way, mat in slope.items():
                h, dh, ddh = np.zeros_like(z), np.zeros_like(dz), np.zeros_like(ddz)
                if way == ():
                    h, dh, ddh = timed(z, dz, ddz, grow)
                elif len(way) == 1:
                    dh[:, :, way[0]] = z
                    ddh[:, :, way[0], :] += dz
                    ddh[:, :, :, way[0]] += dz
                    ddh[:, :, 0, way[0]] += grow * z
                    ddh[:, :, way[0], 0] += grow * z
                else:
                    ddh[:, :, way[0], way[1]] += z
                    if way[0] != way[1]:
                        ddh[:, :, way[1], way[0]] += z
                box, xi = operator(self.geo, g, h, dh, ddh)
                inner, own, mat = split(box), split(h), mat[keep]
                if opposite and not MUT.get("mirror"):
                    edge = [own[q] if k[2] else xi[gauge[k[0]][0]] / gauge[k[0]][1] for q, k in enumerate(parts)]
                else:
                    bend = split(0.5 * out * (dh[:, :, 2] - dh[:, 2, :] - np.transpose(dh[:, 2, :], (1, 0, 2))
                                              - 0.5 * h[2, 2] / g[2, 2] * self.dg[:, :, 2]) - h)
                    edge = [bend[q] if k[2] else xi[2] / y0 if k[0] == "xx" else own[q] for q, k in enumerate(parts)]
                self.xi[:, :, col] += xi[:4, :, None] * mat[None]
                if way == ():
                    self.h[:, :, :, col] += h[..., None] * mat
                for q in range(len(parts)):
                    big[q * n + keep, col] += np.where(plane, edge[q], inner[q])[:, None] * mat
        far, wall, rim = np.where(o.rho > 1 - 1e-12)[0], np.where(o.yg > 1 - 1e-12)[0], np.zeros(len(big), bool)
        for q in range(len(parts)):
            big[q * n + far] = 0
            big[q * n + far, q * n + far] = 1
            rim[q * n + far] = rim[q * n + wall] = True
        lift = np.linalg.solve(big[np.ix_(rim, rim)], -big[np.ix_(rim, ~rim)])
        return big[np.ix_(~rim, ~rim)] + big[np.ix_(~rim, rim)] @ lift, lift, rim

    def levels(self, l, opposite, count=5, rate=0):
        """the lowest levels of Delta_L (l = 1), with the size of xi and of the trace over the disturbance's own size"""
        mat, lift, rim = self.matrix(l, opposite, rate)
        w, v = np.linalg.eig(mat)
        gi, plus, out = self.geo[0], np.abs(self.geo[0]), []
        for q in np.argsort(w.real)[:count]:
            full = np.zeros(len(rim), complex)
            full[~rim], full[rim] = v[:, q], lift @ v[:, q]
            h, xi = np.einsum("abnk,k->abn", self.h, full), np.einsum("ank,k->an", self.xi, full)
            own = np.abs(np.einsum("abn,acn,bdn,cdn->n", h, plus, plus, h.conj())).max()
            off = np.abs(np.einsum("an,abn,bn->n", xi, plus[:4, :4], xi.conj())).max()
            trace = np.abs(np.einsum("abn,abn->n", gi, h)).max()
            out.append([float(w[q].real), float(w[q].imag), math.sqrt(off / own) * min(self.wide, 1),
                        trace / math.sqrt(own)])
        return out


def grown(job):
    """the lowest opposite levels with growth at 1, 2 and 3 steps of the hole's own rate; for a fourth number, in half
    steps on the finer grid with that many nodes in r"""
    hole = Hole(*job[:4])
    if len(job) > 4:
        hole = hole.fine(job[4])
    kinds = [(l, q) for l in (0, 1, 2) for q in (1, 2, 3)]
    if len(job) > 4:
        kinds = [(0, q / 2) for q in range(7)] + [(1, 0.5)]
    return {"b": job[0], "grid": list(job[2:]), "wide": hole.wide,
            "levels": {"%d %g" % (l, q): hole.levels(l, True, 5, q) for l, q in kinds}}


def exact_growth(hole, grow=0.7):
    """S3: Delta_L (D_a D_b q) = D_a D_b (-box q) for any q round Tangherlini's hole; here q grows.  The worst error,
    over the size of the right side"""
    f = 1 - rho
    g = sp.diag(-rho * (2 - rho) / 4, 1 / ((2 - rho) * rho * f ** 4), 4 / (f ** 2 * (2 - x ** 2)),
                x ** 2 * (2 - x ** 2) / f ** 2, x ** 2 * (2 - x ** 2) * sp.sin(th) ** 2 / f ** 2)

    def d(q, i):
        return grow * q if i == 0 else sp.diff(q, COORD[i]) if COORD[i] is not None else sp.Integer(0)

    def own(q, i):
        return sp.diff(q, COORD[i]) if COORD[i] is not None else sp.Integer(0)

    up = [[[sp.cancel((own(g[k, i], j) + own(g[k, j], i) - own(g[i, j], k)) / g[k, k] / 2) for k in range(5)]
           for j in range(5)] for i in range(5)]
    # the logarithm's slopes of the root of -det g over g_ii
    slope = {1: 1 / rho + 1 / f - 1 / (2 - rho), 2: 2 / x - 3 * x / (2 - x ** 2), 3: sp.cos(th) / sp.sin(th)}

    def double(q):
        return sp.Matrix(5, 5, lambda i, j: d(d(q, i), j) - sum(up[i][j][k] * d(q, k) for k in range(5)))
    q = rho ** 2 * (1 - rho) * (1 + x ** 2 * sp.cos(th))
    box = sp.factor(sum((d(d(q, i), i) + slope.get(i, 0) * d(q, i)) / g[i, i] for i in range(4)))
    left = operator(hole.geo, hole.g, *timed(*hole.at(double(q)), grow))[0]
    right = -hole.at(double(box))[0]
    return float(np.abs(left - right).max() / np.abs(right).max())


def true(level, tol=0.2):
    """a level that is a disturbance and not an artefact: next to no xi, next to no trace"""
    return level[2] < tol and level[3] < 0.5


def run(job, count=5, ls=(0, 1, 2)):
    """one hole's levels, both ways; at two sizes the opposite ones of degree 3 and 4 as well"""
    hole = Hole(*job)
    kinds = [(l, o) for l in ls for o in (1, 0)] + [(l, 1) for l in (3, 4) if job[0] in (1, 2) and len(ls) == 3]
    return {"b": job[0], "grid": list(job[2:]), "wide": hole.wide,
            "levels": {"%d %s" % (l, "opposite" if o else "alike"): hole.levels(l, o, count) for l, o in kinds}}


def compute(live=True):
    t = Hole(1, 0, 12, 9, exact=True)
    gi, _, _, rie, ric = t.geo
    es = np.einsum
    low = es("aen,ebcdn->abcdn", t.g, rie)
    square = es("abcdn,abcdn->n", low, es("bfn,cgn,dhn,ebcdn->efghn", gi, gi, gi, rie))
    f = 1 - t.o.rho[t.keep]
    o = {"growth": exact_growth(t), "ricci": math.sqrt(np.abs(es("abn,cdn,acn,bdn->n", ric, ric, gi, gi)).max()),
         "square": float(np.abs(square / (72 * f ** 8) - 1)[f > 0.05].max())}
    if live:
        hole = Hole(1, 12, 9, 8)
        o["wide"], o["now"] = hole.wide, [hole.levels(l, True, 1, q)[0][0] for l, q in ((0, 0), (1, 0), (0, 1))]
        with open(DATA, encoding="utf-8") as h:
            rest = next(r for r in json.load(h) if r["b"] == 1)["levels"]
        with open(GROWTH, encoding="utf-8") as h:
            grew = next(r for r in json.load(h) if r["b"] == 1 and len(r["grid"]) == 2)["levels"]
        o["saved"] = [rest["0 opposite"][0][0], rest["1 opposite"][0][0], grew["0 1"][0][0]]
    return o


def checks(o):
    r = [("S1", "computed, to rounding", "Tangherlini's hole in this chart: R_ab at most %.0e, R_abcd R^abcd right to "
          "%.0e" % (o["ricci"], o["square"]), o["ricci"] < 1e-6 and o["square"] < 1e-6),
         ("S3", "computed, to rounding", "a growing disturbance with a known answer, right to %.0e" % o["growth"],
          o["growth"] < 1e-6)]
    if "now" in o:
        r.append(("S2", "computed, numerical", "a hole %.2f l wide, now and on the finer grid: opposite, round %.2f and "
                  "%.2f; not round %.2f and %.2f; growing by one step %.2f and %.2f" % (
                      o["wide"], *[q for pair in zip(o["now"], o["saved"]) for q in pair]),
                  all(abs(a / c - 1) < 0.15 for a, c in zip(o["now"], o["saved"]))))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for q in r if q[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """mirror: put back for the opposite part, so its round levels are the alike ones, with one below nothing; frozen:
    the growth's own push, the second derivative in time, left out"""
    caught = 0
    for m, tag in (("mirror", "S2"), ("frozen", "S3")):
        MUT[m] = True
        bad = [q[0] for q in checks(compute(live=m == "mirror")) if not q[3]]
        MUT.clear()
        caught += tag in bad
        print("  [%s] %s: %s" % ("caught" if tag in bad else "MISSED", m, ", ".join(bad)))
    print("mutants: %d/2" % caught)
    return caught == 2


if __name__ == "__main__":
    if "--write" in sys.argv:
        import multiprocessing
        with multiprocessing.get_context("spawn").Pool(3) as pool:
            for work, jobs, name in ((run, JOBS, DATA), (grown, GROW_JOBS, GROWTH)):
                rows = pool.map(work, jobs, chunksize=1)
                with open(name, "w", encoding="utf-8") as out_file:
                    json.dump(rows, out_file)
        sys.exit(0)
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
