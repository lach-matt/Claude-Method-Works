"""RR24 check 4: weight bookkeeping and the integrals of lem:iii-h-2-4, rem:iii-h-2-6 and lem:iii-h1-6-2.

(1) sympy over x := alpha + 2 in (0,1), eps0 = (1 - x)/4, delta = eps0:
    x + eps0 < 1 - delta; 1 - x - delta >= eps0; 1 - x >= eps0 ((A3)); alpha < -1 (w in A^1 in H_b^(inf,alpha));
    beta' = alpha + 1 < 0, beta'' = alpha + 2 < 1, with room delta; l + 2 = x + eta' < 1 for eta' <= eps0, so l < -1.
(2) A^q in H_b^(inf,a) near the boundary iff a < q - 2 (H_b^(p,a) = rho^(a+2) H_b^p(mu_b), mu_b = |d rho/rho| d omega).
(3) lem:iii-h-2-4 (b): the bound <x>^-(3-b) is in L^2(dr/r) on r >= 1 iff b < 3; rho^(3-M+M') in L^2(d rho/rho) on
    (0,1] iff M' > M - 3.  (c): s (int_{2s}^1 rho^(-2a-1) d rho)^(1/2) <= C s^(1-a) for a in (0,1); (d) the part
    rho <= 2 s of a rho^3 bound has H_b^(p,a)-norm O(s^(1-a)).
(4) lem:iii-h1-6-2, the case s = 0: the exponent bookkeeping, and a numerical test (mpmath) of
    int t^-2l |int_{T}^t t'^(l-1) g0|^2 dt <= C int |g0|^2, C = 1/((2a+1)(2l-2a-2)), for l = 1, 2 and two g0.
(5) thresholds of lem:iii-h1-1-2 and sec:s18-remarks (b) from def:ii-c-2-4 (4)-(6), alpha_K = -2, margin 1.
"""
import sympy as sp
import mpmath as mp

x, eta = sp.symbols('x eta', real=True)
eps0 = (1 - x) / 4
delta = eps0
alpha = x - 2
cond = sp.And(x > 0, x < 1)
checks = {
    "x + eps0 < 1 - delta": (1 - delta) - (x + eps0),
    "1 - x - delta - eps0 >= 0": 1 - x - delta - eps0,
    "1 - x - eps0 >= 0 ((A3))": 1 - x - eps0,
    "-1 - alpha > 0 (alpha < -1)": -1 - alpha,
    "-1 - delta - alpha > 0 (w in A^(1-delta) inside H_b^(inf,alpha))": -1 - delta - alpha,
    "0 - (alpha + 1) - delta > 0 (beta' < -delta)": -(alpha + 1) - delta,
    "1 - (alpha + 2) - delta > 0 (beta'' < 1 - delta)": 1 - (alpha + 2) - delta,
}
for name, expr in checks.items():
    sol = sp.solve_univariate_inequality(sp.simplify(expr) > 0, x, relational=False)
    ok = sp.Interval.open(0, 1).is_subset(sol) or (">=" in name and sp.Interval.open(0, 1).is_subset(
        sp.solve_univariate_inequality(sp.simplify(expr) >= 0, x, relational=False)))
    print(f"(1) {name}: holds on (0,1): {ok}")
    assert ok
# l + 2 = x + eta' < 1 for eta' in [0, eps0]
assert sp.simplify((1 - (x + eps0)) - 3 * (1 - x) / 4) == 0
print("(1) l + 2 = x + eta' <= x + eps0 = 1 - 3(1-x)/4 < 1, so l < -1   [OK]")

# (2)
rho, q, a, s_, b, M, Mp = sp.symbols('rho q a s b M Mp', positive=True)
k = sp.symbols('k', real=True)
# integrand |rho^(q - a - 2)|^2 d rho / rho on (0,1): finite iff 2(q - a - 2) > 0
I = sp.integrate(rho**(2 * k - 1), (rho, 0, 1), conds='piecewise')
print("(2) int_0^1 rho^(2k-1) d rho =", I, " -> finite iff k = q - a - 2 > 0, i.e. a < q - 2   [OK]")

# (3)
r = sp.symbols('r', positive=True)
Ib = sp.integrate(r**(-2 * k - 1), (r, 1, sp.oo), conds='piecewise')
print("(3b) int_1^oo r^(-2k-1) dr =", Ib, " with k = 3 - beta_tf: finite iff beta_tf < 3   [OK]")
aa = sp.Rational(1, 3)
ss = sp.symbols('varsigma', positive=True)
Ic = sp.integrate(rho**(-2 * aa - 1), (rho, 2 * ss, 1))
expr = ss * sp.sqrt(Ic) / ss**(1 - aa)
lim0 = sp.limit(expr, ss, 0, '+')
print("(3c) a = 1/3: varsigma (int_{2 vs}^1 rho^(-2a-1))^(1/2) / varsigma^(1-a) -> ", lim0,
      " as vs -> 0 (bounded)   [OK]")
