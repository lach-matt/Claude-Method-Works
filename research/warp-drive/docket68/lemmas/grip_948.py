#!/usr/bin/env python3
"""grip_948.py -- entry 8175103872 checked: a filling of two windings, its torque without turning; the well's bound; the
ties by slip width; the light on walls that move; a law of energy with one constant to choose.

Page: GRIP-948.md.  Units as in grip_946.py (beside this file or in docket68/lemmas), whose guide, bends and stretched
solid are used; new here: a filling with two families of fibres (their pull, twist, hoop pull and own stiffness), the
rod, the well's levels on a fine row of points, the light with sheets that swing on a hollow cylinder (Bessel functions;
its answer checked by elements and by the balance of powers), the energy law by straight differences.
Run: python3 grip_948.py [--selftest | --mutants | --words] [names]     (numpy, scipy, mpmath; one thread)
"""

import os

for v_ in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[v_] = '1'
import cmath, importlib.util, math, re, sys, time
import mpmath as mp
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import ive, jv, kve, yv

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
LEM = HERE
X_, N_ = {}, {}


def load(name):
    p = next(q for d in (HERE, LEM) if os.path.exists(q := os.path.join(d, name + '.py')))
    s = importlib.util.spec_from_file_location(name, p)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


h = load('grip_946')
g = h.g
A2, RO, CC, UN, LU, SH = h.A2, h.RO, h.CC, h.UN, h.LU, h.SH
near = h.near
E0 = h.guide()
A, B, _ = h.sums(E0)  # the ends' push and half their twist, over pi
S2, S4 = RO**2 - A2**2, RO**4 - A2**4
W0, I0 = 10.3, 5e7 + 2 * SH
page = lambda **kw: N_.update(kw)


# ---- two windings
def a1():
    """the stored turns; what makes a torque without turning"""
    turn = 2 * B / (SH * S4 / 2) / (2 * math.pi * LU)  # M/(G J), per metre unstretched
    s = A / S2 / SH
    x = (s + math.sqrt(s * s + 4)) / 2  # x - 1/x = pull over shear: their law
    turn2 = turn / x * X_.get('turns', 1)
    arm = 2 * B / A  # M/F
    ang = [math.degrees(math.atan(arm / r)) for r in (A2, RO)]
    q = arm / ((A2**2 + RO**2) / 2)  # one pitch for all: tan = q r
    ang1 = [math.degrees(math.atan(q * r)) for r in (A2, RO)]
    mid = 2 / 3 * (RO**3 - A2**3) / S2
    ok = near(turn2, 32084, 1e-4)
    page(slant=100 * arm / mid, slantp=arm / mid * A / S2 * math.log(RO / A2) * UN)
    page(turn=turn2, turn0=turn, arm=arm, armnm=arm * LU * 1e9, in1=ang[0], out1=ang[1], in2=ang1[0], out2=ang1[1],
         pitch=2 * math.pi / q * LU * 1e9, stretch=100 * (x - 1))
    return ok, (f'{turn:.0f} turns a metre before the stretch, {turn2:.0f} after ({100*(x-1):.4f} in 100); torque over '
                f'pull {arm:.4f} L = {arm*LU*1e9:.4f} nm: lay {ang[0]:.2f} deg at the inner face, {ang[1]:.2f} at the '
                f'outer; with one pitch, {2*math.pi/q*LU*1e9:.0f} nm, {ang1[0]:.2f} and {ang1[1]:.2f}; straight '
                f'fibres and a winding at 45 deg with {100*arm/mid:.1f} in 100 of the pull do it too, but press inward '
                f'with {N_["slantp"]:.2g} Pa')


def stiff(parts, soft):
    """[pull, twist] from [stretch, turn], over pi; parts: (modulus x share, tan(lay)/r); soft: the rest's shear"""
    M = np.array([[2 * soft * S2, 0], [0, soft * S4 / 2]])
    for E, q in parts:
        f = lambda n: h.quad(lambda r: 2 * r * E * np.cos(np.arctan(q * r)) ** 4 * (q * r * r) ** n, A2, RO)
        M += np.array([[f(0), f(1)], [f(1), f(2)]])
    return M


