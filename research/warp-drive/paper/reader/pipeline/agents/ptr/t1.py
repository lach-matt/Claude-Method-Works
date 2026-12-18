exec(open('setup.py').read())
# check h=0
P0=sp.factor(P.subs(h,0)); print('h=0:',P0)
# derivative at (2,0)
dP_h=sp.diff(P,h).subs({h:0,i:2}); dP_i=sp.diff(P,i).subs({h:0,i:2})
c=sp.simplify(-dP_h/dP_i); print('c(kappa)=',sp.factor(c))
print('c at kappa=8, e=1/102400:', c.subs({k:8,e:sp.Rational(1,102400)}), float(c.subs({k:8,e:sp.Rational(1,102400)})))
