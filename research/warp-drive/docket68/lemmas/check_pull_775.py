#!/usr/bin/env python3
"""check_pull_775.py -- second reading of PULL-775.md (the pull that stays round the throat).  Page: CHECK-PULL-775.md

Own code from the laws; nothing of the read script is imported.  Units: a = 1 the tube's radius, half a push = 1,
c = 1; lines F = b a^2 by Born and Infeld's law; rates in 1/clock.  Pairs: smallest and largest l.
  exact:    C1 (shape, bill, rim), C3, C9 (the slope law's form), C10, C13 (quanta in one state), C15.
  computed: C2, C4, C5, C6, C7, C8, C9 (numbers), C11, C14.      estimate: C4 (tracks), C8, C12, C13 (price), C14.
  read:     l, r_h, the README's colour 1.03 c/r_h, the page's numbers (the record's);
            1.31e-3 (0905.2562, p. 35, opened).
  assumed:  thin planes, small shakes; in C5 to C7 a pull that keeps its place; in C8, C9, C11 planes and neck that
            follow at once and a thin round ring of bonds; in C12 the law of flat mirrors at each radius.
The second change (C2, C5, C6) is taken by the normal shift of the surface and the lines' own flux density, all from
det(g + F); it is not the read script's form.
Run: python3 check_pull_775.py [--selftest | --mutants]
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad, simpson, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.linalg import eig_banded
from scipy.optimize import brentq
from scipy.special import erf, spherical_jn, spherical_yn

PI, GN, CC, HB, LP = math.pi, 6.6743e-11, 299792458.0, 1.054571817e-34, 1.616255e-35
KH = quad(lambda t: 2 * t / math.sqrt((1 + t * t) ** 4 - 1) if t else 1.0, 0, np.inf)[0]      # 1.31103
R0, WD, D0 = 3.16, 0.843, 8.4


def ends():
    out = []
    for l, a in ((0.667e-9, 8.5e-18), (10.607e-6, 2.1e-16)):
        sig, E = 3 * CC**4 / (8 * PI * GN * l * l), 3 * PI * a * a * CC**4 / (8 * GN * l)
        out.append(dict(L=l / a, s=sig * a**4 / HB / CC, e=E * a / HB / CC, n=2 * PI**2 * a**3 / (4 * LP * LP * l),
                        Es=E / (sig * a**3), byl=E / (2 * l) / (sig * a * a), cap=(a**3 / (LP * LP * l))))
    return out


U = ends()


# ---------------------------------------------------------------- the shape, marched along the surface
def gauss(r0, w):
    n = 1 / w / math.sqrt(2 * PI)
    return lambda r: (n * np.exp(-((r - r0) / w) ** 2 / 2), -n * (r - r0) / w**2 * np.exp(-((r - r0) / w) ** 2 / 2))


class Sh:
    """from the throat outward; W sin(psi) = c, dc/dr = P prof(r); D = gap at rest far off"""
    def __init__(s, b, P=0.0, prof=None, S=60.0, n=500):
        s.b, s.P, s.prof = b, P, prof
        s.s = np.sinh(np.linspace(0, math.asinh(S), n + 1)); s.s[0], s.s[-1] = 0.0, S

        def f(x, y):
            r, z, p = y; W = math.sqrt(r**4 + b * b)
            return [math.cos(p), math.sin(p), ((P * prof(r)[0] if P else 0.0) - math.sin(p) * 2 * r**3 / W) / W]
        y = solve_ivp(f, (0, S), [1.0, 0.0, PI / 2], t_eval=s.s, rtol=1e-10, atol=1e-12, method="DOP853").y
        s.r, s.z, s.psi = y
        s.ok = bool((np.cos(s.psi)[1:] > 0).all()); s.c1 = math.sqrt(1 + b * b)
        s.c = math.sqrt(s.r[-1] ** 4 + b * b) * math.sin(s.psi[-1]); s.D = 2 * (s.z[-1] + s.c / s.r[-1])

    def gap(s, r):
        return 2 * np.interp(r, s.r, s.z)


def need(b, prof, rest=D0, **k):
    f = lambda P: (lambda q: q.D - rest if q.ok else 50.0)(Sh(b, P, prof, **k))
    return Sh(b, brentq(f, 0, 9, xtol=1e-7), prof, **k)


def shake(sh, l, par=1, mut=False):
    """lowest rate^2: normal shift and lines, l lobes; par = +1, -1: even, odd about the throat"""
    b, s, n, L, H = sh.b, sh.s, len(sh.s) - 1, l * (l + 1.0), np.diff(sh.s)
    d, m, o = np.zeros((n + 1, 2)), np.zeros((n + 1, 2)), np.zeros((n, 2))
    e0, c1, c2 = np.zeros(n + 1), np.zeros(n), np.zeros(n)
    for t in (0.5 - 0.5 / math.sqrt(3), 0.5 + 0.5 / math.sqrt(3)):
        r, p = sh.r[:-1] * (1 - t) + sh.r[1:] * t, sh.psi[:-1] * (1 - t) + sh.psi[1:] * t
        W = np.sqrt(r**4 + b * b); k2 = np.sin(p) / r; q = qp = 0 * r
        if sh.P:
            q, qp = (sh.P * x for x in sh.prof(r))
        w, wp = q / r**2, qp / r**2 - 2 * q / r**3; k1 = (q - np.sin(p) * 2 * r**3 / W) / W
        xx = (W * W * k1**2 + (8 if not mut else 0) * r**4 * k1 * k2 + 6 * r**4 * k2**2) / W + L * r * r / W
        xx = xx - r * r * (np.sin(p) * wp + (k1 + 2 * k2) * w) - (r * r * w) ** 2 / W
        u, v, h = 1 - t, t, H / 2
        for j, (K, V) in enumerate(((W, xx), (r * r / L / W, 1 / W - b * b / W**3)) if l else ((W, xx),)):
            d[:-1, j] += h * (K / H**2 + V * u * u); d[1:, j] += h * (K / H**2 + V * v * v)
            o[:, j] += h * (-K / H**2 + V * u * v); m[:-1, j] += h * K * u; m[1:, j] += h * K * v
        if l:
            X = h * b * (-2 * k1 / W + r * r * w / W**2)
            e0[:-1] += X * u * u; e0[1:] += X * v * v; c1 += X * u * v; c2 += X * u * v
    lo = 0 if par > 0 else 1
    if not l:
        B = np.zeros((2, n - lo)); B[0] = (d[:, 0] / m[:, 0])[lo:n]
        B[1, :-1] = (o[:, 0] / np.sqrt(m[:-1, 0] * m[1:, 0]))[lo:n - 1]
    else:
        M = 2 * (n + 1); q = np.sqrt(m.ravel()); B = np.zeros((4, M)); B[0] = d.ravel(); B[1, 0::2] = e0
        B[1, 1:-1:2] = c2; B[2, 0:-2:2], B[2, 1:-2:2] = o[:, 0], o[:, 1]; B[3, 0:-2:2] = c1
        for k in range(4):
            B[k, :M - k] /= q[:M - k] * q[k:]
        B = B[:, 2 * lo:2 * n]
        for k in (1, 2, 3):
            B[k, B.shape[1] - k:] = 0
    return float(eig_banded(B, lower=True, eigvals_only=True, select="i", select_range=(0, 0))[0])


# ---------------------------------------------------------------- C1 to C4: the wider throat
def c1(mut=False):
    fac = lambda b: 2 * KH * math.sqrt(1 + b * b) * (1 if not mut else 0.8)
    x = D0 / fac(1.4); K = 8 * PI * KH / 3
    bill = K * (1 + 3 * 1.96) * x**3
    s = Sh(1.4, S=300, n=3000); W = np.sqrt(s.r**4 + 1.96); j = np.cosh(np.arcsinh(s.s))
    own = 2 * (simpson((W - s.r**2 * np.cos(s.psi)) * j, x=np.arcsinh(s.s)) - 1 / 3)
    own = 4 * PI * (own + (s.c**2 + 1.96) / s.r[-1])
    rim = lambda b, a: K * (b**3 * (1 + 3 / b**2) - (1 + 3 * b * b)) * a**3
    pull = 4 * PI * math.sqrt(2.96) * x * x
    far = [(u["Es"] / (K * (1 + 3 * 1.96) / fac(1.4) ** 3)) ** (1 / 3) for u in U]
    band = (fac(1.4) / fac(1.0)) ** 2, (D0 / fac(1.0)) ** 2
    ok = abs(s.D - fac(1.4)) < 1e-4 and abs(x - 1.862) < 0.002 and abs(own / K / (1 + 3 * 1.96) - 1) < 1e-3
    ok = ok and abs(pull - 75) < 0.2 and abs(rim(1.4, 1) - K * 0.4**3) < 1e-9
    return ok, ("a throat %.2f, %.2f, %.2f, %.2f wide fits 8.4 at b = 1.4, 1.25, 1.1, 1: always gap/4.51 to "
                "gap/3.71. Bill "
                "%.0f = %.1e / %.1e E. It draws the planes with %.0f half pushes x r_h^2. Its rim is %.1f high "
                "(%.2f at "
                "r_h, 1.25). READMEs of its own size fit within %.2f times in E; if the throat may be up to 1.86 times "
                "wider, %.1f times. Rest gap with all of E: %.0f / %.0f"
                % (x, *(D0 / fac(b) for b in (1.25, 1.1, 1.0)), bill, *(bill / u["Es"] for u in U), pull, rim(1.4, x),
                   rim(1.25, 1), *band, *far))


def c2(mut=False):
    e = 1 / math.sqrt(max(1e-9, -shake(Sh(0.0), 0, mut=mut)))
    edge = [shake(Sh(b, S=200, n=900), 0, mut=mut) for b in (0.97, 1.03)]
    move = shake(Sh(1.4), 1, mut=mut)
    low = min(shake(Sh(b), l, p, mut) for b in (1.03, 1.1, 1.25, 1.4)
              for l in range(9) for p in (1, -1) if (l, p) != (1, 1))
    ok = abs(e - 0.875) < 0.002 and edge[0] < 0 < edge[1] and abs(move) < 2e-4 and low > 5e-4
    return ok, ("own second change: a bare neck runs off e-fold in %.3f clocks; the edge lies at b = 1 (%+.4f, "
                "%+.4f at 0.97, "
                "1.03); moved bodily %.0e. From b = 1.03 to 1.4, round, off centre and to 8 lobes none grows (lowest "
                "%+.4f). All sizes are alike, so this is the wide one's too" % (e, *edge, move, low))


def c3(mut=False):
    """the edge a turned holder needs, drawing with te of the wall's pull at the throat"""
    fac = lambda b, te: 2 * math.sqrt(1 + b * b - te * te * (1 if not mut else -1)) * quad(
        lambda t: 2 * t / math.sqrt((1 + t * t) ** 4 - 1 + te * te * (not mut)) if t else (0.0 if te else 1.0),
        0, np.inf)[0]
    w = [D0 / fac(1.4, te) for te in (0, 0.1, 0.31, 0.53)]
    ok = abs(fac(1.09, 0.31) - 3.42) < 0.02 and abs(fac(1.13, 0.53) - 3.14) < 0.02 and w[0] < w[1] < w[2] < w[3]
    return ok, ("test: gaps %.2f, %.2f as in GAP-769, 5. With an edge of 0, 0.1, 0.31, 0.53 of the wall's pull "
                "the throat at "
                "b = 1.4 is %.2f, %.2f, %.2f, %.2f r_h" % (fac(1.09, 0.31), fac(1.13, 0.53), *w))