def a2():
    """equal and opposite windings, unequal ones, and each with a lay of its own"""
    F, T, soft = A, -2 * B * X_.get('hand', 1), 1e3
    turns = lambda parts, soft=soft: np.linalg.solve(stiff(parts, soft), (F, T))
    per = lambda t: abs(t) / 2 / math.pi / LU
    even = turns([(SH, 0.03), (SH, -0.03)])
    # one winding, or two unequal ones: the lay that leaves the ends where they are
    one = brentq(lambda q: turns([(2 * SH, q)])[1], -0.05, 0.0)
    two = brentq(lambda q: turns([(1.5 * SH, q), (0.5 * SH, 0.03)])[1], -0.1, 0.0)
    left = [abs(turns(p)[1]) for p in ([(2 * SH, one)], [(1.5 * SH, two), (0.5 * SH, 0.03)])]
    m = stiff([(2 * SH, one)], soft)
    ok = per(even[1]) > 1e4 and max(left) < 1e-12 and near(m[0, 1] / m[0, 0], T / F, 1e-9)
    ok &= one < 0 and two < one
    # a pair at 45 degrees for turning alone
    half = turns([(SH, 1 / 12.6), (SH, -1 / 12.6)], SH)
    page(even=per(even[1]))
    return ok, (
        f'equal and opposite (tan of the lay 0.03 r): {per(even[1]):.0f} turns a metre left; one winding: none at '
                f'tan = {one:.6f} r; three parts against one at +0.03 r: none at {two:.5f} r; always when coupling over '
                f'stretch stiffness is M/F = {T/F:.4f} L; the old solid with a pair at some 45 deg: {per(half[1]):.0f}')


def wound(k, parts, soft, tie, n=121, hoop=True):
    """2 x 2 in the two faces: a filling of fibres that carry all the pull, in a soft rest; every piece at its best.
    parts: (modulus x share, tan(lay)/r, pull per area)"""
    x = np.linspace(A2, RO, n)
    d = np.diff(x)[:, None]
    r = x[:-1, None] + d * g.T5
    w, row = g.W5 * d * r, h.rows_of(r, d)
    one = np.ones(r.shape)
    rows = [(a, soft * s * one) for a, s in h.strains(row, r, k)]
    szz, spz, spp = 0 * r, 0 * r, 0 * r
    hoop_ = lambda s: 0 * s
    for E, q, s in parts:
        a = np.arctan(q * r)
        c, z = np.cos(a), np.sin(a)
        # shift (U cos, -V sin, -W sin): stretch along the fibre
        rows.append((row(cu=z * z / r, cv=-z * z / r - z * c * k, cw=-c * c * k - z * c / r), E * one))
        szz, spz, spp = szz + s * c * c, spz + s * z * c, spp + s * z * z
        hoop_ = (lambda f, s, q: lambda y: f(y) + s * np.sin(np.arctan(q * y)) ** 2)(hoop_, s, q)
    if hoop:  # the soft rest takes the inward pull, faces free
        mean = h.quad(hoop_, A2, RO) / (RO - A2)
        c = np.array([h.quad(lambda y: hoop_(y) - mean, A2, v, 1) for v in r.ravel()]).reshape(r.shape)
        srr, spp = c / r, spp - mean
        rows += [(row(du=1.0), srr), (row(dv=1.0), srr), (row(dw=1.0), srr), (row(cw=1 / r), spp)]
    u = row(cu=1.0, cv=-1.0)
    rows += [(row(cu=k), szz), (row(cv=k), szz), (row(cw=k), szz), (u, 2 * spz * k / r + 2 * spp / r**2 * hoop),
             (row(cw=1.0), 2 * spz * k / r)]
    e, M = sum(np.einsum('eq,eqi,eqj->eij', w * s, a, a) for a, s in rows), np.zeros((3 * n,) * 2)
    for i in range(n - 1):
        M[3 * i : 3 * i + 6, 3 * i : 3 * i + 6] += e[i]
    M[0, 0] += tie * A2
    M[-3, -3] += tie * RO
    R = np.zeros((3 * n, 2))
    R[0, 0], R[-3, 1] = -tie * A2, -tie * RO
    return np.diag([tie * A2, tie * RO]) - R.T @ np.linalg.solve(M, R)


