"""RR18 check 3: Prop np-10-13 (ii)-(iii), Prop np-10-14 (iv), Prop np-10-22 (iv).

The bundle map S = A + A*, A = 2 delta(c (x)_s .) + e d iota_(c#), A* the formal adjoint for B and the Lebesgue density,
is computed directly from the definitions on 4+1 Minkowski space (Cartesian, flat), for the radial 1-forms of (ii)
and (iii), and compared with the formulas of the text.  Exact arithmetic (sympy)."""
import sympy as sp

t = sp.Symbol('t')
X = sp.symbols('x1:5')
co = (t,) + X
v, e, d, bK, rhoK, x, r0 = sp.symbols('v e d b_K rho_K x r_0', real=True)
eta = sp.diag(-1, 1, 1, 1, 1)
gi = eta.inv()
r = sp.sqrt(sum(q**2 for q in X))
n = 5


def operator_A_coeffs(c):
    """Return (Amu list, A0) with (A om) = sum_mu Amu[mu] d_mu om + A0 om, om column of components."""
    f = sp.Function('f')
    # apply to om = E_j * phi(x) with phi generic: use symbols for phi and its derivatives
    phi = sp.Symbol('phi')
    dphi = sp.symbols('dphi0:5')
    Amu = [sp.zeros(n, n) for _ in range(n)]
    A0 = sp.zeros(n, n)
    for j in range(n):
        # om_k = delta_kj * PHI, PHI a function; we compute symbolically with a dummy function
        PHI = sp.Function('PHI')(*co)
        om = [PHI if k == j else 0 for k in range(n)]
        # 2 delta (c (x)_s om): (c (x)_s om)_ab = (c_a om_b + c_b om_a)/2 ; (delta k)_a = - g^{bc} d_c k_ab
        k = [[(c[a]*om[b] + c[b]*om[a])/2 for b in range(n)] for a in range(n)]
        cw = sum(gi[a, a]*c[a]*om[a] for a in range(n))
        res = [2*(-sum(gi[b, b]*sp.diff(k[a][b], co[b]) for b in range(n))) + e*sp.diff(cw, co[a]) for a in range(n)]
        for a in range(n):
            ex = sp.expand(res[a])
            for mu in range(n):
                Amu[mu][a, j] = ex.coeff(sp.Derivative(PHI, co[mu]))
            rest = ex - sum(Amu[mu][a, j]*sp.Derivative(PHI, co[mu]) for mu in range(n))
            A0[a, j] = sp.simplify(rest/PHI)
    return Amu, A0


def S_direct(c, point):
    """S = A + A* at a point (dict), with B; returns (S, B, ok) evaluated at the point."""
    G = sum(gi[a, a]*c[a]**2 for a in range(n))
    csh = sp.Matrix([gi[a, a]*c[a] for a in range(n)])
    B = gi - (1 + e)/G*csh*csh.T
    Amu, A0 = operator_A_coeffs(c)
    dterm = sp.zeros(n, n)
    for mu in range(n):
        dterm += (Amu[mu].T*B).diff(co[mu]).subs(point)
    Bp = sp.simplify(B.subs(point))
    A0p = sp.simplify(A0.subs(point))
    ok = all(sp.simplify(Bp*Amu[mu].subs(point) - (Bp*Amu[mu].subs(point)).T) == sp.zeros(n, n) for mu in range(n))
    S = A0p + Bp.inv()*(A0p.T*Bp - sp.simplify(dterm))
    return sp.simplify(S), Bp, ok


def ell(c, zeta, B=None):
    """matrix of ell(zeta) acting on columns: ell(zeta)om = 2(<c,zeta>om + <zeta,om>c - e<om,c>zeta)."""
    cz = sum(gi[a, a]*c[a]*zeta[a] for a in range(n))
    M = sp.zeros(n, n)
    for j in range(n):
        om = [1 if k == j else 0 for k in range(n)]
        zo = sum(gi[a, a]*zeta[a]*om[a] for a in range(n))
        oc = sum(gi[a, a]*om[a]*c[a] for a in range(n))
        for a in range(n):
            M[a, j] = 2*(cz*om[a] + zo*c[a] - e*oc*zeta[a])
    return M


