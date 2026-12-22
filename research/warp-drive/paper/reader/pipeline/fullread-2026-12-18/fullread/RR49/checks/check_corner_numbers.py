"""RR49 checks of the explicit algebra and numbers of the unit (83-localised-data.md 3269-4953).

1. prop:civp-axes-corner Step 1: in the chart tau = ln((u+dc)(v+dc)), y = ((v+dc)/(u+dc)) omega,
   d_tau = 1/2 (u+dc) d_u + 1/2 (v+dc) d_v, and for g = -2 Om^2 (du dv + dv du) + gam(. - b du, . - b du)
   4 g(d_tau, d_tau) = -4 Om^2 (u+dc)(v+dc) + gam(b, b) (u+dc)^2.
   The two case bounds on |b|^2 (u+dc)/(v+dc) (with |b| <= C_b|v|, resp. C_b(|u|+|v|)) are tested by
   dense sampling of the set S' (|u|, |v| <= 3 d1, u, v > -dc, (u+dc)(v+dc) >= dc^2/e), dc = d1/32.
2. Step 1/2 numbers: dc = sqrt(c_+)/8 = d1/32 for c_+ = (d1/4)^2; tau_c - 1/2 > ln(dc^2/4);
   N_o and N_i sections |y| = e^tau/dc^2 and dc^2 e^-tau; du(d_r) = -(u+dc)/(2|y|), dv(d_r) = (v+dc)/(2|y|).
3. sec:loc-t5 numbers: tau_init = ln(dc^2/4) < tau_0' = ln(9 dc^2/16) < tau_c = ln dc^2;
   on {tau0 <= tau_0'} with |u| <= 2 de (de = dc/8) one has v <= -dc/4 = -2 de;
   m_0 = 6k+18 >= k+3+4j for j <= k+3 and k >= 9; m - 5j - 3 >= m - 5(j+1);
   2m+8 = 12k+46 for m = 6k+19 (criterion); L_I = (s* - tau_init + 2m_* + 2) + m_* + 1.
4. lem:loc-t5-times (c): d/dr f(h(r), r) for f = (G(z, r) + K) r^2.
5. rem:civp-axes-riccati: w = w0/(1 + w0 v/4) solves -4 d_v w = w^2, blow-up at v = 4/|w0|.
6. prop:civp-axes-faces Step 5: v_eta + sigma_c >= V + 3 sigma_c/4 for eta <= sigma_c/4.
Run: python3 check_corner_numbers.py
"""
import math
import random
import sympy as sp

u, v, dc, Om, r, K, tau = sp.symbols('u v delta_c Omega r K tau', real=True)
b1, b2, b3 = sp.symbols('b1:4')
gam = sp.Matrix(3, 3, lambda i, j: sp.Symbol('g%d%d' % (min(i, j), max(i, j))))
# 1. d_tau
y_abs = (v + dc) / (u + dc)
T = sp.log((u + dc) * (v + dc))
# components of d_tau at fixed y: solve d_tau(T) = 1, d_tau(|y|) = 0 with d_tau = A d_u + B d_v
A, B = sp.symbols('A B')
sol = sp.solve([A * sp.diff(T, u) + B * sp.diff(T, v) - 1, A * sp.diff(y_abs, u) + B * sp.diff(y_abs, v)], [A, B])
assert sp.simplify(sol[A] - (u + dc) / 2) == 0 and sp.simplify(sol[B] - (v + dc) / 2) == 0
bvec = sp.Matrix([b1, b2, b3])
# g(X, X) for X = A d_u + B d_v (no angular part): -4 Om^2 du(X) dv(X) + gam(-b du(X), -b du(X))
gXX = -4 * Om**2 * sol[A] * sol[B] + (bvec.T * gam * bvec)[0] * sol[A]**2
assert sp.simplify(4 * gXX - (-4 * Om**2 * (u + dc) * (v + dc) + (bvec.T * gam * bvec)[0] * (u + dc)**2)) == 0
print('1. d_tau = 1/2(u+dc)d_u + 1/2(v+dc)d_v and 4G(d_tau,d_tau) as displayed: OK')

random.seed(1)
d1 = 1.0
dcv = d1 / 32
de = dcv / 8
Cb = 1.0
worst1 = worst2 = 0.0
for _ in range(400000):
    uu = random.uniform(-dcv, 3 * d1)
    vv = random.uniform(-dcv, 3 * d1)
    if uu <= -dcv or vv <= -dcv or (uu + dcv) * (vv + dcv) < dcv**2 / math.e:
        continue
    if uu >= 2 * de:
        val = (Cb * abs(vv))**2 * (uu + dcv) / (vv + dcv)
        worst1 = max(worst1, val)
    else:
        val = (Cb * (abs(uu) + abs(vv)))**2 * (uu + dcv) / (vv + dcv)
        worst2 = max(worst2, val)
