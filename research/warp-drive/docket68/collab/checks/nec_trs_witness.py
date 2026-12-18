"""Pointwise minimum of T(k,k) over Eulerian-normalised null k=(1,n): trust-region solve with the exact KKT
certificate, 300 random/hard cases, and the CW-011 equatorial witness point (issue #7, CW-032). numpy."""
import numpy as np, math
rng=np.random.default_rng(7)
def trs_min(T00,b,A):
    lam,Q=np.linalg.eigh(A); bp=Q.T@b; l1=lam[0]; tol=1e-12*max(1,np.abs(lam).max())
    low=np.abs(lam-l1)<=tol
    norm2=lambda mu: float(np.sum(bp**2/(lam-mu)**2))
    if np.all(np.abs(bp[low])<=1e-14*max(1,np.linalg.norm(bp))):
        others=~low; r2=float(np.sum(bp[others]**2/(lam[others]-l1)**2)) if others.any() else 0.0
        if r2<=1.0:
            npv=np.zeros(3); npv[others]=-bp[others]/(lam[others]-l1); npv[np.where(low)[0][0]]=math.sqrt(max(0.0,1-r2))
            n=Q@npv; return T00+2*b@n+n@A@n, n, l1, "hard"
    lo=l1-np.linalg.norm(b)-1.0; hi=l1
    while norm2(lo)>1: lo=l1-2*(l1-lo)
    for _ in range(200):
        mid=0.5*(lo+hi)
        if mid>=l1 or norm2(mid)>1: hi=mid
        else: lo=mid
    mu=0.5*(lo+hi); n=Q@(-bp/(lam-mu)); n/=np.linalg.norm(n); return T00+2*b@n+n@A@n, n, mu, "regular"
def certificate(b,A,n,mu):
    return (np.linalg.eigvalsh(A-mu*np.eye(3)).min()>=-1e-9, float(np.linalg.norm((A-mu*np.eye(3))@n+b)), abs(np.linalg.norm(n)-1)<1e-12)
def dense(T00,b,A,N=20000):
    v=rng.normal(size=(N,3)); v/=np.linalg.norm(v,axis=1)[:,None]; return float((T00+2*v@b+np.einsum('ij,jk,ik->i',v,A,v)).min())
worst=0; kinds={"regular":0,"hard":0}; maxres=0
for trial in range(300):
    M=rng.normal(size=(3,3)); A=(M+M.T)/2; b=rng.normal(size=3)*(0 if trial%10==0 else 1); T00=rng.normal()
    if trial%7==0: A=np.diag([1.0,1.0,3.0]); b=np.array([0,0,0.3])
    q,n,mu,k=trs_min(T00,b,A); psd,res,unit=certificate(b,A,n,mu); kinds[k]+=1; maxres=max(maxres,res)
    assert psd and unit and res<1e-7, (trial,psd,res,unit)
    worst=max(worst,q-dense(T00,b,A))
print(f"300 cases ({kinds}): KKT certificate holds in all (max stationarity residual {maxres:.1e}); max(TRS - dense sampling) = {worst:.2e} (<= 0 required)")
s,R,v,r=8.0,1.0,1.0,0.6; th=math.tanh; se2=lambda u:1/math.cosh(u)**2
h=(th(s*(r+R))-th(s*(r-R)))/(2*th(s*R)); hp=s*(se2(s*(r+R))-se2(s*(r-R)))/(2*th(s*R))
hpp=-s*s*(se2(s*(r+R))*th(s*(r+R))-se2(s*(r-R))*th(s*(r-R)))/th(s*R)
fx,fy,fz,fxx,fyy,fzz,fxy,fxz=0.0,hp,0.0,hp/r,hpp,hp/r,0.0,0.0; S=fy*fy+fz*fz; pi=math.pi; f=h
T00=-v*v*S/(32*pi); b=np.array([v*(fyy+fzz)/(16*pi),-v*fxy/(16*pi),-v*fxz/(16*pi)])
A=np.array([[-3*v*v*S/(32*pi), v*v*(2*fx*fy+f*fxy)/(16*pi), v*v*(2*fx*fz+f*fxz)/(16*pi)],
            [v*v*(2*fx*fy+f*fxy)/(16*pi), -v*v*(fz*fz-fy*fy+4*(fx*fx+f*fxx))/(32*pi), v*v*fy*fz/(16*pi)],
            [v*v*(2*fx*fz+f*fxz)/(16*pi), v*v*fy*fz/(16*pi), v*v*(fz*fz-fy*fy-4*(fx*fx+f*fxx))/(32*pi)]])
q,n,mu,k=trs_min(T00,b,A)
print(f"static table, equatorial witness point: min T(k,k) over k=(1,n): {q:.6e} at n={np.round(n,6)} ({k}); +-x pair: {T00+A[0,0]+2*b[0]:.6e}, {T00+A[0,0]-2*b[0]:.6e}; certificate {certificate(b,A,n,mu)[:1]}; dense {dense(T00,b,A,200000):.6e}")
