#!/usr/bin/env python3
"""check_776.py -- second reader of MOVED-776 (light here, light there, tied by gravity in magnetic lines).

Own code from the laws; nothing of moved_776.py is imported.  Units: hbar = c = 1, the README's radius r_h = 1, so
8 G5 E = 3 pi; l the bulk's reach; w a colour (the README's: 1.03); b the lines' strength on Born and Infeld's law.
READ: l, r_h, a pole's weight, the neck's bill (the record); the slowing by known charges in strong lines, n = 1 +
alpha/(6 pi) for one kind (hep-th/0307214, eq. 30); the field that restores the electroweak order (2206.14008).
Assumed: the lines fill a round street evenly; light in it is one number (good to some b^2); hypercharges as known.

  N1  light's stress on 676's law from the inverse of (metric + field), its tie to gravity, and the page's length
  N2  a street of finite width: light half outside, 1.7 times longer at the page's width, 15 E at best; with walls 3.3
  N3  the same by a grid in (radius, depth), light and gravity solved together
  N4  a round bundle's lines outside weigh as much as inside; what holds it at rest weighs as much as both
  N5  let go, the bundle is gone long before light has run through
  N6  known charges slow light too: b^2 + 0.006.  What that does to the page's rows
  N7  weak lines (the page's M9): how many turns light then falls behind gravity's wave
  N8  how alike the lines on the two sheets must be
  N9  a taper swept over ten J each way still leaves some in 100 behind, for its ends are cut off
  N10 all that arrives has passed the middle of the strip as gravity's flow
  N11 light also shakes its sheet, but out of step, so next to nothing goes that way
  N12 the G law isn't why it works: plain gravity gives the same turn, and f changes the length and not the weight
  N13 numbers beside each other: what is in between, the neck's bill, the swing that is light's own in such lines
  N14 the bundle's own pull: no hole, and the sheets are hardly drawn together

  python3 check_776.py --selftest | --mutants
"""
import math
import sys

import numpy as np
import scipy.sparse as sps
import scipy.sparse.linalg as sla
from scipy.optimize import brentq, minimize
from scipy.special import j0, j1, k0e, k1e

MUT = {}
G, C, MU0, HBC = 6.67430e-11, 299792458.0, 1.25663706212e-6, 1.973269804e-16     # HBC in GeV m
ELL, RH = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)                              # metres (READ, the record)
POLE = (57000.0, 454.0)                                                          # TeV (READ, the record)
W0 = 1.03
KNOWN = 0.006                                                                    # n^2 - 1 by known charges: see n6
XG, WG = np.polynomial.legendre.leggauss(500)


def page(b, w, D):
    """the page's length for a whole passage, in l"""
    u = 1 + b * b
    return math.pi * u * math.exp(b * w * D) / (b * (1 + u + u * u))


def weigh(area, b, L):
    """lines on both sheets inside the street, in E; half push = 3/(8 pi G5 l)"""
    return 2 * b * b / (math.sqrt(1 + b * b) + 1) * 3 / (8 * math.pi) * L * area / (3 * math.pi / 8)


def n1():
    """T^mn = -sqrt(-det(eta + F)) [(eta + F)^-1]^(mn); first order in the wave by complex step"""
    out = []
    for b in (0.1, 0.26, 1.0):
        u, w = 1 + b * b, 1.0
        k = math.sqrt(u) * w
        eta = np.diag([-1.0, 1, 1, 1]).astype(complex)
        h = 1e-20j

        def T(e, m):                                                             # E along y, B along x, light along z
            f = np.zeros((4, 4), complex)
            f[2, 0], f[0, 2], f[2, 3], f[3, 2] = e, -e, b + m, -b - m
            M = eta + f
            inv = np.linalg.inv(M)
            return -np.sqrt(-np.linalg.det(M)) * (inv + inv.T) / 2
        t = (T(-w * h, k * h)).imag / 1e-20
        kept = np.abs(w * t[0, :] - k * t[3, :]).max()                           # d_t T^0n + d_z T^3n
        low = eta.real @ t @ eta.real
        x = (low * t).sum() - np.trace(eta.real @ t) ** 2 / 3
        if MUT.get("N1"):
            x = (low * t).sum() - np.trace(eta.real @ t) ** 2 / 2 + 0.1 * b * b
        # light: (w^2/u^.5 - k^2/u^1.5)/2 + (2 pi G5 s/q) x (1 +- e) = 0, 2 pi G5 s = 3/(4 l)
        dk2 = 2 * u ** 1.5 * 2 * 0.75 / (b * w) * x                              # k+^2 - k-^2, times l, at D = 0
        out.append((kept, math.pi / (dk2 / (2 * k)) / page(b, w, 0.0) - 1))
    return out


