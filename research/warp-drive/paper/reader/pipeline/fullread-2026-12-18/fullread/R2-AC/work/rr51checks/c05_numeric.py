# RR51 check 5: numbers of sec:bg-below and sec:margins (Tangherlini time, R_*, v-hat values, the bump, the bend),
# and eq:bg-nk-packet (sympy). mpmath at 40 digits.
import mpmath as mp
import sympy as sp
mp.mp.dps = 40
s32 = mp.sqrt(mp.mpf(3)/2)
F = lambda R: 2*R + s32*mp.log((R - s32)/(R + s32))
vh = lambda r: F(r) - F(mp.mpf('2.321'))
print('F(6.5)-F(5) =', mp.nstr(F(mp.mpf('6.5')) - F(mp.mpf(5)), 12), '> 3.1453 ?')
tau = lambda R: F(R) - F(mp.mpf('2.321')) - R + mp.mpf('0.68')
print('tau(3.43718006) =', mp.nstr(tau(mp.mpf('3.43718006')), 6), ' (<= -8.4e-9)')
print('tau(3.43718007) =', mp.nstr(tau(mp.mpf('3.43718007')), 6), ' (>= 4.4e-9)')
Rs = mp.findroot(tau, mp.mpf('3.43718'))
print('R_* =', mp.nstr(Rs, 15))
for r, note in [('2.77362', '+0.68 >= 1.8614098'), ('2.77364', '+0.68 <= 1.8614596'), ('2.7735', '>= 1.18111'),
                ('2.3282', '<= 0.0199332'), ('2.321', '= 0')]:
    print(' vhat(%s) = %s   %s' % (r, mp.nstr(vh(mp.mpf(r)), 12), note))
print(' vhat(2.77362)+0.68 =', mp.nstr(vh(mp.mpf('2.77362')) + mp.mpf('0.68'), 10),
      ' vhat(2.77364)+0.68 =', mp.nstr(vh(mp.mpf('2.77364')) + mp.mpf('0.68'), 10))
# lem:bg-reduction (a): R(u1), S(u1)
print('R(u1) =', 5 - mp.mpf('0.47')*mp.mpf('5.7'), ' S(u1) =', mp.mpf(25)/2 - mp.quad(lambda u: (5 - mp.mpf('0.47')*u)/2, [0, mp.mpf('5.7')]),
      ' mu corner =', 25*(1 - mp.mpf('0.94')))
# ---- the bump
beta = lambda y: mp.exp(1 - 1/(1 - y**2)) if abs(y) < 1 else mp.mpf(0)
z = lambda y: 1/(1 - y**2)
b1 = lambda y: -2*y*z(y)**2*beta(y)
b2 = lambda y: 2*z(y)**2*(2*z(y)**2 - 6*z(y) + 3)*beta(y)
q3 = lambda Z: Z**3 - 7*Z**2 + mp.mpf(21)/2*Z - 3
q4 = lambda Z: 4*Z**5 - 56*Z**4 + 232*Z**3 - 348*Z**2 + 195*Z - 30
b3 = lambda y: -8*y*z(y)**3*q3(z(y))*beta(y)
b4 = lambda y: 4*z(y)**3*q4(z(y))*beta(y)
# check derivative formulas numerically
for y0 in (mp.mpf('0.3'), mp.mpf('-0.71')):
    print(' bump derivs check:', [mp.nstr(mp.diff(beta, y0, k) - g(y0), 5) for k, g in ((1, b1), (2, b2), (3, b3), (4, b4))])
y1 = mp.mpf(3)**(-mp.mpf(1)/4)
print('b2(y1) =', mp.nstr(b2(y1), 5), '  sup|b1| = |b1(y1)| =', mp.nstr(abs(b1(y1)), 12))
print('q3 values:', [mp.nstr(q3(mp.mpf(v)), 8) for v in ('0', '0.5', '1.594', '1.595', '5.031', '5.032')])
print('q4 values:', [mp.nstr(q4(mp.mpf(v)), 8) for v in ('0', '0.5', '1', '1.300', '1.301', '3.597', '3.598', '8.039', '8.040')])
yz = lambda Z: mp.sqrt(1 - 1/Z)
for Z in (mp.findroot(q3, mp.mpf('1.5945')), mp.findroot(q3, mp.mpf('5.0315'))):
    print(' q3 root z=', mp.nstr(Z, 10), ' beta2 =', mp.nstr(b2(yz(Z)), 8))
