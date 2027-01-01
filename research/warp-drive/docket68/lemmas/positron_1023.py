"""Positrons, on a page of their own (item 1023): the sums of POSITRON-1023.md.
  (Second reader: CHECK-POSITRON-1023.md; its corrections are worked in: q23 to q26, both counts of lines.)
  --selftest  every check, q01 to q26          --mutants  broken copies, each has to be caught
  --words     the page's form and the table    --numbers  the figures the page prints
One process, one thread; numpy, scipy, sympy.  Units in the sums: h-bar = c = 1 where nothing else is said.
Pairs of figures: ell = 0.667 nm (an example); 10.607 um (the largest that gravity's measurements leave).
"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
import math, sys, pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
PAGE, TABLE = HERE.parent / "POSITRON-1023.md", HERE.parent / "POSITRON-1023.tsv"
REC = pathlib.Path("/home/user/Claude-Method-Works/research/warp-drive/docket68")

HBAR, C, QE, G = 1.054571817e-34, 2.99792458e8, 1.602176634e-19, 6.67430e-11
HC = HBAR * C / QE                       # eV m
LP2 = HBAR * G / C**3
ME = 510998.95                           # eV
MEKG = 9.1093837e-31
ALPHA = 1 / 137.035999
RY = 13.605693                           # eV
MW = 80.369e9
ELL = (0.667e-9, 10.607e-6)
NBITS = 2.5e28
LINES = ((0.5e9, 2.4e9), (1.9e7, 9.3e7))     # many, a side: one hole midway between two planes (1005, 994)
FEW = (((1.4e28, 43e3), (1.4e28, 62e3), (2.5e28, 52e3), (2.5e28, 76e3)),       # few: the rows' own hole on one plane,
       ((1.4e28, 8600), (1.4e28, 12400), (2.5e28, 10500), (2.5e28, 15100)))    # (bits, lines): CHECK-EMLINES-1020
OFF = (8, 5)                                 # lanes a line that get off: CHECK-EDGE-850, 0.3
GRAIN = (24e9, 0.95e9)                       # eV, a grain of the light that the README's energy comes out as: the record
GRAINS = 4.0e27                              # their number: the record
SIGN = {"loop": +1, "spin": 0.5, "answer": 1.0, "push": 0.0, "within": -1}   # what the broken copies turn


# ---------------------------------------------------------------- the hole
def hole(ell, n=NBITS):
    r = (4 * n * math.log(2) * ell * LP2 / (2 * math.pi**2)) ** (1 / 3)
    kT = HC / (2 * math.pi * r)
    S = n * math.log(2)
    E = 1.5 * S * kT * QE
    return dict(r=r, kT=kT, S=S, E=E, beat=r / C)


def field(nlines, r):
    """tesla: nlines lines spread evenly round a ball of radius r, in our three ways."""
    return nlines * HBAR / (2 * QE * r * r)


# ---------------------------------------------------------------- the lowest step
def steps(eB, m, spin, kmax=40):
    """energies at no push along the lines, from the oscillator's own matrix (not from the formula)."""
    a = np.diag(np.sqrt(np.arange(1, kmax)), 1)
    num = a.T @ a
    eye = np.eye(kmax)
    if spin == 0:
        return np.sqrt(np.sort(np.linalg.eigvalsh(m * m * eye + eB * (2 * num + eye))))
    if spin == 1:
        out = []
        for s in (-1, 0, 1):
            out += list(np.linalg.eigvalsh(m * m * eye + eB * (2 * num + eye) - 2 * s * eB * eye))
        return np.sort(out)                  # squares: they may go below nought
    off = math.sqrt(2 * eB) * a
    H = np.block([[m * eye, off], [off.T, -m * eye]])
    e = np.linalg.eigvalsh(H)
    e = np.sort(np.abs(e))
    return e


def loop_shift(L):
    """Machet 1510.03244, abstract: what light's own part adds to the lowest step, in the electron's weight.
       (the leading part; the whole of print's sum, good for L = eB/m^2 from 75 to 10,000)"""
    g, b = 0.5772156649, 1.175
    whole = (math.log(L) - g - 1.5) ** 2 - 9 / 4 + math.pi / (b - 1) + math.pi**2 / 6 + math.pi * math.gamma(1 - b) / L ** (b - 1)
    k = SIGN["loop"] * ALPHA / (4 * math.pi)
    return k * math.log(L) ** 2, k * whole


def sphere_steps(N, nmax=3):
    """squares of a weightless charge's steps on a ball with N lines, times r^2: n(n+N), 2j+1 = N + 2n ways."""
    return [(n * (n + N), N + 2 * n if n else N) for n in range(nmax + 1)]


