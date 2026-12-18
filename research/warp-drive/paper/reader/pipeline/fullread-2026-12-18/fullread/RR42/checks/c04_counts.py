"""RR42 check 4: the integrals and counts of lem:tr-z3 (b), prop:tr-lambda (c), def:tr-flat-excess,
prop:tr-flat-lambda (c), prop:tr-measure, prop:tr-fail, prop:tr-mu-small, prop:tr-eps, thm:tr-transfer (ii),
rem:tr-scope, rem:tr-flat-scope; exact rationals where the integrals have closed forms, mpmath at 50 digits else."""
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps = 50

def show(label, val, claim, kind='<'):
    ok = {'<': val < claim, '<=': val <= claim, '>': val > claim, '>=': val >= claim}[kind]
    vv = mp.mpf(val.numerator)/val.denominator if isinstance(val, Fr) else mp.mpf(val)
    print(('OK  ' if ok else 'BAD ') + f'{label}: {mp.nstr(vv, 15)} {kind} {claim}')

# ---- lem:tr-z3 (b): (1/2) int_0^inf g(x) x^(-1/2) dx
c = mp.mpf(11)/15
IB = mp.quad(lambda X: (1 - X/2)**2/mp.sqrt(X), [0, 0.5]) + mp.quad(lambda X: (mp.mpf('1.01') - X)**2/mp.sqrt(X), [0.5, mp.mpf('1.01')])
IP = mp.mpf(9)/16*mp.quad(lambda X: (c - X)**2/mp.sqrt(X), [0, c])
show('half int g_B', IB/2, mp.mpf('0.626246'))
show('half int g_P', IP/2, mp.mpf('0.138158'))
show('0.626246 + 2*0.138158', mp.mpf('0.626246') + 2*mp.mpf('0.138158'), mp.mpf('0.90257'))
show('sqrt(1.01) + 2 sqrt(11/15)', mp.sqrt(mp.mpf('1.01')) + 2*mp.sqrt(c), mp.mpf('2.7177'))
# closed form check of the g_P integral: (3/5) c^(5/2)/2
print('   g_P closed form (3/10)c^(5/2) =', mp.nstr(mp.mpf(3)/10*c**mp.mpf(2.5), 20))
# ---- prop:tr-lambda (c)
K = Fr('1125001468750.5')
show('sum bound const 426 + 3.39e-6*426', 426 + Fr('3.39e-6')*426, Fr('426.0015'))
show('h^-1/2 coeff 0.90257 + 3.39e-6*2.7177', Fr('0.90257') + Fr('3.39e-6')*Fr('2.7177'), Fr('0.90258'))
show('N-bar const', Fr('1.67472e13') + K*Fr('426.0015'), Fr('4.961e14'))
show('N-bar coeff', K*Fr('0.90258'), Fr('1.0155e12'))
# rem:tr-scope values of the bound
hm = Fr('4.76e-11')
show('bound at h=1e-6', 4.961e14 + 1.0155e12*1000, 1.512e15)
show('bound at h_m', mp.mpf('4.961e14') + mp.mpf('1.0155e12')/mp.sqrt(mp.mpf('4.76e-11')), mp.mpf('1.477e17'))
# ---- def:tr-flat-excess / prop:tr-flat-lambda (c)
print('59,377,257 + 3,623,813,354 =', 59377257 + 3623813354)
IfB = mp.quad(lambda X: (1 - X/2)/mp.sqrt(X), [0, 0.5]) + mp.quad(lambda X: (mp.mpf('1.01') - X)/mp.sqrt(X), [0.5, mp.mpf('1.01')])
IfP = mp.mpf(3)/4*mp.quad(lambda X: (c - X)/mp.sqrt(X), [0, c])
show('half int f_B', IfB/2, mp.mpf('0.728547'))
show('half int f_P', IfP/2, mp.mpf('0.313995'))
print('   f_P closed form c^(3/2)/2 =', mp.nstr(c**mp.mpf(1.5)/2, 20))
show('426*3000002.5834', Fr('426')*Fr('3000002.5834'), 1278001101)
show('3000002.5834*1.356537', Fr('3000002.5834')*Fr('1.356537'), Fr('4069614.6'))
show('const 59377683+1278001101', 59377683 + 1278001101, Fr('1.33738e9'))
show('coeff 2.7177 + 4069614.6', Fr('2.7177') + Fr('4069614.6'), Fr('4.0697e6'))
show('flat bound at h=1e-6', Fr('1.33738e9') + Fr('4.0697e6')*1000, Fr('5.408e9'))
show('flat bound at h_m', mp.mpf('1.33738e9') + mp.mpf('4.0697e6')/mp.sqrt(mp.mpf('4.76e-11')), mp.mpf('5.913e11'))
# ---- prop:tr-measure
eU = mp.mpf('1.4619e-10')
sB = 1/mp.sqrt(mp.mpf('0.9899')) + 2*(mp.sqrt(mp.mpf('48.9899')) - mp.sqrt(mp.mpf('0.9899')))
show('J_B integral bound', sB, mp.mpf('13.014'))
sB_exact = sum(1/mp.sqrt(n - mp.mpf('2.0101')) for n in range(3, 52))
print('   (direct sum', mp.nstr(sB_exact, 10), ')')
show('L_n factor B: 1/(1-1/(1000*sqrt(.9899)))', 1/(1 - 1/(1000*mp.sqrt(mp.mpf('0.9899')))), mp.mpf('1.0011'))
show('J_B length / eps', 2/mp.mpf('0.98')*mp.mpf('1.0011e-3')*mp.mpf('13.014'), mp.mpf('0.02659'))
sP = 1/mp.sqrt(mp.mpf('0.3999')) + mp.mpf(3)/2*(mp.sqrt(mp.mpf('64.3999')) - mp.sqrt(mp.mpf('0.3999')))
show('J_P integral bound', sP, mp.mpf('12.671'))
print('   (direct sum', mp.nstr(sum(1/mp.sqrt(mp.mpf(4)*n/3 - mp.mpf('3.6001')) for n in range(3, 52)), 10), ')')
show('L_n factor P', 1/(1 - 1/(1000*mp.sqrt(mp.mpf('0.3999')))), mp.mpf('1.0016'))
show('J_P length / eps', 5*mp.mpf('1.0016e-3')*mp.mpf('12.671'), mp.mpf('0.06346'))
sv = 1 + 2*(mp.sqrt(48) - 1)
show('J_v integral bound', sv, mp.mpf('12.857'))
show('J_v length / eps', 2/mp.mpf('0.99')*mp.mpf('1.0011e-3')*mp.mpf('12.857'), mp.mpf('0.02601'))
tot = mp.mpf('0.02659') + mp.mpf('0.06346') + mp.mpf('0.02601')
show('total/eps', tot, mp.mpf('0.1161'))
show('total', mp.mpf('0.1161')*eU, mp.mpf('1.698e-11'))
show('1.7e-5 * (1e-6 - h_m)', mp.mpf('1.7e-5')*(mp.mpf('1e-6') - mp.mpf('4.76e-11')), mp.mpf('1.698e-11'), '>')
# radii of the I-sets for J_P
for n in (3, 4, 17, 18, 51):
    xn = mp.mpf(4*n - 10)/3
    rho = mp.mpf(1)/20 if xn <= 20 else mp.mpf(1)/5
    print(f'   n={n}: x_n={mp.nstr(xn, 8)}, I = ({mp.nstr(xn - 4*(rho + eU)/3, 8)}, {mp.nstr(xn + 4*(rho + eU)/3, 8)})')
