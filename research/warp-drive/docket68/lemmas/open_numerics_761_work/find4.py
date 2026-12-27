from evans import *
from polar6 import mat
from polar4 import *
def newton(l,s0,X=30.,n=3000,par=0):
    s=s0
    for _ in range(12):
        h=1e-5; v=dets(np.array([s,s+h,s-h]),l,X,n)[par]; ds=v[0]/((v[1]-v[2])/(2*h)); s=s-ds
        if abs(ds)<1e-9: break
    return s
if __name__=='__main__':
    for X,n in ((20.,2000),(30.,3000),(30.,6000),(45.,6000)): print('evans l=3',X,n,newton(3,.26+1.8j,X,n))
    s0=newton(3,.26+1.8j)
    for N,X in ((40,10.),(60,10.),(80,10.),(100,14.),(120,20.)):
        x,A=mat(3,N,X); ev=np.linalg.eigvals(A); s=np.sqrt(ev.astype(complex)); s=np.where(s.real<0,-s,s); k=np.argmin(abs(s-s0)); print('reduced collocation',N,X,s[k])
    for N,X in ((40,10.),(60,10.),(80,10.)):
        x,D1,D2=ops(N,X); n=N+1; A=build(fo,3,x,D1,D2); C=build(fc,3,x,D1,D2); idx=np.concatenate([k*n+np.arange(1,n-1) for k in range(5)]); ev,V=np.linalg.eig(A[np.ix_(idx,idx)]); s=np.sqrt(ev.astype(complex)); s=np.where(s.real<0,-s,s); k=np.argmin(abs(s-s0)); full=np.zeros(5*n,complex); full[idx]=V[:,k]; print('all five fields',N,X,s[k],'constraints',np.abs((C@full).reshape(3,n)[:,4:-4]).max()/np.abs(full).max())