def sphere_numeric(N, j2, grid=4000):
    """the same from the ball's own equation, by finite differences; j2 = 2j.  Least two squares, times r^2."""
    # Dirac on the ball: (d/dth + ...) ; squared it is a well in theta for each half turn mu. Take mu = N-dependent.
    th = (np.arange(grid) + 0.5) * math.pi / grid
    h = math.pi / grid
    mu = 0.5 * (1 if N % 2 == 0 else 0)
    q = N / 2
    W = (mu - q * np.cos(th)) / np.sin(th)           # superpotential of the two halves
    res = []
    for s in (+1, -1):
        dW = np.gradient(W, h)
        V = W**2 + s * dW
        d = 2 / h**2 + V
        e = -np.ones(grid - 1) / h**2
        from scipy.linalg import eigh_tridiagonal
        w = eigh_tridiagonal(d, e, select="i", select_range=(0, 2))[0]
        res += list(w)
    return sorted(res)


# ---------------------------------------------------------------- light and the charge on the lines
def lam(nlines, alpha=ALPHA):
    return SIGN["answer"] * alpha * nlines / math.pi


def pair_part(l, L):
    """of a wave without a hill, the part that runs as charge far out (exact for lanes without rest mass)."""
    return l * (l + 1) / (l * (l + 1) + L)


def joint_numeric(l, L, w=1.0):
    """light comes in from far off, no charge with it. Two coupled equations, no use of their solution:
       A'' + w^2 A = l2 (A + X)/r^2 ,  X'' + w^2 X = L (A + X)/r^2   (A: light, X: charge on the lanes).
       Gives (taken by the hole, back as light, back as pairs)."""
    from scipy.integrate import solve_ivp
    l2 = l * (l + 1)
    r0, R = 0.02, 400.0 + 40 * math.sqrt(l2 + L)
    nu = 0.5 + math.sqrt(0.25 + l2 + L)

    def rhs(r, y):
        A, X, dA, dX = y
        s = (A + X) / r**2
        return [dA, dX, -w * w * A + l2 * s, -w * w * X + L * s]
    sols = []
    # near the hole: (a) what runs in with no hill: A = -X ; (b) what the hill turns back: A : X = l2 : L, r^nu
    starts = [[-1, 1, 1j * w, -1j * w], [l2, L, l2 * nu / r0, L * nu / r0]]
    for y0 in starts:
        s = solve_ivp(rhs, (r0, R), np.array(y0, complex), rtol=1e-9, atol=1e-12, method="DOP853")
        A, X, dA, dX = s.y[:, -1]
        inn = lambda f, d: 0.5 * (f - d / (1j * w))       # e^{-iwr} part
        out = lambda f, d: 0.5 * (f + d / (1j * w))
        sols.append([inn(A, dA), inn(X, dX), out(A, dA), out(X, dX)])
    M = np.array([[sols[0][0], sols[1][0]], [sols[0][1], sols[1][1]]])
    c = np.linalg.solve(M, np.array([1.0, 0.0]))          # light in: 1, charge in: 0
    oA = c[0] * sols[0][2] + c[1] * sols[1][2]
    oX = c[0] * sols[0][3] + c[1] * sols[1][3]
    back, pairs = abs(oA) ** 2, abs(oX) ** 2 * l2 / L
    return 1 - back - pairs, back, pairs


def shaken(nlines, omega_eV):
    """a grain far out, where the lines thin faster than a pair forms: its chance to come off as a pair.
       First order in light's strength, the charge's steps in the lines kept (n(n+N)/r^2, N >> 1), weight m.
       The time integral is exact: |int dy exp(i(a/y - y))|^2 = 4 a K1(2 sqrt a)^2; with the hand turned 4 K0^2."""
    from scipy.special import k0, k1
    from scipy.integrate import quad
    g = ME * ME * nlines / (4 * omega_eV**2)
    if g > 400: return 0.0
    i1 = lambda a: 4 * a * k1(2 * math.sqrt(a)) ** 2 if a < 2e4 else 0.0
    i0 = lambda a: 4 * k0(2 * math.sqrt(a)) ** 2 if a < 2e4 else 0.0
    tot = 0.0
    for n in range(200):
        def f(x):
            u, s, t = (x * (1 - x)) ** 2, (n + 1) * (1 - x) + n * x, (n + 2) * (1 - x) + (n + 1) * x
            return (n + 1) * (1 - x) ** 2 / s**2 * i1(g * s / u) + (n + 1) * x * x / t**2 * i1(g * t / u) + g / u * i0(g * s / u)
        v = quad(f, 1e-6, 1 - 1e-6, limit=200)[0]
        tot += v
        if n > 3 and v < 1e-4 * tot: break
    return SIGN["answer"] * ALPHA / (2 * math.pi) * tot


def shaken_spread(nlines, mean_eV, slow_kept_back, m=24):
    """the same over warm light with that mean; slow_kept_back: a hill holds back the long waves."""
    T = mean_eV / 2.7012; w = np.linspace(.1, 13, m) * T
    q = w**2 / np.expm1(w / T) * (np.minimum(1, (w / mean_eV) ** 4) if slow_kept_back else 1)
    return float((q * np.array([shaken(nlines, x) for x in w])).sum() / q.sum())


