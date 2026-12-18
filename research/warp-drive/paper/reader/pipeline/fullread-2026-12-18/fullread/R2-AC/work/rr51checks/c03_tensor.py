# RR51 check 3: lem:loc-harmonics (c), lem:loc-tt-second, lem:loc-tensor-variations, thm:loc-tensor (i), (iii), (iv)
# and lem:loc-tensor-sign (a), done directly for the eigentensor T_0 (k_T^2 = 6) on G dR^2 + R^2 dOmega_3^2.
# sympy, exact.
import sympy as sp
R, th, eps = sp.symbols('R theta epsilon')
x = [R, th, sp.Symbol('p1'), sp.Symbol('p2')]
n = 4
c, s = sp.cos(th), sp.sin(th)
sc = s*c
B0 = (3*sp.cos(2*th) - 1)/2; C0 = -(3*sp.cos(2*th) + 1)/2

def christ(g):
    gi = g.inv()
    return gi, [[[sp.simplify(sum(gi[a, d]*(sp.diff(g[d, b], x[cc]) + sp.diff(g[d, cc], x[b]) - sp.diff(g[b, cc], x[d]))
                                  for d in range(n))/2) for cc in range(n)] for b in range(n)] for a in range(n)]
def ricci(g, gi, Gm):
    Ric = sp.zeros(n, n)
    for b in range(n):
        for d in range(n):
            Ric[b, d] = sum(sp.diff(Gm[a][b][d], x[a]) - sp.diff(Gm[a][b][a], x[d])
                            + sum(Gm[a][a][e]*Gm[e][b][d] - Gm[a][d][e]*Gm[e][b][a] for e in range(n)) for a in range(n))
    return Ric
def scal(g):
    gi, Gm = christ(g)
    Ric = ricci(g, gi, Gm)
    return sum(gi[a, b]*Ric[a, b] for a in range(n) for b in range(n))

# --- (c) T_0 on the unit S^3 (coordinates th, p1, p2), embedded with a dummy R-direction dR^2 that is flat
# Work in 3d directly:
x3 = [th, x[2], x[3]]
g3 = sp.diag(1, c**2, s**2)
g3i = g3.inv()
G3 = [[[sp.simplify(sum(g3i[a, d]*(sp.diff(g3[d, b], x3[cc]) + sp.diff(g3[d, cc], x3[b]) - sp.diff(g3[b, cc], x3[d]))
                         for d in range(3))/2) for cc in range(3)] for b in range(3)] for a in range(3)]
T0 = sp.diag(1, C0*c**2, B0*s**2)
def cov(Tt):  # nabla_c T_ab
    return [[[sp.diff(Tt[a, b], x3[cc]) - sum(G3[d][cc][a]*Tt[d, b] + G3[d][cc][b]*Tt[a, d] for d in range(3))
              for cc in range(3)] for b in range(3)] for a in range(3)]
DT = cov(T0)
trT = sp.simplify(sum(g3i[a, b]*T0[a, b] for a in range(3) for b in range(3)))
divT = [sp.simplify(sum(g3i[a, cc]*DT[a][b][cc] for a in range(3) for cc in range(3))) for b in range(3)]
# second derivative nabla_e nabla_c T_ab
def cov2(DT):
    out = {}
    for a in range(3):
        for b in range(3):
            for cc in range(3):
                for e in range(3):
                    v = sp.diff(DT[a][b][cc], x3[e]) - sum(G3[d][e][a]*DT[d][b][cc] + G3[d][e][b]*DT[a][d][cc]
                                                           + G3[d][e][cc]*DT[a][b][d] for d in range(3))
                    out[(a, b, cc, e)] = v
    return out
DDT = cov2(DT)
lap = sp.Matrix(3, 3, lambda a, b: sp.simplify(sum(g3i[cc, e]*DDT[(a, b, cc, e)] for cc in range(3) for e in range(3))))
print('T0 trace:', trT, ' div:', divT, ' lap+6T0:', sp.simplify(lap + 6*T0))
nT0 = sp.simplify(sum(g3i[a, cc]*g3i[b, d]*T0[a, b]*T0[cc, d] for a in range(3) for b in range(3) for cc in range(3) for d in range(3)))
I_T0 = sp.integrate(sp.expand(sp.simplify(nT0*sc)), (th, 0, sp.pi/2))
print('|T0|^2 pointwise =', sp.simplify(nT0), '  |T0|^2 :=', I_T0)
# --- lem:loc-tt-second for T_0: int D2Scal[T0,T0] = (1 - 6/2) int |T0|^2 = -2 int|T0|^2
gS = sp.diag(1, c**2, s**2) + eps*T0
gSi = gS.inv()
GS = [[[sum(gSi[a, d]*(sp.diff(gS[d, b], x3[cc]) + sp.diff(gS[d, cc], x3[b]) - sp.diff(gS[b, cc], x3[d]))
            for d in range(3))/2 for cc in range(3)] for b in range(3)] for a in range(3)]