def lay(q2, share2):
    """pulls per area of two windings, the second at q2 with that share of the pull, that make F and M"""
    f = lambda q, n: h.quad(lambda r: 2 * r * np.cos(np.arctan(q * r)) ** 2 * (q * r * r) ** n, A2, RO)
    s2 = share2 * A / f(q2, 0)
    q1 = brentq(lambda q: (1 - share2) * A / f(q, 0) * f(q, 1) + s2 * f(q2, 1) + 2 * B, -0.2, 0.05)
    return q1, (1 - share2) * A / f(q1, 0), s2


def a3():
    """the common bend feels the sums only; what a wound filling asks of its ties"""
    ok, o = True, []
    for q2, sh in ((0.0, 0.0), (0.03, 0.25), (0.02, 0.4)):
        q1, s1, s2 = lay(q2, sh)
        parts = [(2 * SH * (1 - sh), q1, s1), (2 * SH * sh, q2, s2)]
        k = 8e-4  # small: a soft rest shears, and k^6 grows as 1e13
        a, b = (wound(z, parts, SH / 10, 1e4).sum() for z in (k, -k))
        eve, odd = (a + b) / 2, (a - b) / 2
        a, b = (wound(z, parts, SH / 10, 1e4).sum() for z in (2 * k, -2 * k))
        eve = (16 * eve - (a + b) / 2) / 12 / k**2  # the k^4 taken off
        odd = (32 * odd - (a - b) / 2) / 24 / k**3
        ok &= near(eve, A * X_.get('sum', 1), 2e-3) and near(odd, -2 * B, 2e-2)
        o.append(f'lay {q1:.5f} r with {1-sh:.2f} of the pull, {q2} r with {sh}: k^2 x {eve:.6g}, k^3 x {odd:.6g}')
        if sh == 0.25:
            q3, keep = q1, parts
    # the ties of the unequal pair
    need = {}
    for k in (-0.056, -0.01, -0.003):
        L_ = h.least(E0, k)
        need[k] = h.enough(lambda t: np.linalg.eigvalsh(L_ + wound(k, keep, SH / 10, t))[0] > 0, 1e-2, 1e6)
    ok &= 1 < need[-0.003] < 5 and 19 < need[-0.056] < 25
    # the inward pull of one winding with one pitch, and how far each part is from kinking by itself
    q = 2 * B / A / ((A2**2 + RO**2) / 2)
    p = A / S2 * q * q * S2 / 2
    kink = 2 * math.sqrt(A / 2 * SH * S4 / 4) / (2 * B)
    page(tie=need[-0.056], tie3=need[-0.003], squeeze=p, squeezepa=p * UN, kink=kink)
    return ok, '; '.join(o) + (f' (wanted {A:.6g}, {-2*B:.6g}); the unequal pair asks ties of ' + ', '.join(
        f'{v:.3g} at {k}' for k, v in need.items()) + f'; one winding presses inward with {p:.2f} U0 = {p*UN:.2g} Pa; '
        f'each half could hold {kink:.0f} times M against the other before it kinks')