def tie(a, b, w, D, d=0.0, wall=False):
    """round street, radius a: length (in l), dying-off rate q, share of light inside, V, and the tie I/N"""
    V = a * w * math.sqrt(b * b + d)
    if wall:
        U = 2.404825557695773
        if V <= U:
            return None
        W = math.sqrt(V * V - U * U)
    else:
        def f(x):
            y = math.sqrt(V * V - x * x)
            return x * j1(x) * k0e(y) - y * k1e(y) * j0(x)
        U = brentq(f, 1e-9, min(V, 2.404825) - 1e-13)
        W = math.sqrt(V * V - U * U)
    q, u, area = W / a, 1 + b * b, math.pi * a * a
    if wall:
        N = Nin = area * j1(U) ** 2
        top = 1.0
    else:
        top = j0(U)
        Nin = area * (1 + (j1(U) / j0(U)) ** 2)
        N = Nin + area * ((k1e(W) / k0e(W)) ** 2 - 1)
    P = 14 / a + 10 / D
    p, wp = (XG + 1) / 2 * P, WG * P / 2
    S = 2 * area * b * (U * j1(U) * j0(p * a) - p * a * j0(U) * j1(p * a)) / (U * U - (p * a) ** 2) / top
    Q = np.sqrt(p * p + q * q)
    I = (wp * p * S * S * np.exp(-Q * D) / (2 * Q)).sum() / (2 * math.pi)
    if MUT.get("N2"):
        I = Nin * b * b * math.exp(-q * D) / (2 * q)                             # as if gravity went straight over
    g = (u * u + u + 1) / u ** 1.5
    return math.pi * N / (2 * math.sqrt(w * w + q * q) * g * max(I, 1e-280)), q, Nin / N, V, I / N


def lightest(w, D, d=0.0, wall=False, b0=None):
    def f(x):
        b = b0 or math.exp(x[1])
        a = math.exp(x[0]) / (w * math.sqrt(b * b + d))
        if not (1e-3 < b < 1.4 and 0.3 < math.exp(x[0]) < 60):
            return 1e9
        t = tie(a, b, w, D, d, wall)
        return 1e9 if t is None else math.log(weigh(math.pi * a * a, b, t[0]))
    x0 = [math.log(3.0 if wall else 1.5)] + ([] if b0 else [math.log(min(1, 1 / (w * D)))])
    r = minimize(f, x0, method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-5))
    b = b0 or math.exp(r.x[1])
    a = math.exp(r.x[0]) / (w * math.sqrt(b * b + d))
    return math.exp(r.fun), b, a, tie(a, b, w, D, d, wall)


def n2():
    D = 3.8
    b = 1 / (W0 * D)
    a = 3 / (b * W0) / math.sqrt(math.pi)                                        # the page's own area
    t = tie(a, b, W0, D)
    far = tie(30 / (b * W0), b, W0, D)[0] / page(b, W0, D)
    cols = [tie(a, b, W0 * s, D)[0] / t[0] for s in (0.9, 1.1)]
    own = weigh(math.pi * a * a, b, t[0])
    return far, t[0] / page(b, W0, D), t[2], own, lightest(W0, D), lightest(W0, D, wall=True), cols