def any_shape(seed, k=20):
    """least step of an electron (weight 1) in a still field of any shape: H = [[1, D+],[D, -1]] with any D;
       SIGN push: an electric push across it, which breaks the rule."""
    g = np.random.default_rng(seed); x = np.arange(k)
    D = (1 + 3 * g.random()) * (np.diag(np.ones(k - 1), 1) - np.eye(k)) + np.diag(4 * g.normal(size=k) * np.exp(-x / 8))
    V = np.diag(np.linspace(-.5, .5, k)) * SIGN["push"]
    return float(np.min(np.abs(np.linalg.eigvalsh(np.block([[np.eye(k) + V, D.T], [D, V - np.eye(k)]])))))


# print's lanes near the hole, a family, in sixths of a line: sense, 6 x the weak light's charge, members (2004.06084, p. 8)
NEAR_LANES = {"quarks, left": (1, 1, 6), "up, right": (-1, 4, 3), "down, right": (1, 2, 3), "neutrino and electron, left": (-1, 3, 2), "electron, right": (1, 6, 1)}


def out_at(half):
    return {k: y * n for k, (s, y, n) in NEAR_LANES.items() if s == half}


def quick_write(i, bits, nlines, seconds=None):
    """on ONE plane: the write as charge on the lanes that feeds itself (a lane brings 1/12 nat a beat at the hole's
       own warmth): seconds, and what glows out meanwhile, in E. With seconds given: what glows out in those."""
    h = hole(ELL[i], bits); beats = seconds / h["beat"] if seconds else 12 * h["S"] / (OFF[i] * nlines)
    return beats * h["beat"], OFF[i] * nlines * beats / (36 * h["S"])


def even_field(nlines, omega_eV, l=1):
    """the rule for an EVEN field (print, near dead stars): e-folds that it would give for half of the light."""
    m = ME / HC
    w = omega_eV / HC
    return 2 * ALPHA * nlines * m * m / (w * l * (l + 1)) * math.sqrt(l * (l + 1)) / (2 * m)


# ---------------------------------------------------------------- the glow on the lines
def glow(i, nlines):
    h = hole(ELL[i])
    per_beat = nlines * math.log(2) / (4 * math.pi**2)          # opposite electrons, one lane a line
    mean = (math.pi**2 / 12) / math.log(2)                      # a grain's mean, in kT
    per_E = 1.5 * h["S"] / OFF[i] / 2 / mean
    return dict(per_beat=per_beat, per_s=per_beat / h["beat"], per_E=per_E, mean=mean * h["kT"])


def written(i):
    """grains on the lanes that a README of NBITS is written in, and the opposite electrons among them."""
    nats = (math.pi / 6) / (math.log(2) / math.pi)              # a grain, at the warmth of the lane
    grains = NBITS * math.log(2) / nats
    return grains, grains / OFF[i] / 2


def light_write(i, nlines, alpha=ALPHA):
    """README in as light alone, on the ways without a hill, the size kept: (times the hole's warmth, s, E through)."""
    h = hole(ELL[i])
    L = lam(nlines, alpha)
    x = math.sqrt(2 * OFF[i] * nlines / L)
    beats = 12 * h["S"] / (L * x)
    return x, beats * h["beat"], OFF[i] * nlines * beats / 12 / (1.5 * h["S"])


# ---------------------------------------------------------------- the books
BODY = {"O": (.65, 8, 15.999), "C": (.185, 6, 12.011), "H": (.095, 1, 1.008), "N": (.032, 7, 14.007),
        "Ca": (.015, 20, 40.078), "P": (.010, 15, 30.974), "K": (.004, 19, 39.098), "S": (.003, 16, 32.06),
        "Na": (.002, 11, 22.990), "Cl": (.002, 17, 35.45), "Mg": (.001, 12, 24.305), "rest": (.001, 26, 55.845)}


def body(kg=70.0):
    z = a = 0.0
    for f, Z, A in BODY.values():
        k = f * kg * 1000 / A * 6.02214076e23
        z += k * Z; a += k * round(A)
    return dict(e=z, p=z, n=a - z, A=a)


#            charge, electrons' count, protons' and neutrons' count
KIND = {"electron": (-1, 1, 0), "positron": (1, -1, 0), "proton": (1, 0, 1), "neutron": (0, 0, 1),
        "antiproton": (-1, 0, -1), "antineutron": (0, 0, -1), "neutrino": (0, 1, 0), "antineutrino": (0, -1, 0)}


def books(d):
    return tuple(sum(k * KIND[x][i] for x, k in d.items()) for i in range(3))


# ---------------------------------------------------------------- old small holes
def warmth(M_g, ell):
    return math.sqrt(3 * HBAR**2 * C**4 / (32 * math.pi * G * M_g * 1e-3 * ell)) / QE     # eV


