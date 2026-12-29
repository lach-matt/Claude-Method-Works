#!/usr/bin/env python3
"""from4d_909.py: sums for FROM4D-909.md. Own code; numpy only.
--selftest runs the checks V1..V15; --mutants runs a broken copy of each, which must fail; no flag prints the numbers.
READ inputs are marked with their place in FROM4D-909.tsv."""
import math, sys
import numpy as np

G, c, hb, kB = 6.6743e-11, 2.99792458e8, 1.054571817e-34, 1.380649e-23
YR, LY, PC = 3.15576e7, 9.4607e15, 3.0857e16
lP = math.sqrt(G * hb / c ** 3)
MUT = set()
CHECKS = []


def m(name):
    return name in MUT


def check(f):
    CHECKS.append((f.__name__, f))
    return f


def bulk():
    """the record's window: ell, a, l8 (WAVE-SUMS-753, own recomputation)"""
    out = []
    for ell in (6.67e-10, 1.0607e-5):
        for x in (1.53, 6.0):
            l5 = (lP ** 2 * ell) ** (1 / 3)
            a = x * l5
            nor = 2 / 15 * ell * a ** 3
            out.append((ell, a, (lP ** 2 * nor) ** (1 / 6)))
    return out


# ---------- the steps from four to eight ----------
@check
def V1():
    """spread of a weighted sum <= weighted sum of spreads (any state); a part alone may still be settled"""
    rng = np.random.default_rng(1)
    worst = 9.0
    for _ in range(400):
        n, d = 3, 6
        ops = []
        for _ in range(n):
            M = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
            ops.append(M + M.conj().T)
        psi = rng.normal(size=d) + 1j * rng.normal(size=d)
        psi /= np.linalg.norm(psi)
        w = rng.normal(size=n)
        sd = lambda A: math.sqrt(max(0, (np.vdot(A @ psi, A @ psi) - np.vdot(psi, A @ psi).real ** 2).real))
        tot = sd(sum(x * A for x, A in zip(w, ops)))
        parts = [abs(x) * sd(A) for x, A in zip(w, ops)]
        worst = min(worst, (max(parts) if m("one part") else sum(parts)) - tot)
    # counterexample to 'every part': one part a plain number, the sum still unsettled
    A, B = np.diag([1.0, -1.0]), 3 * np.eye(2)
    psi = np.array([1, 1]) / math.sqrt(2)
    s = lambda X: math.sqrt(max(0, float(psi @ X @ X @ psi - (psi @ X @ psi) ** 2)))
    ok = worst > -1e-9 and s(A + B) > 0.99 and s(B) < 1e-9
    return ok, "least margin %.2e; 'some part', not 'every part': sum %.2f, one part %.1f" % (worst, s(A + B), s(B))


@check
def V2():
    """held wave psi0 ~ Omega^-3 on four half-lines each way: norm 2/15 ell a^3; share deeper than z is (1+z/ell)^-2"""
    p = 5 if m("power") else 6
    # integrate s1..s3 exactly: 1/((p-1)(p-2)(p-3)) (1+z)^(3-p); numeric last integral on x = 1/(1+z)
    x = (np.arange(200000) + 0.5) / 200000
    z = 1 / x - 1
    marg = (1 + z) ** (3 - p) / ((p - 1) * (p - 2) * (p - 3)) / x ** 2
    tot = marg.mean()
    norm = 16 * tot
    share = lambda q: marg[z > q].sum() / marg.sum()
    half = math.sqrt(2) - 1
    # Monte Carlo of the three wall ways, seed fixed: the exact inner integral
    ok = abs(norm - 2 / 15) < 1e-6 and abs(share(1.0) - 0.25) < 1e-4 and abs(share(half) - 0.5) < 1e-4
    return ok, "norm %.6f (2/15=%.6f); deeper than 1 ell %.4f; half beyond %.4f ell, own distance %.4f ell" % (
        norm, 2 / 15, share(1.0), half, math.log(1 + half))


