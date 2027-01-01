"""inverse_1057.py -- from gravity's pull on a plane, at 2N evenly spaced distances, back to the pace at N depths and to
the hill there (one hidden way, like sides, five directions; a row of N depths stands for the way).  Used by
cannots_1057.py, k12 to k14.  Own code; mpmath."""
import mpmath as mp, random, time
mp.mp.dps=120
def Fw(z,k=1,t=mp.mpf('0.5')): return 1+k*(mp.sqrt(z*z+t*t)-t)
def jac(N,h,F):
    ph=[F(j*h)**(-mp.mpf(3)/2) for j in range(N)]
    # symmetrised with mirror at 0: weights: site 0 half
    d=[];o=[]
    for j in range(N):
        if j==0: d.append(2*ph[1]/ph[0]/h**2)
        elif j==N-1: d.append(ph[j-1]/ph[j]/h**2)
        else: d.append((ph[j-1]+ph[j+1])/ph[j]/h**2)
    o=[-(mp.sqrt(2) if j==0 else mp.mpf(1))/h**2 for j in range(N-1)]
    return d,o
def measure(d,o):
    N=len(d); A=mp.zeros(N)
    for j in range(N): A[j,j]=d[j]
    for j in range(N-1): A[j,j+1]=A[j+1,j]=o[j]
    E,Q=mp.eigsy(A); return [abs(e) if abs(e)<mp.mpf(10)**-60 else e for e in E],[Q[0,i]**2 for i in range(N)]
def pulls(E,w,r0,n): return [sum(wi*mp.exp(-mp.sqrt(e)*r0*(k+1)) for e,wi in zip(E,w)) for k in range(n)]
def prony(s,N):
    A=mp.matrix(N); b=mp.matrix(N,1)
    for i in range(N):
        for j in range(N): A[i,j]=s[i+j]
        b[i]=-s[i+N]
    c=mp.lu_solve(A,b); co=[mp.mpf(1)]+[c[N-1-i] for i in range(N)]
    xs=mp.polyroots(co,maxsteps=500,extraprec=400)
    V=mp.matrix(N); q=mp.matrix(N,1)
    for i in range(N):
        for j in range(N): V[i,j]=xs[j]**(i+1)
        q[i]=s[i]
    w=mp.lu_solve(V,q); return xs,[w[i] for i in range(N)]
def lanczos(E,w):
    N=len(E); tot=sum(w); v=[mp.sqrt(x/tot) for x in w]; vp=[mp.mpf(0)]*N; b=mp.mpf(0); d=[];o=[];B=[v]
    for j in range(N):
        u=[E[i]*v[i]-b*vp[i] for i in range(N)]; a=sum(u[i]*v[i] for i in range(N)); d.append(a)
        u=[u[i]-a*v[i] for i in range(N)]
        for q in B:
            c=sum(q[i]*u[i] for i in range(N)); u=[u[i]-c*q[i] for i in range(N)]
        if j==N-1: break
        b=mp.sqrt(sum(x*x for x in u)); o.append(b); vp=v; v=[x/b for x in u]; B.append(v)
    return d,o
def back(s,N,r0,h):
    xs,w=prony(s,N); 
    if any(abs(mp.im(x))>mp.mpf(10)**-20*abs(x) or mp.re(x)<=0 for x in xs): return None
    xs=[mp.re(x) for x in xs]; w=[mp.re(x) for x in w]
    if min(w)<=0: return None
    E=[(mp.log(x)/r0)**2 for x in xs]
    d,o=lanczos(E,w)
    # zero mode by recursion from site 0: d0 p0 - b0 p1=0 ; with symmetrised site 0
    p=[mp.mpf(1)]; p.append(d[0]*p[0]/o[0])
    for j in range(1,N-1): p.append((d[j]*p[j]-o[j-1]*p[j-1])/o[j])
    p[0]=p[0]*mp.sqrt(2)   # undo half weight of site 0
    return [(x/p[0]) for x in p]
def hill(F,h): # kappa V=(3/2)(F F''-4F'^2), P=3F''/F at inner sites
    out=[]
    for j in range(1,len(F)-1):
        F1=(F[j+1]-F[j-1])/(2*h); F2=(F[j+1]-2*F[j]+F[j-1])/h**2; out.append((mp.mpf(3)/2*(F[j]*F2-4*F1**2),3*F2/F[j]))
    return out
