#!/usr/bin/env python3
"""NUMBERS-910: how far numbers settle gravity's quantum half. Own code. n1 to n21.
usage: numbers_910.py | --selftest | --mutants      (numpy, scipy; SI units)"""
import sys, math
import numpy as np
from math import pi, sqrt
from scipy.special import erfc, gamma, kv
from scipy.integrate import quad
from scipy.linalg import expm
BUG = None
def bug(n): return BUG == n
G, hbar, c, kB, u = 6.6743e-11, 1.054571817e-34, 2.99792458e8, 1.380649e-23, 1.66053907e-27
lP = sqrt(hbar * G / c**3); Gh = G * hbar; yr = 3.156e7
X_ray = 4.5e-10                     # m, READ 2610.35608: grain over this, 95 in 100, noise white to 1e18 Hz

# ---------- 1. the least jitter of a gravity that is not quantum
def floor_uniform(R, d=None):
    """one-sided S_a of the difference of two equal balls (radius R, d apart), least kernel: push growth (4
    pi/3) G hbar rho M
    each; one-sided = 2 x; two balls; and the bit they share, 8 G hbar/d^3"""
    V = 4 * pi / 3 * R**3
    one = 2 * (4 * pi / 3) * Gh / V if not bug('n1') else 2 * (4 * pi / 3) * Gh / V * 9
    return 2 * one + (8 * Gh / d**3 if d else 0.)
def n1():
    """LISA Pathfinder: 1.74e-15 m/s2 per root Hz (READ, 2611.38148, (41), H48) over the floor for its cubes as balls"""
    S = floor_uniform(28.5e-3, 0.376); return math.sqrt(S), 1.74e-15 / math.sqrt(S), (1.74e-15)**2 / S

def n2():
    """how the jitter is split doesn't matter: total = (k + 1/k)/2 of the least, never under it; so what shuts the least
    law shuts every split. Grain from 907's 5.5e-14 m to the X-rays' own"""
    k = np.logspace(-12, 12, 200001); tot = (k + 1 / k) / 2 if not bug('n2') else k / 2
    return float(tot.min()), float(k[tot.argmin()]), X_ray / 5.5e-14

# ---------- 2. two bodies: what jitter keeps them from sharing; and does its colour matter?
def lowest(V):
    """least eigenvalue of (V with p2 -> -p2) + i J/2: under nought means they share (hbar = 1)"""
    P = np.diag([1., 1., 1., -1.]); J = np.array([[0, 1], [-1, 0]]); O = np.kron(np.eye(2), J)
    return np.linalg.eigvalsh(P @ V @ P + 0.5j * O)[0]
def share_rate(N, K=1e-3, r=6.0):
    """free of all else: H = K x1 x2, push noise N each; best squeezed start; share after a short time?"""
    # start: both squeezed in place (narrow) so that the pull tells; V = diag(e^-r/2, e^r/2, ..)
    t = 1e-3 / K; s = math.exp(r) / 2
    A = np.zeros((4, 4)); A[1, 2] = A[3, 0] = -K                   # dp1 = -K x2, dp2 = -K x1
    V0 = np.diag([s, .25 / s, s, .25 / s])                         # wide in place, sharp in push
    M = expm(A * t); D = np.diag([0, N, 0, N]) * t
    return lowest(M @ V0 @ M.T + D)
def threshold(f, lo, hi, tol=1e-4):
    while hi / lo > 1 + tol:
        m = math.sqrt(lo * hi)
        if f(m) < -1e-12: lo = m
        else: hi = m
    return math.sqrt(lo * hi)
def n3():
    """N over hbar K at which sharing stops: 1 (so S1 + S2 = 2 hbar K = 4 G m^2 hbar/d^3, as READ in 2603.26075, (26))"""
    K = 1e-3; return threshold(lambda N: share_rate(N, K), 1e-2 * K, 1e2 * K) / K * (1 if not bug('n3') else 2)