def n3(l=3000.0, R=45.0, Y=30.0, h=0.3):
    D, w = 3.8, W0
    b = 1 / (w * D)
    a = 1.693 / (b * w)
    nr, ny = int(R / h), int(Y / h)
    e = np.arange(1, nr) * h
    r = (np.arange(nr) + 0.5) * h
    off = e / np.sqrt(r[:-1] * r[1:]) / h ** 2
    dia = -(np.r_[0, e] + np.r_[e, R]) / r / h ** 2
    Lr = sps.diags([off, dia, off], [-1, 0, 1])
    e0 = np.arange(nr) * h
    inside = np.clip((np.minimum(e0 + h, a) ** 2 - e0 ** 2) / ((e0 + h) ** 2 - e0 ** 2), 0, 1)
    s = (D / 2) / h - 0.5
    c = np.zeros(ny)
    c[int(s)], c[int(s) + 1] = 1 - (s - int(s)), s - int(s)
    u = 1 + b * b
    tk = tie(a, b, w, D)
    law = 2 * (w * w + tk[1] ** 2) * (u * u + u + 1) / u ** 1.5 / l              # light to gravity, squared
    C2 = law * (1.1 if MUT.get("N3") else 1)
    top = []
    for mirror in (1, -1):
        d = -2 * np.ones(ny) / h ** 2
        d[0] += mirror / h ** 2
        Ly = sps.diags([np.ones(ny - 1) / h ** 2, d, np.ones(ny - 1) / h ** 2], [-1, 0, 1])
        H = sps.kron(Lr, sps.eye(ny)) + sps.kron(sps.eye(nr), Ly) + w * w * sps.eye(nr * ny)
        A = Lr + sps.diags(w * w * (1 + b * b * inside))
        M = sps.kron(sps.diags(math.sqrt(C2) * b * inside / math.sqrt(h)), sps.csr_matrix(c))
        T = sps.bmat([[A, M], [M.T, H]]).tocsc()
        top.append(sla.eigsh(T, k=2, sigma=w * w + tk[1] ** 2 * 1.02, which="LM", return_eigenvectors=False).max())
    return top[0] - top[1], 2 * law * tk[4], (top[0] + top[1]) / 2 - w * w, tk[1] ** 2


def n4():
    """even lines inside r < 1, a two-pole's lines outside; push along x (the lines), y, z.  Weak field."""
    r = np.exp(np.linspace(0, 12, 20001))
    f = np.linspace(0, 2 * math.pi, 721)[:-1]
    ring = lambda g: g.mean() * 2 * math.pi
    bx, by = np.cos(2 * f), np.sin(2 * f)
    rad = np.trapezoid(r ** -4 * r * r, np.log(r))
    Uin, Uout = math.pi / 2, rad * ring((bx ** 2 + by ** 2) / 2)
    if MUT.get("N4"):
        Uout *= 0.5
    px = -Uin + rad * ring((by ** 2 - bx ** 2) / 2)
    pz = Uin + Uout
    return Uout / Uin, px / Uin, pz / (Uin + Uout)


def energies():
    """E in joules at both ends of l, from 8 G5 E = 3 pi r_h^2"""
    return [3 * math.pi * C ** 4 * r * r / (8 * G * l) for l, r in zip(ELL, RH)]


def n5():
    out = []
    D = 3.8
    b = 1 / (W0 * D)
    wide, L = 3 / (b * W0), page(b, W0, D)
    for l, r, pole, E in zip(ELL, RH, POLE, energies()):
        field = b * math.sqrt(3 * MU0 * C ** 4 / (8 * math.pi * G)) / l
        lines = field * (wide * r) * (L * l) / 4.135667696e-15
        poles = 4 * lines * pole * 1e12 * 1.602176634e-19 / E                    # both ends, both sheets, in E
        share = poles / weigh(wide ** 2, b, L)
        fall = max(math.sqrt(share / 2), 0.5) * wide * r / C                     # the walls' own weight is no brake
        if MUT.get("N5"):
            fall *= 1e11
        out.append((lines, poles, fall, L * l / C))
    return out


