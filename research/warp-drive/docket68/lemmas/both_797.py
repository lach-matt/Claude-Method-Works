#!/usr/bin/env python3
"""both_797.py: one object that is a black and a white hole at once (items 797 to 799).  Beside BOTH-797.md.

Own code; nothing of the record is imported.  Units: c = the hole's radius = 1, light speed 1, hbar 1, so a clock is 1.
Empty hole in five dimensions, f = 1 - 1/r^2, E = 3 pi/(8 G5), heat T = 1/(2 pi), S = pi^2/(2 G5) = (4 pi/3) E,
N = S/ln 2.
eta = (our clock + theirs), both counted forward from the moment through the meeting sphere.  A moment that runs from our
clock to theirs cuts the black part if eta > 0 and the white part if eta < 0 (the naming of 1805.03872, VI).
  exact:    B1 two states; B2 the ratio and the cap; B3 whole and bits; B4 partners; B7 one plane; B8 the average shape
            (given how points are matched); B9 the averaged law on a ray (if the law holds for the whole as it stands);
            B10 shares; B11 a skin of bits (the bits are assumed); B12, B13 a small model; B16 two sewings
  computed: B5, B6 (one shell of light, reduced as in gr-qc/0107102), B14 (light on our plane, by the bare hole)
  estimate: B14's times, B15
  READ:     N = 2.5e28; writes 3.7e25 and 9.3e28 clocks; radii 8.5e-18, 2.1e-16 m; l5 = 6.7e-10 c; 4.1e27 quanta;
            one glow quantum in 2.61 clocks, one of light in 176 (CHECK-743)
  assumed:  round; Einstein's law in the bulk; c = a; that a bit is a thing which can be black or white
Closed here: how shares are found, sorted or read; coupled sides; states of light that keep a face quiet.
Run: python3 both_797.py [--selftest | --mutants]
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.special import erfc

NBITS = 2.5e28
LN2 = math.log(2)
S_NAT = NBITS * LN2
E_H = 3 * S_NAT / (4 * math.pi)              # E in hbar/clock
T_H = 1 / (2 * math.pi)
WRITES = (3.7e25, 9.3e28)
RADII = (8.5e-18, 2.1e-16)
L5 = 6.7e-10
QUANTA = 4.1e27
MUT = None


def m(name):
    return MUT == name


def close(a, b, tol):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


def b1():
    """any passing z between two states of one energy: the lower state is an equal sum, its own mirror, |z| below"""
    rng = np.random.default_rng(1)
    ok, worst = True, 0.0
    for _ in range(200):
        z = complex(*rng.normal(size=2))
        H = np.array([[0, z], [np.conj(z), 0]])
        w, v = np.linalg.eigh(H)
        g = v[:, 0]
        mirror = np.array([[0, 1], [1, 0]]) @ (g if m("B1") else np.conj(g))      # film backwards: swap and conjugate
        over = abs(np.vdot(g, mirror))
        worst = max(worst, abs(over - 1), abs(abs(g[0])**2 - 0.5), abs(w[0] + abs(z)))
        ok &= worst < 1e-12
    return ok, "lower state: equal shares, its own mirror, below either alone by the passing (off %.0e)" % worst


def b2():
    """sizes: the whole passes once a clock; each bit does; what is asked; and the cap for the whole"""
    half = math.pi / 2                                              # passing energy for one full passing a clock
    whole = half / E_H
    each = NBITS * half / E_H
    law = 2 * math.pi**2 / (3 * LN2)
    clocks = {k: each / v for k, v in (("2/3", 2 / 3), ("4/3", 4 / 3), ("4", 4.), ("8", 8.))}
    rng = np.random.default_rng(2)
    cap = 0.0
    for _ in range(300):
        A = rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6))
        H = A @ A.conj().T                                          # any law with no energy below nought
        if m("B2"):
            H = H - 0.9 * np.trace(H).real / 6 * np.eye(6)
        cap = max(cap, abs(H[0, 1]) / math.sqrt(abs(H[0, 0].real * H[1, 1].real)))
    ok = close(each, law, 1e-12) and cap <= 1 + 1e-12 and close(whole, 3.8e-28, 0.02)
    return ok, ("whole once a clock %.1e E; once in l5 %.1e E; each bit once a clock %.2f E; clocks a bit for "
                "2/3, 4/3, 4, 8 E: %.1f %.1f %.1f %.1f; cap %.3f E") % (
        whole, whole / L5, each, clocks["2/3"], clocks["4/3"], clocks["4"], clocks["8"], cap)


def b3():
    """bits that pass one by one give (all black + all white) nothing; their own best state is a product"""
    out = []
    for n in (1, 2, 3, 6):
        d = 2**n
        H = np.zeros((d, d))
        for i in range(d):
            for k in range(n):
                H[i ^ (1 << k), i] -= 1
        cat = np.zeros(d)
        cat[0] = cat[-1] = 1 / math.sqrt(2)
        if m("B3"):
            cat[:] = 1 / math.sqrt(d)
        w, v = np.linalg.eigh(H)
        allblack = v[0, 0]**2
        out.append((n, cat @ H @ cat, w[0], allblack))
    ok = close(out[0][1], -1, 1e-12) and all(abs(x[1]) < 1e-12 for x in out[1:]) and all(
        close(x[2], -x[0], 1e-9) and close(x[3], 2.0**-x[0], 1e-9) for x in out)
    return ok, "gain of all-black + all-white for 1, 2, 3, 6 bits: %s; best state: all black at once 1 in 2^n" % (
        ", ".join("%.0f" % abs(x[1]) for x in out))


def b4():
    """partners: dE ^ dt = dS ^ d(eta)/(2 pi), five dimensions, bare and with lines at a fixed count"""
    r, q, t, G = sp.symbols("r q t G", positive=True)
    ok = True
    for Q in (0, q):
        n = 2 if m("B4") else 3                                     # sphere's dimension
        E = 3 * sp.pi / (8 * G) * (r**2 + Q**2 / r**2)
        S = 2 * sp.pi**2 * r**n / (4 * G)
        k = sp.simplify((1 / r) * (1 - Q**2 / r**4))                # slope of f = 1 - (r+^2 + Q^2/r+^2)/R^2 + Q^2/R^4
        f = lambda R: 1 - (r**2 + Q**2 / r**2) / R**2 + Q**2 / R**4
        R = sp.symbols("R", positive=True)
        ok &= sp.simplify(sp.diff(f(R), R).subs(R, r) / 2 - k) == 0
        eta = k * t
        jac = sp.diff(E, r) * 1 - sp.diff(S, r) * sp.diff(eta, t) / (2 * sp.pi)
        ok &= sp.simplify(jac) == 0
    lim = math.pi / LN2
    return bool(ok), "S/(2 pi) and the clock-angle are partners, bare or charged: (bits)(clocks) >= pi/ln 2 = %.2f" % lim


def white_share(dN, late):
    """share of white at a moment that lies 'late' clocks after the meeting, for a smooth spread dN of the count"""
    sj = dN * LN2 / (2 * math.pi)
    seta = 1 / (2 * sj)
    if m("B5"):
        seta = sj
    return 0.5 * erfc(late / (math.sqrt(2) * seta))


def b5():
    """how sharp the count has to be for black and white at once"""
    dN = 5.0                                                        # by transform, against the closed form
    sj = dN * LN2 / (2 * math.pi)
    j = np.linspace(-12 * sj, 12 * sj, 4001)
    a = np.exp(-j**2 / (4 * sj**2))
    et = np.linspace(-40, 40, 8001)
    amp = np.array([np.sum(a * np.exp(1j * j * (x - 1.0))) for x in et])
    p = abs(amp)**2
    p /= p.sum()
    num = p[et < 0].sum() + 0.5 * p[et == 0].sum()
    ok = close(num, white_share(dN, 1.0), 2e-3)
    from scipy.optimize import brentq
    need10 = brentq(lambda x: white_share(x, 1.0) - 0.10, 0.01, 100) if not m("B5") else 0
    need1 = brentq(lambda x: white_share(x, 1.0) - 0.01, 0.01, 100) if not m("B5") else 0
    ok &= close(white_share(1e-6, 1.0), 0.5, 1e-5)
    bit = T_H * LN2                                                 # one bit in hbar/clock
    slot = math.sqrt(QUANTA) * 0.5 / bit                            # each quantum known to a clock
    longq = [math.sqrt(QUANTA) * 0.5 / w / bit for w in WRITES]     # each as long as the write
    tau = math.sqrt(QUANTA) * 0.5 / (need10 * bit) if need10 else 0
    return ok, ("one clock after: 10 in 100 white if N is sharp to %.1f bits, 1 in 100 at %.1f; for a write %.0e, %.0e; "
                "README: %.0e bits if each quantum is timed to a clock, %.0e, %.0e if as long as a write; quanta longer "
                "than %.0e clocks do; one quantum counts %.1f bits, so in or not in sets the angle to %.2f; a shell "
                "sharp to %.1f bits is %.2f c thick") % (
        need10, need1, need10 / WRITES[0], need10 / WRITES[1], slot, *longq, tau, NBITS / QUANTA,
        math.pi / LN2 / (NBITS / QUANTA), need10, 0.5 / max(need10 * bit, 1e-9))


def b6():
    """one shell of light (the packet of gr-qc/0107102, eq. 9): black share = what of its time lies ahead"""
    kap, lam = 4, 1.0
    pp = np.linspace(1e-6, 40, 8001)
    dp = pp[1] - pp[0]
    phi = pp**(kap + 0.5) * np.exp(-lam * pp)                       # measure dp/p
    amp = phi / np.sqrt(pp)
    amp /= math.sqrt((amp**2).sum() * dp)
    r = np.linspace(0, 60, 6001)
    dr = r[1] - r[0]
    res = []
    for t in (-8.0, 0.0, 8.0):
        F = lambda s: (np.exp(-1j * np.outer(s, pp)) @ amp) * dp / math.sqrt(2 * math.pi)
        fin, fout = F(t + r), F(t - r)                              # falling, rising
        psi = fout - (0 if m("B6") else 1) * fin
        w = np.ones_like(r)
        w[0] = w[-1] = 0.5
        tot = lambda y: (abs(y)**2 * w).sum() * dr
        res.append((tot(fin), tot(fout), tot(psi), abs(psi[0])))
    ok = all(close(x[2], 1, 2e-3) and x[3] < 1e-10 for x in res)
    ok = ok and res[0][0] > 0.99 and close(res[1][0], 0.5, 2e-3) and res[2][1] > 0.99
    return ok, "falling share %.3f, %.3f, %.3f at 8 before, 0, 8 after the turn; the wave is nought at the middle" % (
        res[0][0], res[1][0], res[2][0])


def b7():
    """one plane alone: black, white and any mix of them are one and the same; a sum shows only as a sharper count"""
    levels = [(0, 2), (1, 3), (2, 4), (3, 5)]                       # (N, ways), a toy count
    num = np.concatenate([[n] * g for n, g in levels])
    def state(eta):
        return np.diag(np.exp(-1j * num * eta)) / math.sqrt(len(num))         # sum over the ways, |i>|i>
    A, B = state(0.7), state(-0.7)
    if m("B7"):
        B = B @ np.diag(1 + 0.3 * (num == 1))
        B /= np.linalg.norm(B)
    ours = lambda M: M @ M.conj().T
    gap = np.abs(ours(A) - ours(B)).max()
    joint = abs(np.vdot(A, B))
    s = A + B
    s = s / np.linalg.norm(s)
    cnt = lambda M: np.array([np.diag(ours(M)).real[num == n].sum() for n, _ in levels])
    comb = np.abs(cnt(s) - cnt(A)).max()                            # the sum has its count combed, the mix has not
    even = max(np.ptp(np.diag(ours(s)).real[num == n]) for n, _ in levels)    # within one count: a full blur
    ok = gap < 1e-14 and joint < 0.9 and comb > 0.05 and even < 1e-14
    return ok, ("our plane alone: black against white %.0e; both planes: overlap %.2f; the sum differs from a mix only "
                "in its count (%.2f)") % (gap, joint, comb)


def einstein_diag(g, x):
    """Einstein tensor of a metric without cross terms, mixed components"""
    n = len(x)
    ginv = [1 / a for a in g]
    G = [[[0] * n for _ in range(n)] for _ in range(n)]
    for a in range(n):
        for b in range(n):
            for d in range(n):
                s = 0
                if a == b:
                    s += sp.diff(g[a], x[d])
                if a == d:
                    s += sp.diff(g[a], x[b])
                if b == d:
                    s -= sp.diff(g[b], x[a])
                G[a][b][d] = s * ginv[a] / 2
    Ric = []
    for b in range(n):
        e = 0
        for a in range(n):
            e += sp.diff(G[a][b][b], x[a]) - sp.diff(G[a][b][a], x[b])
            for d in range(n):
                e += G[a][a][d] * G[d][b][b] - G[a][b][d] * G[d][b][a]
        Ric.append(e * ginv[b])
    Rs = sum(Ric)
    return [sp.simplify(q - Rs / 2) for q in Ric]


def b8():
    """the average of the falling and the rising shape, matched by what falls freely: -f dt^2 + dr^2 + r^2 dO"""
    t, r, a, b, d = sp.symbols("t r a b d", positive=True)
    v = 1 / r
    f = 1 - v**2
    dim = [-f, sp.Integer(1), r**2, r**2 * sp.sin(a)**2, r**2 * sp.sin(a)**2 * sp.sin(b)**2]
    if m("B8"):
        dim[0], dim[1] = -f, 1 / f                                  # matched by the still clock: no source at all
    e = einstein_diag(dim, (t, r, a, b, d))
    rho, pr, ps = [sp.simplify(x) for x in (-e[0], e[1], e[2])]
    want = (sp.simplify(pr - 3 / (r**4 * f)) == 0, sp.simplify(ps + 1 / (r**4 * f) + 1 / (r**6 * f**2)) == 0)
    x = sp.symbols("x", positive=True)                              # r^2 = 1 + x^2: light runs by dt = dr/sqrt f = dx
    even = sp.simplify((1 / sp.sqrt(-dim[0] / dim[1])).subs(r, sp.sqrt(1 + x**2)) * sp.diff(sp.sqrt(1 + x**2), x)) == 1
    ok = rho == 0 and all(want) and even
    return bool(ok), ("8 pi G5 times: weight %s; along %s > 0; sideways %s < 0; on a ray above nought; light from 3 c "
                      "gets to c in %.2f clocks") % (rho, sp.factor(pr), sp.factor(ps), math.sqrt(8))


def b9():
    """light's sphere on a ray: d<th> = -<th^2>/3 - 8 pi G5 <T>.  A sum that stands with <th> = 0 at size 1"""
    E = 3 * math.pi / 8                                             # times G5
    th = 3.0                                                        # 3/r times dr = -+1 on a ray of far energy 1
    area = 2 * math.pi**2
    stand = -(th**2 / 3) / (8 * math.pi) * area / E                 # E for each radius of ray
    jump = -(2 * th) / (8 * math.pi) * area / E                     # black to white at one stroke
    # let go: no source, start with nought on average, halves +-3: the average falls at once
    xs = np.linspace(0, 0.2, 2001)
    halves = [s * 3 / (1 + s * xs) for s in (1, -1)]
    mean = 0.5 * (halves[0] + halves[1])
    if m("B9"):
        mean = -mean
    slope = (mean[1] - mean[0]) / (xs[1] - xs[0])
    ok = close(stand, -2, 1e-12) and close(jump, -4, 1e-12) and close(slope, -3, 1e-2) and mean[-1] < 0
    return ok, "turn at one stroke %.0f E; to stand as a sum %.0f E for each radius of ray; let go, the mean falls" % (
        jump, stand)


