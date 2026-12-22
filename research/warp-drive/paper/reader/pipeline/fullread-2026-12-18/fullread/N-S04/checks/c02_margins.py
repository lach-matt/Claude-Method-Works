"""N-S04 c02: the margins of the construction of sec:ii-c-5-2 off the characteristic set (route (a) of N-S04-M1).

The monotonicity paragraph of the proof of prop:ii-c-5-1 works on dSigma^+.  The derivative identities it uses hold on
the whole fibre; Sigma enters only through bounds on xi^ and |eta^|^2.  With P the normalised symbol (sigma^-2 G) and E
the perturbation error, those bounds survive on {|P| small}, and so does the sign for every rescaling l -> f l by a
positive function f of the base.

D. Near scri+ (eb-coordinates, eq:ii-b-7-2 / eq:ii-b-7-4):
   D1-D4  H0 xi^ = -2|eta^|^2, H0 x_I = (xi^ - 1) x_I, H0 |eta^|^2 = 2(xi^ - 1)|eta^|^2, H0 P = 0, all identically;
   D5     |P| + |E| <= 1/8 excludes xi^ in [-1/2, -1/8)            (the branch where phi' >= 0);
   D6     |P|, |E| <= 1/16 and xi^ in [1/4, 1/2] give |eta^|^2 >= 3/32, so H0 xi^ <= -3/16 (margin for the error);
   D7     |P|, |E| <= 1/16 and |xi^| <= 1/2 give |eta^|^2 <= 1/2 < 2 (psi = 1) and sigma^2/|nu|^2 >= 4/7 > 0.09 (Psi = 1);
   D8     sigma^-1 H_{f G0} xi^ = -2 f |eta^|^2 + P (-x f_x + xi^ rho f_rho): the sign survives for |P| < 1/(8K) when
          |x f_x| + |rho f_rho| <= K f;
   D9     control: at P = 89/200 the point xi^ = -3/10, |eta^|^2 = 1/10 exists, phi'(xi^) > 0 there and H0 xi^ < 0,
          so H s > 0: the neighbourhood must be thin.
E. The gluing set U (x_I^2 = u in [eps^2/4, eps^2], delta = eps^2/32): on supp chi_iota, for every fibre point (not only
   on Sigma), |xi^_eb| <= 2/15 <= 1/4, |eta^_eb|^2 <= 64/75 < 2, sigma_eb^2/|nu|_eb^2 >= 225/421 > 0.09, so chi_I = 1 and
   (U1) holds off Sigma; (U2) uses only H0 x_I = (xi^ - 1) x_I.  Control: without |eta^_3b|^2 < 6 delta the bound fails.
F. Near iota+ (3b, as (C3) of lem:iii-i-5-1): |p|, |E| < delta/16 exclude xi^ in [-delta/2, -delta/8) and give
   |eta^|^2 < 4 delta (psi = 1) on |xi^| <= delta/2; Hbar f_W >= delta/2 on [delta/4, delta/2].  Control at |p| = delta.
"""
import sympy as sp
from fractions import Fraction as Fr

fails = 0


def check(name, cond):
    global fails
    print(('PASS ' if cond else 'FAIL ') + name)
    fails += (not cond)


# ---------------- D. eb model
rp, x, sig, xi, Q = sp.symbols('rho_p x_I sigma xi Q', real=True)     # Q = |eta_eb|^2


def HG0(F):
    """H_{G0_eb} from eq:ii-b-7-2, with |eta|^2 as one variable Q (eta d_eta Q = 2Q; x H_{|eta|^2} Q = 0)."""
    return (-xi*rp*sp.diff(F, rp) + (xi - sig)*(x*sp.diff(F, x) + 2*Q*sp.diff(F, Q))
            - 2*Q*sp.diff(F, xi))


def H0(F):
    return sp.simplify(HG0(F)/sig)            # rho_inf = 1/sigma_eb


xh, qh = xi/sig, Q/sig**2
check('D1 H0 xi^ = -2|eta^|^2 identically', sp.simplify(H0(xh) + 2*qh) == 0)
check('D2 H0 x_I = (xi^ - 1) x_I identically', sp.simplify(H0(x) - (xh - 1)*x) == 0)
check('D3 H0 |eta^|^2 = 2(xi^ - 1)|eta^|^2 identically', sp.simplify(H0(qh) - 2*(xh - 1)*qh) == 0)
P = sp.Rational(1, 2)*xh*(xh - 2) + qh
check('D3b P = sigma^-2 G0_eb', sp.simplify(P - (sp.Rational(1, 2)*xi*(xi - 2*sig) + Q)/sig**2) == 0)
check('D4 H0 P = 0 identically', sp.simplify(H0(P)) == 0)