RicS = sp.zeros(3, 3)
for b in range(3):
    for d in range(3):
        RicS[b, d] = sum(sp.diff(GS[a][b][d], x3[a]) - sp.diff(GS[a][b][a], x3[d])
                         + sum(GS[a][a][e]*GS[e][b][d] - GS[a][d][e]*GS[e][b][a] for e in range(3)) for a in range(3))
ScS = sum(gSi[a, b]*RicS[a, b] for a in range(3) for b in range(3))
d2 = sp.simplify(sp.diff(ScS, eps, 2).subs(eps, 0))
print('Scal(unit)=', sp.simplify(ScS.subs(eps, 0)), ' D1Scal=', sp.simplify(sp.diff(ScS, eps).subs(eps, 0)))
I_d2 = sp.integrate(sp.expand(sp.simplify(d2*sc)), (th, 0, sp.pi/2))
print('int D2Scal =', sp.simplify(I_d2), '  (1-k^2/2)|T0|^2 =', sp.simplify(-2*I_T0))

# --- lem:loc-tensor-variations and thm:loc-tensor (i) on G dR^2 + R^2(gamma_hat + 2 eps H T0),
# in the angular coordinate xx = sin^2(theta): dtheta^2 = dxx^2/(4xx(1-xx)), sc dtheta = dxx/2,
# B0 = 1 - 3xx, C0 = 3xx - 2.
xx = sp.Symbol('xx', positive=True)
x = [R, xx, sp.Symbol('p1'), sp.Symbol('p2')]
G = sp.Function('G')(R); k0 = sp.Function('kappa0')(R); Y0 = sp.Function('Y0')(R)
H = sp.Function('H')(R); Pi = sp.Function('Pi')(R)
ghx = [1/(4*xx*(1 - xx)), 1 - xx, xx]
T0x = [1/(4*xx*(1 - xx)), (3*xx - 2)*(1 - xx), (1 - 3*xx)*xx]
gam = sp.diag(G, *[R**2*(ghx[i] + 2*eps*H*T0x[i]) for i in range(3)])
KK = sp.diag(k0*G, *[R**2*(Y0*ghx[i] + eps*(Pi + 2*Y0*H)*T0x[i]) for i in range(3)])
nT0x = sum((T0x[i]/ghx[i])**2 for i in range(3))
print('|T0|^2 in xx      :', sp.simplify(nT0x - (sp.Rational(9, 2)*(1 - 2*xx)**2 + sp.Rational(3, 2))))
gi = gam.inv()
Gm = [[[sum(gi[a, d]*(sp.diff(gam[d, b], x[cc]) + sp.diff(gam[d, cc], x[b]) - sp.diff(gam[b, cc], x[d]))
            for d in range(n))/2 for cc in range(n)] for b in range(n)] for a in range(n)]
Ric = ricci(gam, gi, Gm)
Sc = sum(gi[a, a]*Ric[a, a] for a in range(n))
trK = sum(gi[a, a]*KK[a, a] for a in range(n))
nK = sum((gi[a, a]*KK[a, a])**2 for a in range(n))
QK = trK**2 - nK
def Mcomp(bb):
    sm = 0
    for a in range(n):
        term = sp.diff(KK[a, bb], x[a]) - sum(Gm[d][a][a]*KK[d, bb] + Gm[d][a][bb]*KK[a, d] for d in range(n))
        sm += gi[a, a]*term
    return sm - sp.diff(trK, x[bb])
MR = Mcomp(0); Mth = Mcomp(1)
Hc = Sc + QK
def coef(e, k):
    return sp.simplify(sp.diff(e, eps, k).subs(eps, 0)/sp.factorial(k))