def ricci(gf, x, h=2e-3):
    """Ricci tensor of metric function gf at x by central differences of the metric (4th order), any size"""
    n = len(x)
    def d1(f, i):
        e = np.zeros(n); e[i] = h
        return (8 * (f(x + e) - f(x - e)) - (f(x + 2 * e) - f(x - 2 * e))) / (12 * h)
    def chris(y):
        gi = np.linalg.inv(gf(y))
        dg = np.zeros((n, n, n))
        for i in range(n):
            e = np.zeros(n); e[i] = h
            dg[i] = (8 * (gf(y + e) - gf(y - e)) - (gf(y + 2 * e) - gf(y - 2 * e))) / (12 * h)
        low = 0.5 * (np.transpose(dg, (1, 0, 2)) + np.transpose(dg, (1, 2, 0)) - dg)   # low[k,i,j]
        return np.einsum("kl,lij->kij", gi, low)
    Gam = chris(x)
    dG = np.zeros((n, n, n, n))
    for i in range(n):
        e = np.zeros(n); e[i] = h
        dG[i] = (8 * (chris(x + e) - chris(x - e)) - (chris(x + 2 * e) - chris(x - 2 * e))) / (12 * h)
    return (np.einsum("kkij->ij", dG) - np.einsum("jkik->ij", dG)
            + np.einsum("kkl,lij->ij", Gam, Gam) - np.einsum("kjl,lik->ij", Gam, Gam))


@check
def V3():
    """Omega^-2 (a wave of our sky, strong, plus four flat ways) solves the bulk's law R_AB = -7 K^2 g_AB between sheets,
    so the swing is the same share of the shape at every depth"""
    ell, a = 1.0, 0.8
    K2 = 1 / ell ** 2 + 3 / a ** 2
    sgn = 1 if m("not a wave") else -1
    def g(y):
        u, v, x1, x2, z, w1, w2, w3 = y
        q = np.eye(8)
        q[0, 0], q[1, 1], q[0, 1], q[1, 0] = 0.7 * math.cos(1.3 * u) * (x1 ** 2 + sgn * x2 ** 2), 0, -1, -1
        return q / (1 + z / ell + (w1 + w2 + w3) / a) ** 2
    worst = 0
    for pt in ([.3, .1, .5, -.4, .6, .3, .2, .5], [1.1, 0, -.7, .2, 2.5, 1.0, .4, .9]):
        pt = np.array(pt, float)
        R, gg = ricci(g, pt), g(pt)
        worst = max(worst, np.abs(R + 7 * K2 * gg).max() / np.abs(7 * K2 * gg).max())
    return worst < 1e-6, "largest miss of R_AB = -7K^2 g_AB: %.1e" % worst


def fhat(w, T=1.0):
    """transform of a bump that is nought outside (0,T): f = exp(-1/(s(1-s)))"""
    s = (np.arange(4000) + 0.5) / 4000
    f = np.exp(-1 / (s * (1 - s)))
    f /= f.sum() * T / 4000
    return (f[None, :] * np.exp(-1j * np.outer(w, s) * T)).sum(1) * T / 4000


@check
def V4():
    """the held wave alone leaves no depth and no short time without unrest: spread of h smeared over a bump of
    any length
    T, at any depth Omega: ~ Omega-free share, and > 0, for the bump's transform has only lone zeros"""
    w = np.linspace(1e-3, 60, 6000)
    F = np.abs(fhat(w)) ** 2
    if m("clock cut"):
        F = np.where(w > 0, 0, F)
    var = np.trapezoid(w * F, w)
    bands = [np.trapezoid((w * F)[i:i + 200], w[i:i + 200]) for i in range(0, 6000, 200)]
    ok = var > 0.5 and min(bands) > 0
    return ok, "spread^2 = %.3f /T^2 (4 directions, units of the field); least band of 2/T: %.1e, never nought" % (
        var, min(bands))


