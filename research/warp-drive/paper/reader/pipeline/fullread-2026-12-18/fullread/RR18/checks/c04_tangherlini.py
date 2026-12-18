"""RR18 check 4: Prop np-10-14 (ii)-(iii), (v) and the table of Tangherlini numerators; Prop np-10-79.

Tangherlini metric in Kerr-Schild time (eq:s14-tang) in coordinates (t, r, chi, th, ph) on R x (0,inf) x S^3.
Christoffel symbols, K = nabla c, s of eq:s14-s, B, S = B^-1 s are computed from the metric with sympy (exact)."""
import sympy as sp

t, r, ch, th, ph = sp.symbols('t r chi theta phi', positive=True)
m, v, e, x, h = sp.symbols('m v e x h', positive=True)
co = [t, r, ch, th, ph]
f = 1 - m/r**2
g = sp.zeros(5, 5)
g[0, 0] = -f
g[0, 1] = g[1, 0] = 1 - f
g[1, 1] = 2 - f
g[2, 2] = r**2
g[3, 3] = r**2*sp.sin(ch)**2
g[4, 4] = r**2*sp.sin(ch)**2*sp.sin(th)**2
gi = sp.simplify(g.inv())
print('g^tt, g^tr, g^rr:', sp.simplify(gi[0, 0]), sp.simplify(gi[0, 1]), sp.simplify(gi[1, 1]))
static_dt = sp.simplify(sp.Integer(1)/f - 1)
print('t - t_static derivative (f^-1 - 1):', static_dt)

Gam = [[[sp.simplify(sum(gi[a, dd]*(sp.diff(g[dd, b], co[c]) + sp.diff(g[dd, c], co[b]) - sp.diff(g[b, c], co[dd]))
                          for dd in range(5))/2) for c in range(5)] for b in range(5)] for a in range(5)]
claims = {(0, 0, 0): m**2/r**5, (0, 0, 1): m*(m + r**2)/r**5, (0, 1, 1): m*(m + 2*r**2)/r**5,
          (1, 0, 0): m*(r**2 - m)/r**5, (1, 0, 1): -m**2/r**5, (1, 1, 1): -m*(m + r**2)/r**5}
print('Christoffels (t,r):', all(sp.simplify(Gam[a][b][c] - val) == 0 for (a, b, c), val in claims.items()))
gs = sp.diag(1, sp.sin(ch)**2, sp.sin(ch)**2*sp.sin(th)**2)
ok = True
for lam in (0, 1):
    for A in range(3):
        for Bq in range(3):
            if sp.simplify(Gam[lam][2 + A][2 + Bq] - (-r*gi[lam, 1]*gs[A, Bq])) != 0:
                ok = False
        for mu in (0, 1):
            if sp.simplify(Gam[lam][mu][2 + A]) != 0:
                ok = False
print('Christoffels angular forms:', ok)


def Sbundle(cvec, ee):
    """cvec: covariant components (5). Returns S matrix (acting on component columns), B, s, and helpers."""
    K = sp.Matrix(5, 5, lambda a, b: sp.diff(cvec[b], co[a]) - sum(Gam[l][a][b]*cvec[l] for l in range(5)))
    csh = gi*sp.Matrix(cvec)
    G = sp.simplify((sp.Matrix(cvec).T*csh)[0])
    trK = sp.simplify(sum(gi[a, b]*K[a, b] for a in range(5) for b in range(5)))
    Kcc = sp.simplify((csh.T*K*csh)[0])
    dc = K - K.T                                      # dc(X,Y) = K(X,Y) - K(Y,X)
    Ks = (K + K.T)/2
    # s(om, om') for basis covectors; om# = gi om
    s = sp.zeros(5, 5)
    for i in range(5):
        for j in range(5):
            oi = sp.zeros(5, 1); oi[i] = 1
            oj = sp.zeros(5, 1); oj[j] = 1
            oish = gi*oi; ojsh = gi*oj
            cw_i = (csh.T*oi)[0]; cw_j = (csh.T*oj)[0]
            F_i = (oish.T*dc*csh)[0]; F_j = (ojsh.T*dc*csh)[0]
            s[i, j] = (-2*(oish.T*Ks*ojsh)[0] - trK*gi[i, j] + (1 + ee)/G*(cw_i*F_j + cw_j*F_i)
                       + ((1 + ee)**2/G*trK + 2*(1 - ee**2)/G**2*Kcc)*cw_i*cw_j)
    B = gi - (1 + ee)/G*csh*csh.T
    return K, csh, G, trK, Kcc, s, B


