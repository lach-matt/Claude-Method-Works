"""R2-Z, unit RR49, finding RR49-M1: an independent model of the Borel construction at the corner.

The referee's model (RR49/checks/check_borel_corner.py) uses the transport field d_u + d_v, Theta = 0, and
data whose corner jets are flat except c_00.  Here a different field and nonflat corner jets are used:

    P = d_u + 2 d_v,  Theta = lam = 7/10,  exact solution  q(u, v) = exp(-lam u) G(v - 2u),
    G(x) = c (1 + x) psi(|x|/s),  psi = 1 on [0, 1/3], 0 on [1, oo)   (c = 1, s = 1/100).

Data on N_o = {u = 0}: q(0, v) = G(v) >= 0; on N_i = {v = 0}: q(u, 0) = exp(-lam u) G(-2u) >= 0.  They come
from one smooth solution, so all corner jets agree, and K := supp q on N meets the corner point.  Near the
corner (|v - 2u| < s/3) q = c exp(-lam u)(1 + v - 2u), so c_jk = d_u^j d_v^k q(0, 0) are exact rationals in lam.

The construction of the proof of lem:loc-cone-borel is implemented as printed (Steps 1-3):
    f = f_1 + sum_k chi(v/e_k) v^k d_k(u)/k!,  f_1 = sum_j chi(u/e_j) u^j at_j(v)/j!,
    at_j = a_j on v >= 0, the Borel sum in v of (c_jk)_k on v < 0,
    d_k = b_k - sum_j chi(u/e_j) u^j c_jk/j! on u > 0, 0 on u <= 0.
Checked:
 1. edge values and first transverse derivatives: f(0, v) = q(0, v), d_u f(0, v) = a_1(v), f(u, 0) = q(u, 0),
    d_v f(u, 0) = b_1(u), at points where the data are analytic (mpmath differentiation);
 2. at points of the box 0 < u, v <= eps_B off both generator strips over K (the reading of B_A at line 3372),
    and off the tube of the true solution (|v - 2u| > s), f != 0, and it equals the negative of the corner
    Taylor polynomial; it is negative there; the true solution vanishes there;
 3. on the side of P the box term is f = +(corner polynomial) in the quadrant u, v < 0 and cancels (f = 0) off the
    strips in the quadrants of mixed sign: the corner part of supp f lies in the box {|u|, |v| <= 2 eps_B};
 4. outside the strips and outside the box f = 0 (so supp f lies in strips + corner box: the referee's B_A);
 5. control: data on N_o supported in 2s <= v <= 4s and zero on N_i (K does not meet the corner): every c_jk = 0,
    and f = 0 at box points off the strip over K, while f != 0 on that strip (the corner term is the cause).
Run: python3 check_corner_independent.py
"""
import mpmath as mp

mp.mp.dps = 40


def h(t):
    return mp.e ** (-1 / t) if t > 0 else mp.mpf(0)


def step(t):
    return h(t) / (h(t) + h(1 - t))


def chi(x):  # 1 on [-1, 1], 0 outside (-2, 2)
    return 1 - step(abs(x) - 1)


def psi(x):
    x = abs(x)
    return 1 - step((x - mp.mpf(1) / 3) / (mp.mpf(2) / 3))


lam = mp.mpf(7) / 10
s = mp.mpf(1) / 100
epsB = mp.mpf(1) / 20
J = 8
R_ = 3
eps = [epsB if j <= R_ else epsB * mp.mpf(10) ** (-j) for j in range(J + 1)]


def make(cc, shifted=False):
    if shifted:   # control: support 2s <= x <= 4s, away from the corner
        G = lambda x: psi((x - 3 * s) / s)
    else:
        G = lambda x: cc * (1 + x) * psi(x / s)
    q = lambda u, v: mp.e ** (-lam * u) * G(v - 2 * u)
    # corner jets, exact, from the germ c exp(-lam u)(1 + v - 2u): d_u^j d_v^k at (0, 0)
    C = [[mp.mpf(0)] * (J + 1) for _ in range(J + 1)]
    if not shifted:
        for j in range(J + 1):
            C[j][0] = cc * ((-lam) ** j - 2 * j * (-lam) ** (j - 1)) if j else cc
            C[j][1] = cc * (-lam) ** j

    def a(j, v):  # d_u^j q(0, v), v >= 0
        if (not shifted and v > s * mp.mpf(11) / 10) or (shifted and (v < s * mp.mpf(19) / 10 or v > 5 * s)):
            return mp.mpf(0)
        return mp.diff(lambda uu: q(uu, v), 0, j) if j else q(0, v)

    def b(k, u):  # d_v^k q(u, 0), u >= 0
        if shifted or 2 * u > s * mp.mpf(11) / 10:
            return mp.mpf(0)
        return mp.diff(lambda vv: q(u, vv), 0, k) if k else q(u, 0)

    def at(j, v):
        if v >= 0:
            return a(j, v)
        return sum(chi(v / eps[k]) * v ** k * C[j][k] / mp.factorial(k) for k in range(J + 1))

    def d(k, u):
        if u <= 0:
            return mp.mpf(0)
        return b(k, u) - sum(chi(u / eps[j]) * u ** j * C[j][k] / mp.factorial(j) for j in range(J + 1))

    def f(u, v):
        f1 = sum(chi(u / eps[j]) * u ** j * at(j, v) / mp.factorial(j) for j in range(J + 1))
        return f1 + sum(chi(v / eps[k]) * v ** k * d(k, u) / mp.factorial(k) for k in range(J + 1))

    return q, C, a, b, f