def geo(b):
    f = lambda x, y: [math.cos(y[1]), -math.sin(y[1]) * 2 * y[0] ** 3 / (y[0] ** 4 + b * b)]
    s = np.linspace(0, 60, 6001)
    return CubicSpline(s, solve_ivp(f, (0, 60), [1, PI / 2], t_eval=s, rtol=1e-10, atol=1e-12, method="DOP853").y[0])


def hank(l, x):
    return spherical_jn(l, x) + 1j * spherical_yn(l, x), spherical_jn(l, x, True) + 1j * spherical_yn(l, x, True)


def over(b, w, l, light):
    """share that gets over: a field that is one number, or light with its electric side along the lines"""
    R, L = geo(b), l * (l + 1.0)
    p = (lambda r: math.sqrt(r**4 + b * b) / r**2) if light else (lambda r: r * r)
    v = (lambda r: L / math.sqrt(r**4 + b * b)) if light else (lambda r: L)

    def f(x, y):
        r = float(R(x)); P = p(r); q = v(r) - w * w * P
        return [y[1] / P, q * y[0], y[3] / P, q * y[2]]
    y = solve_ivp(f, (0, 60), [1, 0, 0, 1], rtol=1e-9, atol=1e-11, method="DOP853").y[:, -1]
    r = float(R(60)); x = w * r; h, k = hank(l, x)
    H, G = (x * h, w * (h + x * k)) if light else (h, w * k)
    A = [np.linalg.solve([[np.conj(H), H], [np.conj(G), G]], [y[i], y[i + 1] / p(r)]) for i in (0, 2)]
    o = [q[1] / q[0] for q in A]
    return float(abs(o[0] - o[1]) ** 2 / 4)


