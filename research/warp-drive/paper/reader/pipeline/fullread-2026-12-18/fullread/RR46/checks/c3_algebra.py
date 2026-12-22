#!/usr/bin/env python3
"""RR46 check 3: algebra of 82-vlasov.md checked by exact computation (sympy) and quadrature
(mpmath).

 (a) lem:vlasov-axis-commutator: the null-frame expansion of <H, S> (lines 2013-2017), the vector
     V = H(lbar, e) e (2021), the assembly of eq:vlasov-axis-commutator from 2<H, S>, and lbar null
     with g(l, lbar) = -1 (2005-2006).
 (b) eq:vlasov-mixed-angle as used in rem:vlasov-radial-pair (2151): g^-1(k, k') = -2 E E' sin^2(db/2)
     for future null covectors in 2+1.
 (c) rem:vlasov-axis-density (206-210): total density -> pi^(-1/2), T(e_rho,e_rho)/rho^2 -> 1/(2 sqrt pi).
 (d) the harmonic content of the stage residuals (383 against 1316-1317 and 1333): a product of two
     waves, each carrying its first harmonic and (through the gauge part) its second, already has
     |j|_1 = 4 at stage 0, so "|j|_1 <= m + 2" fails at m = 0 while 2(m + 2) holds.
 (e) lem:vlasov-trapezoid: E_n = -2 pi sum_{l != 0} hhat_{ln} on a test integrand; and
     n^2 (1 - cos(2 pi/n)) -> 2 pi^2 (377-380).
 (f) rem:vlasov-coherence-values (420-422): least |Q_j|/(nu_B1 nu_B2) over |j|_1 <= 5 for the four
     labels 2 pi A/4 in flat 2+1, for several hierarchy ratios Lambda (the remark does not state one).
Run: python3 c3_algebra.py
"""
import sys
import itertools
from fractions import Fraction
import sympy as sp
import mpmath as mp

fails = []


def ok(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)


# ---------------- (a) frame algebra ----------------
# basis order (l, lbar, e, e1, e2), g(l, lbar) = -1, others orthonormal
G = sp.Matrix([[0, -1, 0, 0, 0], [-1, 0, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 1]])
Gi = G.inv()
a, b, Th, k1, k2 = sp.symbols('a b Theta_h kappa1 kappa2')
H = sp.Matrix([[0, 0, 0, 0, 0],
               [0, a, b, 0, 0],
               [0, b, Th, 0, 0],
               [0, 0, 0, k1, 0],
               [0, 0, 0, 0, k2]])
Ssym = sp.symbols('s0:15')
S = sp.zeros(5, 5)
idx = 0
for i in range(5):
    for j in range(i, 5):
        S[i, j] = S[j, i] = Ssym[idx]
        idx += 1
HS = (Gi*H*Gi*S).trace()
L, LB, E, E1, E2 = range(5)
line2013 = a*S[L, L] - 2*b*S[L, E] + Th*S[E, E] + k1*S[E1, E1] + k2*S[E2, E2]
ok("<H,S> = H(lb,lb)S(l,l) - 2H(lb,e)S(l,e) + Th S(e,e) + sum k_i S(e_i,e_i)", sp.expand(HS - line2013) == 0)
trS = (Gi*S).trace()
ok("tr S = -2S(l,lb) + S(e,e) + sum S(e_i,e_i)",
   sp.expand(trS - (-2*S[L, LB] + S[E, E] + S[E1, E1] + S[E2, E2])) == 0)
sig1, sig2 = Th - k1, Th - k2
line2017 = Th*trS + a*S[L, L] - 2*b*S[L, E] + 2*Th*S[L, LB] - sig1*S[E1, E1] - sig2*S[E2, E2]
ok("<H,S> = Th tr S + H(lb,lb)S(l,l) - 2H(lb,e)S(l,e) + 2Th S(l,lb) - sum sigma_i S(e_i,e_i)",
   sp.expand(HS - line2017) == 0)
