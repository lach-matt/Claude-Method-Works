"""RR13, l.1241-1243: Seeley constants. sin(pi s/2) = sum_l c_l s^l, eps_l = 3^-l.
Claims: sum_l c_l eps_l^-q = sin(pi 3^q/2) = (-1)^q, sum_l c_l (-eps_l^-1)^q = 1, c_Sigma = sum |c_l| = sinh(pi/2).
Ball arithmetic (python-flint arb), with a rigorous tail bound for the truncated series.
"""
import sys
from flint import arb, fmpq, ctx
ctx.prec = 2000
pi = arb.pi()

def c(l):
    # Taylor coefficient of sin(pi s/2): l odd, l = 2k+1: (-1)^k (pi/2)^l / l!
    if l % 2 == 0:
        return arb(0)
    k = (l - 1)//2
    return (-1)**k * (pi/2)**l / arb.fac_ui(l)

def tail_bound(x, L):
    # |sum_{l>=L} c_l x^l| <= sum_{l>=L} (pi|x|/2)^l / l!  <= 2 (pi|x|/2)^L / L!  once L >= pi|x|
    y = pi*abs(x)/2
    return 2*y**L/arb.fac_ui(L)

fails = 0
for q in range(0, 6):
    x = arb(3)**q
    L = 4*3**q + 400          # L well above e*pi*x/2, so the tail bound is tiny
    s1 = sum((c(l)*x**l for l in range(L)), arb(0))
    s2 = ((-1)**q)*s1         # sum_l c_l (-eps_l^-1)^q = (-1)^q sum_l c_l 3^(lq)
    tb = tail_bound(x, L)
    target1 = arb((-1)**q)
    tight = tb < arb(10)**-30 and s1.rad() < arb(10)**-30
    ok1 = tight and abs(s1 - target1) <= tb + arb(10)**-30
    ok2 = tight and abs(s2 - 1) <= tb + arb(10)**-30
    print('q=%d  L=%d  sum c_l 3^(lq) = %s  (target %d)  %s ; sum c_l(-3^l)^q = %s  %s' %
          (q, L, s1.str(15), (-1)**q, 'OK' if ok1 else 'FAIL', s2.str(15), 'OK' if ok2 else 'FAIL'))
    fails += (not ok1) + (not ok2)
cs = sum((abs(c(l)) for l in range(200)), arb(0))
okc = abs(cs - (pi/2).sinh()) < arb(10)**-50
print('c_Sigma = sum|c_l| = %s, sinh(pi/2) = %s  %s' % (cs.str(15), (pi/2).sinh().str(15), 'OK' if okc else 'FAIL'))
fails += not okc
print('%d failures' % fails)
sys.exit(1 if fails else 0)