def mixed(b, w, l, mut=False):
    """light with its magnetic side along the lines; it stirs the plane.  Over as light, over as shakes, both back"""
    L, c = l * (l + 1.0), math.sqrt(1 + b * b)

    def f(x, y):
        r = y[0]; W = math.sqrt(r**4 + b * b); k2 = math.sin(y[1]) / r; k1 = -math.sin(y[1]) * 2 * r**3 / W**2
        xx = (W * W * k1**2 + 8 * r**4 * k1 * k2 + 6 * r**4 * k2**2) / W + L * r * r / W; kk = r * r / L / W
        xb = -2 * k1 * b / W; o = [math.cos(y[1]), k1]
        for i in range(2, 18, 4):
            o += [y[i + 1] / W, (xx - w * w * W) * y[i] + xb * y[i + 2], y[i + 3] / kk,
                  (1 / W - b * b / W**3 - w * w * kk) * y[i + 2] + xb * y[i] * (1 if not mut else -1)]
        return o
    y = solve_ivp(f, (0, 60), [1.0, PI / 2, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 1], rtol=1e-9, atol=1e-11,
                  method="DOP853").y[:, -1]
    r = y[0]; W = math.sqrt(r**4 + b * b); x = w * r; h, k = hank(l, x); S = []
    H, G, fl = (h, x * h), (w * k, w * (h + x * k)), (1 / w, math.sqrt(1 / L))
    for i in (2, 10):
        A, B = np.zeros((2, 2), complex), np.zeros((2, 2), complex)
        for j in (0, 1):
            z = y[i + 4 * j:i + 4 * j + 4]
            for q, (u, du) in enumerate(((z[0], z[1] / W), (z[2], z[3] * L * W / r / r))):
                A[q, j], B[q, j] = np.linalg.solve([[np.conj(H[q]), H[q]], [np.conj(G[q]), G[q]]], [u, du]) * fl[q]
        S.append(B @ np.linalg.inv(A))
    T, Q = (S[0] - S[1]) / 2, (S[0] + S[1]) / 2
    return [float(abs(v) ** 2) for v in (T[1, 1], T[0, 1], Q[1, 1], Q[0, 1])]


