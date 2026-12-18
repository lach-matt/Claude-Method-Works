# RR51 check 4: lem:loc-scalar-reduction (static slice, eq:loc-scal-exact, eq:loc-mom-modes, eq:loc-z-identity,
# the e_K identity and eq:loc-ek, eq:loc-c, eq:loc-ev-af, and the l = 0 statements of (d)).
# sympy, exact. Angular coordinate x = sin^2(theta): dtheta^2 = dx^2/(4x(1-x)), sc dtheta = dx/2.
import sympy as sp
R, mu, eps, th = sp.symbols('R mu epsilon theta', positive=True)
X = sp.Symbol('x', positive=True)
p1, p2 = sp.symbols('p1 p2')
f = 1 - mu/R**2
vs = mu/R**2   # varsigma

def scal_diag(d, coords):
    n = len(coords)
    g = sp.diag(*d); gi = sp.diag(*[1/e for e in d])
    Gm = [[[sum(gi[a, e]*(sp.diff(g[e, b], coords[c]) + sp.diff(g[e, c], coords[b]) - sp.diff(g[b, c], coords[e]))
                for e in range(n))/2 for c in range(n)] for b in range(n)] for a in range(n)]
    S = 0
    for b in range(n):
        Rbb = sum(sp.diff(Gm[a][b][b], coords[a]) - sp.diff(Gm[a][b][a], coords[b])
                  + sum(Gm[a][a][e]*Gm[e][b][b] - Gm[a][b][e]*Gm[e][b][a] for e in range(n)) for a in range(n))
        S += gi[b, b]*Rbb
    return S, Gm, g, gi

# ---- static slice: Ric and Scal
cT = [R, th, p1, p2]
dstat = [1/f, R**2, R**2*sp.cos(th)**2, R**2*sp.sin(th)**2]
Sst, Gst, gst, gist = scal_diag(dstat, cT)
print('static Scal =', sp.simplify(Sst))
print('Gamma^R_RR + vs/(R f) =', sp.simplify(Gst[0][0][0] + vs/(R*f)), '  Gamma^R_thth + R f =', sp.simplify(Gst[0][1][1] + R*f))
# Ricci RR and thth
def ric_comp(Gm, coords, b, d):
    n = len(coords)
    return sp.simplify(sum(sp.diff(Gm[a][b][d], coords[a]) - sp.diff(Gm[a][b][a], coords[d])
                           + sum(Gm[a][a][e]*Gm[e][b][d] - Gm[a][d][e]*Gm[e][b][a] for e in range(n)) for a in range(n)))
print('Ric_RR + 3vs/(R^2 f) =', sp.simplify(ric_comp(Gst, cT, 0, 0) + 3*vs/(R**2*f)), '  Ric_thth - vs =', sp.simplify(ric_comp(Gst, cT, 1, 1) - vs))

# ---- eq:loc-scal-exact, alpha, beta functions of (R, theta)
al = sp.Function('alpha')(R, th); be = sp.Function('beta')(R, th)
dex = [sp.exp(2*al)/f, R**2*sp.exp(2*be), R**2*sp.exp(2*be)*sp.cos(th)**2, R**2*sp.exp(2*be)*sp.sin(th)**2]
Sex = scal_diag(dex, cT)[0]
sct = sp.sin(th)*sp.cos(th)
lap = lambda u: sp.diff(sct*sp.diff(u, th), th)/sct
ze = al - be
rhs = 6 - 2*lap(ze) - 2*sp.diff(ze, th)**2 - 6*lap(be) - 6*sp.diff(al, th)*sp.diff(be, th) \
    - 6*sp.sqrt(f)*sp.exp(-al)*sp.diff(R*sp.sqrt(f)*sp.exp(2*be - al)*(1 + R*sp.diff(be, R)), R)
print('eq:loc-scal-exact residual =', sp.simplify(R**2*sp.exp(2*be)*Sex - rhs))

# ---- modes in the x coordinate
cX = [R, X, p1, p2]
gh = [1/(4*X*(1 - X)), 1 - X, X]           # unit S^3
def dth(u):   # d/dtheta in terms of x: dx/dtheta = 2 sqrt(x(1-x))
    return 2*sp.sqrt(X*(1 - X))*sp.diff(u, X)