# D5: on [-1/2, -1/8], (1/2) X (2 - X) <= -17/128, so |eta^|^2 = P - E + X(2-X)/2 < 0 when |P| + |E| <= 1/8
X = sp.symbols('X', real=True)
g = sp.Rational(1, 2)*X*(2 - X)
gmax_neg = max(g.subs(X, a) for a in (-sp.Rational(1, 2), -sp.Rational(1, 8)))   # g increasing on [-1/2, -1/8]
check('D5a g increasing on [-1/2,-1/8]', sp.diff(g, X).subs(X, -sp.Rational(1, 8)) > 0
      and sp.diff(g, X).subs(X, -sp.Rational(1, 2)) > 0)
check(f'D5 max g on [-1/2,-1/8] = {gmax_neg} and 1/8 + {gmax_neg} < 0', gmax_neg == -sp.Rational(17, 128)
      and sp.Rational(1, 8) + gmax_neg < 0)
# D6
gmin_pos = min(g.subs(X, a) for a in (sp.Rational(1, 4), sp.Rational(1, 2)))     # g increasing on [1/4,1/2]
check(f'D6 min g on [1/4,1/2] = {gmin_pos}; |eta^|^2 >= {gmin_pos - sp.Rational(1, 8)} = 3/32; H0 xi^ <= -3/16',
      gmin_pos == sp.Rational(7, 32) and gmin_pos - sp.Rational(1, 8) == sp.Rational(3, 32))
# D7
gmax_half = g.subs(X, sp.Rational(1, 2))
eta_max = gmax_half + sp.Rational(1, 8)
ratio_min = 1/(1 + sp.Rational(1, 4) + eta_max)
check(f'D7 |eta^|^2 <= {eta_max} < 2 and sigma^2/|nu|^2 >= {ratio_min} > 9/100',
      eta_max == sp.Rational(1, 2) and ratio_min == sp.Rational(4, 7) and ratio_min > sp.Rational(9, 100))
# D8: rescaling by a base function f(x_I, rho_p): H_{x_I} = -x_I d_xi, H_{rho_p} = -rho_p d_sigma (eq:ii-a-2-2)
f = sp.Function('f')(x, rp)


def Hf(F):
    return -x*sp.diff(f, x)*sp.diff(F, xi) - rp*sp.diff(f, rp)*sp.diff(F, sig)


G0 = sp.Rational(1, 2)*xi*(xi - 2*sig) + Q
HfG_xh = sp.simplify((f*HG0(xh) + G0*Hf(xh))/sig)
target = -2*f*qh + P*(-x*sp.diff(f, x) + xh*rp*sp.diff(f, rp))
check('D8a sigma^-1 H_{f G0} xi^ = -2 f |eta^|^2 + P (-x f_x + xi^ rho f_rho)', sp.simplify(HfG_xh - target) == 0)
K = sp.symbols('K', positive=True)
# worst case on xi^ in [1/4,1/2]: |-x f_x + xi^ rho f_rho| <= |x f_x| + |rho f_rho| <= K f (|xi^| <= 1), so
# sigma^-1 H_{fG0} xi^ <= f(-2 (3/32) + |P| K); negative for |P| <= 1/(8K)
bound = sp.simplify(-2*sp.Rational(3, 32) + sp.Rational(1, 8)/K*K)
check(f'D8b at |P| = 1/(8K) the bound is f*({bound}) < 0', bound == -sp.Rational(1, 16))
bad = sp.simplify(-2*sp.Rational(3, 32) + sp.Rational(1, 4)/K*K)
check(f'D8c control: at |P| = 1/(4K) the bound is f*({bad}) > 0, so the margin is needed', bad > 0)
# D9 control
Pc = sp.Rational(1, 2)*sp.Rational(-3, 10)*(sp.Rational(-3, 10) - 2) + sp.Rational(1, 10)
check(f'D9 control: P = {Pc} at xi^ = -3/10, |eta^|^2 = 1/10; there phi\' >= 0 and H0 xi^ = -1/5 < 0, so H s > 0',
      Pc == sp.Rational(89, 200) and -2*sp.Rational(1, 10) < 0)

