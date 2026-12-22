# Second reader, unit RR36, finding RR36-m1 (Ch 45, thm:rwg-1, Step 5).
# Run: python3 rr36_m1.py      (sympy exact for parts A; mpmath at 30 digits for B; floats for C, orientation only)
#
# A (exact).  A1  the measure identity  |c| dU dV = (1/4) V du dv  used in Step 5, with c of Step 1;
#             A2  V_S >= 0 on r >= r_h for every k^2 >= 8 (so |c| = -c and the printed (1/4)∫∫V du dv is ∫∫|c|);
#             A3  W_S = V_S/f is O(r^-2) and finite at r_h, so ∫_(r_h)^∞ W_S dr < ∞.
# B (30 digits). I := ∫∫_strip |c| dU dV = (1/2)(u_1 - u_0)∫ W_S dr for l = 2, r_h = 1, u_1 - u_0 = 2.
# C (floats, orientation only). The Goursat problem of Step 2 solved on the strip u_0 <= u <= u_1 in (u, v), for Phi and
#   for T Phi with the data Step 5 names; sup|Phi|, sup|T Phi| stay bounded as v grows and lie under C e^I, while the
#   bound of Step 2, sup|g| sum (M|U - U_1|V)^n/(n!)^2 = sup|g| I_0(2 (M|U - U_1|V)^(1/2)), grows without bound.
#   T Phi from the solve with T-data is compared with T Phi = (d_u + d_v)Phi by differences: a check that can fail.
import math
import sympy as sp
import mpmath as mp

r, rh, u, v = sp.symbols('r r_h u v', positive=True)
s, K = sp.symbols('s K', nonnegative=True)
m0 = rh**2
f = 1 - m0/r**2
H = K - 3 + 6*s
r2WS_s = K + sp.Rational(3, 4) - sp.Rational(39, 4)*s - (72*s - 120*s**2)/H + 288*s**2*(1 - s)/H**2   # eq:rw-potentials
WS = (r2WS_s/r**2).subs(s, m0/r**2)
V = f*WS
# Step 1
rstar = r + rh/2*sp.log((r - rh)/(r + rh))
F = sp.exp(2*r/rh)*(r - rh)/(r + rh)
print('A0 dr_*/dr = 1/f:', sp.simplify(sp.diff(rstar, r) - 1/f) == 0)
print('A0 exp(2 r_*/r_h) = F(r):', sp.simplify(sp.expand_log(sp.log(F) - 2*rstar/rh, force=True)) == 0)
print('A0 F\'(r) as printed:', sp.simplify(sp.diff(F, r) - 2*r**2*sp.exp(2*r/rh)/(rh*(r + rh)**2)) == 0)
c = -(rh**2/4)*WS*(r + rh)**2*sp.exp(-2*r/rh)/r**2
c_alt = -(rh**2/4)*(V/f)*(f/F)
print('A0 the two forms of c agree:', sp.simplify(c - c_alt) == 0)
# A1: U = -exp(-u/r_h), V_ = exp(v/r_h); dU dV = (-U V_/r_h^2) du dv = (F/r_h^2) du dv
U = -sp.exp(-u/rh); Vk = sp.exp(v/rh)
jac = sp.diff(U, u)*sp.diff(Vk, v)
print('A1 dU dV = (-U V/r_h^2) du dv:', sp.simplify(jac - (-U*Vk)/rh**2) == 0)
print('A1 c dU dV = -(1/4) V du dv:', sp.simplify(c*F/rh**2 + V/4) == 0)
print('A1 at fixed u, dv = (2/f) dr:', sp.simplify(sp.diff(2*rstar, r) - 2/f) == 0)
# so ∫∫|c| dU dV = (1/4)∫∫|V| du dv = (1/2)(u_1 - u_0)∫ |V|/f dr = (1/2)(u_1 - u_0)∫ |W_S| dr
# A2: 4 H^2 r^2 W_S is a cubic in s; its Bernstein coefficients on [0, 1], with K = 8 + k, have positive coefficients in k
kk = sp.Symbol('k', nonnegative=True)
P = sp.expand(sp.together(4*H**2*r2WS_s).subs(K, 8 + kk))
P = sp.Poly(sp.expand(sp.cancel(P)), s)
deg = P.degree()
a = [P.coeff_monomial(s**i) for i in range(deg + 1)]
bern = [sp.expand(sum(sp.binomial(j, i)/sp.binomial(deg, i)*a[i] for i in range(j + 1))) for j in range(deg + 1)]
okB = True
for j, bj in enumerate(bern):
    cs = sp.Poly(bj, kk).all_coeffs()
    okB = okB and all(x >= 0 for x in cs) and bj.subs(kk, 0) > 0
    print('A2 Bernstein coefficient', j, '=', sp.factor(bj))
