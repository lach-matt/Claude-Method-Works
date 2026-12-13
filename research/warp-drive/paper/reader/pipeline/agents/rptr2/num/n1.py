from fractions import Fraction as Fr
from mpmath import mp, mpf, sqrt, iv
mp.dps = 50
dh = Fr(146214, 10**15)          # delta-hat
db = Fr(194137057, 10**16)       # delta-bar
muG_up = Fr(164160217198, 10**25)
# (ii)
eK = Fr(16417, 10**18)
s = 3*eK + 2*dh + db
print('3eK+2dh+db =', float(s), s < Fr(198,10**10))
c = 3*(1-Fr(198,10**10))/dh
print('3(1-1.98e-8)/dh =', mpf(c.numerator)/c.denominator, c > Fr(20517,10**6)*10**10)
print('21*2.0517e10 =', 21*20517e6, Fr(21)*Fr(20517)*10**6 > Fr(43085)*10**7)
f1 = Fr(20517,1)*10**6/muG_up; f2 = Fr(43085)*10**7/muG_up
print('2.0517e10/muG_up =', mpf(f1.numerator)/f1.denominator, f1 > Fr(12498)*10**20)
print('4.3085e11/muG_up =', mpf(f2.numerator)/f2.denominator, f2 > Fr(26245)*10**21)
# muZ check: 2.0517e10/1.6747859e-17
f3 = Fr(20517)*10**6/Fr(16747859,10**24); print('2.0517e10/muZ_up', mpf(f3.numerator)/f3.denominator)
# N-bar constants
S = Fr(11250014687505, 10)
A = Fr(16747200000000)
lo = A + S*Fr(4260015,10000)
print('A + S*426.0015 =', float(lo), lo < Fr(4961)*10**11)
print('S*0.90258 =', float(S*Fr(90258,10**5)), S*Fr(90258,10**5) < Fr(10155)*10**8)
# 3.39e-6 and sums
nu = Fr(169,10**8)
print('2nu+nu^2 =', float(2*nu+nu*nu), 2*nu+nu*nu < Fr(339,10**8))
print('426*3.39e-6 =', float(426*Fr(339,10**8)), '2.7177*3.39e-6 =', float(Fr(27177,10**4)*Fr(339,10**8)))
print('0.90257+2.7177*3.39e-6 =', float(Fr(90257,10**5)+Fr(27177,10**4)*Fr(339,10**8)))
print('426+426*3.39e-6=', float(426+426*Fr(339,10**8)))
# rem:tr-scope values
for h in [mpf('1e-6'), mpf('4.76e-11')]:
    print('bound at', h, mpf('4.961e14') + mpf('1.0155e12')/sqrt(h))
# lem:tr-z3 (b) integrals
from mpmath import quad
gB = quad(lambda x: (1-x/2)**2/sqrt(x), [0, 0.5]) + quad(lambda x: (mpf('1.01')-x)**2/sqrt(x), [0.5, mpf('1.01')])
gP = quad(lambda x: mpf(9)/16*(mpf(11)/15-x)**2/sqrt(x), [0, mpf(11)/15])
print('half int gB =', gB/2, ' half int gP =', gP/2, ' closed gP/2 =', mpf(3)/10*(mpf(11)/15)**mpf(2.5))
print('sum =', gB/2 + gP, (gB/2+gP) < mpf('0.90257'))
print('count coef =', sqrt(mpf('1.01')) + 2*sqrt(mpf(11)/15))
# closed form gB
x0=mpf(1)/2; c1=mpf('1.01')
I1 = 2*sqrt(x0) - (mpf(2)/3)*x0**1.5 + (mpf(1)/4)*(mpf(2)/5)*x0**2.5
I2 = c1**2*2*(sqrt(c1)-sqrt(x0)) - 2*c1*(mpf(2)/3)*(c1**1.5-x0**1.5) + (mpf(2)/5)*(c1**2.5-x0**2.5)
print('closed gB/2 =', (I1+I2)/2)
# h_m stuff
hm = Fr(476,10**13); eU = Fr(14619,10**14)
print('(40/13)hm(1-5e4hm)=', float(Fr(40,13)*hm*(1-50000*hm)), Fr(40,13)*hm*(1-50000*hm) > Fr(14646,10**14))
print('3.1hm=', float(Fr(31,10)*hm), '13eU/40=', Fr(13,40)*eU, float(Fr(13,40)*eU), 'ratio', float(hm/(Fr(13,40)*eU)))
print('5hm/(1+6hm) > 4.99hm', 5*hm/(1+6*hm) > Fr(499,100)*hm, Fr(499,100)*hm > eU)
# h_c
print('h_c =', mpf(1)/1001992)
print('1.986e-34*1002001 =', mpf('1.986e-34')*1002001)
v = 3*(1-Fr(21,10**9))/Fr(199,10**30)**2
print('3(1-2.1e-8)/1.99e-28^2 =', mpf(v.numerator)/v.denominator, v > Fr(75755)*10**51)
print('sqrt(0.3168/7.57245e55)=', sqrt(mpf('0.3168')/mpf('7.57245e55')))
# N1
print(4*765000816, 22119-36)