def c4(mut=False):
    w = 1.03 * D0 / (2 * KH * math.sqrt(2.96)); t = [over(1.25, 1.03, 0, 0), over(1.25, 1.03, 1, 1)]
    num, lig = [over(1.4, w, l, 0) for l in (0, 1, 2)], [over(1.4, w, l, 1) for l in (1, 2)]
    old, new = mixed(1.25, 1.03, 1, mut), mixed(1.4, w, 1, mut)
    ok = abs(t[0] - 0.83) < 0.01 and abs(t[1] - 0.99) < 0.01 and abs(old[0] - 0.26) < 0.01 and abs(old[1] - 0.29) < 0.01
    ok = ok and abs(sum(old) - 1) < 1e-3 and abs(sum(new) - 1) < 1e-3 and num[1] > 0.9 and new[0] < 0.2 < 0.7 < new[1]
    tr = 1 + 3 * num[1]
    return ok, ("test at r_h: %.0f, %.0f and %.0f with %.0f as shakes, in 100, as in LACK-769. In a throat 1.86 "
                "r_h wide, b = "
                "1.4: one number %.0f, with one lobe %.0f, two %.1f; light, electric side along the lines, %.0f "
                "and %.0f; "
                "magnetic side along them only %.0f as light, and %.0f as shakes of the plane. Tracks for one "
                "number %.1f, so "
                "%.1f times the bits for the same E at most"
                % (*(100 * v for v in t), 100 * old[0], 100 * old[1], *(100 * v for v in num), *(100 * v for v in lig),
                   100 * new[0], 100 * new[1], tr, math.sqrt(tr)))


# ---------------------------------------------------------------- C5 to C9: the pull
def c5(mut=False):
    s = need(1.11, gauss(R0, WD)); own, extra = 4 * PI * s.c1, 4 * PI * (s.c - s.c1)
    rows = []
    for b, r0, w in ((1.25, 2.2, 0.7), (1.25, 1.7, 0.5), (1.4, 1.7, 0.5)):
        q = need(b, gauss(r0, w))
        rows.append((4 * PI * (q.c - q.c1), min(shake(q, l, p) for l in range(6) for p in (1, -1)),
                     dead(1.0, b, q.P, gauss(r0, w))[0]))
    f = [v[0] for v in rows]; bill = [min(v[2] for v in rows), dead(1.0, 1.11, s.P, gauss(R0, WD))[0]]
    ok = abs(4 * PI * s.P - 76) < 0.1 and abs(s.gap(R0) - 3.80) < 0.01 and min(v[1] for v in rows) > 1e-3
    ok = ok and max(f) < 45 and (extra if not mut else extra - own) > 70
    return ok, ("own road: 4 pi P = %.1f, gap at the ring %.2f. Far off each plane carries %.0f = the neck's own "
                "%.0f + %.0f: "
                "the 76 stands beside the neck's pull. But it is that ring's need. Rings at 2.2 (spread 0.7) and "
                "1.7 (0.5) "
                "need %.0f, %.0f, %.0f, and all stand to 5 lobes (lowest %+.4f). Below nought: %.0f to %.0f E. "
                "Bill with pull x gap in it: %.1e to %.1e, or %.1e to %.1e E"
                % (4 * PI * s.P, s.gap(R0), own + extra, own, extra, *f, min(v[1] for v in rows), f[2] / (PI**2 / 2),
                   76 / (PI**2 / 2), *(v / u["Es"] for u in U for v in bill)))


def c6(mut=False):
    out = []
    for r0 in (2.2, 3.16, 4.2):
        lo, hi = 0.1 * r0, 0.4 * r0
        sg = lambda w: shake(need(1.25, gauss(r0, w), n=350), 1, mut=mut) + 1e-4
        for _ in range(9):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if sg(m) < 0 else (lo, m)
        out.append((r0, hi, hi / r0))
    e = 1 / math.sqrt(max(1e-9, -shake(need(1.25, gauss(R0, 0.3)), 1, mut=mut)))
    ok = abs(out[1][1] - 0.8) < 0.04 and all(0.2 < o[2] < 0.32 for o in out) and out[0][1] < 0.7 < 0.95 < out[2][1]
    return ok and 11 < e < 16, ("sideways: a ring at %.1f, %.2f, %.1f a must be spread by %.2f, %.2f, %.2f a: a "
                                "quarter of its "
                                "distance (%.2f, %.2f, %.2f), not 0.8 a always. Too thin: e-fold in %.0f clocks"
                                % (*(o[0] for o in out), *(o[1] for o in out), *(o[2] for o in out), e))


def dead(a, F, P, prof, S=200.0, n=1500):
    """energy with flux F and throat a under a pull that keeps its place and strength; and its gap at rest"""
    s = Sh(F / a**2, P, lambda r: (prof(a * r)[0] / a, 0.0), S=S / a, n=n)
    r = a * s.r; x = np.arcsinh(s.s); j = a * np.cosh(x)
    e = 2 * (simpson((np.sqrt(r**4 + F * F) - r * r * np.cos(s.psi)) * j, x=x) - a**3 / 3)
    e += ((s.c * a * a) ** 2 + F * F) / r[-1]
    return 4 * PI * (e + simpson(P * prof(r)[0] * np.cos(s.psi) * 2 * a * s.z * j, x=x)), a * s.D, s