ok("tr H = Th + k1 + k2 (so H(e,e) = Theta_h)", sp.expand((Gi*H).trace() - (Th + k1 + k2)) == 0)
# g^-1 H(lbar, .) as a vector in the basis; V := that + H(lb,lb) l must be b e
vec = Gi*H[:, LB]          # components of the vector g^-1 H(lbar, .)
V = vec + a*sp.Matrix([1, 0, 0, 0, 0])
ok("V := g^-1 H(lb,.) + H(lb,lb) l = H(lb,e) e", list(V) == [0, 0, b, 0, 0])
# assembly: S(l, X) = X(L phi) - H(X, grad phi); the symbols below are the scalars that appear
LL, LBL, EL, Hlb, He, Hl, bphi, D1, D2 = sp.symbols('LL LBL EL Hlb He Hl boxphi D1 D2')
# S(l,l) = l(L phi) - H(l, grad phi) = LL - 0 ; S(l,lb) = LBL - Hlb ; S(l,e) = EL - He
two_HS = 2*(Th*bphi + a*(LL - 0) - 2*b*(EL - He) + 2*Th*(LBL - Hlb) - sig1*D1 - sig2*D2)
M_Lphi = 2*a*LL - 4*b*EL + 4*Th*LBL          # M(L phi), M = 2 H(lb,lb) l - 4 V + 4 Th lbar
N_phi = 4*b*He - 4*Th*Hlb - 2*(sig1*D1 + sig2*D2)  # N phi without the Y term; H(V, grad phi) = b He
ok("2<H, Hess phi> = 2 Th box phi + M(L phi) + N phi - Y(phi)", sp.expand(two_HS - (2*Th*bphi + M_Lphi + N_phi)) == 0)
# lbar: l = E(n + m), n unit timelike, m unit spacelike orthogonal
Ee = sp.symbols('E', positive=True)
g3 = sp.diag(-1, 1, 1)
n_ = sp.Matrix([1, 0, 0])
l_ = Ee*sp.Matrix([1, 1, 0])
lb = n_/Ee - l_/(2*Ee**2)


def gg(u, v):
    return (u.T*g3*v)[0]


ok("E = -g(l, n)", sp.simplify(-gg(l_, n_) - Ee) == 0)
ok("lbar null and g(l, lbar) = -1", sp.simplify(gg(lb, lb)) == 0 and sp.simplify(gg(l_, lb) + 1) == 0)

# ---------------- (b) mixed angle ----------------
E1s, E2s, b1, b2 = sp.symbols('E1 E2 beta1 beta2', real=True)
k_a = E1s*sp.Matrix([-1, sp.cos(b1), sp.sin(b1)])
k_b = E2s*sp.Matrix([-1, sp.cos(b2), sp.sin(b2)])
gi3 = sp.diag(-1, 1, 1)
prod = (k_a.T*gi3*k_b)[0]
ok("g^-1(k,k') = -2 E E' sin^2((b-b')/2)",
   sp.simplify(sp.expand_trig(prod + 2*E1s*E2s*sp.sin((b1 - b2)/2)**2)) == 0)

# ---------------- (c) Gaussian density at an axis ----------------
mp.mp.dps = 30


def dens(rho):
    fbeta = lambda be: (mp.e**(-be**2/rho**2) + mp.e**(-(abs(be) - mp.pi)**2/rho**2))/rho
    tot = mp.quad(fbeta, [-mp.pi, -mp.pi + 20*rho, -20*rho, 0, 20*rho, mp.pi - 20*rho, mp.pi])/(2*mp.pi)
    T = mp.quad(lambda be: fbeta(be)*mp.sin(be)**2,
                [-mp.pi, -mp.pi + 20*rho, -20*rho, 0, 20*rho, mp.pi - 20*rho, mp.pi])/(2*mp.pi)
    return tot, T/rho**2


for rho in ('0.01', '0.001'):
    tot, TT = dens(mp.mpf(rho))
    print("   rho2 =", rho, " total density =", mp.nstr(tot, 12), " T/rho2^2 =", mp.nstr(TT, 12))
tot, TT = dens(mp.mpf('0.001'))
ok("total density -> pi^(-1/2)", abs(tot - 1/mp.sqrt(mp.pi)) < 1e-5)
ok("T(e_rho,e_rho)/rho2^2 -> 1/(2 sqrt pi)", abs(TT - 1/(2*mp.sqrt(mp.pi))) < 1e-5)
ok("int t^2 e^(-t^2/r^2) dt = (sqrt pi/2) r^3",
   abs(mp.quad(lambda t: t**2*mp.e**(-t**2/mp.mpf('0.3')**2), [-mp.inf, mp.inf]) -
       mp.sqrt(mp.pi)/2*mp.mpf('0.3')**3) < 1e-20)

# ---------------- (d) harmonic content ----------------
zA, zB = sp.symbols('zA zB')            # zA = e^{i theta_A}
cA, cB, gA, gB = sp.symbols('cA cB gA gB')
waveA = cA*(zA + 1/zA)/2 + gA*(zA**2 - zA**-2)/(2*sp.I)   # cos theta_A and sin 2 theta_A
waveB = cB*(zB + 1/zB)/2 + gB*(zB**2 - zB**-2)/(2*sp.I)
dA = sp.I*zA*sp.diff(waveA, zA)                           # d/d theta_A = i zA d/dzA
dB = sp.I*zB*sp.diff(waveB, zB)
quad = sp.expand(dA*dB)
harm = set()
for term in sp.Add.make_args(quad):
    pw = term.as_powers_dict()
    harm.add((int(pw.get(zA, 0)), int(pw.get(zB, 0))))