# ---- the well and the ties
def b1():
    """the well's first step and the bound on its stiffness"""
    hb, m, ns = 1.054571817e-34, g.MP, 7.09994e26
    p = 12
    x = np.linspace(-14, 14, 28001)
    d = x[1] - x[0]
    e, V = eigh_tridiagonal(2 / d**2 - p * (p + 1) / np.cosh(x) ** 2, np.full(len(x) - 1, -1 / d**2), select='i',
        select_range=(0, 11))
    step = float(e[1] - e[0]) * X_.get('step', 1)  # hbar^2/(2 m delta^2)
    f = [(float(e[i] - e[0]) * float(np.sum(V[:, 0] * x * V[:, i])) ** 2) for i in range(1, 12)]  # adds up to 1
    chi = sum(v * (step / (e[i + 1] - e[0])) ** 2 for i, v in enumerate(f))  # answer of the bound levels over the bound
    k = {}
    for dl in (60e-15, 25.23e-15):
        k[dl] = ns * m * (step * hb / 2 / m / dl**2) ** 2 * LU / UN
    ok = near(step, 23, 1e-4) and near(k[60e-15], 1.23579e6, 3e-4) and near(k[25.23e-15], 3.95455e7, 1e-3)
    ok &= near(sum(f), 1, 0.01) and chi <= 1
    sheet = ns / g.NI / LU
    page(k60=k[60e-15], k25=k[25.23e-15], sheet=sheet, over=k[25.23e-15] / 20, f1=f[0], width=sheet * LU * 1e12)
    return ok, (
        f'first step {step:.4f}; the first takes {f[0]:.4f} of the sum, the bound ones {sum(f):.4f}; answer over the '
                f'bound at least {chi:.4f}; ties {k[60e-15]:.6g}, {k[25.23e-15]:.6g}; 7.09994e26 a square metre is '
                f'{sheet:.4f} L of our wall, {sheet*LU*1e12:.1f} pm')


def b2():
    """the ties at kL = -0.056 by slip width; a field, a rod, our solid"""
    k, o = -0.056, {}
    R = {'field': SH * S2 * k * k, 'rod': A * k * k - 2 * B * k**3 + SH * S4 / 2 * k**4 * X_.get('bend', 1)}
    for hw in (1e-7, 0.005):
        a, c, b = h.theirs(E0, k, hw)
        for nm, r in R.items():
            f = lambda t: np.linalg.eigvalsh(np.array([[a + t * A2, c, -t * A2], [c, b + t * RO, -t * RO],
                [-t * A2, -t * RO, t * (A2 + RO) + r]]))[0] > 0
            o[nm, hw] = h.enough(f, 1e-2, 1e6, 40)
    want = dict(zip(o, (19.71, 19.79, 12.87, 12.91)))
    ok = all(near(o[q], want[q], 1.5e-3) for q in o)
    page(t1=o['field', 1e-7], t2=o['rod', 1e-7], t3=o['field', 0.005], t4=o['rod', 0.005])
    return ok, ', '.join(f'{q[0]} {q[1]:g}: {v:.3f}' for q, v in o.items()) + ' (theirs 19.71, 19.79, 12.87, 12.91)'


# ---- the light on walls that move
def cylinder(k, I, Gam):
    """shift of the two faces for a push on each, along +r, per area; no shear at the faces; first Lame constant
    nought"""
    a, b, m = A2, RO, SH
    w2 = I * (W0 * W0 + 1j * W0 * Gam)
    p, s = cmath.sqrt(w2 / 2 / m - k * k), cmath.sqrt(w2 / m - k * k)
    M, U = np.zeros((4, 4), complex), np.zeros((2, 4), complex)
    for j, r in enumerate((a, b)):
        for c, Z in enumerate((jv, yv)):
            z0, z1, y0, y1 = Z(0, p * r), Z(1, p * r), Z(0, s * r), Z(1, s * r)
            M[j, c], M[2 + j, c], U[j, c] = 2 * m * (-p * p * z0 + p * z1 / r), -2j * m * k * p * z1, -p * z1
            M[j, 2 + c] = 2 * m * -1j * k * (s * y0 - y1 / r)
            M[2 + j, 2 + c], U[j, 2 + c] = m * (k * k - s * s) * y1, -1j * k * y1
    n = np.abs(M).max(0)
    return (U / n) @ np.linalg.solve(M / n, np.array([[-1, 0], [0, 1], [0, 0], [0, 0]], complex))