def b10():
    """the push: one face's heat times its bits is half of what a seam lacks; two sides add, two colours average"""
    rng = np.random.default_rng(3)
    rho = 1e-6
    G5 = 1.0
    face = (1 / (2 * math.pi * rho)) / (4 * G5)                     # local heat times bits by area, in nats
    missing = 1 / (4 * math.pi * G5 * rho)
    share = T_H * S_NAT / E_H                                       # the whole face, far clock, in E
    lo, hi = 9.0, -9.0
    for _ in range(4000):
        A = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
        P = A @ A.conj().T
        P[0, 0] = P[1, 1] = p0 = math.sqrt(P[0, 0].real * P[1, 1].real)       # black and white push alike
        if m("B10"):
            P[0, 1] *= 2
            P[1, 0] *= 2
        v = np.array([1, 1]) / math.sqrt(2)
        x = (v @ P @ v).real / p0
        lo, hi = min(lo, x), max(hi, x)
    two = 2 * T_H * LN2 / (2 * T_H * S_NAT)                         # a sum of just two things holds one bit
    ok = close(2 * face, missing, 1e-12) and close(share, 2 / 3, 1e-12) and lo > -1e-9 and 1.9 < hi <= 2 + 1e-9
    return ok, ("face %.3f of the push, %.4f E in all; colours of one face: %.2f to %.2f shares; a sum of two only: "
                "%.0e of the push") % (face / missing, share, lo, hi, two)