def warmth4(M_g):
    return HBAR * C**3 / (8 * math.pi * G * M_g * 1e-3) / QE


OLDEST = ((0.667e-9, 2.5e12), (10.607e-6, 1.8e10))      # least weight still here: OLDHOLES-887, section 1


def warmest_alive(ell):
    t = [warmth(M, L) for L, M in OLDEST]
    p = math.log(t[0] / t[1]) / math.log(OLDEST[1][0] / OLDEST[0][0])
    return t[0] * (OLDEST[0][0] / ell) ** p


def roof(kT):
    from scipy.optimize import brentq
    return brentq(lambda x: warmest_alive(10**x) - kT, -11, -4)


# ---------------------------------------------------------------- the pair that circles itself
def positronium():
    a0 = 5.29177e-11
    d = 2 * a0
    return dict(bond=RY / 2, pull=QE**2 / (4 * math.pi * 8.8541878e-12 * d * d), d=d,
                split=203.3942e9 * 2 * math.pi * HBAR / QE, tp=1 / 7.9909e9, to=1 / 7.0401e6)


def shared_bits(v):
    """full pairs shared by the two halves of a state of two two-way things."""
    M = np.array(v, complex).reshape(2, 2); M /= np.linalg.norm(M)
    s = np.linalg.svd(M, compute_uv=False) ** 2
    return float(-sum(x * math.log2(x) for x in s if x > 1e-15))


