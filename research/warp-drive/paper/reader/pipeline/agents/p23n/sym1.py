import sympy as sp
p,a,b,rho=sp.symbols('p a b rho',real=True)  # a=v+, b=v-
q=1-p; al=q-p
u1=al/2*a+q*b; u2=p*a-al/2*b
U2=u1**2+u2**2+rho/4
V2=a**2+b**2+rho
uv=u1*a+u2*b-rho/2
P1=2*p*a**2+2*q*b**2+rho
G=sp.expand(P1**2-8*p**2*(U2*V2+uv**2))
print(sp.collect(G,rho))
Gp=sp.Poly(G,rho)
for c in Gp.all_coeffs(): print('coef:',sp.factor(c))
