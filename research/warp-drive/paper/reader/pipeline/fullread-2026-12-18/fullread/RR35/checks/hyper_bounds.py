"""RR35: lem:own-self-similar (energy bound), prop:own-transfer T(l), rem:own-low-weight T_(3/2)(l). mpmath, 40 digits."""
from mpmath import mp, mpf, sqrt, pi, gamma, rgamma, exp, quad
mp.dps = 150   # the alternating series for large l cancel heavily
def H(A, B, C, z, N=6000):
    term, tot = mpf(1), mpf(1)
    for k in range(N):
        term *= (A + k)*(B + k)/((C + k)*(k + 1))*z
        tot += term
        if term == 0 or (k > 50 and abs(term) < mpf(10)**(-155)*abs(tot)):
            break
    return tot
# energy bound |phi| <= exp((2c-1)/6) on [0, 3/4] when kappa^2 = (l+1)^2 - (p-1)^2 > 0
worst = 0
for p in [mpf(2), mpf(5)/2, mpf(3), mpf(7)/2, mpf(4), mpf(5), mpf(6)]:
    c = p - mpf(1)/2
    bound = exp((2*c - 1)/6)
    for l in range(0, 61):
        if (l + 1)**2 - (p - 1)**2 <= 0:
            continue
        for k in range(0, 76):
            y = mpf(k)/100
            val = abs(H(p + l, p - l - 2, c, y))
            worst = max(worst, val/bound)
print('max |2F1|/exp((2c-1)/6) over p in {2,..,6}, l <= 60, y in [0,3/4]:', mp.nstr(worst, 8), '(<= 1 claimed)')
# integral of (16/3)(2c-1)(2y-1) over [1/2, 3/4] equals (2c-1)/3
cc = mpf(7)/3
print('integral check:', quad(lambda y: mpf(16)/3*(2*cc - 1)*(2*y - 1), [mpf(1)/2, mpf(3)/4]), (2*cc - 1)/3)
print('min of y(1-y) on [1/2,3/4] = 3/16 -> 1/(y(1-y)) <= 16/3')
# derivative growth (1+l)^(2i): print ratio sup|d^i 2F1|/(1+l)^(2i) for p = 5/2
for i in range(0, 4):
    rat = []
    for l in [5, 10, 20, 40, 80]:
        p = mpf(5)/2
        A, B, C = p + l, p - l - 2, p - mpf(1)/2
        coef = mpf(1)
        for n in range(i):
            coef *= (A + n)*(B + n)/(C + n)
        sup = max(abs(coef*H(A + i, B + i, C + i, mpf(k)/100)) for k in range(0, 76))
        rat.append(mp.nstr(sup/(1 + l)**(2*i), 4))
    print('p=5/2, i =', i, ': sup|d_y^i 2F1|/(1+l)^(2i) for l = 5,10,20,40,80:', rat)
# T(l) and T_(3/2)(l): Gauss's second summation theorem
print('T(l) = 2F1(5/2+l, 1/2-l; 2; 1/2) vs sqrt(pi)/(Gamma((2l+7)/4) Gamma((3-2l)/4)):')
for l in range(0, 13):
    lhs = H(mpf(5)/2 + l, mpf(1)/2 - l, mpf(2), mpf(1)/2)
    rhs = sqrt(pi)*rgamma((2*l + mpf(7))/4)*rgamma((3 - 2*mpf(l))/4)
    print('  l =', l, mp.nstr(lhs, 15), mp.nstr(rhs, 15), 'diff', mp.nstr(abs(lhs - rhs), 3))
print('T_(3/2)(l) = 2F1(3/2+l, -1/2-l; 1; 1/2) vs sqrt(pi)/(Gamma((l+5/2)/2) Gamma((1/2-l)/2)):')
for l in range(0, 13):
    lhs = H(mpf(3)/2 + l, -mpf(1)/2 - l, mpf(1), mpf(1)/2)
    rhs = sqrt(pi)*rgamma((l + mpf(5)/2)/2)*rgamma((mpf(1)/2 - l)/2)
    print('  l =', l, mp.nstr(lhs, 15), mp.nstr(rhs, 15), 'diff', mp.nstr(abs(lhs - rhs), 3))
