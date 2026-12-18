from sympy import *
i,k,h,e,K,s,v=symbols('iota kappa h e K s v')
def Pmat(iota,kap,hh,ee,vv=Rational(1,2)):
    return Matrix([[hh*(kap-iota**2+2*iota)-2*vv*(iota-2), 2*(iota-2), 2*kap],
                   [2*ee*(iota+1), hh*(kap+3-iota**2+2*iota)+2*ee*vv*(iota+1)-4*vv*(iota-2), -2*kap*(hh+vv)],
                   [-2*ee, -2*(ee*vv+hh), hh*(kap-1-iota**2+2*iota)-2*vv*(iota-3)]])
P=expand(Pmat(i,k,h,e).det())
E0=Rational(1,102400)
H0=Rational(1,10**6)
PE=expand(P.subs(e,E0))
