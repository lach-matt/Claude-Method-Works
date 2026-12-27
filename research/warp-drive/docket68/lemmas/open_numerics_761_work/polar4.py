from polar3 import *
x,D1,D2=ops(80,8.); A=build(fo,2,x,D1,D2); n=len(x)
r,w=rofx(x); LL=8.; f=np.exp(-x**2/2)*(1+x); g=np.exp(-x**2/3)*(x-.3)
h=np.concatenate([2*D1@f, f+r**2*(D1@g), w/r*f-LL/3*g, g, g])
div=D1@f+3*w/r*f-LL*g; rho=-6/r**6; de=f*36*w/r**7+rho*div
S=np.zeros(5*n); S[:n]=2*de/3; S[2*n:3*n]=de/3
res=(A@h+S).reshape(5,n); print('gauge residual',np.abs(res[:,6:-6]).max(axis=1),'size',np.abs((A@h).reshape(5,n)).max(axis=1)); 
def spec(l,N,X,show=6):
    x,D1,D2=ops(N,X); n=N+1; keep=[k for k in range(5) if not (l==1 and k==3)]
    A=build(fo,l,x,D1,D2); C=np.vstack([build(fc,l,x,D1,D2)]); idx=np.concatenate([k*n+np.arange(1,n-1) for k in keep])
    if l==1: pass
    ev,V=np.linalg.eig(A[np.ix_(idx,idx)]); 
    full=np.zeros((5*n,len(ev)),complex); full[idx]=V
    cr=np.abs(C@full).reshape(3,n,-1)[:,4:-4].max(axis=(0,1))/np.abs(full).max(axis=0)
    sg=np.sqrt(ev.astype(complex)); o=np.argsort(-sg.real)[:show]
    return [(sg[k],cr[k]) for k in o]
if __name__=='__main__':
    for l in (2,3,4,6):
        for N,X in ((40,12.),(60,12.),(80,12.),(60,25.)):
            print(l,N,X,' '.join('%.3f%+.3fi(%.0e)'%(a.real,a.imag,b) for a,b in spec(l,N,X)))