def ring(kind, N, K=2e-3, W=1.0, Gam=0.1, r=3.0, cyc=20):
    """two swings of beat W, pull K x1 x2, each with its own push noise: white; only near W ('band'); all but
    near W ('notch').
    Exact for bell-shaped states: noise made by a filter y'' + 2 Gam y' + W^2 y = w. Returns the lowest value reached"""
    n = 8; A = np.zeros((n, n))                                    # x1 p1 x2 p2 y1 v1 y2 v2
    A[0, 1] = A[2, 3] = 1; A[1, 0] = A[3, 2] = -W * W; A[1, 2] = A[3, 0] = -K
    for a, b in ((4, 5), (6, 7)): A[a, b] = 1; A[b, a] = -W * W; A[b, b] = -2 * Gam
    B = np.zeros((n, 2)); B[5, 0] = B[7, 1] = 1
    if bug('n4'): kind = 'white'
    if kind == 'white': B[1, 0] = B[3, 1] = 1
    if kind == 'band': A[1, 5] = A[3, 7] = 2 * Gam
    if kind == 'notch': B[1, 0] = B[3, 1] = 1; A[1, 5] = A[3, 7] = -2 * Gam
    Q = N * B @ B.T; dt = 0.02
    F = np.block([[-A, Q], [np.zeros((n, n)), A.T]]); E = expm(F * dt); M = E[n:, n:].T; D = M @ E[:n, n:]
    V = np.zeros((n, n)); s = math.exp(2 * r) / 2
    V[:4, :4] = np.diag([s, .25 / s, s, .25 / s])                  # both sharp in push, as in n3
    v = N / (4 * Gam); V[4, 4] = V[6, 6] = v / W**2; V[5, 5] = V[7, 7] = v
    low = 0.
    for i in range(int(cyc * 2 * pi / W / dt)):
        V = M @ V @ M.T + D; V = (V + V.T) / 2
        if i % 25 == 0: low = min(low, lowest(V[:4, :4]))
    return low
def n4():
    """colour is no way out: white over the floor, no sharing; twice the floor at the swings' own beat but
    quiet elsewhere, or
    twenty times the floor everywhere but quiet at that beat: they share. So the floor N(w) >= hbar |chi(w)| holds
    beat by beat"""
    K = 2e-3
    return [ring(k, m * K, K, cyc=60 if k == 'white' else 120) for k, m in (('white', .9), ('white', 1.1), ('band',
        2), ('notch', 20))]

# ---------- 3. bounds on the grain R0 (balls of bell shape, least law), by the beat at which each hears
def heat(R0): return Gh / (4 * sqrt(pi) * R0**3) * (1 if not bug('n5') else 100)      # W per kg, exact for any binding
def n5():
    """coldest copper, 10 pW/kg (READ, 2109.14980): grain over"""
    return X_ray * (heat(X_ray) / 1e-11)**(1 / 3), heat(X_ray)
def n6():
    """free atoms: Rb-87 cloud, 20 +- 30 pK/s (READ, 1605.01891): two errors up, 80 pK/s; energy 3/2 k dT/dt"""
    m = 87 * u; E = 1.5 * kB * 80e-12 / (1 if not bug('n6') else 1e6); return (m * Gh / (4 * sqrt(pi)) / E)**(1 / 3)
def n7():
    """Pathfinder with bell-shaped grains smaller than the lattice's gaps: gold and platinum, 1.928 kg each"""
    m = 197 * u if not bug('n7') else 197e3 * u
    S = lambda R0: 2 * 2 * (4 * pi / 3) * Gh * m / (8 * pi**1.5 * R0**3) / 1.928
    return (S(1.0) / (1.74e-15)**2)**(1 / 3)
def n8():
    """the grain's top: weights smeared (bell shape, R0 each) pull too little across 52 um. Flat plates 54 um thick; the
    measured limit (own-strength extra pull, reach 38.6 um; READ, 2002.11761) sets how big a change would be seen.
    Estimate"""
    g, th, lam = 52e-6, 54e-6, 38.6e-6; z = np.linspace(0, th, 121); a, b = np.meshgrid(z, z); Z = g + a + b
    seen = np.exp(-Z / lam).mean()
    miss = lambda R0: erfc(Z / (2 * R0)).mean() if not bug('n8') else erfc(Z / (200 * R0)).mean()
    lo, hi = 1e-6, 1e-3
    while hi / lo > 1.001:
        m = sqrt(lo * hi)
        if miss(m) < seen: lo = m
        else: hi = m
    return lo, seen
def n9():
    """powers of ten of grain: from the least length to the top, shut and open; and how much jitter is still free"""
    top = n8()[0]; whole = math.log10(top / lP); op = math.log10(top / X_ray)
    if bug('n9'): op = whole
    nu2 = n1()[2]; Rstar = X_ray * nu2**(1 / 3)                    # above it Pathfinder hears better than X-rays
    return whole, op, 1 - op / whole, Rstar, 2 * math.log10(2 * nu2), math.log10(top / n6()) / whole