maxj1 = max(abs(p) + abs(q) for p, q in harm)
print("   harmonics (jA, jB) of d_theta W_A * d_theta W_B:", sorted(harm))
ok("stage-0 mixed term reaches |j|_1 = 4 = 2(0 + 2) > 0 + 2", maxj1 == 4)

# ---------------- (e) trapezoid and the n^2 limit ----------------
al = sp.symbols('alpha', real=True)
hfun = sp.exp(sp.cos(al)) + sp.sin(3*al)**2
for n in (3, 5, 8):
    integral = sp.N(sp.Integral(hfun, (al, 0, 2*sp.pi)), 40)
    trap = sp.N(2*sp.pi/n*sum(hfun.subs(al, 2*sp.pi*A_/n) for A_ in range(1, n + 1)), 40)
    En = integral - trap
    # Fourier: hhat_m = (2 pi)^-1 int h e^{-i m alpha}; exp(cos) has hhat_m = I_m(1), sin^2(3a) has -1/4 at m = +-6
    def hhat(mm):
        v = mp.besseli(abs(mm), 1) if abs(mm) < 60 else mp.mpf(0)  # I_m(1) < 1e-80 beyond
        if abs(mm) == 6:
            v += mp.mpf(-1)/4
        if mm == 0:
            v += mp.mpf(1)/2
        return v
    pred = -2*mp.pi*sum(hhat(l*n) + hhat(-l*n) for l in range(1, 20))
    ok("E_n = -2 pi sum_{l != 0} hhat_{ln} at n = %d" % n, abs(mp.mpf(str(En)) - pred) < 1e-25)
nn = sp.symbols('n', positive=True)
ok("n^2 (1 - cos(2 pi/n)) -> 2 pi^2", sp.limit(nn**2*(1 - sp.cos(2*sp.pi/nn)), nn, sp.oo) == 2*sp.pi**2)
mq, wr = sp.symbols('m w_r')
roots = sp.solve(sp.Eq((1 + mq)*wr**2 + 2*mq*wr + mq - 1, 0), wr)
ok("(1+m) w^2 + 2 m w + m - 1 has roots -1 and (1-m)/(1+m)",
   set(sp.simplify(x) for x in roots) == {sp.Integer(-1), sp.simplify((1 - mq)/(1 + mq))})

# ---------------- (f) coherence observation ----------------
def least_ratio(Lam, nmax=5):
    angles = [sp.pi/2, sp.pi, 3*sp.pi/2, 2*sp.pi]
    # unit-energy future null covectors k = (-1, cos, sin) in flat 2+1; g^-1(k_A, k_B) = -1 + cos(da)
    gab = [[int(sp.cos(angles[i] - angles[j])) - 1 for j in range(4)] for i in range(4)]
    nu = [Fraction(Lam)**i for i in range(4)]
    best = None
    rng = range(-nmax, nmax + 1)
    for j in itertools.product(rng, repeat=4):
        if sum(abs(x) for x in j) > nmax:
            continue
        supp = [i for i in range(4) if j[i] != 0]
        if len(supp) < 2:
            continue
        Q = sum(j[A_]*j[B_]*nu[A_]*nu[B_]*gab[A_][B_] for A_ in range(4) for B_ in range(4))
        B1, B2 = supp[-2], supp[-1]       # the two largest indices of the support
        ratio = abs(Fraction(Q))/(nu[B1]*nu[B2])
        if best is None or ratio < best:
            best = ratio
    return best


# the hierarchy of lem:vlasov-hierarchy: Lambda > (m + m^2/2) Ebar^2 / c with m = 5, unit energies
# (Ebar^2 = |(-1, cos, sin)|^2 = 2) and c = min |g^-1(k_A, k_B)| = 1 (adjacent labels), i.e. Lambda > 35
thr = Fraction(5 + Fraction(25, 2))*2/1
print("   hierarchy threshold (m + m^2/2) Ebar^2/c =", thr)
for Lam in (35, 36, 37, 100):
    lr = least_ratio(Lam)
    print("   Lambda = %d: least |Q_j|/(nu_B1 nu_B2) = %s = %.6f" % (Lam, lr, float(lr)))
ok("with Lambda = 36, the least integer above the threshold 35, the least ratio is exactly 359/216",
   thr == 35 and least_ratio(36) == Fraction(359, 216))

print("\nfailures:", fails if fails else "none")
sys.exit(1 if fails else 0)