# ---------------- (iii): middle piece at m = 1, r0 = 100, v = 1/2, e = 1/102400
V = sp.Rational(1, 2)
E = sp.Rational(1, 102400)
r0 = 100
cmid = [sp.Rational(1, 2*r0), -V*(r - r0)/(2*r0**2), 0, 0, 0]
sub1 = {m: 1}
Gam_saved = Gam
Gam = [[[sp.simplify(q.subs(sub1)) for q in row] for row in mat] for mat in Gam_saved]
gi_saved = gi
gi = gi.subs(sub1)
K, csh, G, trK, Kcc, s, B = Sbundle(cmid, E)
tab = {'K_tt': (K[0, 0], (r**3 - 100*r**2 - r - 100)/(40000*r**5)),
       'K_tr': (K[0, 1], -(200*r**2 + r + 100)/(40000*r**5)),
       'K_rt': (K[1, 0], -(200*r**2 + r + 100)/(40000*r**5)),
       'K_rr': (K[1, 1], -(r**5 + r**3 + 300*r**2 + r + 100)/(40000*r**5)),
       'c^t': (csh[0], -(200*r**2 + r + 100)/(40000*r**2)),
       'c^r': (csh[1], -(r**3 - 100*r**2 - r - 100)/(40000*r**2)),
       'trK': (trK, -(2*r**3 - 150*r**2 - r - 50)/(20000*r**3)),
       'G': (G, (r + 100)*(r**3 - 300*r**2 - r - 100)/(1600000000*r**2))}
for k_, (a_, b_) in tab.items():
    print('table %s:' % k_, sp.simplify(a_ - b_) == 0)
Kang = sp.simplify(K[2, 2] - csh[1]/r*r**2)
print('angular K = (c^r/r) r^2 gslash:', Kang == 0)
S = sp.simplify(B.inv()*s)
print('S block diagonal:', all(sp.simplify(S[a, b]) == 0 for a in range(5) for b in range(5)
                               if (a < 2) != (b < 2) or (a >= 2 and b >= 2 and a != b)))
angS = sp.simplify(S[2, 2])
ang_general = (6*v*r**3 - 5*v*r0*r**2 - 4*m*v*r + 3*m*v*r0 - 3*m*r0)/(2*r0**2*r**3)
print('angular entry = -(2c^r/r + trK):', sp.simplify(angS + (2*csh[1]/r + trK)) == 0)
print('angular entry numeric form:', sp.simplify(angS - (3*r**3 - 250*r**2 - 2*r - 150)/(20000*r**3)) == 0,
      ' general-m form at m=1,v=1/2:', sp.simplify(angS - ang_general.subs({m: 1, v: V})) == 0)
blk = S.extract([0, 1], [0, 1])
trS = sp.simplify(blk.trace())
detS = sp.simplify(blk.det())
rx = 100 + sp.Rational(5, 8)*x
Gx = sp.factor(sp.simplify(G.subs(r, rx)))
print('G in x:', sp.simplify(Gx - (x + 320)*(25*x**3 - 1920064*x - 204820480)/(102400000000*(x + 160)**2)) == 0)
cub = 25*x**3 - 1920064*x - 204820480
nT = sp.factor(sp.simplify(51200000000*(x + 160)**3*(x + 320)*cub*trS.subs(r, rx)))
nD = sp.factor(sp.simplify(2560000000000000*(x + 160)**6*(x + 320)**2*cub**2*detS.subs(r, rx)))
pT = sp.Poly(sp.expand(nT), x)
pD = sp.Poly(sp.expand(nD), x)
tk = [-1718058975468810403840000, -73018691827719051673600, -1144272129284370268160, -8221270229136175104,
      -23332106345472000, 22936225276800, 261120350000, 384000625]
dk = [691283997693777039477894644527792128000000, 31003448547550721811482399641771704320000,
      -460291250745815174622431267350323920896000, -28803457351687623824496336970154455859200,
      -810342385919601704061086309289075671040, -13507764074283873631686844328997552128,
      -147756818727644797455049722691584000, -1108267502227834917423973767577600,
      -5772599670499424139106452766720, -20617372291059693810769920000, -48322770602554550168064000,
      -67110961509632992000000, -41924966581050600000, 43520096875000, 32000078125]