# ---------------- (ii): c = r^-1 (dt - v dr)
c = [1/r] + [-v*q/r**2 for q in X]
pt = {X[0]: 1, X[1]: 0, X[2]: 0, X[3]: 0}     # r = 1, dr = dx1, angular dx2..dx4
S1, B1, sym_ok = S_direct(c, pt)
print('(ii) M^mu B-self-adjoint (first-order part of A + A* cancels):', sym_ok)
S2, B2, ok2 = S_direct(c, {X[0]: 2, X[1]: 0, X[2]: 0, X[3]: 0})
print('(ii) homogeneity: 4 S(r=2) = S(r=1):', sp.simplify(4*S2 - S1) == sp.zeros(5, 5))
# at r = 1, r^2 S = S
claimS = sp.Matrix([[v*(5 + 3*e - 2*v**2), 1 + 2*v**2 + 3*e*v**2], [-(3*v**2 + 4*e*v**2 - e), v*(1 + e)*(1 - 4*v**2)]])/(1 - v**2)
blk = S1.extract([0, 1], [0, 1])
print('(ii) r^2 S (dt,dr) block matches:', sp.simplify(blk - claimS) == sp.zeros(2, 2))
print('(ii) angular entries:', [sp.simplify(S1[k, k]) for k in (2, 3, 4)], ' off-diagonal zero:',
      all(sp.simplify(S1[a, b]) == 0 for a in range(5) for b in range(5) if a != b and not (a < 2 and b < 2)))
claimB = sp.Matrix([[e + v**2, (1 + e)*v], [(1 + e)*v, 1 + e*v**2]])/(1 - v**2)
print('(ii) B block matches:', sp.simplify(B1.extract([0, 1], [0, 1]) - claimB) == sp.zeros(2, 2),
      ' det B block = e:', sp.simplify(claimB.det()))
claims = sp.Matrix([[2*v*(2*e**2 + 3*e + v**2), 4*e**2*v**2 + 5*e*v**2 + e + 2*v**2],
                    [4*e**2*v**2 + 5*e*v**2 + e + 2*v**2, 2*v*(1 + e)*(2*e*v**2 + 1)]])/(1 - v**2)
print('(ii) r^2 s = B S block matches:', sp.simplify(B1.extract([0, 1], [0, 1])*blk - claims) == sp.zeros(2, 2))
# r ell(dr), r ell(dt) with r c = dt - v dr at r=1
c1 = [sp.Integer(1), -v, 0, 0, 0]
Ldr = ell(c1, [0, 1, 0, 0, 0])
Ldt = ell(c1, [1, 0, 0, 0, 0])
print('(ii) r ell(dr):', Ldr.extract([0, 1], [0, 1]) == sp.Matrix([[-2*v, 2], [2*e, -4*v + 2*e*v]]),
      [Ldr[k, k] for k in (2, 3, 4)])
print('(ii) r ell(dt):', sp.expand(Ldt.extract([0, 1], [0, 1]) - sp.Matrix([[2*(e - 2), 2*e*v], [2*v, -2]])) == sp.zeros(2, 2),
      [Ldt[k, k] for k in (2, 3, 4)])
# T at rho_K = 0
T0 = d*Ldr + S1
nu = sp.Symbol('nu')
qve = sp.expand((nu*sp.eye(2) - T0.extract([0, 1], [0, 1])).det()*1)
qclaim = (nu**2 - (6*v + 4*e*v - (6 - 2*e)*v*d)*nu - (4*e*(1 + v**2) - 8*v**2)*d**2
          - (4*e*(1 + v**2) + 16*v**2)*d + 8*v**2 + 8*e*v**2 - e)