def n10():
    """the number that shuts all grains at once: warmth x rate of loss for a solid weight. 4 k T g/m = 2 (4
    pi/3) G hbar rho"""
    f = lambda rho: 2 * pi / 3 * Gh * rho / kB * (1 if not bug('n10') else 1e3)
    lpf = (1.74e-15)**2 / 2 * 1.928 / (4 * kB); lev = 0.02 * 2 * pi * 26.7 / 9.3e6
    return f(2e4), f(2e4) / (2 * pi), lpf / f(19881.), lev / f(7.5e3)

# ---------- 4. a plain gravity with one light cone, no memory and so no grain
def n11():
    """blur e^-C (4 pi G/c^2)^2 int Dm^2 c t (READ, 2605.05375, (92), (101)); weight in nuclei: int Dm^2 = 2 M rho_n.
    Floors of C: 1.3e55 (Pathfinder), 1.1e66 (waves), READ there. Tops from fringes: Cs, 70 s, contrast 0.03; 172
    kDa, 12 ms"""
    pre = (4 * pi * G / c**2)**2 * c; rn = u / (4 / 3 * pi * (1.2e-15)**3) if not bug('n11') else 1e-10
    ex = lambda M, t: pre * 2 * M * rn * t
    Cs = math.log(1 / 0.03) / ex(133 * u, 70.); mol = 1.0 / ex(172e3 * u, 2 * 0.983 / 160)
    kick = 1.3e55 * pre * 2 * u * rn                               # a second, for each nucleon
    return Cs, mol, math.log10(1.3e55 / Cs), math.log10(1.1e66 / Cs), kick, math.log10(kick * 9.0e29 * yr), rn
def n12():
    """the same law with a grain after all: how big must it be? (Cs, 70 s; contrast 0.03; floors as in n11)"""
    pre = (4 * pi * G / c**2)**2 * c * 70 * 2 * (133 * u)**2 / (8 * pi**1.5); L = math.log(1 / 0.03)
    r = lambda C: (C * pre / L)**(1 / 3) if not bug('n12') else (C * pre / L)**(1 / 6)
    return r(1.3e55), r(1.1e66)

# ---------- 5. feeling only the average
def n13():
    """a weight, half here and half there, shares with a far partner. The partner looks 'here or there', or
    'plus or minus'.
    A probe that feels the mean gets a push g or -g in the first case, 0 in the second: its spread tells at once. A
    jitter law,
    linear in the state, gives the same both times. Returns (spread mean-law case 1, 2; linear law case 1, 2)"""
    Z = np.diag([1., -1.]); L, R = np.array([1, 0.]), np.array([0, 1.]); p, m = (L + R) / sqrt(2), (L - R) / sqrt(2)
    mean = lambda states: float(np.mean([(s @ Z @ s)**2 for s in states]))
    lin = lambda states: float(np.mean([s @ (Z @ Z) @ s for s in states]))
    return mean((L, R)), mean((p, m) if not bug('n13') else (L, R)), lin((L, R)), lin((p, m))

# ---------- 6. Einstein's law from the count of what is shared, weak fields, n ways of space, straight across sheets
def ball_mean(f, n, R, surface=False, m=40):
    """mean over a ball (or its skin) in n ways of a function of y = one coordinate: weight (R^2 -
    y^2)^((n-1)/2) or ^((n-3)/2)"""
    p = (n - 3) / 2 if surface else (n - 1) / 2
    w = lambda y: (R * R - y * y)**p
    pts = [0.3 * R]
    return quad(lambda y: f(y) * w(y), -R, R, points=pts, limit=200)[0] / quad(w, -R, R)[0]
def n14(n=7):
    """space (1 + 2 psi) delta, psi = a kinked sheet at y0 = 0.3 R plus a smooth part, y^4: skin's change at fixed room
    against the weighed bend  -int (R^2 - r^2)/2R G00: equal, exactly, kink and all (Green's rule)"""
    R, y0, s = 1.0, 0.3, 0.7; psi = lambda y: -s * abs(y - y0) + 0.4 * y**4
    skin, room = ball_mean(psi, n, R, True), ball_mean(psi, n, R)
    left = (n - 1) * (skin - room)                                 # (dA - (n-1)/R dV)/A, A = n V/R
    lap = lambda y: 4.8 * y**2                                     # the smooth part of psi''
    # weight f = (R^2-r^2)/2R; G00 = -(n-1) lap psi; mean over the slice at height y of (R^2-r^2): (R^2-y^2) 2/(n+1)
    V = pi**(n / 2) / gamma(n / 2 + 1) * R**n; A = n * V / R; Vs = pi**((n - 1) / 2) / gamma((n + 1) / 2)
    sl = lambda y: Vs * (R * R - y * y)**((n - 1) / 2) * (R * R - y * y) * 2 / (n + 1) / (2 * R)
    right = (n - 1) * (quad(lambda y: lap(y) * sl(y), -R, R)[0] - 2 * s * sl(y0) * (1 if not bug('n14') else 0)) / A
    return left, right