print('n_T degree', pT.degree(), ' coefficients match table:', pT.all_coeffs()[::-1] == tk)
print('n_D degree', pD.degree(), ' coefficients match table:', pD.all_coeffs()[::-1] == dk)
if pT.all_coeffs()[::-1] != tk:
    print('  computed t_k:', pT.all_coeffs()[::-1])
if pD.all_coeffs()[::-1] != dk:
    print('  computed d_k:', pD.all_coeffs()[::-1])
# bounds of the proof
X6 = sp.Rational(6, 5)
print('cubic factor bound:', 25*X6**3 + 1920064*X6 - 204820480, '< 0')
sT = sum(abs(tk[k])*X6**k for k in range(1, 8))
print('sum |t_k|(6/5)^k = %.6e < 8.93e22: %s ; -t_0 = %.6e' % (float(sT), sT < sp.Float('8.93e22'), -tk[0]))
b0 = dk[0] + sp.Rational(36, 25)*dk[2]
print('d0 + (36/25) d2 = %.6e > 2.846e40: %s' % (float(b0), b0 > sp.Float('2.846e40')))
xs = sp.sqrt(sp.Rational(dk[1], 3*abs(dk[3])))
pmin = min(dk[1]*(-xs) + dk[3]*(-xs)**3, dk[1]*X6 + dk[3]*X6**3)
print('x_* = %.6f < 0.6 ; min p = %.6e > -1.26e40: %s' % (float(xs), float(pmin), pmin > sp.Float('-1.26e40')))
s4 = sum(abs(dk[k])*X6**k for k in range(4, 15))
print('sum_{k>=4} |d_k|(6/5)^k = %.6e < 1.72e39: %s' % (float(s4), s4 < sp.Float('1.72e39')))
print('n_D lower bound %.6e > 1.4e40' % float(b0 + pmin - s4))
# exact check on a fine rational grid (orientation) of positivity of tr and det on |x| <= 6/5
okg = True
for k in range(-120, 121):
    xx = sp.Rational(k, 100)
    if not (sp.simplify(trS.subs(r, rx.subs(x, xx))) > 0 and sp.simplify(detS.subs(r, rx.subs(x, xx))) > 0
            and angS.subs(r, rx.subs(x, xx)) > 0):
        okg = False
print('grid |x|<=6/5 step 1/100: tr, det, angular > 0:', okg)

# ---------------- (ii) bounds (exact rationals)
print('(ii) r0 e^1/2 / v =', sp.Rational(100, 320)/V)
print('(ii) 2(1-e)(1-1/2500)^2 =', float(2*(1 - E)*(1 - sp.Rational(1, 2500))**2), '>= 1.99')
print('(ii) 2(1-e)(0.967)^2 =', float(2*(1 - E)*sp.Rational(967, 1000)**2), '>= 1.87')
print('(ii) 0.032/320 =', sp.Rational(32, 1000)/320, ' (= 1e-4)')
print('(ii) r>=200: r^-2 - f/2 at r=200:', float(sp.Rational(1, 40000) - (1 - sp.Rational(1, 40000))/2))
print('(ii) r<=50: -3e/2 + (1-e)/8 > 0:', -3*E/2 + (1 - E)/8 > 0)
# (v)
print('(v) 2(1-e)/(e(1-v^2)) =', 2*(1 - E)/(E*(1 - V**2)), '; times (1/200)^2 =', float(2*(1 - E)/(E*(1 - V**2))/40000))

# ---------------- np-10-79: horizon threshold, general b, r_h symbolic via m = r_h^2
Gam = Gam_saved
gi = gi_saved
rh = sp.Symbol('r_h', positive=True)
subh = {m: rh**2}
Gt = sp.Matrix(2, 2, lambda k, c: sp.simplify(Gam[c][0][k].subs(subh).subs(r, rh)))   # rows k, columns c
print('np-10-79 2Gamma_t at r_h:', sp.simplify(2*Gt - (2/rh)*sp.Matrix([[1, 0], [2, -1]])) == sp.zeros(2, 2))
print('np-10-79 Gamma_t angular at r_h zero:',
      all(sp.simplify(Gam[2 + A][0][2 + Bq].subs(subh).subs(r, rh)) == 0 or A != Bq and True for A in range(3) for Bq in range(3)),
      [sp.simplify(Gam[2][0][2].subs(subh).subs(r, rh))])