print('(ii) q_(v,e) matches:', sp.simplify(qve - qclaim) == 0)
print('(ii) at e=0 factorises:', sp.expand(qclaim.subs(e, 0) - (nu - 2*v*(1 - d))*(nu - 4*v*(1 - d))) == 0)
print('(ii) T angular block:', sp.simplify((d*Ldr + bK*rhoK*Ldt + S1)[2, 2] - (2*v*(2 - d) - 2*bK*rhoK)) == 0)
# dw/w with w = rho_sf^bsf rho_K^bK: check -r d log w = d dr + bK rhoK dt (r=1)
rr, tt, bsf = sp.symbols('rr tt b_sf', positive=True)
w = (1/rr)**bsf*(rr/tt)**bK
dlw = [sp.simplify(sp.diff(sp.log(w), tt)), sp.simplify(sp.diff(sp.log(w), rr))]
print('(ii) dw/w components (dt, dr):', dlw, ' expect (-bK/t, -(bsf-bK)/r)')

# ---------------- np-10-14 (iv): q(d, nu)
E = sp.Rational(1, 102400)
qd = sp.expand(102400*qclaim.subs({v: sp.Rational(1, 2), e: E}))
qtext = 102400*nu**2 - (307202 - 307199*d)*nu + 204795*d**2 - 409605*d + 204801
print('np-10-14 (iv) 102400 q_(1/2,e) = q(d,nu):', sp.expand(qd - qtext) == 0)
disc = 409605**2 - 4*204795*204801
print('discriminant', disc, '== 7372845:', disc == 7372845)
bs = [(409605 - sp.sqrt(disc))/(2*204795), (409605 + sp.sqrt(disc))/(2*204795)]
print('b*, b*\' =', [sp.N(z, 15) for z in bs], ' 2*204795 =', 2*204795, ' 307202/307199 =', sp.N(sp.Rational(307202, 307199), 12))

# ---------------- np-10-22 (iv): T at C_0 = 100, b_K = 1, b_sf = -101.5, d = b_sf - b_K at general rho_K
dval = sp.Rational(-203, 2) - 1
TT = (dval*Ldr + 1*rhoK*Ldt + S1).subs({v: sp.Rational(1, 2), e: E})
blk = TT.extract([0, 1], [0, 1])
trc = sp.simplify(blk.trace())
dt_ = sp.expand(blk.det())
print('np-10-22 (iv) angular:', sp.simplify(TT[2, 2] - (209 - 4*rhoK)/2) == 0)
print('np-10-22 (iv) trace:', sp.simplify(trc - (63590199 - 1228796*rhoK)/204800) == 0, trc)
print('np-10-22 (iv) det:', sp.expand(dt_ - 3*(1092260*rhoK**2 - 113048512*rhoK + 2925089043)/sp.Integer(409600)) == 0, dt_)
print('   vertex', sp.Rational(113048512, 2*1092260), float(sp.Rational(113048512, 2*1092260)),
      ' det at 10:', 1092260*100 - 113048512*10 + 2925089043)

# ---------------- (iii): c = r0^-2 (r0 dt - v (r - r0) dr) on Minkowski, r0 = 1 (r0^2 S depends on r/r0 only)
q_ = sp.Symbol('q', positive=True)
c3 = [sp.Integer(1)] + [-v*(r - 1)*qq/r for qq in X]
trK = -v*(v + 4*q_*x)/(v + q_*x)
ee = q_**2
trclaim = 2*v*(1 + ee**2*x**2)/(1 - ee*x**2) - (3 + ee)*trK
declaim = ((2*v*ee**2*x**2 - (2 + ee)*(1 - ee*x**2)*trK)*(2*v - (1 - ee*x**2)*trK) - 4*v**2*x**2)/(1 - ee*x**2)**2
angclaim = v*(6*q_*x + v)/(q_*x + v)
samples = [(sp.Rational(2, 5), sp.Rational(1, 7), sp.Rational(3, 4)), (sp.Rational(1, 2), sp.Rational(1, 320), sp.Rational(-6, 5)),
           (sp.Rational(1, 2), sp.Rational(1, 320), sp.Rational(6, 5)), (sp.Rational(1, 2), sp.Rational(1, 320), sp.Integer(0)),
           (sp.Rational(3, 5), sp.Rational(1, 10), sp.Rational(-2, 3)), (sp.Rational(1, 2), sp.Rational(1, 320), sp.Integer(7))]
