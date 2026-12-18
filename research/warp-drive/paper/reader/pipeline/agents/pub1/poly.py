# The sextic 64e18*P_l(iota) = sum pi_k(kappa) iota^k (table sec:tab-a-sextic), and C at h=1e-6
from fractions import Fraction as F
import sympy as sp

def pis(k):  # k = kappa (int)
    return [64*k**3 + 2322999247*k**2 + 5157998188999183*k + 1536019389993366000000,
            -255998991*k**2 - 3218988513000625*k - 2047993994985531001634,
            -192*k**2 + 319992327003268*k + 895982956005094002579,
            511997982*k - 127994763015010999375,
            192*k - 319994650002515,
            -255998991,
            -64]   # coefficient of iota^0..iota^6

def check_det():
    i, kap = sp.symbols('iota kappa')
    h = sp.Rational(1,10**6); e = sp.Rational(1,102400); v = sp.Rational(1,2)
    M = sp.Matrix([[h*(kap - i**2 + 2*i) - 2*v*(i-2), 2*(i-2), 2*kap],
                   [2*e*(i+1), h*(kap+3-i**2+2*i) + 2*e*v*(i+1) - 4*v*(i-2), -2*kap*(h+v)],
                   [-2*e, -2*(e*v+h), h*(kap-1-i**2+2*i) - 2*v*(i-3)]])
    P = sp.expand(M.det()*64*10**18)
    k = sp.symbols('k')
    tab = sum(c*i**j for j,c in enumerate(pis(k)))
    print('det minus table:', sp.expand(P - tab.subs(k,kap)))
    # C
    C = -h**2*i**3 + h*(2*h + 2*e*v - 6*v)*i**2 + (3*h**2 + 2*e*h*v + 12*h*v + 4*e*(1+v**2) - 8*v**2)*i + 6*h*v + 4*e*(1+v**2) + 16*v**2
    P0 = sp.expand(M[:2,:2].det().subs(kap,0))
    print('P0 + (i-2)C:', sp.expand(P0 + (i-2)*C))
    Cint = sp.Poly(sp.expand(C*102400*10**12), i)
    print('C int coeffs (high->low):', Cint.all_coeffs())

if __name__ == '__main__':
    check_det()
