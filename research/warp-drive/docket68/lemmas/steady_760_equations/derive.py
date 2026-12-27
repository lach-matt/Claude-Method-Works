# steady_760_equations/derive.py: where the ripple equations of STEADY-760.md section 3 come from, as the helper wrote it
# (item 760). Run derive.py, first.py and shell.py in that order; derive.py writes a pickle beside itself.
# Lines are left as they were handed in, some longer than the record's 121.
import sympy as sp, pickle, time
t,r,x,th,ph,eps,c,M,k2=sp.symbols('t r x theta phi epsilon c M k2')
X=[t,r,x,th,ph]
f=1-M/r**2+c/r**4
e=sp.sqrt(6*c); Ef=e/r**3
S=sp.Function('S')(x)
A,B,C,D,al,be=[sp.Function(n)(t,r) for n in ('A','B','C','D','al','be')]
g0=sp.diag(-f,1/f,r**2,r**2*sp.sin(x)**2,r**2*sp.sin(x)**2*sp.sin(th)**2); gi=g0.inv()
h=sp.zeros(5); h[0,0]=f*A*S; h[0,1]=h[1,0]=B*S; h[1,1]=C*S/f
for i in (2,3,4): h[i,i]=D*S*g0[i,i]
def ssub(z):
    z=z.doit()
    S2=-2*sp.cos(x)/sp.sin(x)*sp.diff(S,x)-k2*S
    S3=sp.diff(S2,x).subs(sp.diff(S,x,2),S2)
    z=z.subs(sp.diff(S,x,3),S3).subs(sp.diff(S,x,2),S2)
    return z
G=[[[sum(gi[a,d]*(sp.diff(g0[d,b],X[cc])+sp.diff(g0[d,cc],X[b])-sp.diff(g0[b,cc],X[d])) for d in [a])/2 for cc in range(5)] for b in range(5)] for a in range(5)]
def cov(T,rank):  # all lower indices, dict by tuple -> nabla_last
    import itertools
    out={}
    for idx in itertools.product(range(5),repeat=rank):
        for m in range(5):
            v=sp.diff(T[idx],X[m])
            for p,i in enumerate(idx):
                for l in range(5):
                    if G[l][i][m]!=0:
                        j=list(idx); j[p]=l; v-=G[l][i][m]*T[tuple(j)]
            out[idx+(m,)]=v
    return out
import itertools
hd={(i,j):h[i,j] for i in range(5) for j in range(5)}
nh=cov(hd,2)
dG={(d,b,cc):(nh[(d,cc,b)]+nh[(d,b,cc)]-nh[(b,cc,d)])/2 for d in range(5) for b in range(5) for cc in range(5)} # lower first
ndG=cov(dG,3)
R1=sp.zeros(5)
for b in range(5):
    for cc in range(b,5):
        R1[b,cc]=sum(gi[a,a]*(ndG[(a,b,cc,a)]-ndG[(a,a,cc,b)]) for a in range(5))
# EM
F0=sp.zeros(5); F0[0,1]=Ef; F0[1,0]=-Ef           # F_tr
dA=[al*S,be*S,0,0,0]
F1=sp.Matrix(5,5,lambda i,j: sp.diff(dA[j],X[i])-sp.diff(dA[i],X[j]))
g1i=-gi*h*gi
def lin(fun0,fun1): return fun1
# T_mn = F_ma F_n^a - g F^2/4 ; R_mn = F_ma F_n^a - g F^2/6 (5D: R=T - g T/3, T= F^2(1-5/4)=-F^2/4 -> -1/4+1/12=-1/6)
FF1=sp.zeros(5)
P0=F0*gi*F0.T
P1=F1*gi*F0.T+F0*gi*F1.T+F0*g1i*F0.T
sq0=sum(P0[i,i]*gi[i,i] for i in range(5)); sq1=sum(P1[i,i]*gi[i,i] for i in range(5))+sum(P0[i,j]*g1i[i,j] for i in range(5) for j in range(5))
Eq=sp.zeros(5)
R0chk=sp.simplify(P0[2,2]-g0[2,2]*sq0/6)
for b in range(5):
    for cc in range(b,5):
        Eq[b,cc]=sp.simplify(ssub(R1[b,cc]-(P1[b,cc]-h[b,cc]*sq0/6-g0[b,cc]*sq1/6)))
sg=r**3*sp.sin(x)**2*sp.sin(th); 
trh=sum(gi[i,i]*h[i,i] for i in range(5))
F1up=gi*F1*gi+g1i*F0*gi+gi*F0*g1i
F0up=gi*F0*gi
Mx=[sp.simplify(ssub(sum(sp.diff(sg*(F1up[m,n]+trh/2*F0up[m,n]),X[m]) for m in range(5))/sg)) for n in range(5)]
pickle.dump((Eq,Mx),open('eqs.pkl','wb'))
Sx=sp.diff(S,x)
print('ij traceless', sp.factor(sp.simplify(Eq[2,2]-Eq[3,3]/sp.sin(x)**2)))
for nm,z in (('ti',Eq[0,2]),('ri',Eq[1,2]),('tr',Eq[0,1]),('Mt',Mx[0]),('Mr',Mx[1]),('Mi',Mx[2])): print(nm,sp.factor(z))
