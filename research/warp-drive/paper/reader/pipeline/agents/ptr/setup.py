import sympy as sp
i,h,e,k,v,x,eta,y,t,tau=sp.symbols('iota h e kappa v x eta y t tau')
def Nl(kap,hh,ee,vv):
    return sp.Matrix([[hh*(kap-i**2+2*i)-2*vv*(i-2), 2*(i-2), 2*kap],
                      [2*ee*(i+1), hh*(kap+3-i**2+2*i)+2*ee*vv*(i+1)-4*vv*(i-2), -2*kap*(hh+vv)],
                      [-2*ee, -2*(ee*vv+hh), hh*(kap-1-i**2+2*i)-2*vv*(i-3)]])
P=sp.expand(Nl(k,h,e,sp.Rational(1,2)).det())