def c7(mut=False):
    pr, out = gauss(R0, WD), []
    for b, g in ((1.11, 1.04), (1.25, 1.10), (1.4, 1.2)):
        P = need(b, pr).P; f = lambda a: dead(a, b, P, pr, n=500)[1] - D0
        tw = brentq(f, g, g * 1.25); out.append((b, tw, dead(tw, b, P, pr)[0] - dead(1.0, b, P, pr)[0], P))
    K = 8 * PI * KH / 3; wave = 4 * PI * (76 / 4 / PI) ** 2 / R0
    rim = [o[2] if not mut else K * (o[0] - 1) ** 3 for o in out]; lone = [K * (o[0] - 1) ** 3 for o in out]
    k = (D0 / 2 / KH) ** 2; b0 = [F / ((k - math.sqrt(k * k - 4 * F * F)) / 2) for F in (1.11, 1.4)]
    ok = all(0.2 < r / q < 0.85 for r, q in zip(rim, lone)) and rim[0] < 0.01 and min(b0) > 7
    return ok, ("with the pull on, the neck's rim is %.4f, %.2f, %.2f at b = 1.11, 1.25, 1.4 (%.3f, %.2f, %.2f "
                "without). The "
                "waves, %.0f, are %.0e and %.0e times it, not 850. But no neck of these lines stands before the "
                "pull: at 8.4 "
                "it would have b = %.0f to %.0f. So the waves are gone before it opens"
                % (*rim, *lone, wave, wave / rim[0], wave / rim[1], b0[1], b0[0]))


def zin(a, F, r0):
    c = math.sqrt(a**4 + F * F)
    return c / a * quad(lambda t: 2 * t / math.sqrt((1 + t * t) ** 4 - 1) if t else 1.0, 0, math.sqrt(r0 / a - 1))[0]


def zout(a, F, P, r0, F2=None):
    c = math.sqrt(a**4 + F * F) + P; k = (c * c - (F2 or F) ** 2) / r0**4
    return None if k >= 1 else quad(lambda x: c / math.sqrt(1 - k * x**4) / r0, 0, 1)[0]


def slope(a, F, P, r, F2=None):
    c = math.sqrt(a**4 + F * F); W2, V2 = r**4 + F * F, r**4 + (F2 or F) ** 2
    return c / math.sqrt(W2 - c * c) + (c + P) / math.sqrt(V2 - (c + P) ** 2)


def throats(F, r, law, lo=0.7, hi=1.4, n=120):
    """all throats with gap at rest 8.4, a thin ring at r pulling with law(gap)"""
    def f(a):
        g = 2 * zin(a, F, r); o = zout(a, F, law(g), r)
        return 9.0 if o is None else g + 2 * o - D0
    xs = np.linspace(lo, min(hi, 0.98 * r), n); v = [f(x) for x in xs]
    return [brentq(f, xs[i], xs[i + 1]) for i in range(n - 1)
            if v[i] * v[i + 1] < 0 and max(abs(v[i]), abs(v[i + 1])) < 4]


def ring(F, r0):
    g = 2 * zin(1.0, F, r0)
    f = lambda P: (lambda o: 9.0 if o is None else g + 2 * o - D0)(zout(1.0, F, P, r0))
    return brentq(f, 0, 9), g


def c8(mut=False):
    out = []
    for F in (1.2, 1.25, 1.4):
        T, _ = ring(F, R0); r, p, t, a, dt = R0, 0.0, 0.0, 1.0, 0.02
        while t < 9 and r > 1.2:
            law = lambda g: T * T * g / math.sqrt((T * g) ** 2 + p * p) * (1 if not mut else (r / R0) ** 3)
            q = throats(F, r, law)
            if not q:
                break
            a = min(q, key=lambda x: abs(x - a)); g = 2 * zin(a, F, r)
            p -= dt * law(g) * slope(a, F, law(g), r); r += dt * p / math.sqrt((T * g) ** 2 + p * p); t += dt
        out.append((t, r))
    q = need(1.11, gauss(R0, WD), n=2000); u = np.linspace(1e-2, math.sqrt(R0 - 1.03), 4001)   # one bond, shape held
    alone = simpson(2 * u / np.sqrt(1 - (q.gap(R0 - u * u) / q.gap(R0)) ** 2), x=u)            # by its own energy
    k = (D0 / 2 / KH) ** 2; left = [math.sqrt((k - math.sqrt(k * k - 4 * F * F)) / 2) for F in (1.11, 1.4)]
    ok = all(1.4 < o[0] < 2.6 and 2.0 < o[1] < 2.8 for o in out) and left[1] < 0.45 and 3.8 < alone < 4.6
    return ok, ("one bond let go at 3.16 a is in the throat after %.1f clocks. A whole ring of them, as it nears, "
                "draws harder than the neck bears: after %.1f, %.1f, %.1f clocks, with the bonds still at %.1f, %.1f, "
                "%.1f a, there is no still neck left (b = 1.2, 1.25, 1.4). And with the pull gone the neck that fits "
                "8.4 is %.2f to %.2f a wide, b = %.0f to %.0f"
                % (alone, *(o[0] for o in out), *(o[1] for o in out), *left, 1.11 / left[0] ** 2, 1.4 / left[1] ** 2))