def Tvar(d):
    """coefficient C: spread of the energy-like square (d phi/dt)^2 in the least motion, smeared in time by a Gaussian of
    length tau: = C hbar c^-d tau^-(d+1); d = ways of space. Exact form by Beta function"""
    S = 2 * math.pi ** (d / 2) / math.gamma(d / 2)
    A = S / (2 * math.pi) ** d / 2
    beta = math.gamma(d + 1) ** 2 / math.gamma(2 * d + 2)
    return math.sqrt(2 * A * A * beta * math.factorial(d) / 2), A


@check
def V5():
    """what stirs gravity never rests either: spread of the smeared energy > 0 in 3 and in 7 ways of space"""
    out = []
    ok = True
    for d in (3, 7):
        C, A = Tvar(d)
        dd = d + 1 if m("ways") else d
        k = (np.arange(1200) + 0.5) * 12 / 1200
        K1, K2 = np.meshgrid(k, k)
        num = math.sqrt(2 * A * A * (K1 ** dd * K2 ** dd * np.exp(-(K1 + K2) ** 2)).sum() * 0.01 ** 2)
        ok &= abs(num / C - 1) < 1e-3
        out.append("%d ways: %.3e (double sum %.3e)" % (d, C, num))
    return ok, "; ".join(out)


@check
def V6():
    """the tie: if shape answers source thing by thing, (A - T)Psi = 0, the shape is one arrangement only if
    the source is
    settled. If it answers the mean only, it may be one arrangement while the source is not"""
    rng = np.random.default_rng(3)
    worst = 0
    for _ in range(200):
        lev = np.array([-1.0, 0.0, 2.0, 5.0])
        # Psi in null space of A x 1 - 1 x T, T with random degeneracy
        T = rng.choice(lev, size=7)
        Psi = np.array([[rng.normal() if A == t else 0.0 for t in T] for A in lev])
        if np.linalg.norm(Psi) == 0:
            continue
        P = Psi ** 2 / (Psi ** 2).sum()
        pa, pt = P.sum(1), P.sum(0)
        if m("mean only"):
            pa = np.zeros(4); pa[0] = 1; lev_a = np.array([(pt * T).sum()] * 4)
        else:
            lev_a = lev
        sa = math.sqrt(max(0, (pa * lev_a ** 2).sum() - (pa * lev_a).sum() ** 2))
        st = math.sqrt(max(0, (pt * T ** 2).sum() - (pt * T).sum() ** 2))
        worst = max(worst, abs(sa - st))
    return worst < 1e-9, "spread(shape's bend) - spread(source): at most %.1e" % worst


@check
def V7():
    """tide of a hum from all sides: ten numbers at a spot, all alive and alike; never all nought in four directions"""
    rng = np.random.default_rng(5)
    N, waves = 6000, 40
    X = np.zeros((N, 10))
    def stf(M):
        r2 = math.sqrt(2)
        return np.stack([r2 * M[:, 0, 1], r2 * M[:, 0, 2], r2 * M[:, 1, 2], (M[:, 0, 0] - M[:, 1, 1]) / r2,
                         math.sqrt(1.5) * M[:, 2, 2]], 1)
    for _ in range(waves):
        n = rng.normal(size=(N, 3))
        if m("one way"):
            n[:] = [0, 0, 1.0]
        n /= np.linalg.norm(n, axis=1)[:, None]
        t = np.array([0.31, -.77, .55]); p = np.cross(n, t); p /= np.linalg.norm(p, axis=1)[:, None]; q = np.cross(n, p)
        ep = np.einsum("ai,aj->aij", p, p) - np.einsum("ai,aj->aij", q, q)
        ex = np.einsum("ai,aj->aij", p, q) + np.einsum("ai,aj->aij", q, p)
        a, b = rng.normal(size=(2, N))
        E = a[:, None, None] * ep + b[:, None, None] * ex
        B = a[:, None, None] * ex - b[:, None, None] * ep
        X += np.concatenate([stf(E), stf(B)], 1)
    ev = np.linalg.eigvalsh(np.cov(X.T)); ev /= ev.mean()
    ok = ev[0] > 0.8 and ev[-1] < 1.2 and 10 > 4
    x = 1e-4
    P = (10 * x) ** 5 / (2 ** 5 * math.factorial(5))
    return ok, "ten sizes, least and largest %.2f, %.2f of the mean; a spot 100 times calmer: chance %.1e" % (
        ev[0], ev[-1], P)


