"""Interval evaluation of the constants of the (X),(T) file. mpmath.iv, 60 digits.
Every quantity printed as an enclosure [lo, hi]; the text rounds outward."""
from mpmath import iv, mpf
iv.dps = 60

def I(x):
    return iv.mpf(x)

def v_of_r(r):
    r = I(r)
    return 2*(r-10) + iv.log(11*(r-1)/(9*(r+1)))

def f(r):
    r = I(r)
    return 1 - 1/r**2

# enclosures of r_s, r_e by bisection on rationals
from fractions import Fraction as F
def root(target, lo, hi, n=80):
    lo, hi = F(lo), F(hi)
    for _ in range(n):
        mid = (lo+hi)/2
        val = v_of_r(iv.mpf(mid.numerator)/mid.denominator)
        t = iv.mpf(target.numerator)/target.denominator
        if val.b < t.a:
            lo = mid
        elif val.a > t.b:
            hi = mid
        else:
            break
    return lo, hi

rs_lo, rs_hi = root(F(1,2), 10, 11)
re_lo, re_hi = root(F(7,2), 11, 12)
print('r_s in', float(rs_lo), float(rs_hi))
print('r_e in', float(re_lo), float(re_hi))
# use rational bounds with 12 digits
rsL, rsU = F('10.24756039'), F('10.24756040')
reL, reU = F('11.73508635'), F('11.73508636')
for (a,t) in ((rsL,F(1,2)),(rsU,F(1,2)),(reL,F(7,2)),(reU,F(7,2))):
    print('v(',float(a),') =', v_of_r(iv.mpf(a.numerator)/a.denominator), 'target', t)
rs = iv.mpf([str(rsL), str(rsU)])
re = iv.mpf([str(reL), str(reU)])
print('rs', rs, 're', re)
f10 = I('0.99')
e2W_lo = f(rs)/(2*f10)   # at r_s
e2W_hi = f(re)/(2*f10)   # at r_e
print('e^{2W} at r_s', e2W_lo, ' at r_e', e2W_hi)
eWm = iv.sqrt(e2W_lo); eWp = iv.sqrt(e2W_hi)
print('e^W_- ', eWm, ' e^W_+', eWp, ' ratio', eWp/eWm)
ell = (re-rs)/2
print('2 ell', 2*ell, ' 2 ell^2', 2*ell**2)
print('dvW max 1/(2 rs^3)', 1/(2*rs**3))
print('(3/2) rho_v max: 3 f(re)/(4 rs)', 3*f(re)/(4*rs), ' crude 3/(4rs)', 3/(4*rs))
rsm32 = 1/(rs*iv.sqrt(rs))
print('r_s^{-3/2}', rsm32)
hp = (I(2)/3)**(I(3)/2)
print('max|h\'| = (2/3)^{3/2}', hp, ' sqrt2+2hp', iv.sqrt(2)+2*hp)

res = {}
for seed, lam, Wbar in ((1, I(1), I('1.99e-3')), (2, 1/iv.sqrt(10), I('8.55e-4'))):
    twol2 = I('1.1064'); twol = I('1.4876'); reU_ = I('11.7351')
    Xb = twol2*Wbar*reU_/(1-twol2*Wbar)
    Xbp = twol*Wbar*(reU_+Xb)
    Theta = iv.sqrt(I(9)/8*Wbar)
    phib = lam/2*rsm32
    pb = (iv.sqrt(2)+2*hp)*phib
    fp = f(re)
    fbar = fp*(Xbp/rs + Xb/rs**2 + Theta*(1 + Xb/rs + pb))
    zeta = 2*iv.exp(2*phib/3)*3*fbar/rs
    dvW = 1/(2*rs**3)
    k1a = iv.sqrt(2)*iv.sqrt(dvW**2 + e2W_hi*zeta**2)
    k1b = 3*f(re)/(4*rs)
    K1 = k1a + k1b
    e3K = iv.exp(3*K1)
    thrT = 3*(eWp/eWm)*3*e3K/rs     # (T): thrT * eps_R < kappa_m
    thrX = (I(9)/2)*(eWp/eWm)*e3K/rs
    print('--- seed', seed)
    print(' Xbar', Xb, " Xbar'", Xbp)
    print(' Theta', Theta, ' phibar', phib, ' pbar', pb)
    print(' terms: Xbp/rs', Xbp/rs, ' Xb/rs^2', Xb/rs**2, ' Theta', Theta, ' cross', Theta*(Xb/rs+pb))
    print(' fbar', fbar)
    print(' zetabar(7/2)', zeta)
    print(' sqrt2 sqrt(dvW^2+e2W zeta^2)', k1a)
    print(' (3/2)rho_v', k1b)
    print(' K1bar', K1, ' e^{3K1}', e3K)
    print(' (T) factor c_R:', thrT, ' threshold eps_R < kappa_m *', 1/thrT)
    print(' (X) factor:', thrX, ' eps_R <', 1/thrX)
    # general case constant at eps0 <= 1/8
    e0 = I(1)/8
    cgen = iv.sqrt(2)/iv.sqrt(1-e0)/eWm * I(3)/2*(1+2*e0)*(iv.sqrt(5)+2*e0)*e2W_hi*3*e3K
    print(' general (T) constant (eps0<=1/8):', cgen)
    e0 = I(1)/1000
    cgen2 = iv.sqrt(2)/iv.sqrt(1-e0)/eWm * I(3)/2*(1+2*e0)*(iv.sqrt(5)+2*e0)*e2W_hi*3*e3K
    print(' general (T) constant (eps0<=1/1000):', cgen2)
    res[seed] = (K1, thrT)