b_, al = sp.symbols('b alpha', positive=True)
gih = sp.simplify(gi.subs(subh).subs(r, rh)).extract([0, 1], [0, 1])
print('g^-1 (t,r) at r_h:', gih)
cc = sp.Matrix([al, al*b_])
cshh = gih*cc
Gc = sp.simplify((cc.T*cshh)[0])
Bh = sp.simplify(gih - (1 + e)/Gc*cshh*cshh.T)
Bclaim = sp.Matrix([[(1 + e)*b_**2 - 4*e*b_ + 4*e, -(1 - e)*b_ - 2*e], [-(1 - e)*b_ - 2*e, 1 + e]])/(2*(1 - b_))
print('B at r_h:', sp.simplify(Bh - Bclaim) == sp.zeros(2, 2), ' G(c)/alpha^2 =', sp.simplify(Gc/al**2))
M2 = 2*Gt
Xs = sp.simplify((M2 + Bh.inv()*M2.T*Bh)/2)
print('X_s trace:', sp.simplify(Xs.trace()), ' det:', sp.simplify(Xs.det() + (1 + e)**2/(e*rh**2)) == 0)
a_ = al
ldr = sp.Matrix(2, 2, lambda i, j: 0)
# ell(dr) om = 2(<c,dr> om + <dr,om> c - e <om,c> dr), components (om_t, om_r)
for j in range(2):
    om = sp.Matrix([1 if k == j else 0 for k in range(2)])
    cdr = (cshh.T*sp.Matrix([0, 1]))[0]
    drom = (sp.Matrix([0, 1]).T*gih*om)[0]
    omc = (om.T*cshh)[0]
    col = 2*(cdr*om + drom*cc - e*omc*sp.Matrix([0, 1]))
    ldr[:, j] = col
print('<c,dr> = alpha:', sp.simplify((cshh.T*sp.Matrix([0, 1]))[0] - al) == 0)
print('ell(dr) matrix:', sp.simplify(ldr - 2*a_*sp.Matrix([[2, 0], [(1 - e)*b_ + 2*e, 1 - e]])) == sp.zeros(2, 2))
nu = sp.Symbol('nu')
Mh = (rh/2)*(Xs - ldr/h)
chi = sp.simplify((nu*sp.eye(2) - Mh).det())
s_ = a_*rh/h
chiclaim = nu**2 + (3 - e)*s_*nu + (1 + e)*s_ + 2*(1 - e)*s_**2 - (1 + e)**2/(4*e)
print('chi(nu) for every b:', sp.simplify(chi - chiclaim) == 0)
# (v)
sv = 1/(200*h)
chiv = chiclaim.subs({a_*rh: 0}).subs({}).subs(e, E)
chi_s = (nu**2 + (3 - e)*sp.Symbol('s')*nu + (1 + e)*sp.Symbol('s') + 2*(1 - e)*sp.Symbol('s')**2 - (1 + e)**2/(4*e))
chi_h = sp.simplify(chi_s.subs({sp.Symbol('s'): sv, e: E}))
val = sp.simplify(chi_h.subs(nu, sp.Rational(-201, 2)))
print('(1+e)^2/(4e) =', (1 + E)**2/(4*E))
print('chi(-201/2):', sp.simplify(val - (102399 - 3077109850*h - 31744512005000*h**2)/(2048000000*h**2)) == 0)
h2 = sp.nsolve(31744512005000*h**2 + 3077109850*h - 102399, h, 2.6e-5)
print('h_2 =', h2, ' 1/(200 h_2) =', 1/(200*h2), ' 201/(3-e) =', float(201/(3 - E)))
rts = sp.Poly(chi_h.subs(h, sp.Rational(1, 10**6))*1, nu).nroots(n=20)
print('roots of chi at h=1e-6:', rts)
th0 = (1 + E)/(2*sp.sqrt(E))
print('theta_0 = (r_h/2)(e^1/2+e^-1/2)/r_h =', th0, ' == 102401/640:', th0 == sp.Rational(102401, 640))
c1 = (1 - E)*sp.Rational(1, 200)
print('c1 =', c1, '== 102399/20480000:', c1 == sp.Rational(102399, 20480000))
print('theta_0 - c1/h at h=1e-6 =', float(th0 - c1*10**6))