def b11():
    """a skin of bits, each in its own even sum: pushes as hard as it lies below nought; where it holds a throat"""
    # the seam at radius R, gate g = sqrt(1 - 1/R^2), alike both ways, times 8 pi G5: weight -6 g/R, push
    # 2/(R^3 g) + 4 g/R
    from scipy.optimize import brentq
    size = lambda g: 1 / math.sqrt(1 - g * g)
    wt = lambda g: -6 * g / size(g)
    pu = lambda g: 2 / (size(g)**3 * g) + 4 * g / size(g)
    ratio = -1 / 3 if m("B11") else -1.0                            # push over weight
    g0 = brentq(lambda g: pu(g) - ratio * wt(g), 0.01, 0.999) if ratio == -1 else 0.9
    R0 = size(g0)
    E = 3 * math.pi / 8
    area = 2 * math.pi**2 * R0**3
    far = wt(g0) * g0 * area / (8 * math.pi) / E
    bits = NBITS * R0**3
    rate = -far * E_H / (bits * math.pi / 2)                        # passings a bit, a far clock
    q = L5
    need = pu(q) / -wt(q)
    raybits = 4 * q * q * E_H / (math.pi / 2)
    # a weightless push: U = T S - p A for a skin alike all over, so U = 0 asks p A = T S
    ok = close(R0, math.sqrt(2), 1e-9) and close(far, -4, 1e-9) and close(g0, math.sqrt(0.5), 1e-9)
    return ok, ("holds at %.4f c, gate %.3f, %.2f E on a scale, each bit once in %.1f clocks; at one l5 the push has to "
                "be %.0e times the weight; light's turn there takes %.0e bits, once a clock") % (
        R0, g0, far, 1 / rate, need, raybits)