print('A2 4H^2 r^2 W_S > 0 for s in [0,1], k^2 >= 8 (all Bernstein coefficients positive):', okB)
print('A2 H > 0 there:', sp.expand(H.subs(K, 8 + kk)), '(>= 5)')
# A3
print('A3 r^2 W_S at s = 0 (r -> oo):', sp.simplify(r2WS_s.subs(s, 0)), '; W_S = O(r^-2), continuous on [r_h, oo)')
print('A3 r^2 W_S at the horizon (s = 1):', sp.simplify(r2WS_s.subs(s, 1)), '; at k^2 = 8:', r2WS_s.subs({s: 1, K: 8}))

# B: the integral for l = 2, r_h = 1
mp.mp.dps = 30
def WS_num(x, K_=8, rh_=1):
    s_ = mp.mpf(rh_)**2/x**2
    H_ = K_ - 3 + 6*s_
    return (K_ + mp.mpf(3)/4 - mp.mpf(39)/4*s_ - (72*s_ - 120*s_**2)/H_ + 288*s_**2*(1 - s_)/H_**2)/x**2
JW = mp.quad(WS_num, [1, 2, 10, mp.inf])
du = 2
I = mp.mpf(du)/2*JW
print('B  ∫_(r_h)^∞ W_S dr (l = 2, r_h = 1) =', mp.nstr(JW, 20), ';  I = (1/2)(u_1 - u_0)∫W_S dr =', mp.nstr(I, 20))

# C: orientation (floats). r_h = 1, l = 2, u_0 = 0, u_1 = 2, alpha = 1, beta = 0.
def rstar_f(x):
    return x + 0.5*math.log((x - 1)/(x + 1))
def rstar_y(y):                     # r_* at r = 1 + e^y, without cancellation near the horizon
    return 1 + math.exp(y) + 0.5*(y - math.log(2 + math.exp(y)))
def r_of(rs):
    lo, hi = -745.0, 12.0           # y = log(r - r_h)
    for _ in range(200):
        mid = 0.5*(lo + hi)
        if rstar_y(mid) < rs:
            lo = mid
        else:
            hi = mid
    return 1 + math.exp(0.5*(lo + hi))
def V_f(x):
    s_ = 1/x**2
    H_ = 5 + 6*s_
    return (1 - s_)*(8 + 0.75 - 9.75*s_ - (72*s_ - 120*s_**2)/H_ + 288*s_**2*(1 - s_)/H_**2)/x**2
u0, u1, h = 0.0, 2.0, 0.02
alpha, beta = 1.0, 0.0
U1 = -math.exp(-u1)
def g(Uv):
    return alpha*(Uv - U1) + beta/2*(Uv - U1)**2
def gp(Uv):
    return alpha + beta*(Uv - U1)