for Z in (mp.findroot(q4, mp.mpf('1.3005')), mp.findroot(q4, mp.mpf('3.5975')), mp.findroot(q4, mp.mpf('8.0395'))):
    print(' q4 root z=', mp.nstr(Z, 10), ' beta3 =', mp.nstr(b3(yz(Z)), 8))
K = mp.quad(beta, [-1, 0, 1])
print('K = int beta =', mp.nstr(K, 15), '  table 1.2069048544, diff', mp.nstr(K - mp.mpf('1.2069048544'), 4))
# total variations by quadrature
TV2 = mp.quad(lambda y: abs(b2(y)), [-1, -y1, 0, y1, 1])
print('int|b2| =', mp.nstr(TV2, 10), ' 4 sup|b1| =', mp.nstr(4*abs(b1(y1)), 10))
# ---- the bend
l1 = mp.mpf(432)/671; l2 = mp.mpf(50)/183
hL, hP, hR = mp.mpf(11)/40, mp.mpf(3)/10, mp.mpf(9)/20
cL, cP, cR = mp.mpf(151)/40, mp.mpf(22)/5, mp.mpf(53)/10
print('l1 =', mp.nstr(l1, 20), ' Cramer:', mp.nstr((hP/hL)*(cR - cP)/(cR - cL), 20))
print('l2 =', mp.nstr(l2, 20), ' Cramer:', mp.nstr((hP/hR)*(cP - cL)/(cR - cL), 20))
bb = lambda x, a, c: beta((2*x - a - c)/(c - a))
phi2 = lambda R: mp.mpf('0.01')*(bb(R, mp.mpf('4.1'), mp.mpf('4.7')) - l1*bb(R, mp.mpf('3.5'), mp.mpf('4.05')) - l2*bb(R, mp.mpf('4.85'), mp.mpf('5.75')))
brk = [mp.mpf(v) for v in ('3.5', '3.775', '4.05', '4.1', '4.4', '4.7', '4.85', '5.3', '5.75')]
print('int phi2 =', mp.nstr(mp.quad(phi2, brk), 5), ' int R phi2 =', mp.nstr(mp.quad(lambda R: R*phi2(R), brk), 5))
def phi(R):
    pts = [p for p in brk if p < R] + [R]
    return mp.quad(lambda t: (R - t)*phi2(t), pts) if len(pts) > 1 else mp.mpf(0)
def phi1(R):
    pts = [p for p in brk if p < R] + [R]
    return mp.quad(phi2, pts) if len(pts) > 1 else mp.mpf(0)
for R in ('4.415', '4.43', '4.445'):
    print(' phi(%s) = %s' % (R, mp.nstr(phi(mp.mpf(R)), 11)))
xs = mp.findroot(phi1, mp.mpf('4.43'))
print('x* =', mp.nstr(xs, 10), ' phi(x*) =', mp.nstr(phi(xs), 11), ' phi(5.75) =', mp.nstr(phi(mp.mpf('5.75')), 5))
print('max|phi1| = 0.01 l1 hL K =', mp.nstr(mp.mpf('0.01')*l1*hL*K, 10), '  0.01 hP (25/61) K =', mp.nstr(mp.mpf('0.01')*hP*25/61*K, 10))
print('phi3 bound =', mp.nstr(mp.mpf('0.01')*abs(b1(y1))/hP, 10), ' phi4 bound P lobe =', mp.nstr(mp.mpf('0.01')*mp.mpf('21.093')/hP**2, 8),
      ' L lobe =', mp.nstr(mp.mpf('0.01')*l1*mp.mpf('21.093')/hL**2, 8))