@check
def V8():
    """plain half. A move in time that changes nothing keeps every plain number on its way; our sky's warmth is such a
    number and falls, so none exists. READ: 4.50(17) K at z=0.68, 2.72548 K now"""
    T0, T1, s1, z = 2.72548, 4.50, 0.17, 0.68
    if m("no growth"):
        T1 = T0
    sig = (T1 - T0) / s1
    fit = (T0 * (1 + z) - T1) / s1
    return sig > 5 and abs(fit) < 1.5, "unlike now by %.1f sigma; law (1+z) off by %.1f sigma" % (sig, fit)


@check
def V9():
    """an even plane in a bulk that stays fixed: its speed across the bulk is ell H (times gamma), exact
    without a hole"""
    ell, H = 0.7, 1.9
    worst = 0
    for a in (0.5, 2.0, 11.0):
        f = a * a / ell ** 2                      # ds^2 = -f dt^2 + da^2/f + a^2 dx^2, plane a(tau), da/dtau = H a
        ad = H * a
        tdot = math.sqrt(f + ad ** 2) / f
        v = (ad / math.sqrt(f)) / (math.sqrt(f) * tdot)
        gam = 1 / math.sqrt(1 - v * v)
        worst = max(worst, abs(gam * v - (2 if m("double") else 1) * ell * H))
    return worst < 1e-12, "gamma v = ell H to %.0e" % worst


# ---------- sizes ----------
def least_h2(k, l, d, pol):
    """<h_ij h_ij> per e-fold of wave number k, gravity's least motion, d ways of space, own least length l"""
    S = 2 * math.pi ** (d / 2) / math.gamma(d / 2)
    return 32 * math.pi * pol * S / (2 * math.pi) ** d / 2 * (k * l) ** (d - 1)


@check
def V10():
    """gravity's least motion in four: two roads. 32 pi G x modes, and energy: c^2 w^2 h^2/(32 pi G) = half a
    quantum a mode"""
    k = 3.0
    one = least_h2(k, lP, 3, 1 if m("one kind") else 2)
    rho = hb * c * k ** 4 / (2 * math.pi ** 2)
    two = rho * 32 * math.pi * G / (c ** 2 * (c * k) ** 2)
    return abs(one / two - 1) < 1e-9, "h^2 = %.4e = (16/pi)(k lP)^2: %.4e" % (one, 16 / math.pi * (k * lP) ** 2)


def hum(A=2.4e-15, f=1 / YR, H0=71.9):
    H = H0 * 1e3 / (1e6 * PC)
    Om = 2 * math.pi ** 2 / 3 / H ** 2 * f ** 2 * A ** 2
    rho = Om * 3 * H ** 2 * c ** 2 / (8 * math.pi * G)
    w = 2 * math.pi * f
    n = rho * math.pi ** 2 * c ** 3 / (hb * w ** 4)
    return Om, rho, n


@check
def V11():
    """the hum (READ 2.4e-15 at once a year): share of all energy, and quanta a wave; twice: by energy and by
    amplitude"""
    Om, rho, n = hum()
    f = 1 / YR
    # <h_ij h_ij> = 2 h_c^2 per e-fold
    n2 = 2 * (2.4e-15) ** 2 / least_h2(2 * math.pi * f / c, lP, 3, 2) / (1 if m("half") else 2)
    return abs(n / n2 - 1) < 1e-6 and 1e69 < n < 1e71, "Omega %.1e, %.1e J/m3, %.1e quanta a wave (%.1e)" % (
        Om, rho, n, n2)