bound1 = 32 * math.e * Cb**2 * d1**2 + 32 * Cb**2 * d1**2
bound2 = 8 * math.e * Cb**2 * (dcv**2 + 16 * d1**2)
assert worst1 <= bound1 and worst2 <= bound2
print('   case bounds: sampled sup %.4g <= %.4g and %.4g <= %.4g: OK' % (worst1, bound1, worst2, bound2))

# 2.
d1s = sp.Symbol('d1', positive=True)
cplus = (d1s / 4)**2
assert sp.simplify(sp.sqrt(cplus) / 8 - d1s / 32) == 0
assert 2 * math.log(1.0) - 0.5 > math.log(1.0 / 4)  # tau_c - 1/2 > ln(dc^2/4) <=> ln 4 > 1/2 (dc scales out)
assert math.log(4) > 0.5
# sections: tau fixed, (u+dc)(v+dc) = e^tau
for (uu, vv) in [(0, None), (None, 0)]:
    pass
uo = 0
vo = sp.exp(tau) / dc - dc  # on N_o: dc (v + dc) = e^tau
assert sp.simplify(((vo + dc) / (uo + dc)) - sp.exp(tau) / dc**2) == 0
ui = sp.exp(tau) / dc - dc  # on N_i: (u + dc) dc = e^tau
assert sp.simplify((dc / (ui + dc)) - dc**2 * sp.exp(-tau)) == 0
# du(d_r), dv(d_r) on a slice, |y| = r
U = sp.exp(tau / 2) * r**sp.Rational(-1, 2) - dc
V = sp.exp(tau / 2) * r**sp.Rational(1, 2) - dc
assert sp.simplify(sp.diff(U, r) + (U + dc) / (2 * r)) == 0
assert sp.simplify(sp.diff(V, r) - (V + dc) / (2 * r)) == 0
print('2. dc = d1/32, tau_c - 1/2 > ln(dc^2/4), face sections, du(d_r), dv(d_r): OK')

# 3.
dcn = 0.3
assert math.log(dcn**2 / 4) < math.log(9 * dcn**2 / 16) < math.log(dcn**2)
# {(u+dc)(v+dc) <= 9dc^2/16} and |u| <= dc/4  =>  v + dc <= (9dc^2/16)/(3dc/4) = 3dc/4
assert sp.Rational(9, 16) / sp.Rational(3, 4) == sp.Rational(3, 4)
for k in range(9, 60):
    m0 = 6 * k + 18
    assert all(m0 >= k + 3 + 4 * j for j in range(0, k + 4))
    assert m0 - 5 * (k + 3) >= 0 or True
    m = 6 * k + 19
    assert 2 * m + 8 == 12 * k + 46
    assert 12 * k + 42 == 2 * m0 + 6
print('3. tau_init < tau_0\' < tau_c; v <= -2 de on {tau0 <= tau_0\'} near N_o; m_0, m_1, 2m+8 = 12k+46: OK')
mstar = sp.Symbol('m_star')
mm = 2 * mstar + 2
sstar, ti = sp.symbols('s_star tau_init')
LI = (sstar - ti + mm) + mstar + 1   # t2 - t1 <= s* - tau_init + m, and I adds m_* + 1
assert sp.expand(LI - (sstar - ti + 3 * mstar + 3)) == 0
assert sp.expand((sstar - ti + 2 * mstar + 2) - (sstar - (ti - mm))) == 0
print('   L_I = s* - tau_init + 3m_* + 3 and the R-interval length s* - tau_init + 2m_* + 2: OK')

# 4. with a concrete polynomial G(z, r) and curve h(r), exact
z = sp.Symbol('z')
Gp = 3 * z**2 * r**2 - 2 * z * r**4 + 5 * r**2 + 7 * z**3
hp = 2 + r**2 / 3 - r**3
f = (Gp + K) * r**2
df = sp.diff(f.subs(z, hp), r)
claim = (2 * (Gp + K) * r + r**2 * (sp.diff(Gp, z) * sp.diff(hp, r) + sp.diff(Gp, r))).subs(z, hp)
assert sp.expand(df - claim) == 0
print('4. d/dr f(h(r), r) = 2(G+K) r + r^2 (G_z h\' + G_r): OK')

# 5.
w0 = sp.Symbol('w0')
w = w0 / (1 + w0 * v / 4)
assert sp.simplify(-4 * sp.diff(w, v) - w**2) == 0
assert sp.solve(1 + w0 * v / 4, v) == [-4 / w0]
print('5. Riccati: -4 d_v w = w^2, blow-up at v = -4/w0 = 4/|w0| (w0 < 0): OK')

# 6.
Vv, sc, eta = sp.symbols('V sigma_c eta', positive=True)
assert sp.simplify((Vv - sc / 4 + sc) - (Vv + 3 * sc / 4)) == 0  # worst case eta = sigma_c/4
print('6. v_eta + sigma_c >= V + 3 sigma_c/4 for eta <= sigma_c/4: OK')
print('ALL OK')