def n6():
    """slope of a coupling with ln(field) = n^2 - 1.  One charged kind: alpha/(3 pi) (READ n = 1 + alpha/6 pi)"""
    one = 1 / 137.036 / (3 * math.pi)
    allq = 8 / 128.0 / (3 * math.pi)                                             # squares of the charges: 3 + 5
    hyper = [41 / 6 / (4 * math.pi) / x for x in (98.4, 89.6)]                   # with the order restored
    d = 0.0 if MUT.get("N6") else KNOWN
    rows = []
    for D, blue in ((3.8, 1), (3.8, 4), (8.4, 4), (100.0, 4)):
        w = W0 * blue
        b = min(1, 1 / (w * D))
        q0, q = b * w, w * math.sqrt(b * b + d)
        rows.append((D, blue, q / q0 * math.exp((q - q0) * D), lightest(w, D, d, b0=b)[0]))
    return one, allq, hyper, rows, lightest(12 * W0, 3.8, d)[0]


def n7():
    """the page's weak lines: b = lambda/(2 l), length pi l/(root 3 b); turns out of step by one light charge alone"""
    out = []
    for l, r in zip(ELL, RH):
        lam = r / W0
        b = lam / (2 * l)
        L = math.pi * l / (math.sqrt(3) * b)
        field = b * math.sqrt(3 * MU0 * C ** 4 / (4 * math.pi * G)) / l
        slow = 1 / 137.036 / (6 * math.pi) * (0 if MUT.get("N7") else 1)
        out.append((field / 4.414e9, L, slow * L / lam))
    return out


def n8():
    D = 3.8
    b = 1 / (W0 * D)
    t = tie(1.693 / (b * W0), b, W0, D)
    out = []
    for l, r in zip(ELL, RH):
        J = math.pi / (2 * t[0] * l / r)                                         # tie, per r_h
        step = W0 * b * t[2] * (0.01 if MUT.get("N8") else 1)                    # change of pace for each db (inside)
        out.append(2 * J / step / b)                                             # out of step by 2 J: half goes over
    H = np.array([[1.0, 1.0], [1.0, -1.0]])                                      # detuned by 2 J
    v, U = np.linalg.eigh(H)
    half = max(abs((U @ (np.exp(1j * v * z) * U[0]))[1]) ** 2 for z in np.linspace(0, 4, 400))
    return out, half


def n9():
    """J = 1, pace difference swept evenly from -10 to 10, J^2/rate = 11, as on the page"""
    rate = 1 / 11.0
    T = 20 / rate
    if MUT.get("N9"):
        T *= 50
    left = []
    for cut in (1.0, 1.003, 1.007):
        n = 20000
        dt = T * cut / n
        v = np.array([1, 0], complex)
        for i in range(n):
            d = rate * ((i + 0.5) * dt - T * cut / 2) / 2
            o = math.hypot(d, 1.0)
            c, s = math.cos(o * dt), math.sin(o * dt) / o
            v = np.array([(c - 1j * s * d) * v[0] - 1j * s * v[1], -1j * s * v[0] + (c + 1j * s * d) * v[1]])
        left.append(abs(v[0]) ** 2)
    return max(left), math.exp(-2 * math.pi * 11)


def n10():
    """light on two sheets and gravity between, slow parts only; flow through the middle summed over the way"""
    b, w, l, D, dy = 0.5, 1.0, 150.0, 1.0, 0.1
    y = (np.arange(-150, 150) + 0.5) * dy
    n = len(y)
    M = np.zeros((n + 2, n + 2))
    i = np.arange(n) + 2
    M[i, i] = -1 / (w * dy * dy)
    M[i[:-1], i[1:]] = M[i[1:], i[:-1]] = 1 / (2 * w * dy * dy)
    for s, y0 in enumerate((-D / 2, D / 2)):
        M[s, s] = b * b * w / 2
        for j in np.argsort(abs(y - y0))[:2]:
            M[s, j + 2] = M[j + 2, s] = b * math.sqrt(1.5 / l) / math.sqrt(dy) / 2
    v, U = np.linalg.eigh(M)
    L = math.pi * l * math.exp(b * w * D) / (3 * b)
    z = np.linspace(0, L, 40001)
    m = n // 2 + 1                                                               # last point below the middle
    keep = {k: (np.exp(1j * np.outer(z, v)) * U[0]) @ U[k] for k in (m, m + 1)}
    flow = (np.conj(keep[m + 1]) * M[m + 1, m] * keep[m]).imag * -2
    if MUT.get("N10"):
        flow = flow / 2
    end = U @ (np.exp(1j * v * L) * U[0])
    return abs(np.trapezoid(flow, z)), (abs(end[m + 1:]) ** 2).sum() + abs(end[1]) ** 2, abs(end[1]) ** 2


