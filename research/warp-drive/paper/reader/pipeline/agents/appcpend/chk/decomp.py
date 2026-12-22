# Private check of (b) of lem:tl5-hf-residual: the tensor with frame components f_ab/rho equals the stated sum.
import random, math
random.seed(3)
def outer(a,b): return [[a[i]*b[j] for j in range(5)] for i in range(5)]
def sym(a,b): return [[(a[i]*b[j]+b[i]*a[j])/2 for j in range(5)] for i in range(5)]
def add(*Ms): return [[sum(M[i][j] for M in Ms) for j in range(5)] for i in range(5)]
def sc(c,M): return [[c*M[i][j] for j in range(5)] for i in range(5)]
for trial in range(5):
    x=random.uniform(-0.99,0.99); R=random.uniform(0.5,3); P,Q,W,s=[random.uniform(-1,1) for _ in range(4)]
    w=1-x*x; b=w*s; S=P+Q; O2=math.exp(2*W); rho=R**4/math.sqrt(72)
    zeta=math.log(R)-S-0.5*math.log(4*w); A=math.log(R)+P+0.5*math.log((1+x)/2); B=math.log(R)+Q+0.5*math.log((1-x)/2)
    du=[1,0,0,0,0]; dv=[0,1,0,0,0]; dx=[0,0,1,0,0]; d1=[0,0,0,1,0]; d2=[0,0,0,0,1]
    th={'l':dv,'n':[2*O2,0,0,0,0],'x':[math.exp(zeta)*c for c in [-b,0,1,0,0]],'1':[math.exp(A)*c for c in d1],'2':[math.exp(B)*c for c in d2]}
    f={k:random.uniform(-1,1) for k in ['ll','ln','nn','lx','nx','xx','11','22']}
    T=[[0]*5 for _ in range(5)]
    for k,v in f.items():
        a,c=k[0],k[1]
        T=add(T, sc(v/rho, outer(th[a],th[c])))
        if a!=c: T=add(T, sc(v/rho, outer(th[c],th[a])))
    ft={k:(v/math.sqrt(w) if k in ('lx','nx') else v) for k,v in f.items()}
    D1=math.exp(2*P)*ft['11']-math.exp(-2*S)*ft['xx']; D2=math.exp(2*Q)*ft['22']-math.exp(-2*S)*ft['xx']
    g0=[[0]*5 for _ in range(5)]; g0[2][2]=1/(4*w); g0[3][3]=(1+x)/2; g0[4][4]=(1-x)/2
    K12=[c*(1+x)/2 for c in d1]; K34=[c*(1-x)/2 for c in d2]
    dxb=[dx[i]-b*du[i] for i in range(5)]
    lin=[ft['lx']*dv[i]+2*O2*ft['nx']*du[i] for i in range(5)]
    rhs=add(sc(ft['ll'],outer(dv,dv)), sc(4*O2*ft['ln'],sym(du,dv)), sc(4*O2*O2*ft['nn'],outer(du,du)),
            sc(R*math.exp(-S),sym(lin,dxb)),
            sc(R*R*math.exp(-2*S)/4*ft['xx'], add(sc(4,g0), sc(-2*s,sym(du,dx)), sc(w*s*s,outer(du,du)))),
            sc(2*R*R*D1/(1+x),outer(K12,K12)), sc(2*R*R*D2/(1-x),outer(K34,K34)))
    err=max(abs(rho*T[i][j]-rhs[i][j]) for i in range(5) for j in range(5))
    print('trial',trial,'max error',err)