vmin = -40.0
def solve(vmax, data_v, data_u):
    """Phi on u_i = u1 - i h (i = 0..Ni), v_j = vmin + j h; 4 d_u d_v Phi = -V Phi; data at v = vmin and at u = u1."""
    Ni = int(round((u1 - u0)/h)); Nj = int(round((vmax - vmin)/h))
    Vt = {}
    def Vk(k2):                      # V at v - u = vmin - u1 + (k2/2) h, cached
        if k2 not in Vt:
            Vt[k2] = V_f(r_of((vmin - u1 + 0.5*k2*h)/2))
        return Vt[k2]
    prev = [data_u(vmin + j*h) for j in range(Nj + 1)]        # i = 0: u = u1
    supv = max(abs(x) for x in prev)
    rows = {0: prev}
    for i in range(Ni):
        cur = [data_v(u1 - (i + 1)*h)] + [0.0]*Nj
        for j in range(Nj):
            Vm = Vk(2*(i + j) + 2)   # midpoint of the cell: (i + j + 1) h
            cur[j + 1] = (cur[j] + prev[j + 1] - prev[j] + h*h/4*Vm*0.5*(cur[j] + prev[j + 1]))/(1 - 0)
        supv = max(supv, max(abs(x) for x in cur))
        prev = cur
        rows[i + 1] = cur
    return supv, rows, Ni, Nj
A_ = -U1*alpha                          # T Phi on C_(tau_1) (r_h = 1)
for vmax in (20.0, 60.0, 120.0):
    sP, rowsP, Ni, Nj = solve(vmax, lambda uu: g(-math.exp(-uu)), lambda vv: 0.0)
    sT, rowsT, _, _ = solve(vmax, lambda uu: -(-math.exp(-uu))*gp(-math.exp(-uu)), lambda vv: A_)
    # T = d_u + d_v; with i counting down in u: d_u Phi ~ -(Phi[i+1] - Phi[i-1])/(2h)
    err = 0.0
    for i in range(1, Ni):
        for j in range(1, Nj, 37):
            TPhi = -(rowsP[i + 1][j] - rowsP[i - 1][j])/(2*h) + (rowsP[i][j + 1] - rowsP[i][j - 1])/(2*h)
            err = max(err, abs(TPhi - rowsT[i][j]))
    Vmax = math.exp(vmax)
    U0 = -math.exp(-u0)
    # sup over the strip of |c| = (1/4) W_S (r + 1)^2 e^(-2r)/r^2 (r_h = 1)
    M = max(0.25*(V_f(x)/(1 - 1/x**2))*(x + 1)**2*math.exp(-2*x)/x**2 for x in [1.0001 + 0.01*k for k in range(1000)])
    z = 2*math.sqrt(M*abs(U0 - U1)*Vmax)
    step2 = mp.nstr(mp.log10(abs(g(U0))*mp.besseli(0, z)), 6)
    Cdata = 3*max(abs(g(U0)), 0.0)
    CdataT = 3*max(abs(A_), max(abs(-(-math.exp(-uu))*gp(-math.exp(-uu))) for uu in (u0, u1)))
    print('C  v_max = %5.0f: sup|Phi| = %.6f (C e^I = %.4f), sup|T Phi| = %.6f (C e^I = %.4f), '
          'max|T Phi(solve) - (d_u+d_v)Phi| = %.2e, log10 of the Step 2 bound at V_max: %s'
          % (vmax, sP, Cdata*math.exp(float(I)), sT, CdataT*math.exp(float(I)), err, step2))
# negative control: the same comparison with the horizon datum of T Phi taken as +U g'(U) (T with the wrong sign)
# must fail (a constant change of the cone datum would not: the data enter as Phi(U_1, V) - Phi(U_1, 0))
sP, rowsP, Ni, Nj = solve(20.0, lambda uu: g(-math.exp(-uu)), lambda vv: 0.0)
sW, rowsW, _, _ = solve(20.0, lambda uu: (-math.exp(-uu))*gp(-math.exp(-uu)), lambda vv: A_)
errW = max(abs(-(rowsP[i + 1][j] - rowsP[i - 1][j])/(2*h) + (rowsP[i][j + 1] - rowsP[i][j - 1])/(2*h) - rowsW[i][j])
           for i in range(1, Ni) for j in range(1, Nj, 37))
print('C  negative control (horizon datum +U g\'(U)): max discrepancy = %.3f (must be large)' % errW)