def n11():
    """the sheet lies in a bend of 1/(2 l) on the mean, so it feels the trace of light's stress; out of step by KNOWN"""
    out = []
    for b in (0.26, 0.97):
        u, h = 1 + b * b, 1e-6
        tr = lambda s: -2 * (2 + s) / math.sqrt(1 + s)                           # trace of 676's stress, s = B^2
        dtr = (tr((b + h) ** 2) - tr((b - h) ** 2)) / (2 * h)                    # for each unit of the wave's field
        pull = abs(dtr) / 2 * math.sqrt(u) / 2                                   # change of k, times l
        off = (0 if MUT.get("N11") else KNOWN) * W0 / 2 * ELL[0] / RH[0]
        out.append((pull, dtr * u ** 1.5 / (2 * b ** 3), (2 * pull) ** 2 / ((2 * pull) ** 2 + off ** 2)))
    return out


def n12():
    B, L = 1e11, 1e4
    plain = 4 * math.pi * G * B * B * L * L / (MU0 * C ** 4)
    weight = 2 * G * (B * B / (2 * MU0) * L ** 3 / C ** 2) / (C * C * L)         # its own hole's size over its size
    star = math.sqrt(3 * MU0 * C ** 4 / (4 * math.pi * G))
    one = []
    for f in (1.0, 1.0 if MUT.get("N12") else 0.01):                             # part of the push that answers
        b, u, q = 0.26, 1 + 0.26 ** 2, 0.26 * W0
        k = math.sqrt(u) * W0
        split = 2 * b * b * k * k * f * (u * u + u + 1) / u ** 1.5 / q * math.exp(-q * 3.8) / (2 * k)
        length = math.pi / split
        one.append((length, (math.sqrt(u) - 1) * f * length))
    return plain / weight / (4 * math.pi), star, one[1][0] / one[0][0], one[1][1] / one[0][1]


def n13():
    D = 3.8
    between = [1.5 * D / (l / r) * (0.1 if MUT.get("N13") else 1) for l, r in zip(ELL, RH)]
    neck = [10.98 * (1 + 3 * b * b) * 3 / (8 * math.pi * l / r) * 8 / (3 * math.pi) for b in (1.0, 1.25)
            for l, r in zip(ELL, RH)]
    return between, neck, 1 - 0.2229


def n14():
    _w, b, a, t = lightest(W0, 3.8)
    out = []
    for l, r in zip(ELL, RH):
        lam = _w / 2 / (t[0] * l / r)                                            # E for each r_h, one sheet
        out.append(math.pi * lam / a * (1e9 if MUT.get("N14") else 1))           # gravity's stretch at its rim
    return out, 0.75 * b ** 4                                                    # pull between, over the holder's need