def lapX(u):  # Laplacian on unit S^3 for functions of x
    return 4*sp.diff(X*(1 - X)*sp.diff(u, X), X)   # = (1/sc) d_th (sc d_th u)
def intS3(u):  # int_0^{pi/2} u sc dtheta = int_0^1 u dx/2
    return sp.integrate(sp.expand(sp.cancel(u)), (X, 0, 1))/2
ps, qs, ws = [sp.Function(nm)(R) for nm in ('p', 'q', 'w')]
A = sp.Function('A')(R); Fh = sp.Function('F')(R)
m_, k2_ = sp.symbols('m k2')
HKI = lambda m: m + 6*vs
for j in (1, 2, 3):
    S = sp.legendre(j, 1 - 2*X)
    k2 = 2*j*(2*j + 2); m = k2 - 3
    assert sp.simplify(lapX(S) + k2*S) == 0
    nS = intS3(S**2)
    # --- momentum constraint of a z = 0 mode: k_RR = pS, k_Rx = R q dS/dx (k_RA = R q d_A S), k_AB = R^2 w S ghat_AB
    gi = [f] + [1/(R**2*e) for e in gh]
    gl = [1/f] + [R**2*e for e in gh]
    Gm = scal_diag(gl, cX)[1]
    Kc = sp.zeros(4, 4)
    Kc[0, 0] = ps*S; Kc[0, 1] = Kc[1, 0] = R*qs*sp.diff(S, X)
    for i, e in enumerate(gh):
        Kc[i + 1, i + 1] = Kc[i + 1, i + 1] + R**2*ws*S*e
    trk = sum(gi[a]*Kc[a, a] for a in range(4))
    def Mc(b):
        s_ = 0
        for a in range(4):
            s_ += gi[a]*(sp.diff(Kc[a, b], cX[a]) - sum(Gm[d][a][a]*Kc[d, b] + Gm[d][a][b]*Kc[a, d] for d in range(4)))
        return sp.simplify(s_ - sp.diff(trk, cX[b]))
    mR = (3*f*ps - 3*ws - k2*qs)/R - 3*sp.diff(ws, R)
    mth = (4 - 3*vs)*qs - f*ps + R*f*sp.diff(qs, R) - 2*ws
    r1 = sp.simplify(Mc(0) - mR*S); r2 = sp.simplify(Mc(1) - mth*sp.diff(S, X))
    # |k|^2 and (tr k)^2
    nk = sum(gi[a]*gi[b]*Kc[a, b]**2 for a in range(4) for b in range(4))
    nkform = (f**2*ps**2 + 3*ws**2)*S**2 + 2*f*qs**2*(dth(S))**2
    r3 = sp.simplify(nk - nkform); r4 = sp.simplify(trk - (f*ps + 3*ws)*S)
    # --- C(A, F): DScal for h = A S dR^2 + R^2 (2F) S ghat
    dl = [1/f + eps*A*S] + [R**2*(1 + 2*eps*Fh*S)*e for e in gh]
    Sc = scal_diag(dl, cX)[0]
    D1 = sp.diff(Sc, eps).subs(eps, 0)
    Cform = R**-2*((k2 + 6 + 6*vs)*f*A + 3*R*f**2*sp.diff(A, R) + 4*(k2 - 3)*Fh - 6*R*(1 + 3*f)*sp.diff(Fh, R)
                   - 6*R**2*f*sp.diff(Fh, R, 2))
    r5 = sp.simplify(sp.cancel(D1 - Cform*S))
    # --- E_V(A, F) = -(int R^3 [Scal]_2)/||S||^2
    D2 = sp.diff(Sc, eps, 2).subs(eps, 0)/2
    sy = sp.symbols('a0 a1 a2 f0 f1 f2 f3')
    rep = {sp.Derivative(A, (R, 2)): sy[2], sp.Derivative(A, R): sy[1], sp.Derivative(Fh, (R, 3)): sy[6],
           sp.Derivative(Fh, (R, 2)): sy[5], sp.Derivative(Fh, R): sy[4]}
    D2s = D2.subs(rep).subs({A: sy[0], Fh: sy[3]})
    D2s = sp.cancel(sp.together(D2s))
    EVdirect = -R**3*intS3(D2s)/nS
    Ap, Fp, Fpp = sy[1], sy[4], sy[5]
    EVform = R*f**2*(k2/2 + 6 + 12*vs)*sy[0]**2 + 6*R**2*f**3*sy[0]*Ap - 3*R**3*f**2*Ap*Fp - 6*R**3*f**2*sy[0]*Fpp \
        - 12*R**2*f*(1 + f)*sy[0]*Fp + 3*k2*R*f*sy[0]*sy[3] + (10*k2 - 24)*R*sy[3]**2 - 12*R**3*f*sy[3]*Fpp \
        - 12*R**2*(1 + 3*f)*sy[3]*Fp
    r6 = sp.simplify(sp.expand(EVdirect - EVform))
    print(f'j={j} k2={k2} ||S||^2={nS}: mom R {r1}, mom th {r2}, |k|^2 {r3}, trk {r4}, C(A,F) {r5}, E_V {r6}')

