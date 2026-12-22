exec(open('base.py').read())
e=A(E0)
# C: T disc |iota-a|=2/5, x<=0.02048
xb=Fr(2048,100000); r=A(Fr(2,5))
al0=[majfun(sp.expand(c.subs(eta,0)),(x,)) for c in alpha]
al1=[majfun(sp.expand(sp.diff(c,eta)),(x,)) for c in alpha]
for j in range(5): print('alpha_%d bound at x<=0.02048:'%j,(al0[j](xb)+A(ETA0)*al1[j](xb)).mid().str(6))
S=sum((al0[j](xb)+A(ETA0)*al1[j](xb))*r**j for j in range(5))
Rad=(10+3*A(xb))/4+r
tot=S+A(H0)*E2bar(Rad,xb,ETA0)+A(H0)**2*E3bar(Rad,ETA0)
print('C: |F| on circle <=',tot.mid().str(6),' e|F|<=',(e*tot).mid().str(6))
low=((2-A(xb))/4-r)*2*(r-A(Fr(9,40)))**2
print('C: |U|>=',low.mid().str(6))
# E: x>=70, |iota|<=51
X=sp.symbols('X')
for xv in [70,100,214,215,300]:
    LHS=e*(E1bar(51,xv,ETA0)+A(H0)*E2bar(51,xv,ETA0)+A(H0)**2*E3bar(51,ETA0))
    m=(A(3*xv)-194)/4 if xv<=Fr(21436,100) else A(xv)/2-49
    RHS=2*(A(xv)-49)*m**2
    print('E x=',xv,'LHS<=',LHS.mid().str(6),'RHS>=',RHS.mid().str(6))
# coefficients of E1bar(51,x) as quadratic in x
c=[E1bar(51,0,ETA0)+A(H0)*E2bar(51,0,ETA0)+A(H0)**2*E3bar(51,ETA0)]
c1=(E1bar(51,1,ETA0)-E1bar(51,0,ETA0))  # not exactly linear coefficient if quadratic
print('Ebar(51,x) at x=0:',c[0].mid().str(8))