print('(i) first order: H1 =', coef(Hc, 1), ' M_R1 =', coef(MR, 1), ' M_x1 =', coef(Mth, 1))
QK2 = coef(QK, 2); MR2 = coef(MR, 2); Sc2 = coef(Sc, 2)
Hp = sp.diff(H, R)
print('[(trK)^2-|K|^2]_2 :', sp.simplify(QK2 - (-(Pi**2 + 4*(k0 + 2*Y0)*H*Pi)*nT0x)))
print('[M_R]_2           :', sp.simplify(MR2 - (2*sp.diff(H*Pi, R) + 2*H*Pi/R - Hp*Pi + 2*(Y0 - k0)*H*Hp)*nT0x))
def intx(u):
    return sp.integrate(sp.expand(sp.cancel(sp.together(u))), (xx, 0, 1))/2
I_Sc2 = intx(Sc2)
form3 = ((2 - 6)*H**2/R**2 + (16*H*Hp/R - Hp**2)/G + 4*G**sp.Rational(-1, 2)*sp.diff(G**sp.Rational(-1, 2)*H*Hp, R))*I_T0
print('int [Scal]_2      :', sp.simplify(I_Sc2 - form3))
# --- thm:loc-tensor (iii): Killing data; N_s, y_s with N_s^2 - y_s^2 = f = 1 - mu/R^2, G = 1/N_s^2,
# Y0 = -y_s/R, kappa0 = -y_s'. Then R^3 sqrt(G)(N_s h + 2 Y_s^R m) = -R^3(Pi^2 + 2 y Pi H' + N^2 H'^2) - (k^2+2)RH^2 + B_T'
mu = sp.Symbol('mu'); ys = sp.Function('y')(R)
f = 1 - mu/R**2
Ns = sp.sqrt(f + ys**2)
sub = {G: 1/Ns**2, Y0: -ys/R, k0: -sp.diff(ys, R)}
YsR = ys/sp.sqrt(G)  # y_s = sqrt(G) Y_s^R
dens = R**3*sp.sqrt(G)*(Ns*Sc2 + Ns*QK2 + 2*YsR*MR2)
# integrate the angular part: everything carries nT0 or integrates to I_T0
dens_int = (R**3*sp.sqrt(G)*(Ns*I_Sc2 + Ns*intx(QK2) + 2*YsR*intx(MR2)))/I_T0
dens_int = sp.simplify(dens_int.subs(sub).doit())
k2 = 6
BT = 4*R**3*Ns**2*H*Hp + 4*R**3*ys*H*Pi + 2*(R**2 - 2*mu)*H**2
rhs = -R**3*(Pi**2 + 2*ys*Pi*Hp + Ns**2*Hp**2) - (k2 + 2)*R*H**2 + sp.diff(BT, R)
resid = sp.expand(dens_int - rhs)
Rpos = sp.Symbol('Rpos', positive=True)  # R > 0
resid = sp.simplify(sp.powsimp(sp.powdenest(resid.subs(R, Rpos), force=True), force=True))
print('eq:loc-tensor-flux:', resid)
# (iv) determinant
Pp, Hd = sp.symbols('Pp Hd')
Gv = 1/Ns**2; YR = ys*Ns
Tm = R**3*((Ns*Pp + YR*Hd)*Pp - sp.Rational(1, 2)*(-Ns)*(-Pp**2 + Hd**2/Gv))
Mq = sp.hessian(Tm, (Pp, Hd))/2
print('(iv) det - R^6 f/(4G):', sp.simplify(Mq.det() - R**6*f/(4*Gv)))
# -2 T_m sqrt(G) expression
TmFull = Tm + sp.Rational(1, 2)*Ns*(k2 + 2)*R*H**2
print('-2Tm sqrtG check   :', sp.simplify((-2*TmFull/Ns).subs({Pp: Pi, Hd: Hp}) - (-R**3*(Pi**2 + 2*ys*Pi*Hp + Ns**2*Hp**2) - (k2 + 2)*R*H**2)))
# lem:loc-tensor-sign (a): Pi = -(Y_s^R/N_s) H'
TmA = TmFull.subs(Pp, -(YR/Ns)*Hd).subs(Hd, Hp)
print('sign (a):', sp.simplify(2*TmA/Ns - (R**3*f*Hp**2 + (k2 + 2)*R*H**2)))