def light(q, I=I0, Gam=1e-11, Rs=40e-9, tie=39545559.0, full=False):
    """k of the ring wave between two sheets that swing on the cylinder, plain vacuum, tails in the core and outside"""
    Z, cc = Rs / 376.730313668 - 1j * W0 / 1e4, X_.get('motion', 1)

    def parts(k):
        q = k * k - W0 * W0
        y = cylinder(k, I, Gam) + np.eye(2) / tie
        y = np.linalg.solve(np.eye(2) - 17.3075 * W0**2 * y, y) * cc
        T = solve_ivp(lambda r, v: np.r_[1j * q / W0 * v[2:], -1j * W0 * v[:2] - v[2:] / r], (A2, RO),
            np.eye(2, dtype=complex).ravel(), method='DOP853', rtol=1e-11, atol=1e-13, dense_output=full)
        t = T.y[:, -1].reshape(2, 2)
        rq = cmath.sqrt(q)
        rq = -rq if rq.real < 0 else rq
        ga = -1j * W0 / rq * ive(1, rq * A2) / ive(0, rq * A2)
        gb = 1j * W0 / rq * kve(1, rq * RO) / kve(0, rq * RO)
        E, H, h0 = np.array([[1, 0], t[0]]), np.array([[0, 1], t[1]]), (CC / A2, CC / RO)
        Ka, Kb = H[0] / (1 + ga * Z), -H[1] / (1 - gb * Z)
        f = np.array([-h0[0] * H[0], h0[1] * H[1]])
        x = y @ f
        return np.array([E[i] - 1j * W0 * x[i] * h0[i] - Z * K for i, K in enumerate((Ka, Kb))]), x, f, Ka, Kb, T, rq, Z
    k = cmath.sqrt(W0**2 + q)
    F = lambda k: np.linalg.det(parts(k)[0])
    for _ in range(40):
        s = F(k) * 2e-6 / (F(k + 1e-6) - F(k - 1e-6))
        k -= s
        if abs(s) < 1e-14:
            break
    if not full:
        return k
    M, x, f, Ka, Kb, T, rq, Z = parts(k)
    v = np.linalg.svd(M)[2][-1].conj()
    x, f, Ka, Kb = x @ v, f @ v, Ka @ v, Kb @ v
    r = np.linspace(A2, RO, 4001)
    H = np.einsum('jn,j->n', T.sol(r).reshape(2, 2, -1)[1], v)
    c = math.pi * k.real / W0
    Pg = c * np.trapezoid(np.abs(H) ** 2 * r, r)
    core = c * quad(lambda s: abs(W0 / rq * Z * Ka * ive(1, rq * s) / ive(0,
        rq * A2)) ** 2 * math.exp(2 * rq.real * (s - A2)
        ) * s, 0, A2)[0]
    out = c * quad(lambda s: abs(W0 / rq * Z * Kb * kve(1, rq * s) / kve(0,
        rq * RO)) ** 2 * math.exp(-2 * rq.real * (s - RO)
        ) * s, RO, RO + 500, limit=300)[0]
    heat = math.pi * Z.real * (A2 * abs(Ka) ** 2 + RO * abs(Kb) ** 2)
    rub = -math.pi * sum(z * (1j * W0 * x[i] * np.conj(f[i])).real for i, z in enumerate((A2, RO)))
    return k, Pg, core + out, heat, rub