def n15():
    """an even energy in the ball: skin lost at fixed room is Omega R^d/(d^2 - 1) G00 (d = 8: Omega_6 R^8/63); with
    S = eta x skin and the shared bits' 2 pi/hbar x weighed energy, G = 1/(4 hbar eta). Returns the 63, and 8 pi G
    hbar eta/2 pi"""
    n = 7; R = 1.0; Om = 2 * pi**(n / 2) / gamma(n / 2)
    I = quad(lambda r: (R * R - r * r) / (2 * R) * Om * r**(n - 1), 0, R)[0]
    eta = 1 / 4. if not bug('n15') else 1 / 2.                     # in units of 1/(hbar G)
    return Om * R**8 / I, 2 * pi / eta / (8 * pi)

# ---------- 7. one round of quanta
def loop(D):
    """Newton's pull in D directions: the part  c x (hbar G_D/c^3)/r^(D-2)  that one round of one light plain field adds.
    From the field's two-quanta states: rho_T = (2/pi) k^4 Phi2/((D-1)(D+1)), k = mu/2"""
    Om = lambda n: 2 * pi**(n / 2) / gamma(n / 2)                  # skin of the ball in n ways
    Phi = (2 * pi)**(2 - D) / 8 * Om(D - 1) * 0.5**(D - 4)         # times mu^(D-4)
    rho = 2 / pi / 16 * Phi / ((D - 1) * (D + 1))                  # times mu^D
    if bug('n16'): rho *= 2
    n = D - 1; nu = n / 2 - 1
    yuk = lambda mu: (2 * pi)**(-n / 2) * mu**nu * kv(nu, mu)      # at r = 1; massless: gamma(nu)/(4 pi^(n/2))
    I = quad(lambda mu: 2 * mu * mu**(D - 4) * yuk(mu), 0, 60)[0] / (gamma(nu) / (4 * pi**(n / 2)))
    return 8 * pi * rho * ((D - 2) / (D - 1)) / ((D - 3) / (D - 2)) * I
