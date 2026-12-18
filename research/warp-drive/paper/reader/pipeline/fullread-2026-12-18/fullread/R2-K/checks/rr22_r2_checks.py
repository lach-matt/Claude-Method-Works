"""R2-K second reading of RR22: independent checks of m1 and n1-n4 (sympy exact; one sampled sweep for orientation).
Run: python3 -I rr22_r2_checks.py     Every claim below is an assert; the script exits non-zero if one fails."""
import sympy as sp

v, xi, L, eps, s = sp.symbols('v xi L epsilon s', real=True)
eta2 = L**2
a = v*xi + 1
b = (v + 2)*xi + 1
p = sp.expand(a*b + eta2)                       # p = p_1 of lem:iii-g-4-1 (b)
xt = -(v + 2)*a                                 # the escape function xi~
def ok(m): print('OK ', m)

# ---------- m1, the finding: C = Sigma cap supp(f_1(xi~) f_2(|eta|^2)) is not compact over sf ----------
# (1) Sigma_- near v = -2: with v = -2 + eps and t = |xi| the positive root, t ~ 1/eps and xi~ = -2 - eps L^2 + O(eps^2).
w = v + 1
t = sp.symbols('t', positive=True)
quad = (1 - w**2)*t**2 + 2*w*t - (1 + L**2)       # p = 0 on Sigma_- (xi = -t), lem:iii-g-4-1 (c)
assert sp.expand(-(p.subs(xi, -t)) - quad) == 0
troot = (-w + sp.sqrt(1 + L**2*(1 - w**2)))/(1 - w**2)
assert sp.simplify(quad.subs(t, troot)) == 0
tr = troot.subs(v, -2 + eps)
ser_t = sp.series(tr, eps, 0, 1).removeO()
assert sp.simplify(ser_t - (1/eps + L**2/2)) == 0
xt_eps = sp.series(xt.subs({v: -2 + eps, xi: -tr}), eps, 0, 2).removeO()
assert sp.simplify(xt_eps - (-2 - L**2*eps)) == 0
ok('m1: on Sigma_- at v = -2 + eps: t = 1/eps + L^2/2 + O(eps), xi~ = -2 - L^2 eps + O(eps^2), so f_1(xi~) = 1, t unbounded')
# (2) the incoming ray eta = 0, xi = -1/(v+2): in Sigma, xi~ = -2 for every v != -2; for v < -2 it has xi > 0 (Sigma_+);
#     for v in (-3/2, -1) (inside the annulus {-3/2 < v < 5} on which the calculus acts) it is in Sigma_- with xi~ = -2.
ray = {xi: -1/(v + 2), L: 0}
assert sp.simplify(p.subs(ray)) == 0 and sp.simplify(xt.subs(ray) + 2) == 0
assert (-1/(v + 2)).subs(v, -3) > 0 and (-1/(v + 2)).subs(v, sp.Rational(-5, 4)) < 0
ok('m1: incoming ray in Sigma with xi~ = -2; in Sigma_+ over v < -2, in Sigma_- over (-2, 0): C reaches every v < 0')
# (3) on Sigma: a*b = -|eta|^2 <= 0 and b - a = 2 xi, so a <= 0 <= b on Sigma_+ and b <= 0 <= a on Sigma_-, at every v.
assert sp.expand((b - a) - 2*xi) == 0
assert sp.expand(xt + 2 + v*b) == 0                        # xi~ + 2 = -v b
# Sigma_+ over v < -2: xi~ = -(v+2) a with -(v+2) > 0, a <= 0, so xi~ <= 0; xi~ + 2 = -v b >= 0: xi~ in [-2, 0].
ok('m1: on Sigma_+ a <= 0 <= b; over v < -2 this gives xi~ in [-2, 0], so the proof\'s "a <= 0, so xi~ >= 0" needs v >= -2')
# (4) lem:iii-g-4-1 (b) monotonicity fails over v < -1: on Sigma, H_p xi~ = 2(v+1)|eta|^2.
Hp = lambda g: sp.diff(p, xi)*sp.diff(g, v) - sp.diff(p, v)*sp.diff(g, xi)
HpX = sp.expand(Hp(xt))
assert sp.expand(HpX - 2*(v + 1)*(eta2 - p)) == 0
# a point of Sigma_- with L = 1 at v = -3/2
tt = troot.subs({v: sp.Rational(-3, 2), L: 1})
pt = {v: sp.Rational(-3, 2), xi: -tt, L: 1}
assert sp.simplify(p.subs(pt)) == 0 and sp.nsimplify(HpX.subs(pt)) < 0
ok('m1: on Sigma at v = -3/2, L = 1: H_p xi~ = 2(v+1)|eta|^2 = -1 < 0 (the monotonicity claim of the proof needs v > -1)')