def elements(k, n=12000):
    """the cylinder again, by elements of second order"""
    import scipy.sparse as sp
    import scipy.sparse.linalg as spl
    N = 2 * n + 1
    x = np.linspace(A2, RO, N)
    d = x[2] - x[0]
    t, wt = np.polynomial.legendre.leggauss(4)
    S, D = np.stack([t * (t - 1) / 2, 1 - t * t, t * (t + 1) / 2], 1), np.stack([t - 0.5, -2 * t, t + 0.5], 1) * 2 / d
    e = np.arange(n) * 2
    r = x[e + 1][:, None] + d / 2 * t
    K, w2 = 0, I0 * (W0 * W0 + 1e-11j * W0)
    for (cu, du, cv, dv), s in (((0, 1, 0, 0), 2 * SH), ((1 / r, 0, 0, 0), 2 * SH), ((0, 0, -k, 0), 2 * SH),
                                ((k, 0, 0, 1), SH), ((1, 0, 0, 0), -w2), ((0, 0, 1, 0), -w2)):
        z = np.zeros(r.shape + (6,))
        z[..., 0::2] = (cu + 0 * r)[..., None] * S + du * D
        z[..., 1::2] = cv * S + dv * D
        K = K + np.einsum('eq,eqi,eqj->eij', wt * d / 2 * r * s + 0j, z, z)
    i = np.stack([2 * e + j for j in range(6)], 1)
    M = sp.csc_matrix((K.ravel(), (np.repeat(i, 6, 1).ravel(), np.tile(i, (1, 6)).ravel())), shape=(2 * N,) * 2)
    R = np.zeros((2 * N, 2), complex)
    R[0, 0], R[2 * N - 2, 1] = A2, RO
    X = spl.splu(M).solve(R)
    return np.array([X[0], X[2 * N - 2]])


def c1():
    """their 91.302 with their inputs"""
    k, Pg, tails, heat, rub = light(0.007, full=True)
    q, al = (k * k - W0**2).real, 2 * k.imag / LU
    k0 = light(0.007, Gam=0.0)
    hot = 2 * k0.imag / LU
    whole = (heat + rub) / (2 * k.imag)  # all the power, from what is lost
    y = cylinder(10.30035, I0, 1e-11) * 39545559
    ye = elements(10.30035) * 39545559
    ok = near(whole, Pg + tails, 2e-4) and np.abs(y - ye).max() < 3e-3 * np.abs(y).max()
    ok &= near(math.exp(-al), 0.91302, 4e-3) and near(q, 0.00643, 2e-3)
    more = light(0.012, I=I0 * 1.0015)
    page(left=100 * math.exp(-al), q=q, hot=hot, rub=al - hot, share=100 * Pg / (Pg + tails), yaa=y[0, 0].real, ybb=y[1,
        1].real, yab=y[0, 1].real, yba=y[1, 0].real, more=100 * math.exp(-2 * more.imag / LU))
    return ok, (f'{100*math.exp(-al):.3f} in 100 left after 1 m (theirs 91.302); q {q:.7f} (0.0072105942); {hot:.6f} + '
                f'{al-hot:.6f} per metre (0.090134 + 0.000861); in the gap {100*Pg/(Pg+tails):.4f} of it (98.5734); '
                f'power from the losses over power in the fields {whole/(Pg+tails):.6f}; the cylinder x 39545559: '
                f'{y[0,0].real:.4f}, {y[0,1].real:.4f}, {y[1,0].real:.4f}, {y[1,1].real:.4f} (elements '
                f'{ye[0,0].real:.4f}, {ye[0,1].real:.4f}, {ye[1,0].real:.4f}, {ye[1,1].real:.4f}); '
                f'0.15 in 100 more weight: {100*math.exp(-2*more.imag/LU):.2f} left')


