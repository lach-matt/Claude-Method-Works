# Check of the master potentials of thm. s15-ki (T), (V) at n = 3 from the stated equations for H_T and Omega,
# of the positivity identity 4ac - b^2 = 48 p^2 (23p - 24)(35p + 192), and of the static exponents of Steps 1-2.
import sympy as sp
r, m0, sig, kT2, kV2, p = sp.symbols('r m_0 sigma kT2 kV2 p')
t = sp.symbols('t')
f = 1 - m0/r**2
def box2(u):   # orbit-space wave operator -f^{-1} d_t^2 + d_r f d_r
    return -sp.diff(u, t, 2)/f + sp.diff(f*sp.diff(u, r), r)
def Drdot(u):  # D r . D u = g^{rr} d_r u
    return f*sp.diff(u, r)
Phi = sp.Function('Phi')(r)*sp.exp(-sp.I*sig*t)
# tensor: H = r^{-3/2} Phi; equation  box2 H + (3/r) Dr.DH - ((kT2+2)/r^2) H = 0
H = r**sp.Rational(-3, 2)*Phi
eqT = box2(H) + (3/r)*Drdot(H) - ((kT2 + 2)/r**2)*H
VT = (f/r**2)*(kT2 + 2 + sp.Rational(3, 4) + 9*m0/(4*r**2))
assert sp.simplify(eqT*r**sp.Rational(3, 2) - (box2(Phi) - VT/f*Phi)) == 0
print('V_T confirmed')
# vector: Omega = r^{3/2} Phi; equation  box2 Omega - (3/r) Dr.DOmega - ((kV2-2)/r^2) Omega = 0
Om = r**sp.Rational(3, 2)*Phi
eqV = box2(Om) - (3/r)*Drdot(Om) - ((kV2 - 2)/r**2)*Om
VV = (f/r**2)*(kV2 + 1 + sp.Rational(3, 4) - 27*m0/(4*r**2))
assert sp.simplify(eqV*r**sp.Rational(-3, 2) - (box2(Phi) - VV/f*Phi)) == 0
print('V_V confirmed')
# positivity identity
a = 624*p - 144; b = 36*p*(p - 12); c = 16*p**3 + 60*p**2
assert sp.expand(4*a*c - b**2 - 48*p**2*(23*p - 24)*(35*p + 192)) == 0
assert sp.expand(4*a*c - b**2 - 16*p**2*((624*p - 144)*(4*p + 15) - 81*(p - 12)**2)) == 0
print('4ac - b^2 identity confirmed')
# static exponents
l, q = sp.symbols('l q')
print('tensor exponents:', sp.solve(q*(q + 2) - l*(l + 2), q))
print('vector exponents of y:', sp.solve(q*(q + 4) - (l*(l + 2) - 3), q))
assert sp.expand(l*(l + 2) - 3 - (l + 3)*(l - 1)) == 0