# ---------------- E. the gluing set
d, u, a, e = sp.symbols('delta u a e', positive=True)   # a = |xi^_3b|, e = |eta^_3b|^2
xi_eb = 2*a/(u - a)                                     # worst sign of xi^_3b in u + xi^_3b
eta_eb = u*e/(u - a)**2
ratio = 1/(1 + xi_eb**2 + eta_eb)
check('E1 |xi^_eb| decreases in u, increases in a', sp.simplify(sp.diff(xi_eb, u)) .subs({u: 8*d, a: d/2}) < 0
      and sp.simplify(sp.diff(xi_eb, a)).subs({u: 8*d, a: d/2}) > 0)
check('E2 d/du |eta^_eb|^2 = -e (u + a)/(u - a)^3 < 0 for u > a',
      sp.simplify(sp.diff(eta_eb, u) + e*(u + a)/(u - a)**3) == 0)
xe = sp.simplify(xi_eb.subs({u: 8*d, a: d/2}))
ee = sp.simplify(eta_eb.subs({u: 8*d, a: d/2, e: 6*d}))
rr = sp.simplify(1/(1 + xe**2 + ee))
check(f'E3 sup |xi^_eb| = {xe} <= 1/4, sup |eta^_eb|^2 = {ee} < 2, inf ratio = {rr} > 9/100',
      xe == sp.Rational(2, 15) and ee == sp.Rational(64, 75) and rr == sp.Rational(225, 421) and rr > sp.Rational(9, 100))
# monotonicity in u of the three quantities on u in [8d, 32d] checked on a rational grid, a in [0, d/2], e in [0, 6d]
ok = True
for dd in (Fr(1, 32), Fr(1, 3200)):
    for iu in range(0, 25):
        uu = 8*dd + iu*dd
        for ia in range(0, 6):
            aa = Fr(ia, 10)*dd
            for sgn in (1, -1):
                x3 = sgn*aa
                for ie in range(0, 7):
                    ee_ = Fr(ie, 1)*dd
                    xe_ = abs(2*x3/(uu + x3))
                    et_ = uu*ee_/(uu + x3)**2
                    rt_ = 1/(1 + xe_**2 + et_)
                    ok &= xe_ <= Fr(2, 15) and et_ <= Fr(64, 75) and rt_ >= Fr(225, 421)
check('E4 grid (exact rationals): every point of supp chi_iota over U meets the three bounds', ok)
et_bad = Fr(8, 1)*100/(Fr(15, 2))**2     # u = 8 delta, |eta^_3b|^2 = 100 delta, xi^_3b = -delta/2 (delta = 1)
check(f'E5 control: with |eta^_3b|^2 = 100 delta, |eta^_eb|^2 = {et_bad} > 2 (psi would vary)', et_bad > 2)

# ---------------- F. near iota+
ok = True
for dd in (Fr(1, 10), Fr(1, 100), Fr(1, 10**6)):
    # wrong branch: xi^ in [-d/2, -d/8): xi^(2 - xi^) <= 2 xi^ < -d/4 ; |eta^|^2 = p - E + xi^(2-xi^) < d/8 - d/4 < 0
    for j in range(0, 11):
        X_ = -dd/2 + j*(dd/2 - dd/8)/10
        if X_ >= -dd/8:
            continue
        ok &= X_*(2 - X_) + dd/16 + dd/16 < 0
    # psi = 1: |xi^| <= d/2: |eta^|^2 <= xi^(2 - xi^) + d/8 <= 3|xi^| + d/8 < 4 d  (for |xi^| <= 1/2)
    for j in range(0, 21):
        X_ = -dd/2 + j*dd/20
        ok &= X_*(2 - X_) + dd/8 < 4*dd
    # Hbar f_W = 2 (2 - xi^) xi^ >= d/2 on [d/4, d/2]
    for j in range(0, 11):
        X_ = dd/4 + j*(dd/4)/10
        ok &= 2*(2 - X_)*X_ >= dd/2
check('F1 near iota+: wrong branch excluded, psi = 1, Hbar f_W >= delta/2 (exact, three delta)', ok)
dd = Fr(1, 100)
X_ = -dd/4
check('F2 control: at |p| = delta the point xi^ = -delta/4 is allowed (|eta^|^2 = p + xi^(2-xi^) >= 0)',
      dd + X_*(2 - X_) >= 0)

print('ALL PASS' if fails == 0 else f'{fails} FAIL')