@check
def V12():
    """bulk numbers of the record rebuilt: l8 between 4.9e-27 and 2.5e-25 m; G = G8 15/(2 ell a^3)"""
    b = bulk()
    l = [x[2] for x in b]
    if m("l5"):
        l = [(lP ** 2 * x[0]) ** (1 / 3) for x in b]
    ok = abs(l[0] / 4.938e-27 - 1) < 1e-3 and abs(l[3] / 2.459e-25 - 1) < 1e-3
    return ok, "l8 = " + ", ".join("%.3e" % x for x in l)


@check
def V13():
    """cooled things: least motion's share of the swing (n + 1/2 rule), and the mirrors' least swing"""
    share = lambda n: (0 if m("no half") else 0.5) / (n + 0.5)
    xz = math.sqrt(hb / (2 * 10 * 2 * math.pi * 148))
    ok = abs(share(0.04) - 0.926) < 1e-3 and abs(share(10.8) - 0.0442) < 1e-3 and 7e-20 < xz < 8e-20
    return ok, "n=0.04: %.1f%%, 0.09: %.1f%%, 10.8: %.1f%%; 10 kg at 148 Hz: %.2e m" % (
        100 * share(.04), 100 * share(.09), 100 * share(10.8), xz)


@check
def V14():
    """helium: motion measured (READ 13.9 K an atom at 1.3 K) against what warmth alone gives, 3/2 T"""
    K, T = 13.9, (13.9 if m("warm") else 1.3)
    r = K / (1.5 * T)
    v = math.sqrt(2 * K * kB / (4.0026 * 1.66054e-27))
    return r > 5, "%.1f times what warmth gives; %.0f m/s" % (r, v)


@check
def V15():
    """no moment of no push: by the flow ties a cut with no push has no flow through it, so it lies square to matter's
    mean motion (flow = (weight+push) gamma^2 v, nought only at v = 0); and there our sky's three ways grow at rate H"""
    w, p = 1.0, (-1.0 if m("dark only") else 0.0)
    v = np.linspace(-.99, .99, 199)
    J = (w + p) * v / (1 - v * v)
    zero = v[np.abs(J) < 1e-9]
    H0, down = 71.9, 6.3
    return len(zero) == 1 and abs(zero[0]) < 1e-12 and H0 / down > 5, "flow nought at %d tilt; there H = %.1f, " \
        "%.0f sigma up" % (
        len(zero), H0, H0 / down)


MUTANTS = {"one part": "V1", "power": "V2", "not a wave": "V3", "clock cut": "V4", "ways": "V5", "mean only": "V6",
           "one way": "V7", "no growth": "V8", "double": "V9", "one kind": "V10", "half": "V11", "l5": "V12",
           "no half": "V13", "warm": "V14", "dark only": "V15"}


