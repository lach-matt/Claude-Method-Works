import sympy as sp
i,h,e,k,x,eta,y,t,tau=sp.symbols('iota h e kappa x eta y t tau')
def Nl(kap,hh,ee,vv):
    return sp.Matrix([[hh*(kap-i**2+2*i)-2*vv*(i-2), 2*(i-2), 2*kap],
                      [2*ee*(i+1), hh*(kap+3-i**2+2*i)+2*ee*vv*(i+1)-4*vv*(i-2), -2*kap*(hh+vv)],
                      [-2*ee, -2*(ee*vv+hh), hh*(kap-1-i**2+2*i)-2*vv*(i-3)]])
P=sp.expand(Nl(k,h,e,sp.Rational(1,2)).det())
q=2*i**2-(10+3*x)*i+(4+x)*(3+x)+(3-2*eta)*x/eta
U=(2+x-i)*q
E1=(5*i**3-20*i**2+5*i+30)+x*(-9*i**2+15*i-3)+x**2*(i-1)+eta*(-5*i**4+33*i**3-71*i**2+45*i+10)+eta*x*(8*i**3-32*i**2+33*i+1)+eta*x**2*(-3*i**2+6*i-2)
E2=6*i**4-19*i**3+6*i**2+21*i-10+x*(-2*i**3+4*i**2-i-1)+eta*(-4*i**5+25*i**4-49*i**3+21*i**2+21*i-6)+eta*x*(3*i**4-12*i**3+12*i**2-3)
E3=-i*(i-2)*(i-1)**2*(i+1)*(eta*i-3*eta-1)
EE=e*(E1+h*E2+h**2*E3)