# J_v: (l+1)^2 > (n-1)^2 + 1e6(n-3) - 2e-4
for n in (4, 51):
    lhs = (n - 1 - eU)**2 + (n - 3 - eU)*mp.mpf(10)**6
    print(f'   n={n}: (n-1-e)^2 + 1e6(n-3-e) - [(n-1)^2 + 1e6(n-3)] =', mp.nstr(lhs - ((n - 1)**2 + mp.mpf(10)**6*(n - 3)), 8))
# ---- prop:tr-fail
print('h_c =', mp.nstr(1/mp.mpf(1001992), 12), '; (l+1)^2-(n-1)^2 =', 1001**2 - 9)
show('3(1-2.1e-8)/(1.45e-19)^2', 3*(1 - mp.mpf('2.1e-8'))/mp.mpf('1.45e-19')**2, mp.mpf('1.4268e38'), '>')
show('1.447e-25 * 1002001', mp.mpf('1.447e-25')*1002001, mp.mpf('1.45e-19'))
show('5*1.45e-19', 5*mp.mpf('1.45e-19'), mp.mpf('1e-18'))
show('1e-18 + dbar', mp.mpf('1e-18') + mp.mpf('1.94137057e-8'), mp.mpf('2.1e-8'))
# ---- prop:tr-mu-small and prop:tr-flat-lower (b)
print('390*392 =', 390*392, ' y =', mp.nstr(mp.mpf(152880)/102400, 8), ' x(1e-6) =', 152880e-6, ' x(5e-7) =', 152880*5e-7,
      ' 2+3x/2 at 5e-7 =', 2 + 1.5*152880*5e-7)
