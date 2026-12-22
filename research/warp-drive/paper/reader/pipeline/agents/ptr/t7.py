exec(open('setup.py').read())
E0=sp.Rational(1,102400)
et=sp.symbols('eta')
P2=sp.expand(P.subs({k:8,e:E0}))
Q=sp.expand(P2.subs(i,2+h*tau).subs(h,et*E0))
Q=sp.expand(Q/(et*E0**2))
pq=sp.Poly(Q,tau,et)
print(pq.as_expr())
for tv in [sp.Rational(40,13)]:
    f=sp.expand(Q.subs(tau,tv)); print('at 40/13:',sp.Poly(f,et).all_coeffs()[::-1][:4])
t0=sp.Rational(40,13)-sp.Rational(3,2)*et
f=sp.expand(Q.subs(tau,t0)); print('at tau0:',[sp.nsimplify(c) for c in sp.Poly(f,et).all_coeffs()[::-1]])