def c9(mut=False):
    """the slope law by moving the ring; and bonds that are dearer in the neck's own lines"""
    b = 1.25; P = need(b, gauss(R0, WD), S=200, n=1500).P; e = []
    for d in (-0.005, 0.005):
        pr = gauss(R0 + d, WD); a = brentq(lambda a: dead(a, b, P, pr)[1] - D0, 0.9, 1.1, xtol=1e-9)
        e.append(dead(a, b, P, pr)[0])
    s = Sh(b, P, gauss(R0, WD), S=200, n=3000); x = np.linspace(1.0, 9, 8001)
    want = 4 * PI * simpson(P * gauss(R0, WD)(x)[0] * np.gradient(s.gap(x), x), x=x)
    got = (e[1] - e[0]) / 0.01 * (1 if not mut else -1)
    F, r0 = 1.4, 3.16; Q, g = ring(F, r0); y = slope(1.0, F, Q, r0) * r0 / g; kB = y / (4 - y); k = kB * r0**4 / F**2
    T = Q / (1 + kB)

    def net(r):
        f = 1 + k * F * F / r**4; a = min(throats(F, r, lambda g: T * f, 0.8, 1.25, 80)); g = 2 * zin(a, F, r)
        return 4 * T * (f - 1) * g / r - T * f * slope(a, F, T * f, r)
    n = net(r0 - 0.02), net(r0 + 0.02)
    ok = abs(got / want - 1) < 0.03 and n[0] < 0 < n[1]
    return ok, ("moved outward, the ring costs %.1f half pushes x a^2, and pull x slope is %.1f: exact, if a "
                "bond's strength "
                "hangs on the gap alone. Bonds dearer in the neck's lines (factor 1 + %.0f B^2) do balance at 3.16 a, "
                "but on a hilltop: pushed in %+.2f, out %+.2f" % (got, want, k, *n))


# ---------------------------------------------------------------- C10 to C15
def c10(mut=False):
    D = 3.8; dens = lambda r: 4 * PI * r * r * D / 2 / (r * r + D * D) ** 2
    F, near = quad(dens, 0, np.inf)[0], quad(dens, 0, 4)[0]
    # source of the pull on slow things in five dimensions: rho + (sum p - rho)/3; the wall's own is -1/3
    wall = 1 + (-3 - 1) / 3; push = lambda sp: PI**2 / 2 * (1 - sp * (1 if not mut else -1))
    w = math.sqrt(1 + 1.25**2); lines = push(((1 - w) + 2 * (1 - 1 / w)) / (w - 1))
    ok = abs(F - PI**2 / 2) < 1e-9 and all(abs(u["byl"] - F) < 1e-9 for u in U) and abs(wall + 1 / 3) < 1e-12
    ok = ok and abs(push(1)) < 1e-12 and abs(push(-1) - 9.87) < 0.01 and abs(push(3) + 9.87) < 0.01
    ok = ok and abs(lines - 3.70) < 0.01
    k = 76 / 9.87; M = PI / 8                                         # the need with E at rest at the mouth, by shape
    x = np.linspace(0, math.asinh(math.sqrt(3999)), 20001); r = 1 + np.sinh(x) ** 2; b2 = 1.11**2
    cd = lambda q: 0.5 * (1 + erf((q - R0) / WD / math.sqrt(2)))

    def half(P, m):
        c = math.sqrt(1 + b2) + P * (cd(r) - cd(1.0)) - m
        f = np.r_[c[0], c[1:] / np.sqrt(r[1:] ** 4 + b2 - c[1:] ** 2) * 2 * np.sinh(x[1:])] * np.cosh(x)
        return simpson(f, x=x) + c[-1] / r[-1]
    v = r / D; away = M * 2 / PI * (np.arctan(v) - v / (1 + v * v)); away = away - away[0]
    here = M * np.clip(r - 1, 0, 1)
    both = [4 * PI * brentq(lambda P: half(P, on * here) + half(P, on * away) - D0, 4, 8) for on in (0, 1)]
    ok = ok and abs(both[0] - 76) < 0.1 and 80 < both[1] < 88
    return ok, ("a weight E pushes the other plane off with %.3f (own density), E c^2/(2 l) the same; only %.2f "
                "of it falls within "
                "4 a. Goes as weight less the sum of the pressures: light %.1f, strings %.1f, stiffest gas %.1f, "
                "lines %.2f. So "
                "stuff above nought does pull where it is, and its walls push where they are; it would take %.1f E. "
                "While a write runs 7e-20 E is there: a push of %.0e. With all E at rest there the "
                "need goes from %.0f to %.0f"
                % (F, near, push(1), push(-1), push(3), lines, k, 7e-20 * F, *both))