# ---- the law of energy
def d1():
    """2 + beta e, and what that law is in Murnaghan's constants"""
    mp.mp.dps = 40

    def U(F, be):
        J = mp.det(F)
        t = mp.fsum(F[i, j] ** 2 for i in range(3) for j in range(3))
        return (t - 3) / 2 - mp.log(J) + be * (J - 1) ** 3 / 6

    def modulus(e, be, i=0, d=0, z=mp.mpf('1e-10')):
        def at(s):
            F = mp.diag([1, 1, 1 + e])
            F[i, d] += s
            return U(F, be)
        return (at(z) - 2 * at(0) + at(-z)) / z**2
    ok, o = True, []
    e = mp.mpf('1e-6')
    for be in (0, 1, -3.6):
        be = mp.mpf(be)
        s = float((modulus(e, be) - modulus(0, be)) / e)
        ok &= abs(s - float(be) * X_.get('beta', 1)) < 1e-4
        o.append(f'beta {float(be):g}: {s:.6f}')
    far = float(modulus(mp.mpf('0.3'), 0))
    ok &= abs(far - 2) < 1e-10
    # the same law as l, m, n: match the energy at third order in random strains
    rng, rows, rhs = np.random.default_rng(948), [], []
    be = mp.mpf('0.7')
    for _ in range(12):
        G = rng.normal(size=(3, 3))
        G = mp.matrix((G + G.T).tolist())
        t1, t2, t3 = (mp.fsum((G**p)[i, i] for i in range(3)) for p in (1, 2, 3))
        z = mp.mpf('1e-8')

        def V(s):  # energy of the strain s G: J from its own invariants
            C = mp.eye(3) + 2 * s * G
            J = mp.sqrt(mp.det(C))
            return (2 * s * t1) / 2 - mp.log(J) + be * (J - 1) ** 3 / 6
        third = (V(2 * z) - 2 * V(z) + 2 * V(-z) - V(-2 * z)) / 2 / z**3 / 6
        I2, I3 = (t1**2 - t2) / 2, (t1**3 - 3 * t1 * t2 + 2 * t3) / 6
        rows.append([float(t1**3 / 3), float(2 * t1**3 / 3 - 2 * t1 * I2), float(I3)])
        rhs.append(float(third))
    l, m, n = np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)[0]
    ok &= near(l, 0.35, 1e-5) and near(m, -2, 1e-5) and near(n, -4, 1e-5)
    K = W0 / math.sqrt(2 * SH / I0)
    ph = K * (RO - A2) / 2 * (N_.get('stretch', 0.62860) / 100) / 2  # radians per unit of beta
    page(m=m, n=n, perbeta=ph, betamax=0.80 / ph)
    return ok, ('; '.join(o) + f'; at beta = 0 {far:.10f} even at a stretch of 0.3; for beta 0.7: l = {l:.5f} (beta/2), '
                f'm = {m:.4f}, n = {n:.4f}, in shears; the sound moves by {ph:.2f} radians for each unit of beta, '
                f'so 0.80 is a beta of {0.80/ph:.2f}, and a C112/C11 of -1.8 one of -3.6')


CHECKS = [('A1', 'turns and lay', a1), ('A2', 'two windings', a2), ('A3', 'the common bend', a3), ('B1', 'the well', b1),
          ('B2', 'ties by slip', b2), ('C1', 'walls that move', c1), ('D1', 'the law of energy', d1)]
MUTANTS = [
    ('turns', 1.00629, a1, 'turns by the unstretched metre'),
    ('hand', -1, a2, 'the winding laid the other way round'),
    ('sum', 1.01, a3, 'a pull 1 in 100 off in the bend'),
    ('step', 12 / 11.5, b1, 'a first step of 24'),
    ('bend', 0.5, b2, 'a rod half as stiff'),
    ('motion', 3, c1, 'walls that move three times as far'),
    ('beta', 0.5, d1, 'half the constant'),
]
# text on the page: the number behind it, how near
WORDS = [('32,285', 'turn0', 1e-4), ('32,084', 'turn', 1e-4), ('0.6286', 'stretch', 1e-3), ('1.0277 L', 'arm', 1e-4),
         ('0.409 nm', 'armnm', 1e-3), ('7.6°', 'in1', 0.01), ('3.6°', 'out1', 0.02), ('388 nm', 'pitch', 2e-3),
         ('2.8°', 'in2', 0.02), ('5.9°', 'out2', 0.01), ('8 in 100', 'slant', 0.05), ('2e27', 'slantp', 0.05),
         ('1.4e26', 'squeezepa', 0.05), ('110 times', 'kink', 0.01), ('20.7', 'tie', 5e-3), ('1.23579e6', 'k60', 3e-4),
         ('3.95e7', 'k25', 2e-3), ('4.0 pm', 'width', 0.01), ('0.999', 'f1', 1e-3), ('19.71, 19.79', 't1', 1e-3),
         ('12.87, 12.91', 't3', 1e-3), ('91.52', 'left', 1e-4), ('0.00643', 'q', 2e-3), ('0.0879', 'hot', 2e-3),
         ('0.00063', 'rub', 0.01), ('98.06', 'share', 1e-4), ('0.2093', 'yaa', 1e-3), ('0.2086', 'ybb', 1e-3),
         ('1.4172', 'yab', 1e-3), ('0.6754', 'yba', 1e-3), ('90.96', 'more', 2e-4), ('1.67 radians', 'perbeta', 3e-3),
         ('0.48', 'betamax', 0.01), ('−2', 'm', 1e-4), ('−4', 'n', 1e-4)]