okall = True
for (vv, qq, xx) in samples:
    c3n = [cc.subs(v, vv) for cc in c3]
    xpt = 1 + qq*xx/vv
    S3p, B3p, ok3 = S_direct([cc.subs(e, qq**2) for cc in c3n], {X[0]: xpt, X[1]: 0, X[2]: 0, X[3]: 0})
    S3p = S3p.subs(e, qq**2)
    blk3 = S3p.extract([0, 1], [0, 1])
    vals = {v: vv, q_: qq, x: xx}
    good = (ok3 and sp.simplify(blk3.trace() - trclaim.subs(vals)) == 0 and sp.simplify(blk3.det() - declaim.subs(vals)) == 0
            and sp.simplify(S3p[2, 2] - angclaim.subs(vals)) == 0)
    okall &= good
    print('(iii) sample v=%s q=%s x=%s: %s' % (vv, qq, xx, good))
print('(iii) trace/det/angular formulas at all samples:', okall)
print('(iii) limits q->0:', sp.simplify(trclaim.subs(q_, 0)), sp.factor(sp.simplify(declaim.subs(q_, 0))))
ang = angclaim
sub = {v: sp.Rational(1, 2), q_: sp.Rational(1, 320)}
trv = sp.factor(sp.simplify(trclaim.subs(sub)))
dev = sp.factor(sp.simplify(declaim.subs(sub)))
trtext = (614401*x**3 + 24575920*x**2 - 73400524800*x - 4194312192000)/(102400*(x - 320)*(x + 160)*(x + 320))
Nx = (409601*x**6 + 32767960*x**5 - 536975114601600*x**4 - 171809597046784000*x**3 - 13737721299599360000*x**2
      + 773097888153600000*x + 20615943684096000000)
detext = Nx/(51200*(x - 320)**2*(x + 160)**2*(x + 320)**2)
print('(iii) explicit trace:', sp.simplify(trv - trtext) == 0)
print('(iii) explicit det:', sp.simplify(dev - detext) == 0)
# bounds
X6 = sp.Rational(6, 5)
numb = -4194312192000 + 73400524800*X6 + 24575920*X6**2 + 614401*X6**3
print('(iii) trace numerator bound:', numb, numb < 0)
Acoef = sp.Poly(Nx, x).all_coeffs()[::-1]
A0, A1, A2, A3, A4, A5, A6 = Acoef
b1 = A0 + sp.Rational(36, 25)*A2
b2 = A1 + sp.Rational(108, 25)*A3
b3 = -X6*(A1 + sp.Rational(36, 25)*A3)
b4 = A4*X6**4 - abs(A5)*X6**5          # A6 x^6 >= 0
print('(iii) A0+(36/25)A2 =', float(b1), '> 8.3e17:', b1 > sp.Float('8.3e17'))
print('(iii) A1+(108/25)A3 =', float(b2), '> 0:', b2 > 0)
print('(iii) -(6/5)(A1+(36/25)A3) =', float(b3), '> -6.4e17:', b3 > sp.Float('-6.4e17'))
print('(iii) A4x^4+A5x^5+A6x^6 >=', float(b4), '> -1.2e15:', b4 > sp.Float('-1.2e15'))
print('(iii) N lower bound', float(b1 + b3 + b4), '> 1.8e17:', b1 + b3 + b4 > sp.Float('1.8e17'))
print('(iii) angular at (1/2,1/320):', sp.simplify(ang.subs(sub) - (3*x + 80)/(x + 160)) == 0)
