import sympy as sp
p,q,a,b,rho=sp.symbols('p q a b rho',positive=True)
a,b=sp.symbols('a b',real=True)
al=q-p
u1=al/2*a+q*b; u2=p*a-al/2*b
U2=u1**2+u2**2+(p+q)**2*rho/4
V2=a**2+b**2+rho
uv=u1*a+u2*b-(p+q)*rho/2
P1=2*p*a**2+2*q*b**2+(p+q)*rho
K=(p**2+q**2)/(4*p*q)
D=sp.expand(16*p**2*q**2*(K**2*P1**2-(U2*V2+uv**2)/2))
print(sp.factor(D))
c2,c1,c0=sp.Poly(D,rho).all_coeffs()
print('c2',sp.factor(c2));print('c1',sp.factor(c1));print('c0',sp.factor(c0))
Q0=sp.cancel(c0/(4*(a*p-b*q)**2))
A0=sp.Poly(Q0,a,b).coeff_monomial(a**2);B0=sp.Poly(Q0,a,b).coeff_monomial(a*b);C0=sp.Poly(Q0,a,b).coeff_monomial(b**2)
print('A0',sp.factor(A0),'C0',sp.factor(C0),'disc0 4AC-B^2',sp.factor(sp.expand(4*A0*C0-B0**2)))
c1q=sp.expand(c1/4)
A1=sp.Poly(c1q,a,b).coeff_monomial(a**2);B1=sp.Poly(c1q,a,b).coeff_monomial(a*b);C1=sp.Poly(c1q,a,b).coeff_monomial(b**2)
print('A1',sp.factor(A1),'C1',sp.factor(C1),'disc1',sp.factor(sp.expand(4*A1*C1-B1**2)))
# sqrt route: c1 >= -2 sqrt(c0 c2)? check whether D is psd in rho via c1>=0