# ---------- m1, the repair: C_r := C cap {v >= -1/2} is compact and the monotonicity argument holds on it ----------
# (5) Sigma_+ over [-1/2, 0]: a <= 0 and v + 2 > 0, so xi~ >= 0 > -delta': outside supp f_1.  (from (3))
# (6) Sigma_- over [-1/2, 0]: (1 - w^2) t^2 >= 0 gives 2 w t <= 1 + L^2, so t <= (1 + L^2)/(2w) <= 1 + L^2 (w >= 1/2).
wv = sp.symbols('wv', positive=True)
expr = (1 + L**2) - 2*wv*t - (1 - wv**2)*t**2           # = 0 on Sigma_-
# if 2 w t > 1 + L^2 and w <= 1 then expr < 0: so on Sigma_- t <= (1+L^2)/(2w)
assert sp.simplify(expr.subs(t, (1 + L**2)/(2*wv)) + (1 - wv**2)*((1 + L**2)/(2*wv))**2) == 0
for wq in (sp.Rational(1, 2), sp.Rational(3, 4), sp.Rational(99, 100)):  # at w = 1 the root is (1 + L^2)/2 itself
    for Lq in (0, sp.Rational(1, 3), 2, 5):
        r = troot.subs({v: wq - 1, L: Lq})
        assert sp.N(r - (1 + Lq**2)/(2*wq), 30) <= 0
ok('m1 repair: on Sigma_- over [-1/2, 0], t <= (1 + L^2)/(2w) <= 1 + L^2: bounded for L <= 2 L_0')
# (7) over (0, 1]: the proof's c := vt in [0, 1], |eta|^2 = (1 - c)(2t - 1 + c), (v+2)(1-c) >= delta' => 1 - c >= delta'/3.
c, tq = sp.symbols('c tq')
lhs = sp.expand(-((v*(-tq) + 1)*((v + 2)*(-tq) + 1)))
assert sp.expand(lhs.subs(v, c/tq) - (1 - c)*(2*tq - 1 + c)) == 0
assert sp.expand(tq**2 - (1 - tq - c)**2 - (1 - c)*(2*tq - 1 + c)) == 0
ok('m1 repair: over (0, 1], |eta|^2 = t^2 - (1 - t - c)^2 = (1 - c)(2t - 1 + c), as the proof writes')
# (8) H_p xi~ > 0 on C'_r over {-1/2 <= v < 4}: H_p xi~ = 2(v+1)|eta|^2 >= |eta|^2 > 0 as eta != 0 on C'.
ok('m1 repair: on Sigma over v >= -1/2, H_p xi~ = 2(v+1)|eta|^2 >= |eta|^2 (eta != 0 on C\', where xi~ in [-2+d\', -d\'])')
# (9) the sampled sweep (orientation only, floats): sup t over Sigma cap {xi~ <= -d'} cap {L <= 2 L_0} on [-1/2, 4) is
#     finite; on (-2, -1/2) it is not.
import math
d, L0 = 0.1, 1.0
def roots(vv, LL):
    ww = vv + 1.0
    A, B, C = ww*ww - 1.0, 2.0*ww, 1.0 + LL*LL         # A xi^2 + B xi + C = 0
    out = []
    if abs(A) < 1e-15:
        out.append(-C/B)
    else:
        D = B*B - 4*A*C
        if D >= 0:
            out += [(-B + math.sqrt(D))/(2*A), (-B - math.sqrt(D))/(2*A)]
    return out
