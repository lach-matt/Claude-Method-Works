exec(open('poly.py').read())
F=sp.expand(E1+h*E2+h**2*E3)
# check dP/dh at fixed kappa = kappa*[q+(2+x-i)(5+2x-3i)+e F_x] + Ftilde_eta, with x=h kappa, eta=h/e
Fx=sp.diff(F,x)
Fe=sp.diff(E1,eta)+e*E2+h*sp.diff(E2,eta)+2*e*h*E3+h**2*sp.diff(E3,eta)
lhs=sp.diff(P,h)
qq=2*i**2-(10+3*x)*i+(4+x)*(3+x)+(3-2*eta)*x/eta
rhs=k*(qq+(2+x-i)*(5+2*x-3*i)+e*Fx)+Fe
d=sp.simplify(sp.expand((rhs).subs({x:h*k,eta:h/e})-lhs))
print('derivative identity residual:',d)
# also the h-dependence check: F depends on h only via explicit h, eta: when substituting eta=h/e, does Fe capture d/deta of e*F at fixed x (with h=e*eta)?
