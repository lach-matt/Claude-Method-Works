"""2D model of chapter 81's leaf equation (lem:class-leaf (c), eq:class-leaf-volterra).

gamma3 = A3 dz^2 + 2 C3 r dz dr + (B3 + D3 r^2) dr^2 + B3 r^2 dphi^2 (eq:class-m3-metric), non-constant
coefficients.  A state is represented by its field H(z, r) (the H_L of lem:class-leaf-differences); its leaf
through the axis point z0 solves  H_leaf(h) = H(h(r), r),  integrated from the axis (lem:class-volterra) with
the series start h = z0 + H/(4 a_L) r^2.  sigma_L = H/2 - k_phi,  k_phi = nu^r/r + nu(log B3)/2.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

z, r, p, q = sp.symbols('z r p q', real=True)
A3 = 1 + sp.Rational(1, 5)*sp.sin(z) + sp.Rational(1, 10)*r**2
B3 = sp.Rational(11, 10) + sp.Rational(3, 20)*sp.cos(z) - sp.Rational(1, 20)*r**2
C3 = sp.Rational(1, 10) + sp.Rational(1, 20)*z
D3 = sp.Rational(1, 5) - sp.Rational(1, 10)*z
det2 = A3*(B3 + D3*r**2) - C3**2*r**2
NL = sp.sqrt(B3 + D3*r**2 + 2*C3*r*p + A3*p**2)
nuz = ((B3 + D3*r**2) + C3*r*p)/(sp.sqrt(det2)*NL)
nur = -(C3*r + A3*p)/(sp.sqrt(det2)*NL)
sqg = r*sp.sqrt(B3*det2)
Hexpr = (sp.diff(sqg*nuz, z) + sp.diff(sqg*nur, r) + sp.diff(sqg*nur, p)*q)/sqg
aL = sp.simplify(sp.diff(Hexpr, q))
bL = sp.simplify(Hexpr.subs(q, 0))
kphi = nur/r + sp.Rational(1, 2)*(nuz*sp.diff(sp.log(B3), z) + nur*sp.diff(sp.log(B3), r))
f_a = sp.lambdify((z, r, p), aL, 'numpy')
f_b = sp.lambdify((z, r, p), bL, 'numpy')
f_k = sp.lambdify((z, r, p), kphi, 'numpy')
f_vol = sp.lambdify((z, r), sqg, 'numpy')      # volume density of M3 per dz dr dphi
a0 = sp.lambdify(z, aL.subs({r: 0, p: 0}), 'numpy')
# check against lem:class-leaf (c): a_L = -det2^(1/2)/N_L^3
chk = sp.lambdify((z, r, p), aL + sp.sqrt(det2)/NL**3, 'numpy')
assert abs(chk(1.3, 0.2, 0.05)) < 1e-12

def leaf(Hfield, z0, rmax, r0=1e-4, dense=True):
    H0 = Hfield(z0, 0.0)
    c2 = H0/(4*a0(z0))
    y0 = [z0 + c2*r0**2, 2*c2*r0]
    def rhs(rr, y):
        h, pp = y
        return [pp, (Hfield(h, rr) - f_b(h, rr, pp))/f_a(h, rr, pp)]
    sol = solve_ivp(rhs, [r0, rmax], y0, method='DOP853', rtol=1e-12, atol=1e-14, dense_output=dense)
    return sol

def sigma_on(Hfield, sol, rr):
    h, pp = sol.sol(rr)
    return 0.5*Hfield(h, rr) - f_k(h, rr, pp)

H0field = lambda zz, rr: -0.8 + 0.15*zz + 0.1*rr**2