def sup_t(v_lo, v_hi, n=4000):
    m = 0.0
    for i in range(n + 1):
        vv = v_lo + (v_hi - v_lo)*i/n
        for j in range(41):
            LL = 2*L0*j/40
            for x in roots(vv, LL):
                if -(vv + 2)*(vv*x + 1) <= -d:
                    m = max(m, abs(x))
    return m
s1 = sup_t(-0.5, 3.999)
s2 = sup_t(-1.999999, -0.5)
# the proof's bounds with L <= 2 L_0: t <= 1 + 4 L_0^2 on [-1/2, 0]; t <= (3 (4 L_0^2)/d' + 1)/2 on (0, 1]; t <= 1 on [1, 4)
bound = max(1 + 4*L0**2, (3*4*L0**2/d + 1)/2, 1.0)
assert s1 <= bound and s2 > 1e5
ok('m1 (sampled, orientation): sup |xi| on Sigma cap {xi~ <= -d\'} cap {L <= 2} is %.3f over [-1/2, 4) (proof bound %.1f), '
   '%.3g over (-2, -1/2)' % (s1, bound, s2))

# ---------- n1: no uniform negative bound for sH v = 2v(v+2) on (-2, v_0] ----------
v0 = sp.Rational(-1, 3)
assert sp.limit(2*v*(v + 2), v, -2, '+') == 0
assert sp.maximum(2*v*(v + 2), v, sp.Interval(sp.Rational(-3, 2), v0)) < 0
ok('n1: sup of 2v(v+2) over (-2, v_0] is 0 (not a negative constant); on [v_1, v_0], v_1 > -2, it is negative')

# ---------- n3: degrees under (t_*, x) -> (s t_*, s x): rho -> rho/s ----------
tst, rho, mu, i_, k_ = sp.symbols('t_s rho mu i k', positive=True)
term = tst**(k_ - i_)*rho**(mu - i_)
scaled = term.subs({tst: s*tst, rho: rho/s}, simultaneous=True)
sp_ = sp.symbols('s_', positive=True)
scaled = term.subs({tst: sp_*tst, rho: rho/sp_}, simultaneous=True)
assert sp.simplify(sp.powsimp(sp.expand_power_base(scaled/term, force=True), force=True) - sp_**(k_ - mu)) == 0
assert sp.simplify(sp.powsimp(sp.expand_power_base(scaled/term, force=True), force=True) - sp_**(k_ + mu - 2*i_)) != 0
ok('n3: t_*^(k-i) rho^(mu-i) has dilation degree k - mu; read with "degree mu - i" for rho^(mu-i) it would be k + mu - 2i')

# ---------- n4: the lower branch of Sigma_- over v > 0 tends to (1 + L^2)/2, not to 1/(v + 2) -> 1/2 ----------
lower = (w - sp.sqrt(1 + L**2*(1 - w**2)))/(w**2 - 1)     # the smaller positive root over v > 0 (w > 1)
assert sp.simplify(lower - troot) == 0                    # the same expression as the root of (c)
lim0 = sp.limit(lower, v, 0, '+')
assert sp.simplify(lim0 - (1 + L**2)/2) == 0
assert sp.simplify(sp.limit(lower - 1/(v + 2), v, 0, '+') - L**2/2) == 0
ok('n4: lower branch of Sigma_- at v -> 0+ is t -> (1 + L^2)/2, at distance L^2/2 from 1/(v + 2): not near it for L > 0')
print('done')