def c11(mut=False):
    """like poles, and circling bonds, in the round: the net push outward a step in and a step out"""
    out = []
    for F in (1.15, 1.25, 1.4):
        r0 = 3.0; P, _ = ring(F, r0); c = math.sqrt(1 + F * F)
        fit = lambda P: 2 * zin(1.0, F, r0) + 2 * zout(1.0, F, P, r0, F + gl(P)) - D0
        gl = lambda P: -F + math.sqrt(F * F + P * P + 2 * c * P)
        P = brentq(fit, 1.0, 9); G = gl(P)

        def net(r):
            f = lambda a: 2 * zin(a, F, r) + 2 * zout(a, F, P, r, F + G) - D0
            xs = np.linspace(0.9, 1.1, 161); v = [f(x) for x in xs]
            i = next(i for i in range(160) if v[i] * v[i + 1] < 0); a = brentq(f, xs[i], xs[i + 1])
            c = math.sqrt(a**4 + F * F)
            return math.sqrt(r**4 + (F + G) ** 2 - (c + P) ** 2) - math.sqrt(r**4 + F * F - c * c)
        n = (net(r0 - 0.002), net(r0 + 0.002))
        P2, g = ring(F, r0); y = P2 * slope(1.0, F, P2, r0); e = P2 * g + y * r0; J2, T2 = y * e * r0**3, P2 * e / g

        def spin(r):
            en = lambda g: math.sqrt(T2 * g * g + J2 / r**2 * (1 if not mut else r0**-2 * r**2))
            a = min(throats(F, r, lambda g: T2 * g / en(g), 0.9, 1.1, 160)); g = 2 * zin(a, F, r); p = T2 * g / en(g)
            return (J2 / r**3 if not mut else 0.0) / en(g) - p * slope(a, F, p, r) + (y if mut else 0.0)
        m = (spin(r0 - 0.002), spin(r0 + 0.002)); out.append((G / P, n, m, math.sqrt(y * r0 / e), 4 * PI * e))
    ok = all(1.04 < o[0] < 1.05 and o[1][0] < 0 < o[1][1] and o[2][0] > 0 > o[2][1] for o in out)
    q = out[1]
    return ok, ("like poles rest at %.3f to %.3f of the natural push, on a hilltop: net %+.3f a step in, %+.3f "
                "out. Bonds that "
                "circle at %.2f c and weigh %.0f are held in the round: %+.3f in, %+.3f out"
                % (out[-1][0], out[0][0], *q[1], q[3], q[4], *q[2]))


def c12(mut=False):
    """empty space's pull A/g^5 at each radius from rc to 6 a, less what it is at rest; planes and neck follow it"""
    c4 = 0.75 * math.sqrt(PI) * sum(k**-5.0 for k in range(1, 3000)) / (4 * PI) ** 2.5
    mode = -quad(lambda k: k**3 * math.log1p(-math.exp(-2 * k)), 0, 40)[0] / (16 * PI**2) * (1 if not mut else 3)

    def gap(b, A, rc, rm=6.0):
        c = math.sqrt(1 + b * b); ev = lambda r, y: r**4 + b * b - y[1] ** 2 - 1e-3; ev.terminal = True
        f = lambda r, y: [y[1] / math.sqrt(max(r**4 + b * b - y[1] ** 2, 1e-9)),
                          A * r * r * ((2 * y[0]) ** -5 - D0**-5)]
        y = solve_ivp(f, (rc, rm), [zin(1.0, b, rc), c], rtol=1e-8, atol=1e-10, events=ev)
        if y.status == 1:
            return 99.0
        z, c = y.y[:, -1]
        return 2 * (z + quad(lambda x: c / rm / math.sqrt(1 - (c * c - b * b) * x**4 / rm**4), 0, 1)[0])
    kinds = []
    for b in (1.11, 1.4):
        for rc in (1.5, 2.0):
            A = brentq(lambda q: gap(b, math.exp(q), rc) - D0, 2, 6.5, xtol=1e-4); kinds.append(math.exp(A) / 4 / c4)
    lo, hi = 1.0, 500.0
    for _ in range(40):
        m = (lo + hi) / 2; lo, hi = (m, hi) if gap(1.11, m, 1.2) < 99 else (lo, m)
    ok = abs(mode / c4 - 1) < 1e-6 and all(4e22 < k * U[0]["s"] < 1.6e23 for k in kinds) and gap(1.11, lo, 1.2) < D0 - 1
    return ok, ("worked with the shape itself: %.0e to %.0e, or %.0e to %.0e kinds, so the 8e22 and 1e20 hold. "
                "But if that pull "
                "counts in to 1.2 a, the plane folds there first, at a rest gap of %.1f"
                % (min(kinds) * U[0]["s"], max(kinds) * U[0]["s"], min(kinds) * U[1]["s"], max(kinds) * U[1]["s"],
                   gap(1.11, lo, 1.2)))