q, C, a, b, f = make(mp.mpf(1))
tol = mp.mpf('1e-15')
# 1. edges (analytic region of the data: |v - 2u| < s/3)
for vv in [mp.mpf('0.001'), mp.mpf('0.002')]:
    assert abs(f(0, vv) - q(0, vv)) < tol
    hh = mp.mpf('1e-8')
    du = (f(hh, vv) - f(-hh, vv)) / (2 * hh)   # centred difference; mp.diff's default step is too coarse here
    assert abs(du - a(1, vv)) < mp.mpf('1e-10'), (du, a(1, vv))
for uu in [mp.mpf('0.0005'), mp.mpf('0.001')]:
    assert abs(f(uu, 0) - q(uu, 0)) < tol
    hh = mp.mpf('1e-8')
    dv = (f(uu, hh) - f(uu, -hh)) / (2 * hh)
    assert abs(dv - b(1, uu)) < mp.mpf('1e-10'), (dv, b(1, uu))
print('1. edge values and first transverse derivatives reproduced')

# 2. box points off the strips over K and off the tube
pts = [(mp.mpf('0.015'), mp.mpf('0.045')), (mp.mpf('0.03'), mp.mpf('0.02')), (mp.mpf('0.012'), mp.mpf('0.045')),
       (mp.mpf('0.04'), mp.mpf('0.04'))]
for (uu, vv) in pts:
    assert a(0, vv) == 0 and b(0, uu) == 0          # (0, v) and (u, 0) are not in K: off both strips
    assert abs(vv - 2 * uu) > s and q(uu, vv) == 0   # off the tube; the true density vanishes
    val = f(uu, vv)
    poly = sum(C[j][k] * uu ** j * vv ** k / (mp.factorial(j) * mp.factorial(k))
               for j in range(R_ + 1) for k in range(R_ + 1))
    assert abs(val + poly) < mp.mpf('1e-12'), (val, poly)
    assert val < -mp.mpf('0.5')
    print('2. f(%s, %s) = %s (negative), true density 0' % (mp.nstr(uu, 3), mp.nstr(vv, 3), mp.nstr(val, 8)))

# 3. the side of P: in the quadrant u, v < 0 of the box f = +(corner polynomial) != 0; in the quadrants of mixed
#    sign, off the strips, the corner terms of f_1 and of the d_k cancel and f = 0
uu, vv = mp.mpf('-0.02'), mp.mpf('-0.03')
val = f(uu, vv)
poly = sum(C[j][k] * uu ** j * vv ** k / (mp.factorial(j) * mp.factorial(k)) for j in range(R_ + 1) for k in range(R_ + 1))
assert abs(val - poly) < mp.mpf('1e-12') and abs(val) > mp.mpf('0.5')
for (uu, vv) in [(mp.mpf('0.02'), mp.mpf('-0.03')), (mp.mpf('-0.02'), mp.mpf('0.03'))]:
    assert abs(f(uu, vv)) < mp.mpf('1e-30')
print('3. f(-0.02, -0.03) = %s != 0; f = 0 at (0.02, -0.03) and (-0.02, 0.03)' % mp.nstr(val, 8))

# 4. outside strips and box: zero
for (uu, vv) in [(mp.mpf('0.11'), mp.mpf('0.05')), (mp.mpf('0.03'), mp.mpf('0.2')), (mp.mpf('0.2'), mp.mpf('0.03')),
                 (mp.mpf('0.03'), mp.mpf('-0.11'))]:
    assert f(uu, vv) == 0
print('4. f = 0 outside the strips over K and the corner box')

# 5. control: K away from the corner
q0, C0, a0, b0, f0 = make(mp.mpf(1), shifted=True)
for (uu, vv) in [(mp.mpf('0.02'), mp.mpf('0.012')), (mp.mpf('0.04'), mp.mpf('0.045')), (mp.mpf('0.03'), mp.mpf('0.06'))]:
    assert a0(0, vv) == 0
    assert f0(uu, vv) == 0
v_in = mp.mpf('0.03')
assert q0(0, v_in) == 1 and abs(f0(mp.mpf('0.02'), v_in)) > mp.mpf('0.1')
print('5. control (K off the corner): f = 0 at box points off the strip, f != 0 on the strip')
print('ALL OK')