assert lim0.is_finite
# general a in (0,1): int_{2s}^1 rho^(-2a-1) <= (2s)^(-2a)/(2a)
Ig = sp.integrate(rho**(-2 * a - 1), (rho, 2 * ss, 1))
assert sp.simplify(Ig - ((2 * ss)**(-2 * a) - 1) / (2 * a)) == 0
print("     general a > 0: int = ((2 vs)^(-2a) - 1)/(2a) <= (2 vs)^(-2a)/(2a), so the bound is C vs^(1-a)   [OK]")
Id = sp.integrate(rho**(2 * (3 - a - 2) - 1), (rho, 0, 2 * ss), conds='none')
assert sp.simplify(Id - (2 * ss)**(2 * (1 - a)) / (2 * (1 - a))) == 0
print("(3d) int_0^{2 vs} rho^(2(1-a)-1) = (2 vs)^(2(1-a))/(2(1-a)): norm O(vs^(1-a)) for a < 1   [OK]")

# (4) Hardy bookkeeping
l, A, tp, T = sp.symbols('ell a tp T', positive=True)
e_cs = 2 * A + 1                      # int_0^t t'^(2a) = t^(2a+1)/(2a+1)
e_t = -2 * l + 2 * A + 1              # power of t after Cauchy-Schwarz
inner = sp.integrate(tp**(2 * A), (tp, 0, T))
assert sp.simplify(inner - T**(2 * A + 1) / (2 * A + 1)) == 0
# int_{t'}^oo t^(-2l+2a+1) dt for a < l - 1:
lval, aval = sp.Rational(2), sp.Rational(1, 3)
J = sp.integrate(T**(-2 * lval + 2 * aval + 1), (T, tp, sp.oo))
assert sp.simplify(J - tp**(-2 * lval + 2 * aval + 2) / (2 * lval - 2 * aval - 2)) == 0
assert sp.simplify((2 * l - 2 - 2 * A) + (-2 * l + 2 * A + 2)) == 0
print("(4) Hardy: inner integral, outer integral (a < l - 1) and the cancellation t'^0   [OK]")

mp.mp.dps = 20
def hardy_ratio(ell, g0, T0):
    def v(t):
        return mp.quad(lambda tq: tq**(ell - 1) * g0(tq), [T0, t])
    lhs = mp.quad(lambda t: t**(-2 * ell) * v(t)**2, [T0, T0 + 5, T0 + 30, mp.inf])
    rhs = mp.quad(lambda t: g0(t)**2, [T0, T0 + 5, T0 + 30, mp.inf])
    return lhs / rhs

for ell in [mp.mpf(1), mp.mpf(2)]:
    a_best = (ell - mp.mpf(3) / 2) / 2          # maximises (2a+1)(2l-2a-2)
    a_use = max(a_best, mp.mpf(-1) / 4) if ell == 1 else a_best
    C = 1 / ((2 * a_use + 1) * (2 * ell - 2 * a_use - 2))
    for name, g0 in [("bump", lambda t: mp.exp(-(t - 3)**2)), ("slow", lambda t: 1 / (1 + t))]:
        R = hardy_ratio(ell, g0, mp.mpf(1) / 8)
        print(f"(4) l = {ell}, a = {mp.nstr(a_use, 4)}, g0 = {name}: ratio = {mp.nstr(R, 6)} <= C = {mp.nstr(C, 6)}")
        assert R <= C

# (5) thresholds: def:ii-c-2-4 (4)-(6) with alpha_K = -2, eta = 1
vin, vout, Sbar, vH = sp.symbols('vartheta_in vartheta_out Sbar vartheta_H', real=True)
lower_in = sp.Rational(1, 2) * (-1 + vin) + (-2) + 1
upper_out = sp.Rational(1, 2) * (-1 + vout) + (-2) - 1
assert sp.simplify(lower_in - (sp.Rational(1, 2) * (-1 + vin) - 1)) == 0
assert sp.simplify(upper_out - (sp.Rational(1, 2) * (-1 + vout) - 3)) == 0
# with vout <= 2 Sbar: upper_out <= -1/2 + Sbar - 3; adding 1: r + alpha_sf + 1 > (-1+vin)/2 and < -1/2 + Sbar - 2
assert sp.simplify(upper_out.subs(vout, 2 * Sbar) - (-sp.Rational(1, 2) + Sbar - 3)) == 0
print("(5) thresholds: in: (-1+v_in)/2 - 1, out: (-1+v_out)/2 - 3 <= -1/2 + Sbar - 3; +1 gives the spectral ones   [OK]")
print("ALL OK")