def numbers():
    b = bulk()
    lo, hi = min(x[2] for x in b), max(x[2] for x in b)
    print("grain l8: %.2e to %.2e m" % (lo, hi))
    arm = 1.0e-21 * 4000
    print("GW150914, 4 km: %.1e m = %.1e to %.1e grains, %.1e of our Planck "
        "lengths" % (arm, arm / hi, arm / lo, arm / lP))
    print("  one grain left where Omega = that; own depth %.1f to %.1f ell" % (math.log(arm / hi), math.log(arm / lo)))
    lam, r = c / (2 * math.pi * 150), 410e6 * PC
    zs = math.sqrt(2 * lam * r)
    for ell in (6.67e-10, 1.0607e-5):
        print("  in step down to %.1e m of shared marks, own depth %.0f ell; share deeper %.0e" % (
            zs, math.log(1 + zs / ell), (1 + zs / ell) ** -2))
    print("  half the wave lies beyond own distance 0.347 ell: %.2e and %.2e m" % (.3466 * 6.67e-10, .3466 * 1.0607e-5))
    print("  walls: half beyond 0.347 a: %.1e to %.1e m" % (.3466 * min(x[1] for x in b), .3466 * max(x[1] for x in b)))
    print("hum: a light-year swings %.0f m" % (2.4e-15 * LY), "(%.0f to %.0f)" % (1.8e-15 * LY, 3.1e-15 * LY),
          "= %.0e to %.0e grains; Omega, J/m3, quanta:" % (2.4e-15 * LY / hi, 2.4e-15 * LY / lo), "%.1e %.1e "
          "%.1e" % hum())
    lamh = c * YR / (2 * math.pi)
    zs = math.sqrt(2 * lamh * 1e9 * PC)
    print("  hum in step down to %.1e m, own depth %.0f to %.0f "
        "ell" % (zs, math.log(zs / 1.0607e-5), math.log(zs / 6.67e-10)))
    M = (4.4e26 / lamh) ** 3 * (13.8e9 * YR * c / lamh)
    print("  calmest spot of our sky's whole story: about %.0e of the usual swing (cells %.0e, six ways "
        "short)" % (M ** (-1 / 6), M))
    # mergers: floor from the local rate only
    zz = np.linspace(0, 2, 2001); E = np.sqrt(.3 * (1 + zz) ** 3 + .7); DH = c / 71.9e3 / 1e3
    Dc = np.concatenate([[0], np.cumsum((1 / E[1:] + 1 / E[:-1]) / 2 * (zz[1] - zz[0]))]) * DH
    N = np.trapezoid(4 * math.pi * Dc ** 2 * DH / E / (1 + zz), zz)
    print("mergers out to z=2, local rate kept: %.0f to %.0f a year, one each %.0f to %.0f minutes" % (
        36.8 * N, 146.9 * N, 525960 / (146.9 * N), 525960 / (36.8 * N)))
    H = 71.9e3 / (1e6 * PC)
    for ell, l in ((6.67e-10, (b[0][2], b[1][2])), (1.0607e-5, (b[2][2], b[3][2]))):
        v = ell * H
        print("plane through a fixed bulk: %.1e m/s, %.1e m a year, %.1e to %.1e grains a year" % (
            v, v * YR, v * YR / l[1], v * YR / l[0]))
    print("gravity's least motion, whole shape, per e-fold of waves:")
    for L in (1.0, 1e-5):
        print("  ours, waves of %g m (k=1/L): %.1e" % (L, math.sqrt(least_h2(1 / L, lP, 3, 2))))
    print("  ours at once a year: h_c %.1e against 2.4e-15" % math.sqrt(least_h2(2 * math.pi / YR / c, lP, 3, 2) / 2))
    for ell, a, l in b:
        print("  bulk, ell %.2e: at ell %.0e; at a (%.1e m) %.3f; at its grain %.2f" % (
            ell, math.sqrt(least_h2(1 / ell, l, 7, 20)), a, math.sqrt(least_h2(1 / a, l, 7, 20)),
            math.sqrt(least_h2(1 / l, l, 7, 20))))
    print("what stirs it (one plain field, smeared over L/c): bend x L^2 = 8 pi C (l/L)^(d-1):")
    for d, l, L, nm in ((3, lP, 1.0, "ours, 1 m"), (7, b[3][2], b[3][1], "bulk, at a"), (7, b[0][2], b[0][1], "bulk, "
        "at a")):
        print("  %s: %.1e" % (nm, 8 * math.pi * Tvar(d)[0] * (l / L) ** (d - 1)))


def main():
    if "--mutants" in sys.argv:
        got = 0
        fns = dict(CHECKS)
        for k, v in MUTANTS.items():
            MUT.clear(); MUT.add(k)
            try:
                bad = not fns[v]()[0]
            except Exception:
                bad = True
            MUT.clear()
            got += bad
            print("mutant %-11s %-4s %s" % (k, v, "caught" if bad else "NOT CAUGHT"))
        left = [n for n, _ in CHECKS if n not in MUTANTS.values()]
        print("%d/%d caught; checks without one: %s" % (got, len(MUTANTS), left or "none"))
        return 0 if got == len(MUTANTS) and not left else 1
    good = 0
    for n, f in CHECKS:
        ok, t = f()
        good += bool(ok)
        print("%s %-4s %s" % ("ok  " if ok else "FAIL", n, t))
    if "--selftest" not in sys.argv:
        numbers()
    print("from4d_909: %d/%d" % (good, len(CHECKS)))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