def c13(mut=False):
    def bits(N):                                         # N quanta, each half here and half there, all in one state
        g = math.lgamma; lg = np.array([g(N + 1) - g(i + 1) - g(N - i + 1) for i in range(N + 1)])
        p = np.exp(lg - N * math.log(2)); p = p[p > 1e-300]
        return float(-(p * np.log2(p)).sum()) if not mut else float(N)
    law = lambda N: 0.5 * math.log2(PI * math.e * N / 2)
    want = [76 * u["s"] * 3.8**2 for u in U]; s = need(1.11, gauss(R0, WD), n=2000, S=60); r = np.linspace(2, 6, 4001)
    one = 1.31e-3 / math.log(2) * simpson(4 * PI * r * r / s.gap(r) ** 3, x=r)     # bits one free field shares there
    N = [u["n"] / math.log(2) for u in U]
    ok = bits(1) == 1.0 and abs(bits(400) - law(400)) < 0.01 and 0.01 < one < 0.03 and abs(want[0] / 6e21 - 1) < 0.05
    return ok, ("%.0e / %.0e quanta at hbar c/gap^2 each do it, 1 in %.0e / %.0e of N. But quanta aren't bits: "
                "all in one even state "
                "they share only %.0f / %.0f bits. And one free field shares %.3f bit there. So as many bits ask "
                "for as many "
                "tracks, 6e21 or 9e18, the same debt as the 8e22 or 1e20 kinds; the record's README has 1 to 1,900"
                % (*want, *(n / w for n, w in zip(N, want)), *(law(w) for w in want), one))


def c14(mut=False):
    def rise(w, level):                                                  # flat plane, small slopes, shells of pull
        R = np.linspace(R0 - 3.6 * w, R0 + 3.6 * w, 2001) if w else np.array([R0])
        g = np.exp(-((R - R0) / w) ** 2 / 2) if w else np.ones(1); g = g / g.sum()
        h = lambda t: (g * np.clip(np.minimum(t, R0 + R) - abs(R0 - R), 0, None) / (2 * R0 * R)).sum()
        return brentq(lambda t: h(t) - level * (g / np.maximum(R0, R)).sum(), 0, 40)
    P = 76 / 4 / PI; r = np.linspace(1e-2, 400, 400001); c = P / 2 * (1 + erf((r - R0) / WD / math.sqrt(2)))
    thin, wide = 4 * PI * P * P / R0, 4 * PI * (simpson(c * c / r**2, x=r) + P * P / 400)
    t = rise(0, 0.999) * (1 if not mut else 2), rise(WD, 0.99), rise(WD, 0.999)
    ok = abs(t[0] - 6.3) < 0.05 and 7 < t[1] < t[2] < 8.5 and abs(thin - 145.5) < 0.5 and 125 < wide < 140
    return ok, ("a thin ring's dimple stands after %.1f clocks; the spread one that lets the neck stay takes %.1f "
                "to %.1f. Half the "
                "work runs off: %.0f thin, %.0f spread, half pushes x a^3 = %.1e / %.1e E"
                % (*t, thin, wide, *(wide / u["Es"] for u in U)))


def c15(mut=False):
    """one quantum held by two like dips a distance D apart (depth 1): even q = 1 + e^(-qD), odd q = 1 - e^(-qD)"""
    def E(D, sg):
        q = brentq(lambda q: q - 1 - sg * math.exp(-q * D), 1e-6 if sg < 0 else 1.0, 2.0) if sg > 0 or D > 1 else 0.0
        return -q * q / 2
    f = lambda D, sg: (E(D + 1e-4, sg) - E(D - 1e-4, sg)) / 2e-4                                     # + is a pull
    r = [-f(D, -1) / f(D, 1) for D in (2.0, 4.0, 9.0)]
    # sharing without a term between: any state's force is the mean of dH/dD = 0; with a term it isn't
    rng = np.random.default_rng(3); v = rng.normal(size=9); v /= np.linalg.norm(v)
    A = rng.normal(size=(3, 3)); A = A + A.T
    H = lambda D: np.kron(A, np.eye(3)) + np.kron(np.eye(3), A) + (D * np.kron(A, A) if mut else 0)
    nought = abs(v @ (H(4.0) - H(3.0)) @ v)
    ok = nought < 1e-12 and all(f(D, 1) > 0 > f(D, -1) for D in (2.0, 4.0, 9.0))
    ok = ok and abs(r[2] - 1) < 0.01 and abs(r[0] - 1) > 0.1
    return ok, ("no term with the distance: force %.0e. One quantum on two real dips: even pulls, odd pushes; 'as "
                "hard' only far "
                "apart: push/pull %.2f, %.2f, %.3f at 2, 4, 9 of its own lengths" % (nought, *r))


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15]


def main(argv):
    mut, bad, t0 = "--mutants" in argv, 0, time.time()
    for f in CHECKS:
        t = time.time()
        try:
            ok, msg = f(True) if mut else f()
        except Exception as e:                                               # a mutant may break the sum outright
            if not mut:
                raise
            ok, msg = False, "breaks: %s" % type(e).__name__
        bad += ok if mut else not ok
        word = ("MISSED" if ok else "caught") if mut else ("holds" if ok else "FAILS")
        print("%s %s (%.1f s)%s" % (f.__name__.upper(), word, time.time() - t, "" if mut else ": " + msg), flush=True)
    print("%d of %d %s, %.0f s" % (len(CHECKS) - bad, len(CHECKS), "mutants caught" if mut else "checks hold",
                                   time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