def model(g=0.7, D=0.4):
    """hole black or white; README in our sky, inside, in theirs.  Order: B1 Bi Bn W1 Wi Wn"""
    H = np.zeros((6, 6))
    H[0, 1] = H[1, 0] = g                                           # into black, from ours
    H[4, 5] = H[5, 4] = g                                           # out of white, to theirs
    for k in range(3):
        H[k, k + 3] = H[k + 3, k] = -D                              # the passing
    if m("B12"):
        H[1, 2] = H[2, 1] = g                                       # out of black, to theirs: no passing asked
    return H


def b12():
    """in, pass, out: never fewer steps, though the hole is both from the start; as good back as over"""
    H = model()
    one = np.zeros(6)
    one[0] = 1
    even = np.zeros(6)
    even[0] = even[3] = 1 / math.sqrt(2)
    proj = np.zeros((6, 6))
    proj[2, 2] = proj[5, 5] = 1
    def first(v):
        x = v.copy()
        for k in range(9):
            if np.linalg.norm(proj @ x) > 1e-12:
                return k
            x = H @ x
        return 99
    w, v = np.linalg.eigh(H)
    U = lambda t: v @ np.diag(np.exp(-1j * w * t)) @ v.T
    sym = max(abs(abs(U(t)[5, 0]) - abs(U(t)[0, 5])) for t in (1.0, 3.3, 9.0))
    H0 = model(D=0.0)
    w0, v0 = np.linalg.eigh(H0)
    nopass = max(abs((v0 @ np.diag(np.exp(-1j * w0 * t)) @ v0.T @ even)[k]) for t in (1., 5., 20.) for k in (2, 5))
    st = v[:, 0]
    still = max(abs(np.linalg.norm(proj @ U(t) @ st) - np.linalg.norm(proj @ st)) for t in (1., 7.))
    share = np.linalg.norm(st[[2, 5]])**2
    mirror = close(share, np.linalg.norm(st[[0, 3]])**2, 1e-9)
    ok = first(one) == 3 and first(even) == 3 and sym < 1e-12 and nopass < 1e-12 and still < 1e-12
    ok = ok and mirror and share <= .5
    return ok, ("steps to come out: %d if black, %d if both; over = back to %.0e; without passing %.0e gets out; in a "
                "state that stands still the chance over there never moves (off %.0e) and is as large as over here") % (
        first(one), first(even), sym, nopass, still)