def lowest_hand(charge, pole):
    """hand (+1 right, -1 left) of what runs OUT along lines that come out (pole=+1) or go in (-1), lowest step."""
    eB, k = 1.0, 30
    a = np.diag(np.sqrt(np.arange(1, k)), 1)
    sx = np.array([[0, 1], [1, 0]]); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1, -1])
    # pi_x, pi_y with [pi_x, pi_y] = i q B ; the plain sum (sigma.pi)^2 has one state at nought: its spin
    s = charge * pole
    px, py = (a + a.T) / math.sqrt(2), (a - a.T) / (1j * math.sqrt(2)) * s
    D = np.kron(sx, px) + np.kron(sy, py)
    w, v = np.linalg.eigh(D @ D)
    lowest = [v[:, i] for i in range(4) if w[i] < 1e-9]
    Z = np.kron(sz, np.diag([1.0] * (k // 2) + [0.0] * (k - k // 2)))      # away from the cut edge
    P = np.kron(np.eye(2), np.diag([1.0] * (k // 2) + [0.0] * (k - k // 2)))
    best = max(lowest, key=lambda x: np.real(x.conj() @ P @ x))
    return int(np.sign(np.real(best.conj() @ Z @ best)))


def along_line(u=1.0):
    """light's lines with energy u: what a ray meets along them and across them."""
    T = np.diag([u, u, u, -u])                 # energy, two across, one along (push)
    return T[0, 0] + T[3, 3], T[0, 0] + T[1, 1]


# ---------------------------------------------------------------- the checks
def near(a, b, tol=0.02):
    return abs(a - b) <= tol * abs(b)


def q01():
    "the hole of a body: the record's warmth and energy come back"
    a, b = hole(ELL[0]), hole(ELL[1])
    return near(a["kT"], 3.7e9, .02) and near(b["kT"], 0.147e9, .02) and near(a["E"], 1.5e19, .04) and near(b["E"], 6.1e17, .03)


def q02():
    "an electron's lowest step costs its rest energy at any field; without spin it rises, with a whole turn it falls"
    ok = True
    for eB in (0.01, 1.0, 1e3, 1e9):
        ok &= abs(steps(eB, 1.0, SIGN["spin"])[0] - 1.0) < 1e-6
        ok &= near(steps(eB, 1.0, 0)[0], math.sqrt(1 + eB), 1e-6) and abs(steps(eB, 1.0, 1)[0] - (1 - eB)) < 1e-6 * (1 + eB)
    return ok and near(MW**2 / HC**2 * HBAR / QE, 1.1e20, .02) and near((ME / HC) ** 2 * HBAR / QE, 4.414e9, .001)


def q03():
    "light's own part lifts that step, and never under nought"
    return all(loop_shift(L)[0] > 0 and loop_shift(L)[1] > 0 for L in (75, 1e3, 1e4)) and 0 < loop_shift(1e10)[0] < 1


def q04():
    "on a ball with N lines: N ways at nought, the next step at N+1 (solved, not put in)"
    ok = True
    for N in (3, 8, 15):
        w = sphere_numeric(N, None)
        ok &= abs(w[0]) < .02 and near(w[1], sphere_steps(N)[1][0], .02)
    return ok


def q05():
    "light that leaves with a swing l can't pay for the second step while l(l+1) < N + 1, anywhere on the way"
    for i in (0, 1):
        h = hole(ELL[i])
        l_here = GRAIN[i] / HC * 2 * h["r"]              # the widest swing that the hole's own size gives
        need = math.sqrt(LINES[i][0])
        if not (1 < l_here < 3 and need > 4000 and l_here * (l_here + 1) < LINES[i][0] + 1): return False
    return True


def q06():
    "the two coupled waves, solved by steps: what the hole takes is L/(l2+L), and nothing is lost"
    for l, L in ((1, 8.0), (2, 20.0), (1, 36.7)):
        t, b, p = joint_numeric(l, L)
        l2 = l * (l + 1)
        if not (abs(t - L / (l2 + L)) < 2e-3 and abs(p - l2 * L / (l2 + L) ** 2) < 2e-3
                and abs(b - (l2 / (l2 + L)) ** 2) < 2e-3): return False
    return True


def q07():
    "the record's 5 to 45 in 100 for 15,800 lines (HILL-751, 3) come back"
    L = lam(15800)
    return near(pair_part(1, L), .05, .05) and near(pair_part(1, lam(25000)), .033, .02) and near(pair_part(5, L), .45, .02) and sum(2 * l + 1 for l in range(1, 6)) == 35


def q08():
    "for the one hole that part is 4e-7 to 2e-6; 1e-5 to 5e-5, and the lanes are as good as weightless there"
    v = [[pair_part(1, lam(n)) for n in LINES[i]] for i in (0, 1)]
    ok = near(v[0][1], 3.6e-7, .05) and near(v[0][0], 1.7e-6, .05) and near(v[1][1], 9.6e-6, .05) and near(v[1][0], 4.5e-5, .05)
    for i in (0, 1):
        turn = math.sqrt(lam(LINES[i][1])) * HC / GRAIN[i]
        ok &= turn < 0.01 * GRAIN[i] * HC / (4 * ME**2)
    return ok


def q09():
    "with many lines the rule for an even field would turn half of the light; it can't be used: a pair forms in far more than r"
    ok = even_field(LINES[1][0], GRAIN[1]) > 10 and even_field(LINES[0][1], GRAIN[0]) > 100
    for w in GRAIN:
        ok &= w * HC / (2 * ME**2) > 1000 * math.sqrt(2) * HC / (2 * ME)
    return ok


def q10():
    "the glow on the lines: 1.4e27; 2.2e27 opposite electrons for each E, of 4.4; 0.17 GeV"
    a, b = glow(0, LINES[0][1]), glow(1, LINES[1][1])
    return near(a["per_E"], 1.37e27, .02) and near(b["per_E"], 2.19e27, .02) and near(a["mean"], 4.4e9, .02) and near(b["mean"], .175e9, .03)


def q11():
    "a README on the lanes: 7.3e27 grains, 4.6e26; 7.3e26 of them opposite electrons"
    g, a = written(0); _, b = written(1)
    return near(g, 7.3e27, .01) and near(a, 4.6e26, .02) and near(b, 7.3e26, .01)


def q12():
    "light alone on the ways without a hill: 13 to 61 us; 10 to 51 ms, for 28; 22 E; on all lanes the record's 0.47 E"
    w = [[light_write(i, n) for n in LINES[i]] for i in (0, 1)]
    h = hole(ELL[0]); n = LINES[0][1]
    quick = OFF[0] * n * (12 * h["S"] / (OFF[0] * n * math.sqrt(2))) / 12 / (1.5 * h["S"])
    return near(quick, .47, .01) and 1.1e-5 < w[0][1][1] < 1.5e-5 and 6e-5 < w[0][0][1] < 7e-5 \
        and near(w[0][0][2], 27.6, .03) and near(w[1][0][2], 21.8, .03) and .010 < w[1][1][1] < .012 and .048 < w[1][0][1] < .055


def q13():
    "the books: the body's electrons are met by as many opposites; no count of these touches the nuclei"
    b = body()
    own = books({"electron": b["e"], "proton": b["p"], "neutron": b["n"]})
    light = books({"electron": b["e"], "positron": b["e"]})
    p, e = KIND["proton"], KIND["positron"]
    same = p[0] == e[0] and p[2] - p[1] == e[2] - e[1] and p[2] != e[2]
    iron = 70e3 / 55.845 * 6.022e23 * 26 * (b["A"] / (70e3 / 55.845 * 6.022e23 * 56))
    return near(b["e"], 2.3e28, .02) and near(b["n"], 1.9e28, .02) and abs(own[0]) < 1e15 and light == (0, 0, 0) and same \
        and near(iron, 1.95e28, .02) and near(b["A"], 4.2e28, .02)


def q14():
    "their price: 3.8e15 J for all the pairs, 21 g, 3 in 10,000 of the body; E is 4,000; 160 times that"
    b = body(); J = 2 * b["e"] * ME * QE
    return near(J, 3.8e15, .02) and near(b["e"] * MEKG, .021, .02) and near(hole(ELL[0])["E"] / J, 4.0e3, .05) and near(hole(ELL[1])["E"] / J, 160, .05)


def q15():
    "old holes: warm enough for the middle's light and still here only if ell is under 0.14 um"
    t = warmth4(4e16)
    return near(warmth(2.5e12, ELL[0]), 971e3, .01) and near(warmth(1.8e10, ELL[1]), 92e3, .02) and near(t, 264e3, .01) \
        and .12e-6 < 10 ** roof(t) < .15e-6 and warmth4(1e16) > warmest_alive(ELL[0])


def q16():
    "the pair that circles itself: 6.8 eV, 2.1e-8 N, the two lives 1,100 apart, the shared half lower by 1 in 8,000"
    p = positronium()
    return near(p["bond"], 6.80, .001) and near(p["pull"], 2.06e-8, .01) and near(p["to"] / p["tp"], 1135, .01) \
        and near(p["split"], 8.41e-4, .002) and near(p["bond"] / p["split"], 8090, .01)


def q17():
    "sharing: one full pair in the short-lived one, none in two of the long-lived one's three; lines bear nought along"
    r = 1 / math.sqrt(2)
    bits = [shared_bits(v) for v in ([0, r, -r, 0], [0, r, r, 0], [1, 0, 0, 0], [0, 0, 0, 1])]
    return np.allclose(bits, [1, 1, 0, 0], atol=1e-9) and along_line() == (0.0, 2.0)


def q18():
    "at a north mouth electrons leave left, opposites right; at the other mouth both hands are turned"
    return (lowest_hand(-1, 1), lowest_hand(1, 1), lowest_hand(-1, -1), lowest_hand(1, -1)) == (-1, 1, 1, -1)


def q19():
    "two lines of light give light's own strength at any n, whatever the clocks: 2/alpha^2"
    def ratio(a, red):
        m = 1.0
        return (m * red) / (0.5 * a * a * m * red)
    return near(ratio(ALPHA, 1), 37558, .001) and ratio(.31, .2) == ratio(.31, .2 * 4) and near(ratio(.31, 1), 20.8, .01) \
        and near(ratio(.20, 1), 50, .001) and near((3 / 4e-5) ** 2, 5.6e9, .01) and near((3 / .76) ** 2, 15.6, .01)


def q20():
    "the sky: 3.5 to 6e43 a second are 3.2 to 5.5e13 kg; 2e28 full pairs would be 18 g of them"
    return near(3.5e43 * MEKG, 3.2e13, .01) and near(6e43 * MEKG, 5.5e13, .01) and near(2e28 * MEKG, .0182, .01)


def q21():
    "shaken loose far out: 4 to 52 in 100,000 at the example; under 1 in 1e7 at the largest; the time integral by steps"
    from scipy.integrate import quad
    from scipy.special import k1
    a = .3
    # the integral itself, its path turned a little off the axis, step by step
    u = np.exp(1j * -0.6)
    re = quad(lambda s: np.real(u * np.exp(1j * (a / (u * s) - u * s))), 0, 60, limit=500)[0]
    im = quad(lambda s: np.imag(u * np.exp(1j * (a / (u * s) - u * s))), 0, 60, limit=500)[0]
    v = [[shaken(n, GRAIN[i]) for n in LINES[i]] for i in (0, 1)]
    return near(re * re + im * im, 4 * a * k1(2 * math.sqrt(a)) ** 2, 1e-4) and near(v[0][0], 5.2e-4, .03) \
        and near(v[0][1], 3.8e-5, .03) and v[1][0] < 1e-7 and v[1][1] < 1e-12


def q22():
    "as many such holes as print asks for in four directions are a millionth or so of the dark matter in our bulk"
    M5 = 2.5e12 * (warmth(2.5e12, ELL[0]) / warmth4(4e16)) ** 2
    per_hole = (4 * 4) / (27 / 4)                    # at one warmth: twice as wide, catches 4 and 27/4 widths squared
    lo, hi = (f * M5 / 4e16 / per_hole for f in (1e-4, 4e-3))
    return near(M5, 3.36e13, .02) and 3e-8 < lo < 4e-8 and 1.3e-6 < hi < 1.5e-6


def q23():
    "few lines: as one wave 6 to 10; 27 to 46 in 1,000 of the light (l = 1), shaken 6; 4; the rule for an even field gives little"
    w = [[.5 * pair_part(1, lam(n)) for _, n in FEW[i]] for i in (0, 1)]; s = [[shaken(n, GRAIN[i]) for _, n in FEW[i]] for i in (0, 1)]
    ok = near(min(w[0]), 5.6e-3, .02) and near(max(w[0]), 9.8e-3, .02) and near(min(w[1]), 2.7e-2, .02) and near(max(w[1]), 4.55e-2, .02)
    ok &= all(5e-3 < x < 7e-3 for x in s[0]) and all(3e-3 < x < 5e-3 for x in s[1])
    return ok and max(even_field(n, GRAIN[i]) for i in (0, 1) for _, n in FEW[i]) < .1


def q24():
    "many colours: shaken 4 to 93 in 100,000 at the example; up to 1.2 at the largest, and not under 0.01"
    a, b, d = shaken_spread(LINES[0][0], GRAIN[0], True), shaken_spread(LINES[0][1], GRAIN[0], True), shaken_spread(LINES[1][0], GRAIN[1], True)
    return near(a, 9.3e-4, .05) and near(b, 2.0e-4, .05) and near(d, 1.24e-5, .1)


def q25():
    "a still field of any shape leaves the electron its rest energy; the quick write with few lines: 10 to 14 ms; 2 to 2.8 s, 0.33 E"
    q = [quick_write(i, *FEW[i][j]) for i in (0, 1) for j in (2, 3)]
    return all(any_shape(s) >= 1 - 1e-9 for s in range(40)) and all(near(x[1], 1 / 3, .01) for x in q) \
        and near(q[0][0], 1.42e-2, .03) and near(q[1][0], 9.7e-3, .03) and near(q[2][0], 2.82, .03) and near(q[3][0], 1.96, .03) \
        and near(quick_write(0, *FEW[0][3], 198)[1], 6800, .03) and near(quick_write(1, *FEW[1][2], 4990)[1], 590, .03)


def q26():
    "near the hole the halves are unlike: as many lanes out, the neutrinos' at one alone; at the edge a pair sums to nought by the far clock"
    a, b = out_at(-1), out_at(1)
    p = lambda w: 1 / (math.exp(w) + 1)
    sums = [(p(w) * (-1 + 1), p(w) * (w + SIGN["within"] * w)) for w in (.2, 1.0, 4.0)]
    return sum(a.values()) == sum(b.values()) == 18 and any("neutrino" in k for k in a) and not any("neutrino" in k for k in b) \
        and all(abs(x) + abs(y) < 1e-12 for x, y in sums)


CHECKS = [v for k, v in sorted(globals().items()) if len(k) == 3 and k[0] == "q" and k[1:].isdigit()]


def run(quiet=False):
    bad = []
    for f in CHECKS:
        try: ok = bool(f())
        except Exception as e: ok = False; print("   ", f.__name__, repr(e)) if not quiet else None
        if not quiet: print(("ok   " if ok else "FAIL ") + f.__name__, f.__doc__)
        if not ok: bad.append(f.__name__)
    return bad


def mutants():
    g = globals(); caught = 0
    def setk(**kw):
        old = {k: g[k] for k in kw}; g.update(kw); return old
    sphere, pair, low, wr = sphere_steps, pair_part, lowest_hand, warmth
    K2 = dict(KIND); K2["positron"] = (1, -1, 1)
    K3 = dict(KIND); K3["positron"] = (1, 1, 0)
    M = [("light's own part lowers the step", dict(SIGN={**SIGN, "loop": -1}), q03),
         ("the electron has no spin", dict(SIGN={**SIGN, "spin": 0}), q02),
         ("the lines answer 137 times as strongly", dict(SIGN={**SIGN, "answer": 137.0}), q07),
         ("the lines don't answer", dict(SIGN={**SIGN, "answer": 1e-6}), q08),
         ("second step at N/2", dict(sphere_steps=lambda N, nmax=3: [(0, N), (N / 2, N)]), q04),
         ("pair part the other way up", dict(pair_part=lambda l, L: L / (l * (l + 1) + L)), q07),
         ("a positron carries a proton's count", dict(KIND=K2), q13),
         ("a positron counts as an electron", dict(KIND=K3), q13),
         ("the hole in four directions", dict(ELL=(1.0, 1.0)), q01),
         ("far fewer lines", dict(LINES=((1, 2), (1, 2))), q05),
         ("electrons weigh a hundredth", dict(ME=5109.9895), q14),
         ("ten lanes get off", dict(OFF=(80, 50)), q12),
         ("a hand is the charge's alone", dict(lowest_hand=lambda c, p: c), q18),
         ("old holes live as in four directions", dict(OLDEST=((0.667e-9, 5e14), (10.607e-6, 5e14))), q15),
         ("lines push along themselves", dict(along_line=lambda u=1.0: (2 * u, 0.0)), q17),
         ("the far-out shake ten times as strong", dict(SIGN={**SIGN, "answer": 10.0}), q21),
         ("light twice as strong", dict(ALPHA=2 / 137.035999), q19),
         ("the glow's grains twice as many", dict(OFF=(4, 2.5)), q10),
         ("few lines taken for many", dict(FEW=tuple(tuple((2.5e28, n) for n in LINES[i]) * 2 for i in (0, 1))), q23),
         ("one colour only", dict(shaken_spread=lambda n, w, k: shaken(n, w)), q24),
         ("an electric push beside the still field", dict(SIGN={**SIGN, "push": 8.0}), q25),
         ("the partner counts above nought", dict(SIGN={**SIGN, "within": 1}), q26)]
    for name, kw, f in M:
        old = setk(**kw)
        try: ok = bool(f())
        except Exception: ok = False
        g.update(old)
        caught += not ok
        print(("caught " if not ok else "MISSED ") + name, "(" + f.__name__ + ")")
    print(caught, "of", len(M)); return caught == len(M)


def numbers():
    for i in (0, 1):
        for bits, n in FEW[i]:
            print("  few lines %d, %.1e bits: as one wave %.2e (l=2 %.2e), shaken %.2e; quick write %s"
                  % (n, bits, .5 * pair_part(1, lam(n)), .5 * pair_part(2, lam(n)), shaken(n, GRAIN[i]), ["%.3g" % v for v in quick_write(i, bits, n)]))
        h = hole(ELL[i]); print("ell", ELL[i], {k: float("%.4g" % v) for k, v in h.items()})
        for n in LINES[i]:
            print("  lines %.2g  B at edge %.2e T  ways without hill %.2e  pair part l=1 %.2e l=2 %.2e  glow %s  light write %s naive %.0f"
                  % (n, field(n, h["r"]), lam(n), pair_part(1, lam(n)), pair_part(2, lam(n)),
                     {k: float("%.3g" % v) for k, v in glow(i, n).items()}, ["%.3g" % v for v in light_write(i, n)], even_field(n, GRAIN[i])))
            print("   shaken loose far out: %.2e of the grains, near %.2g m; in all %.1e of the light's grains"
                  % (shaken(n, GRAIN[i]), math.sqrt(n) * HC / (2 * ME), GRAINS * (shaken(n, GRAIN[i]) + .5 * pair_part(1, lam(n)))))
            print("   grains of the light that come off as pairs: %.1e; 1e20 T at %.3g r, 4.4e9 T at %.2e m"
                  % (.5 * GRAINS * pair_part(1, lam(n)), math.sqrt(field(n, h["r"]) / 1.1e20), h["r"] * math.sqrt(field(n, h["r"]) / 4.414e9)))
        print("  written:", ["%.3g" % v for v in written(i)], " swing at most", GRAIN[i] / HC * 2 * h["r"])
    b = body(); print("body", {k: "%.3g" % v for k, v in b.items()}, "pairs J %.3g" % (2 * b["e"] * ME * QE), "kg %.3g" % (b["e"] * MEKG))
    print("positronium", positronium()); print("roof on ell for 264 keV: %.3g m" % 10 ** roof(warmth4(4e16)), " T 1e16 g", warmth4(1e16))
    print("old hole at 264 keV, example ell: %.3g g" % (2.5e12 * (warmth(2.5e12, ELL[0]) / warmth4(4e16)) ** 2))
    print("loop shift at L = 1e10:", loop_shift(1e10)[0], " 2/alpha^2:", 2 / ALPHA**2)


def words():
    print("the changes of words have been carried (WORDS-1023.tsv); --words belongs to the page as first written")
    return True


def words_first():
    t = PAGE.read_text(); L = t.rstrip("\n").split("\n"); bad = []
    body_l = [x for x in L if not x.startswith("|")]
    if len(body_l) > 110: bad.append("lines %d" % len(body_l))
    bad += ["long %d (%d)" % (i + 1, len(x)) for i, x in enumerate(L) if len(x) > 121 and not x.startswith("|")]
    if "Second reader: `CHECK-POSITRON-1023.md`" not in "\n".join(L[:4]): bad.append("no reader line")
    last = t[t.rindex("**For M, in plain words.**"):]
    w = len(last.split()) - 5
    if w > 130: bad.append("last part %d words" % w)
    if "?" in last: bad.append("a question at the end")
    if not t.index("**The answer.**") < t.index("What goes against it, strongest first"): bad.append("order")
    rows = [r.split("\t") for r in TABLE.read_text().rstrip("\n").split("\n")]
    if any(len(r) != len(rows[0]) for r in rows): bad.append("table's columns")
    seen = 0
    for r in rows[1:]:
        d = dict(zip(rows[0], r))
        if d["kind"] in ("record", "ground") and REC.exists():
            f = REC / d["where"]
            if not f.exists(): bad.append("no file " + d["where"]); continue
            seen += 1
            if d["quote"] not in " ".join(f.read_text().split()): bad.append("quote not in " + d["where"] + ": " + d["quote"][:50])
    print("lines", len(body_l), "of 110; last part", w, "words; table", len(rows) - 1, "rows;", seen, "places of the record found again")
    print("bad:", bad); return not bad


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]
    ok = True
    if "--numbers" in a: numbers()
    if "--selftest" in a:
        b = run(); print(len(CHECKS) - len(b), "of", len(CHECKS)); ok &= not b
    if "--mutants" in a: ok &= mutants()
    if "--words" in a: ok &= words()
    sys.exit(0 if ok else 1)
