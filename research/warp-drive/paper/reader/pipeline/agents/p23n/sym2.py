import sympy as sp
p,a,b,rho=sp.symbols('p a b rho',real=True)
exec(open('sym1.py').read().split("G=sp.expand")[0].split("p,a,b,rho=")[1].split('\n',1)[1])
G=sp.expand(P1**2-8*p**2*(U2*V2+uv**2))
c2,c1,c0=sp.Poly(G,rho).all_coeffs()
c0=sp.expand(c0/4); c1=sp.expand(c1/4)
print('c0/4 factor:',sp.factor(c0))
print('c1/4 factor:',sp.factor(c1))
# try c0 = (x a^2 + y ab + z b^2)^2 + rest ?
# discriminant of c1 as quadratic form in a,b
A1=c1.coeff(a,2).subs(b,0); B1=sp.expand(c1).coeff(a,1).coeff(b,1); C1=c1.coeff(b,2).subs(a,0)
print('A1',sp.factor(A1),'B1',sp.factor(B1),'C1',sp.factor(C1))
print('4A1C1-B1^2',sp.factor(sp.expand(4*A1*C1-B1**2)))