# ---- eq:loc-z-identity, e_K identity, eq:loc-ek (symbolic k2)
k2 = k2_; m = k2 - 3; H = m + 6*vs
Z = R**3*(ws - f*qs)
mR = (3*f*ps - 3*ws - k2*qs)/R - 3*sp.diff(ws, R)
mth = (4 - 3*vs)*qs - f*ps + R*f*sp.diff(qs, R) - 2*ws
print('eq:loc-z-identity:', sp.simplify(sp.diff(Z, R) + (R**2*H/3)*qs + R**2*mth + (R**3/3)*mR))
Zf = sp.Function('Z')(R)
w_on = Zf/R**3 + f*qs
p_on = ((4 - 3*vs)*qs + R*f*sp.diff(qs, R) - 2*w_on)/f
eK = R**3*(2*k2*f*qs**2 - 6*w_on**2 - 6*f*p_on*w_on)
eK_form = 6*Zf**2/R**3 + (12*vs - 6)*Zf*qs + 2*R**3*f*H*qs**2 + 6*R*f*sp.diff(Zf, R)*qs \
    + sp.diff(-3*R**4*f**2*qs**2 - 6*R*f*Zf*qs, R)
print('e_K on m_th = 0  :', sp.simplify(eK - eK_form))
q_on = -3*sp.diff(Zf, R)/(R**2*H)
eK2 = eK.subs(qs, q_on).doit()
BK = -3*R**4*f**2*q_on**2 - 6*R*f*Zf*q_on - 9*(2*vs - 1)*Zf**2/(R**2*H)
print('e_K on constraint:', sp.simplify(eK2 - (6*k2*m*Zf**2/(R**3*H**2) + sp.diff(BK, R))))
print('((2vs-1)/(R^2H))\' :', sp.simplify(sp.diff((2*vs - 1)/(R**2*H), R) - 2*(m - 4*m*vs - 12*vs**2)/(R**3*H**2)))
print('6H^2+18(...)-6k2m:', sp.expand(6*H**2 + 18*(m - 4*m*vs - 12*vs**2) - 6*k2*m))
# and the Z map solves both constraints
print('Z map: m_th =', sp.simplify(mth.subs({ps: p_on, ws: w_on}).subs(qs, q_on).doit()),
      ' m_R =', sp.simplify(mR.subs({ps: p_on, ws: w_on}).subs(qs, q_on).doit()))

# ---- (d) l = 0: (ln(vs/f^2))' and w_psi, E_K(l=0)
Ns = sp.sqrt(f)
print('(ln(vs/f^2))\' + 2(1+vs)/(Rf) =', sp.simplify(sp.diff(sp.log(vs/f**2), R) + 2*(1 + vs)/(R*f)))
print('C(c vs/f^2, 0), k2=0 =', sp.simplify(6*(1 + vs)*f*(vs/f**2) + 3*R*f**2*sp.diff(vs/f**2, R)))
psf = sp.Function('psi')(R)
print('w_psi form       :', sp.simplify(f*sp.diff(psf, R)/R - vs*psf/R**2 - (f*Ns/R)*sp.diff(psf/Ns, R)))