def checks():
    o = []
    r = n1()
    o.append(("N1", "energy and push kept to %.0e; the page's length off by %.0e" % (
        max(x[0] for x in r), max(abs(x[1]) for x in r)), all(x[0] < 1e-12 and abs(x[1]) < 1e-9 for x in r)))
    far, more, share, wt, best, wall, cols = n2()
    o.append(("N2", "very wide: %.4f of the page's length; its own width: %.2f times, %.0f in 100 of the light inside, "
              "%.1f E; best %.1f E (b %.2f, %.1f r_h across, %.0f l long); with walls %.1f E; colour 10 in 100 less, "
              "more: %.2f, %.2f times" % (
                  far, more, 100 * share, wt, best[0], best[1], 2 * best[2], best[3][0], wall[0], *cols),
              abs(far - 1) < 1e-3 and 1.65 < more < 1.75 and 14.5 < best[0] < 15.5 and 3 < wall[0] < 3.6))
    g = n3()
    o.append(("N3", "split of the two patterns by the grid %.4e, by the sums %.4e; depth %.5f, %.5f" % g,
              abs(g[0] / g[1] - 1) < 0.02 and abs(g[2] / g[3] - 1) < 0.02))
    v = n4()
    o.append(("N4", "outside over inside %.4f; push along the lines %.4f of the inside, along the way %.4f of all" % v,
              abs(v[0] - 1) < 1e-3 and abs(v[1] + 1) < 1e-3 and abs(v[2] - 1) < 1e-3))
    v = n5()
    o.append(("N5", "; ".join("%.0e lines a sheet, poles %.0e E, gone in %.0e s, light needs %.0e" % x for x in v),
              all(x[2] < 1e-7 * x[3] for x in v)))
    one, allq, hy, rows, floor = n6()
    o.append(("N6", "one kind %.1e, all known %.1e, hypercharge %.1e to %.1e; length times %s; best width %s E; "
              "12 times bluer at 3.8: %.1f E" % (
        one, allq, *hy, ", ".join("%.2g" % x[2] for x in rows), ", ".join("%.3g" % x[3] for x in rows), floor),
        abs(hy[0] - 0.0055) < 2e-4 and rows[0][2] < 1.12 and rows[2][2] > 8 and rows[3][2] > 1e12 and rows[3][3] > 1e3
        and 2.0 < floor < 2.5))
    v = n7()
    o.append(("N7", "; ".join("%.0e of the electron's field, %.1e m long, %.0e radians behind" % x for x in v),
              all(x[2] > 1e10 for x in v)))
    v, half = n8()
    o.append(("N8", "lines alike to 1 in %.0e, %.0e, else half or less goes over (%.3f)" % (1 / v[0], 1 / v[1], half),
              1e7 < 1 / v[0] < 1e8 and 1e10 < 1 / v[1] < 1e11 and abs(half - 0.5) < 1e-3))
    v = n9()
    o.append(("N9", "left behind after a sweep over 10 J each way: %.3f, not %.0e" % v, 0.002 < v[0] < 0.05))
    v = n10()
    o.append(("N10", "gone through the middle as gravity %.4f; now beyond the middle %.4f (light %.4f)" % v,
              abs(v[0] - v[1]) < 2e-3 and v[2] > 0.9))
    v = n11()
    o.append(("N11", "; ".join("tie to the sheet's shakes %.4f/l, trace rule %.3f, lost that way %.0e" % x for x in v),
              all(abs(x[1] + 1) < 1e-3 and x[2] < 1e-9 for x in v)))
    v = n12()
    o.append(("N12", "turn^2 over (its hole over its size) = %.4f x 4 pi; B* l %.3e; f = 0.01: %.0f times longer, "
              "weight times %.2f" % v, abs(v[0] - 1) < 1e-9 and v[2] > 50 and abs(v[3] - 1) < 1e-12))
    bt, nk, own = n13()
    o.append(("N13", "in between %.1e, %.1e; the neck weighs %s E; light's own part in such lines %.3f" % (
        *bt, ", ".join("%.1e" % x for x in nk), own), bt[0] > 5e-8 and max(nk) < 2e-7))
    v, pull = n14()
    o.append(("N14", "gravity's stretch at the rim %.0e, %.0e; sheets pulled together by %.4f of the holder's need" % (
        *v, pull), max(v) < 1e-7 and pull < 0.02))
    return o


def main(argv):
    if argv[:1] == ["--mutants"]:
        fns = ["N%d" % i for i in range(1, 15)]
        caught = 0
        for n in fns:
            MUT.clear()
            MUT[n] = True
            bad = [k for k, _t, ok in checks() if not ok]
            caught += n in bad
            print("%-4s %s" % (n, "caught" if n in bad else "NOT CAUGHT"), flush=True)
        MUT.clear()
        print("mutants caught %d of %d" % (caught, len(fns)))
        return int(caught != len(fns))
    res = checks()
    for n, t, ok in res:
        print("%-4s %-4s %s" % ("ok" if ok else "FAIL", n, t))
    print("%d of %d" % (sum(x[2] for x in res), len(res)))
    return int(not all(x[2] for x in res))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