def n16():
    """D = 4: 1/45 pi (READ, hep-th/0003237, (1)); D = 8: 3/(280 pi^3), new. A charged light one counts 6 in
    four, 56 in eight"""
    f = lambda D: (D - 1) * 2**(D // 2) // 2
    return loop(4) * 45 * pi, loop(8), f(4), f(8)
def n17():
    """sizes: 41/10 pi (l_P/r)^2 at 52 um; the depth's 2 l^2/3 r^2 read as rounds of N light fields on our plane: N"""
    N = 30 * pi * (10.607e-6 / lP)**2; r = 52e-6
    if bug('n17'): N *= 1e6
    return 41 / (10 * pi) * (lP / r)**2, N, N / (45 * pi) * (lP / r)**2, 2 / 3 * (10.607e-6 / r)**2

# ---------- 8. our record's numbers
def n18():
    """dark energy in the record's unit hbar c/16 pi^2 l^4: at l = 8.24 um; gravity's own round there, -0.1385
    (SCALE-630)"""
    rho = 0.69 * 3 * (67.7e3 / 3.0857e22)**2 / (8 * pi * G) * c**2; l = 8.24e-6 if not bug('n18') else 8.24e-5
    D = rho * 16 * pi**2 * l**4 / (hbar * c); return D, 0.1385 / D
def n19():
    """heaviest in two places (172 kDa) against the lightest whose pull was felt (7.6 mg, READ, October 2026)"""
    return 7.6e-6 / (172e3 * u) / (1 if not bug('n19') else 1e6)

def n20():
    """two weights, each here or there, pull phase g Z Z. Noise on places at the floor (each blurs at rate g):
    no share, ever.
    Noise that keeps all energy (jumps made of the pull's own energy, rate y g^2): they share. Negativity, best over
    time"""
    Z = np.diag([1., -1.]); I2 = np.eye(2); ZZ = np.diag(np.kron(Z, Z)); z1 = np.diag(np.kron(Z, I2))
    z2 = np.diag(np.kron(I2, Z))
    best = [0., 0.]
    for t in np.linspace(0, 3, 301):
        for i, (f, y) in enumerate(((1.0 if not bug('n20') else 0.1, 0.), (0., 0.05))):
            d = lambda a: (a[:, None] - a[None, :])
            rho = 0.25 * np.exp(-1j * t * d(ZZ) - t * f * (d(z1)**2 + d(z2)**2) / 2 / 2 * 2 - y * t * d(ZZ)**2 / 2)
            pt = rho.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
            best[i] = max(best[i], -float(np.linalg.eigvalsh(pt)[0]))
    return best
def n21():
    """blur as a bare rule of lifetime, hbar/E with nuclei as grains: 172 kDa in two places (flight 12.3 ms,
    READ, 2507.21211);
    and the pulsars' hum (2.4e-15 at 1/yr, READ by a sister, 2306.16213) as a top on the one-cone law, against LVK's
    3.3e-67"""
    N, m, R = 172e3 / 23, 23 * u, 1.2e-15 * 23**(1 / 3); rate = N * 1.2 * G * m * m / (hbar * R)
    if bug('n21'): rate *= 1e12
    f = 1 / yr; H = 2.2e-18; Om = 2 * pi**2 / (3 * H * H) * f * f * (2.4e-15)**2
    D = 12 * pi**2 * Om * (H / (2 * pi * f))**3
    return 1 / rate / 0.0123, D, math.log10(D / 3.3e-67)

near = lambda a, b, e: abs(a - b) <= e * abs(b)
CHECKS = {
    'n1': lambda r: near(r[1], 5.38e4, 0.10),                                      # print's own number
    'n2': lambda r: near(r[0], 1, 1e-6) and near(r[2], 8182, 0.01),
    'n3': lambda r: near(r, 1, 0.02),
    'n4': lambda r: r[0] < -1e-3 and r[1] > -1e-9 and r[2] < -1e-3 and r[3] < -0.1,
    'n5': lambda r: near(r[0], 4.6e-12, 0.03),                                     # print
    'n6': lambda r: 3e-13 < r < 6e-13,
    'n7': lambda r: 8.2e-14 / 1.7 < r < 8.2e-14 * 1.7,                             # print, other conventions
    'n8': lambda r: 2e-5 < r[0] < 1e-4,
    'n9': lambda r: near(r[0], 30.5, 0.02) and 4.5 < r[1] < 5.5,
    'n10': lambda r: near(r[1], 3.4e-18, 0.05) and r[2] > 1e8,
    'n11': lambda r: r[2] > 4 and r[3] > 15 and 100 < r[4] < 600 and near(r[6], 2.3e17, 0.05),
    'n12': lambda r: 1e-13 < r[0] < 5e-13 and 5e-10 < r[1] < 2e-9,
    'n13': lambda r: r[0] == 1 and abs(r[1]) < 1e-12 and near(r[2], r[3], 1e-12),
    'n14': lambda r: near(r[0], r[1], 1e-6),
    'n15': lambda r: near(r[0], 63, 1e-9) and near(r[1], 1, 1e-9),
    'n16': lambda r: near(r[0], 1, 1e-6) and near(r[1], 3 / (280 * pi**3), 1e-6) and r[2] == 6 and r[3] == 56,
    'n17': lambda r: near(r[2], r[3], 1e-9),
    'n18': lambda r: near(r[0], 0.012, 0.05),                                      # LIGHTLAW-665
    'n19': lambda r: near(r, 2.7e16, 0.03),
    'n20': lambda r: r[0] < 1e-9 and r[1] > 0.3,
    'n21': lambda r: 1e9 < r[0] < 1e12 and 25 < r[2] < 30}
def passes(n): return bool(CHECKS[n](globals()[n]()))
if __name__ == '__main__':
    if len(sys.argv) == 1:
        for n in CHECKS: print(n, globals()[n]())
        print('n14, three ways', n14(3))
    elif sys.argv[1] == '--selftest':
        bad = [n for n in CHECKS if not passes(n)]; print(len(CHECKS) - len(bad), 'of', len(CHECKS), 'pass', bad)
        sys.exit(bool(bad))
    elif sys.argv[1] == '--mutants':
        missed = []
        for n in CHECKS:
            BUG = n
            try: got = passes(n)
            except Exception: got = False
            if got: missed.append(n)
        BUG = None; print(len(CHECKS) - len(missed), 'of', len(CHECKS), 'broken copies caught', missed)
        sys.exit(bool(missed))
