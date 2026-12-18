exec(open('setup.py').read())
Q=sp.expand(P.subs({k:y/e,h:eta*e}))
poly=sp.Poly(Q,e)
for d in sorted(poly.as_dict().keys()):
    print('e^',d,':',sp.factor(poly.as_dict()[d]))
U=(2+eta*y-i)*((4+eta*y-2*i)*(3+eta*y-i)+(3-2*eta)*y)
print('check U:',sp.expand(poly.as_dict()[(0,)]-U))