def words():
    for _, _, f in CHECKS:
        f()
    find = lambda n: next(q for d in (HERE, os.path.join(HERE, '..')) if os.path.exists(q := os.path.join(d, n)))
    p = open(find('GRIP-948.md'), encoding='utf-8').read()
    flat, bad = ' '.join(p.split()), []
    for s, k, tol in WORDS:
        v = float(re.match(r'[−\d.,e-]*\d', s).group().split(', ')[0].replace('−', '-').replace(',', ''))
        if s not in flat:
            bad.append('not on the page: ' + s)
        if not near(v, N_[k], tol):
            bad.append(f'page {s}, sum {N_[k]:.6g}')
    ls = p.rstrip('\n').split('\n')
    bad += [f'line {i+1} is {len(x)} long' for i, x in enumerate(ls) if len(x) > 121 and not x.startswith('|')]
    end = p.split('**For M, in plain words.**')
    if len(ls) > 70 or len(end) != 2 or len(end[-1].split()) > 150 or 'No second reader yet.' not in p:
        bad.append(f'form: {len(ls)} lines, closing words {len(end[-1].split())}')
    bad += ['house word: ' + w for w in ('at rest', 'motionless', 'undisturbed', 'static bulk',
        'quiet bulk') if w in flat]
    n = 0
    for x in open(find('GRIP-948.tsv'), encoding='utf-8').read().rstrip('\n').split('\n')[1:]:
        c = x.split('\t')
        n += 1
        if len(c) != 6 or ' '.join(c[3].split()) not in ' '.join(
                open(os.path.join(LEM, '..', c[1]), encoding='utf-8').read().split()):
            bad.append('quote not found: ' + c[0])
    rp = os.path.join(HERE, 'reply.md')
    r = open(rp, encoding='utf-8').read().rstrip('\n') if os.path.exists(rp) else ''
    if len(r) > 1500:
        bad.append(f'reply {len(r)} characters')
    print('\n'.join(bad) or 'words ok', f'({len(ls)} lines, {len(end[-1].split())} closing words, {len(WORDS)} numbers, '
          f'{n} quotes, reply {len(r)} characters)')
    return len(bad)


def main():
    t, bad = time.time(), 0
    arg = sys.argv[1] if len(sys.argv) > 1 else '--selftest'
    if arg == '--words':
        return words()
    if arg == '--mutants':
        for k, v, f, why in MUTANTS:
            if sys.argv[2:] and k not in sys.argv[2:]:
                continue
            X_.clear()
            X_[k] = v
            try:
                ok = f()[0]
            except Exception as e:
                ok, why = False, why + f' (stopped: {type(e).__name__})'
            bad += bool(ok)
            print(('MISSED ' if ok else 'caught ') + why, flush=True)
        X_.clear()
        print(f'{bad} missed, {time.time()-t:.0f} s')
        return bad
    for n, what, f in CHECKS:
        if sys.argv[2:] and n not in sys.argv[2:]:
            continue
        t1 = time.time()
        ok, s = f()
        bad += not ok
        print(f'{"ok  " if ok else "FAIL"} {n:3}{what}: {s} [{time.time()-t1:.1f} s]', flush=True)
    print(f'{bad} failed, {time.time()-t:.0f} s')
    return bad


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
