exec(open('base.py').read())
e=A(E0); r=Fr(1,100)
def lhs(xb): return e*(A(xb)*Gbar(xb,ETA0,H0)+A(r)*Fibar(2+xb+r,xb,ETA0,H0))
def rhs(xa,xb):
    m=max(A(Fr(40392,100000)),A(Fr(26296875,10**6))*A(xa))
    return A(r)*(m-A(max(abs(xa-2),abs(xb-2)))*A(r)-2*A(r)**2)
pieces=[Fr(0),Fr(1,2),Fr(5),Fr(20),Fr(40),Fr(55),Fr(70)]
for a,b in zip(pieces[:-1],pieces[1:]):
    L=lhs(b); R=rhs(a,b); print(float(a),float(b),'LHS<=',L.mid().str(6),'RHS>=',R.mid().str(6),'ok' if L<R else 'FAIL')