# ---- prop:tr-eps
h_m = mp.mpf('4.76e-11')
show('(40/13)h_m(1-5e4 h_m)', mp.mpf(40)/13*h_m*(1 - 5*10**4*h_m), mp.mpf('1.4646e-10'), '>')
show('3.1 h_m (printed as an equality; exact)', Fr(31,10)*Fr('4.76e-11'), Fr('1.4756e-10'), '<=')
assert Fr(31,10)*Fr('4.76e-11') == Fr('1.4756e-10')
show('5h_m/(1+6h_m) vs 4.99 h_m', 5*h_m/(1 + 6*h_m), 4.99*h_m, '>')
show('13 eps/40', 13*eU/40, mp.mpf('4.751175e-11'), '<=')
print('   (h_m - 13eps/40)/(13eps/40) =', mp.nstr((h_m - 13*eU/40)/(13*eU/40), 6))
# ---- thm:tr-transfer (ii)
dhat = mp.mpf('1.46214e-10'); dbar = mp.mpf('1.94137057e-8'); muG = mp.mpf('1.6417e-14')
show('3 muG + 2 dhat + dbar', 3*muG + 2*dhat + dbar, mp.mpf('1.98e-8'))
show('3(1-1.98e-8)/dhat', 3*(1 - mp.mpf('1.98e-8'))/dhat, mp.mpf('2.0517e10'), '>')
show('21*2.0517e10', 21*mp.mpf('2.0517e10'), mp.mpf('4.3085e11'), '>=')
muGup = mp.mpf('1.64160217198e-14')
show('2.0517e10/muG', mp.mpf('2.0517e10')/muGup, mp.mpf('1.2498e24'), '>')
show('4.3085e11/muG', mp.mpf('4.3085e11')/muGup, mp.mpf('2.6245e25'), '>')
# ---- prop:tr-flat-lower (a): m <= eps_U
show('3*1.4619e-10 + 2dhat + dbar', 3*eU + 2*dhat + dbar, mp.mpf('2.02e-8'))
show('3(1-2.02e-8)/dhat', 3*(1 - mp.mpf('2.02e-8'))/dhat, mp.mpf('2.0517e10'), '>')
# ---- paragraph after prop:tr-mu-small: 0.3168 h^-2 > 1.42556e38 for h <= 4.71e-20
show('0.3168/(4.71e-20)^2', mp.mpf('0.3168')/mp.mpf('4.71e-20')**2, mp.mpf('1.42556e38'), '>')
# ---- lem:tr-slopes (c)
k = 999*1001
show('((k+1)-2501)/1.0001 - 0.99k at l=999', (k + 1 - 2501)/mp.mpf('1.0001') - mp.mpf('0.99')*k, 0, '>')
# ---- thm:tr-flat: J_* = ceil(5/d1) + 2 with 1/d1 < 3000002.5834
print('5*3000002.5834 =', 5*Fr('3000002.5834'))