def b13():
    """bit by bit: how alike the passings must be for less than one quantum to stay behind"""
    x = math.sqrt(1 / QUANTA) / (math.pi / 2)
    lost = math.cos(math.pi / 2 * (1 + (2 * x if m("B13") else x)))**2 if x > 1e-7 else (
        (2 if m("B13") else 1) * math.pi / 2 * x)**2
    ok = close(lost * QUANTA, 1, 1e-6)
    return ok, "rates alike to 1 in %.0e; one passing of the whole leaves nothing behind or all" % (1 / x)


def share_in(w, l=1):
    """share of a wave of light (on our plane, V = f l(l+1)/r^2) that goes into the bare hole"""
    f = lambda r: 1 - 1 / r**2
    r0 = 1 + 1e-6
    x0 = r0 + 0.5 * math.log((r0 - 1) / (r0 + 1))
    y0 = [math.cos(w * x0), -math.sin(w * x0), w * -math.sin(w * x0), w * -math.cos(w * x0)]
    r1 = max(60 / w, 200.)
    fun = lambda r, y: [y[2] / f(r), y[3] / f(r), (l * (l + 1) / r**2 - w * w / f(r)) * y[0],
                        (l * (l + 1) / r**2 - w * w / f(r)) * y[1]]
    s = solve_ivp(fun, (r0, r1), y0, rtol=1e-9, atol=1e-30, method="DOP853")
    u, du = complex(s.y[0, -1], s.y[1, -1]), complex(s.y[2, -1], s.y[3, -1])
    # match with free waves of that l (l = 1): h = e^{iz}(1 + i/z)
    z = w * r1
    hp = np.exp(1j * z) * (1 + 1j / z)
    dhp = w * (1j * np.exp(1j * z) * (1 + 1j / z) + np.exp(1j * z) * (-1j / z**2))
    hm, dhm = np.conj(hp), np.conj(dhp)
    det = hp * dhm - hm * dhp
    B = (hp * du - u * dhp) / det                                   # coming in
    return 1 / abs(B)**2


