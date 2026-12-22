# RR64 check: sec:tab-s14-numerators. Recompute n_T, n_D from the stated definitions (exact rationals, sympy),
# with K from the Christoffel symbols of prop:np-10-14 (iii), m = 1, and check the uses in that proof.
import re
import sympy as sp
from fractions import Fraction as F
TAB = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md'
L = open(TAB, encoding='utf-8').read().split('\n')
t = {}; d = {}
for n in range(2446, 2474):
    m = re.match(r'^\| (\d+) \| (−?\d+) \|$', L[n-1])
    if m:
        (t if n < 2457 else d)[int(m.group(1))] = int(m.group(2).replace('−', '-'))
print(len(t), len(d))
r, x = sp.symbols('r x')
m = 1; r0 = 100; v = sp.Rational(1, 2); e = sp.Rational(1, 102400)
f = 1 - m/r**2
gi = sp.Matrix([[-1 - m/r**2, m/r**2], [m/r**2, f]])
ct = sp.Rational(1, 200); cr = -(r - 100)/40000
# Christoffel symbols (t,r indices) as listed
Gtt_t = m**2/r**5; Gtr_t = m*(m + r**2)/r**5; Grr_t = m*(m + 2*r**2)/r**5
Gtt_r = m*(r**2 - m)/r**5; Gtr_r = -m**2/r**5; Grr_r = -m*(m + r**2)/r**5
Ktt = -Gtt_t*ct - Gtt_r*cr
Ktr = -Gtr_t*ct - Gtr_r*cr
Krr = sp.diff(cr, r) - Grr_t*ct - Grr_r*cr
K = sp.Matrix([[Ktt, Ktr], [Ktr, Krr]])
csh = gi*sp.Matrix([ct, cr])
cupr = csh[1]
trK = gi[0, 0]*Ktt + 2*gi[0, 1]*Ktr + gi[1, 1]*Krr + 3*cupr/r
G = (sp.Matrix([[ct, cr]])*gi*sp.Matrix([ct, cr]))[0]
# printed forms
pr = {'Ktt': (r**3 - 100*r**2 - r - 100)/(40000*r**5), 'Ktr': -(200*r**2 + r + 100)/(40000*r**5),
      'Krr': -(r**5 + r**3 + 300*r**2 + r + 100)/(40000*r**5), 'ct^': -(200*r**2 + r + 100)/(40000*r**2),
      'cr^': -(r**3 - 100*r**2 - r - 100)/(40000*r**2), 'trK': -(2*r**3 - 150*r**2 - r - 50)/(20000*r**3),
      'G': (r + 100)*(r**3 - 300*r**2 - r - 100)/(1600000000*r**2)}
mine = {'Ktt': Ktt, 'Ktr': Ktr, 'Krr': Krr, 'ct^': csh[0], 'cr^': csh[1], 'trK': trK, 'G': G}
for kk in pr: print(kk, sp.simplify(pr[kk] - mine[kk]) == 0)
Kcc = sp.cancel((csh.T*K*csh)[0])
c = lambda e: sp.cancel(sp.together(e))
G = c(G); trK = c(trK)
coef = c((1 + e)**2/G*trK + 2*(1 - e**2)/G**2*Kcc)
s = (-2*gi*K*gi - trK*gi + coef*csh*csh.T).applyfunc(c)
B = (gi - (1 + e)/G*csh*csh.T).applyfunc(c)
detB = c(B[0, 0]*B[1, 1] - B[0, 1]*B[1, 0])
# tr(B^-1 s) for 2x2: (B11 s00 - B01 s10 - B10 s01 + B00 s11)/det B
trS_r = c((B[1, 1]*s[0, 0] - B[0, 1]*s[1, 0] - B[1, 0]*s[0, 1] + B[0, 0]*s[1, 1])/detB)
detS_r = c((s[0, 0]*s[1, 1] - s[0, 1]*s[1, 0])/detB)
sub = {r: 100 + sp.Rational(5, 8)*x}
trS = c(trS_r.subs(sub)); detS = c(detS_r.subs(sub))
cub = 25*x**3 - 1920064*x - 204820480
print('G in x:', sp.simplify(G.subs(sub) - (x + 320)*cub/(102400000000*(x + 160)**2)) == 0)
nT = sp.expand(sp.cancel(51200000000*(x + 160)**3*(x + 320)*cub*trS))
nD = sp.expand(sp.cancel(2560000000000000*(x + 160)**6*(x + 320)**2*cub**2*detS))
PT = sp.Poly(nT, x); PD = sp.Poly(nD, x)
print('deg', PT.degree(), PD.degree())
print('t_k match:', all(PT.coeff_monomial(x**k) == t[k] for k in range(8)), [PT.coeff_monomial(x**k) - t[k] for k in range(8)])
print('d_k match:', all(PD.coeff_monomial(x**k) == d[k] for k in range(15)), [PD.coeff_monomial(x**k) - d[k] for k in range(15)])
# uses in prop:np-10-14 (iii)
Fh = F(6, 5)
sT = sum(abs(t[k])*Fh**k for k in range(1, 8)); print('sum|t_k|(6/5)^k =', float(sT), '< 8.93e22:', sT < F(893, 100)*10**22, ' < -t0:', sT < -t[0])
a = d[0] + F(36, 25)*d[2]; print('d0+(36/25)d2 =', float(a), '> 2.846e40:', a > F(2846, 1000)*10**40)
xs2 = F(d[1], 3*abs(d[3])); print('x_*^2 =', float(xs2), 'x_* < 0.6:', xs2 < F(36, 100))
import math
xs = math.sqrt(float(xs2))
p = lambda z: d[1]*z + d[3]*z**3
print('p(-x*) =', p(-xs), 'p(6/5)=', float(p(Fh)), 'min > -1.26e40:', min(p(-xs), float(p(Fh))) > -1.26e40)
s4 = sum(abs(d[k])*Fh**k for k in range(4, 15)); print('sum_{k>=4} =', float(s4), '< 1.72e39:', s4 < F(172, 100)*10**39)
