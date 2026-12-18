exec(open('base.py').read())
tau,y=sp.symbols('tau y')
e0=sp.Rational(1,102400)
qq=2*i**2-(10+3*x)*i+(4+x)*(3+x)+(3-2*eta)*x/eta
U=(2+x-i)*qq
# A4: Q = P_2(2+tau h)/(h e)
Qfull=sp.expand(((U+e*F).subs(i,2+tau*h).subs(x,8*h))/(h*e))
Qfull=sp.expand(Qfull.subs(e,h/eta))
Q0=120-39*tau+eta*(2*tau**2-11*tau-40)
Qh=sp.expand(sp.cancel((Qfull-Q0)/h))
print('Q_h polynomial in tau,eta,h:',sp.Poly(Qh,tau,eta,h).total_degree(), len(sp.Poly(Qh,tau,eta,h).terms()))
print('Q_h =',sp.collect(Qh,[h]))
Qhbar=majfun(Qh,(tau,eta,h))
print('|Q_h| <= ',Qhbar(Fr(31,10),ETA0,H0))
# A1: F(2+y)/y with x=eta y
F2y=sp.expand(sp.cancel(F.subs(i,2+y).subs(x,eta*y)/y))
pos=sum(c*m for m,c in zip([sp.Mul(*[v**p for v,p in zip((y,eta,h),mm)]) for mm,_ in terms(F2y,(y,eta,h))],[cc for _,cc in terms(F2y,(y,eta,h))]) if c>0)
# bound positive part
T=terms(F2y,(y,eta,h))
posb=arb(0)
for (a,b,c),co in T:
    if co>0: posb+=A(co)*A(Fr(15,100))**a*A(ETA0)**b*A(H0)**c
print('F(2+y)/y: constant term',[co for (a,b,c),co in T if a==b==c==0],' positive part <=',posb)
# A2: |F(a)| with x<=0.01536
Fa=sp.expand(F.subs(i,(10+3*x)/4))
print('|F(a)| <=',majfun(Fa,(x,eta,h))(Fr(1536,100000),ETA0,H0))
# A3: |F(3-y/2)| <= 8 eta + c y + ...
F3=sp.expand(F.subs(i,3-y/2).subs(x,eta*y))
T3=terms(F3,(y,eta,h))
b_eta=arb(0); b_y=arb(0); b_rest=arb(0)
for (a,b,c),co in T3:
    t=abs(co)
    if a==0 and c==0: b_eta+=A(t)*A(ETA0)**(b-1) if b>=1 else 0; 
    elif a>=1: b_y+=A(t)*A(Fr(15,100))**(a-1)*A(ETA0)**b*A(H0)**c
    else: b_rest+=A(t)*A(ETA0)**b*A(H0)**c
print('F(3-y/2) terms without y and h:',[(m,co) for m,co in T3 if m[0]==0 and m[2]==0])
print('|F(3-y/2)| <= eta*',b_eta,' + y*',b_y,' + ',b_rest)