# ---- eq:bg-nk-packet, symbolic
q, f, R_, mu_, B, lv, a, ap, J, Kk = sp.symbols('q f R mu B ell_v a ap J K')
G = -f/(2*lv)
mup = -sp.Rational(2, 3)*B*lv
psiR = B/(3*R_**2*G**2)
fR = 2*mu_/R_**3 - mup/(R_**2*G)
qv = 2*a*J/f
fv = mup*J*a/(R_**2*G)
psiv = a*Kk/J + ap - 2*mu_*J*a/(R_**3*f) - (J*a/G)*B/(3*R_**2*G)
Nk = qv**2*f**2*psiR + qv**2*f*fR/2 - 3*qv*f*psiR - qv*fv/2 - 3*qv*fR/2 - psiv + psiR
pk = -(mu_*qv/R_**3)*(2 - qv*f) - a*Kk/J - ap + B*lv**2*(2 - qv*f)**2/(3*R_**2*f**2)
print('eq:bg-nk-packet residual:', sp.simplify(Nk - pk))
# region III: psi_R = f_vhat = 0, f_R = 2 mu3/R^3
psp = sp.Symbol('psip')
NkIII = q**2*f**2*0 + q**2*f*(2*mu_/R_**3)/2 - 0 - 0 - 3*q*(2*mu_/R_**3)/2 - psp + 0
print('region III N_k residual :', sp.simplify(NkIII - ((mu_*q/R_**3)*(q*f - 3) - psp)))
# kappa K^l_l product, lem:bg-slice-forms
Nkap = sp.Symbol('N_k')
kap = -Nkap/(q*sp.sqrt(2/q - f)*(2 - q*f)); Kll = 3*(q*f - 1)/(q*R_*sp.sqrt(2/q - f))
print('kappa K^l_l residual    :', sp.simplify(kap*Kll - 3*Nkap*(1 - q*f)/(q*R_*(2 - q*f)**2)))
# prop:bg-region-three-end (a), (b)
for r, note in [('2.7734', '+0.68 <= 1.8608633'), ('2.773631', '+0.68 >= 1.86143720'), ('2.7736325', '+0.68 <= 1.86144094')]:
    print(' vhat(%s)+0.68 = %s   %s' % (r, mp.nstr(vh(mp.mpf(r)) + mp.mpf('0.68'), 12), note))
print(' mu3 interval of thm:bg-margins (a) vs mu_s: upper - mu_s =', mp.nstr(mp.mpf('0.8221253') - mp.mpf('0.8221111759474543'), 6),
      ' mu_s - lower =', mp.nstr(mp.mpf('0.8221111759474543') - mp.mpf('0.8220998'), 6))
# lem:margins-shell-data (c): sum_k (|A~0_k| + 2|A~1_k|/h) <= 6.52, with the scheme's A~0, A~1 and exact Acal, Acal'
Acal = lambda v: mp.mpf('3.6')*beta((v - mp.mpf('3.75'))/mp.mpf('0.75'))
Acal1 = lambda v: mp.mpf('3.6')*b1((v - mp.mpf('3.75'))/mp.mpf('0.75'))/mp.mpf('0.75') if abs((v - mp.mpf('3.75'))/mp.mpf('0.75')) < 1 else mp.mpf(0)
hh = mp.mpf(1)/80; tot = 0; A0s = 0
for k in range(120):
    va = 3 + k*hh; vb = va + hh
    A0 = hh/2*(Acal(va) + Acal(vb)) - hh**2/12*(Acal1(vb) - Acal1(va))
    A1 = hh**2/2*Acal(vb) - hh**2/12*(Acal(vb) - Acal(va) + hh*Acal1(vb))
    tot += abs(A0) + 2*abs(A1)/hh; A0s += A0
print('sum(|A0~|+2|A1~|/h) =', mp.nstr(tot, 8), ' (<= 6.52);  sum A0~ =', mp.nstr(A0s, 8), ' int Acal = 2.7 K =', mp.nstr(mp.mpf('2.7')*K, 8))
