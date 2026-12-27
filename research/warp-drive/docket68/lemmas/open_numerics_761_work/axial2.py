import sympy as sp, numpy as np
R,j,s,c,M=sp.symbols('R j s c M',positive=True); q=sp.sqrt(c)
f=1-M/R**2+c/R**4; A=sp.sqrt(f); d=lambda e:A*sp.diff(e,R)       # d/dx with dr/dx=A outside (A^2=f)
Qf,Hf=sp.Function('Q')(R),sp.Function('H')(R); D=lambda e:f*sp.diff(e,R)  # d/dx*
W=A; Sx=sp.sqrt(R)*Qf/A; a=Hf/sp.sqrt(R); St=A**2/s*(d(Sx)+Sx*W/R+Sx*d(A)/A)
ex=(s**2*Sx-s*d(St)+2*s*St*W/R)/(2*A**2)-2*sp.sqrt(3)*q*s*a/(A*R**3)+((j**2-4*W**2)/(2*R**2)-2*c/R**6-d(W)/R-d(A)*W/(A*R))*Sx
em=sp.sqrt(3)*q*(d(St)-s*Sx)/(A*R**3)-2*sp.sqrt(3)*q*St*W/(A*R**4)-j**2*a/R**2-s**2*a/A**2+d(d(a))+W*d(a)/R+d(A)*d(a)/A
e1=sp.expand(sp.simplify(-ex*2*A**3/sp.sqrt(R)))        # Q'' - s^2 Q - V11 Q - ... 
v1=sp.simplify(sp.expand(D(D(Qf)))-e1-0*Qf); v1=sp.expand(sp.simplify(v1)); print('Q**-row: ',sp.factor(sp.simplify(v1.coeff(Qf))),'| H:',sp.simplify(v1.coeff(Hf)),'| left',sp.simplify(v1-v1.coeff(Qf)*Qf-v1.coeff(Hf)*Hf))
# remove St', using ex: d(St)-s Sx-2 St W/R = [..]
B=(d(St)-s*Sx-2*St*W/R); Bs=(2*A**2/s)*((-2*sp.sqrt(3)*q*s*a/(A*R**3))+((j**2-4*W**2)/(2*R**2)-2*c/R**6-d(W)/R-d(A)*W/(A*R))*Sx)
em2=em-sp.sqrt(3)*q/(A*R**3)*B+sp.sqrt(3)*q/(A*R**3)*Bs
v2=sp.expand(sp.simplify(D(D(Hf))-sp.expand(em2*A**2*sp.sqrt(R)))); print('H-row: ',sp.factor(sp.simplify(v2.coeff(Hf))),'| Q:',sp.simplify(v2.coeff(Qf)),'| left',sp.simplify(v2-v2.coeff(Qf)*Qf-v2.coeff(Hf)*Hf))