def b14():
    """what tells black from white: the glow, the README's own light, the sky's cold light"""
    g103, g120 = share_in(1.03), share_in(1.2)
    lows = [share_in(w) / w**4 for w in (0.02, 0.01)]
    if m("B14"):
        lows = [share_in(w) / w**3 for w in (0.02, 0.01)]
    C = lows[1]
    kT = [2.725 * 8.617333e-5 * a / 1.973270e-7 for a in RADII]
    sky = [6 / (2 * math.pi) * C * 24.8863 * x**5 for x in kT]
    waits = [w / QUANTA for w in WRITES]
    ok = close(g103**2, 0.955, 3e-3) and close(g120**2, 0.988, 3e-3) and close(lows[0], lows[1], 0.03)
    return ok, ("in at colours 1.03, 1.2: %.3f %.3f (two hills: the record's 0.955, 0.988); at red %.2f w^4; the sky's "
                "cold light goes in %.0e, %.0e times a clock, %.0e in the longest write; the README's own: one in %.3f "
                "or %.0f clocks") % (
        g103, g120, C, *sky, sky[1] * WRITES[1], *waits)


def b15():
    """on top of a hill with one e-fold a clock: how long the least quantum spread keeps the whole there"""
    t = 0.5 * math.log(E_H * (E_H if m("B15") else 1))
    ok = close(t, 31.8, 0.02)
    return ok, "some %.0f clocks, then it has run off, both ways at once" % t


def b16():
    """two sewings of opposite points: a half turn leaves no angle at all; time kept, the angle is twice our clock"""
    t, p = 0.8, 1.7
    T, X = p * math.sinh(t), p * math.cosh(t)
    half = (-T, -X)
    kept = (T, -X)
    if m("B16"):
        half, kept = kept, half
    theirs = lambda P: math.atanh(P[0] / -P[1])                     # their clock, counted forward
    a, b = t + theirs(half), t + theirs(kept)
    ok = abs(a) < 1e-12 and close(b, 2 * t, 1e-12)
    return ok, "eta at our clock t: half turn 0 always; time kept 2 t"


CHECKS = [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15, b16]


def run(only=None):
    good = True
    for fn in CHECKS:
        if only and fn.__name__.upper() != only:
            continue
        try:
            ok, msg = fn()
        except Exception as e:                                      # a mutant may break the sum itself
            ok, msg = False, "broke: %r" % e
        good &= bool(ok)
        if not only:
            print("%-4s %s  %s" % (fn.__name__.upper(), "ok  " if ok else "FAIL", msg))
    return good


def main():
    global MUT
    t0 = time.time()
    if "--mutants" in sys.argv:
        caught = 0
        for fn in CHECKS:
            MUT = fn.__name__.upper()
            r = run(MUT)
            caught += not r
            print("%-4s %s" % (MUT, "caught" if not r else "NOT CAUGHT"))
        MUT = None
        print("%d of %d mutants caught, %.1f s" % (caught, len(CHECKS), time.time() - t0))
        return 0 if caught == len(CHECKS) else 1
    good = run()
    print("%s, %.1f s" % ("all pass" if good else "FAILED", time.time() - t0))
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
