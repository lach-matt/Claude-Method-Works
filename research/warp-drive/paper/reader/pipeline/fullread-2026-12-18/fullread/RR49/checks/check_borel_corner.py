"""RR49 evidence for RR49-M1: the formal density of a further family need not vanish off B_A.

lem:loc-cone-borel builds, from jets a_j (given on {u = 0}) and b_k (given on {v = 0}) that are
compatible at the corner, the function
    f = f_1 + sum_k chi(v/eps_k) v^k d_k(u)/k!,   f_1 = sum_j chi(u/eps_j) u^j at_j(v)/j!,
    d_k(u) = b_k(u) - sum_j chi(u/eps_j) u^j c_jk / j!,   c_jk = d_v^k a_j(0) = d_u^j b_k(0),
with at_j = a_j for v >= 0 and the Borel sum of (c_jk)_k for v < 0.  The angle enters only as a
parameter, so a model with one point of S^3 is faithful.

Model.  Transport field P = d_u + d_v (it crosses both edges), Theta = 0, so a density solving
P(q) = 0 is q(u, v) = F(v - u).  Take F(x) = c psi(|x|/s) with psi smooth, psi = 1 on [0, 1/3],
psi = 0 on [1, oo): data q = c psi(v/s) on N_o and q = c psi(u/s) on N_i, both >= 0, compatible
to all orders at the corner (they come from one smooth solution), with K := supp q meeting the
corner sphere.  Jets: a_j(v) = (-1)^j F^(j)(v), b_k(u) = F^(k)(-u); c_jk = c if j = k = 0, else 0
(psi is flat at 0).

For u, v >= s every a_j(v) and b_k(u) vanishes, so f(u, v) = -c chi(u/eps_0) chi(v/eps_0):
at (u, v) = (2s, 4s) with 4s <= eps_B (= delta_e) the formal density is -c != 0, although
  * (0, 4s) and (2s, 0) are not in K (so the point is not in B_A as defined at line 3372), and
  * the transport tube from K, {|v - u| <= s}, does not contain it (v - u = 2s).
The script evaluates the construction numerically (mpmath, explicit smooth cut-offs, the series
truncated where every further term vanishes identically at the points used) and confirms the edge
values f(0, v) = c psi(v/s), f(u, 0) = c psi(u/s) as well.
Run: python3 check_borel_corner.py
"""
import mpmath as mp

mp.mp.dps = 30


def h(t):
    return mp.e ** (-1 / t) if t > 0 else mp.mpf(0)


def step(t):  # smooth, 0 for t <= 0, 1 for t >= 1
    return h(t) / (h(t) + h(1 - t))


def psi(x):  # 1 on [0, 1/3], 0 on [1, oo), even in x
    x = abs(x)
    return 1 - step((x - mp.mpf(1) / 3) / (mp.mpf(2) / 3))


def chi(x):  # 1 on [-1, 1], supported in [-2, 2]
    return 1 - step(abs(x) - 1)


c = mp.mpf(1)
s = mp.mpf('0.01')
epsB = mp.mpf('0.05')          # the scale delta_e; 4s = 0.04 <= epsB
J = 6                          # j > J terms: eps_j tiny, their cut-offs vanish at the points used
eps = [epsB if j <= 2 else epsB * mp.mpf(10) ** (-j) for j in range(J + 1)]
F = lambda x: c * psi(x / s)


def Fd(k, x):
    return mp.diff(F, x, k) if k else F(x)


def a(j, v):                   # d_u^j q(0, v) = (-1)^j F^(j)(v)
    return (-1) ** j * Fd(j, v)


def b(k, u):                   # d_v^k q(u, 0) = F^(k)(-u)
    return Fd(k, -u)


def cjk(j, k):
    return c if (j == 0 and k == 0) else mp.mpf(0)


def at(j, v):
    if v >= 0:
        return a(j, v)
    return sum(chi(v / eps[k]) * v ** k * cjk(j, k) / mp.factorial(k) for k in range(J + 1))


def d(k, u):
    if u <= 0:
        return mp.mpf(0)
    return b(k, u) - sum(chi(u / eps[j]) * u ** j * cjk(j, k) / mp.factorial(j) for j in range(J + 1))


def f(u, v):
    f1 = sum(chi(u / eps[j]) * u ** j * at(j, v) / mp.factorial(j) for j in range(J + 1))
    return f1 + sum(chi(v / eps[k]) * v ** k * d(k, u) / mp.factorial(k) for k in range(J + 1))


# edge values (the j, k >= 1 terms vanish on the respective edge)
for vv in [mp.mpf('0.002'), mp.mpf('0.005'), mp.mpf('0.009'), mp.mpf('0.03')]:
    assert abs(f(mp.mpf(0), vv) - c * psi(vv / s)) < mp.mpf('1e-20')
for uu in [mp.mpf('0.002'), mp.mpf('0.005'), mp.mpf('0.009'), mp.mpf('0.03')]:
    assert abs(f(uu, mp.mpf(0)) - c * psi(uu / s)) < mp.mpf('1e-20')
print('edge values reproduced: f(0, v) = c psi(v/s), f(u, 0) = c psi(u/s)')

u0, v0 = 2 * s, 4 * s
assert F(v0) == 0 and F(-u0) == 0            # (0, 4s) and (2s, 0) are outside K = supp q
assert abs(v0 - u0) > s                       # outside the tube {|v - u| <= s}
val = f(u0, v0)
print('formal density at (u, v) = (2s, 4s):', mp.nstr(val, 12))
assert abs(val + c) < mp.mpf('1e-20')
print('=> q_hat = -c != 0 at a point of F outside B_A and outside the tube from K.')
# the true solution vanishes there
assert F(v0 - u0) == 0
print('   (the true density F(v - u) vanishes there.)')
# a grid of such points: the set where q_hat != 0 but the point is in neither B_A nor the tube
cnt = 0
for i in range(1, 11):
    for k in range(1, 11):
        uu, vv = s * (1 + mp.mpf(i) / 4), s * (1 + mp.mpf(k) / 4)
        if abs(vv - uu) > s and F(vv) == 0 and F(-uu) == 0:
            assert abs(f(uu, vv) + c) < mp.mpf('1e-20')
            cnt += 1
print('grid points in the corner box, off B_A and off the tube, all with q_hat = -c:', cnt)
print('ALL OK')
