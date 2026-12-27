import sys,os,time,json; os.environ['OMP_NUM_THREADS']='1'; sys.dont_write_bytecode=True
import numpy as np, warnings; warnings.filterwarnings('ignore')
D68='/home/user/REPO/research/warp-drive/docket68'; sys.path.insert(0,D68+'/lemmas'); sys.path.insert(0,D68+'/n1star')
import hf_mirror5 as H
LAM_P=(64*np.pi**2/3)**(1/3)
def cc(N):
    k=np.arange(N+1); T=np.cos(np.outer(np.pi*k/N,k)); w=np.array([0 if j%2 else 1/(1-j*j) for j in k],float); return np.linalg.solve(T.T,w)   # area average over the sphere, dA ~ dx
def exact_mass(lam,A=1.,m0=1.,vs=None,n=40001):
    dt=H.Data(lam,A,m0=m0); x=np.cos(np.pi*np.arange(33)/32); w=cc(32); c2,s2=(1+x)/2,(1-x)/2; v=np.linspace(0,4.5,n); r=[]
    for t in v:
        F,G=dt.FG(t,x,1); p,q=(2*c2*G-s2*F)/3,(2*s2*F-c2*G)/3; r.append(w@(p*p+p*q+q*q)*4/3)
    r=np.array(r); return v,m0+np.concatenate([[0],np.cumsum((r[1:]+r[:-1])/2*np.diff(v))])
def run(L,lam_l5,yex,Ny,Nx,v_end=4.5,cfl=2.,A=1.,limit=280,muf=1.25,pr=True,v0=.5,tag='',filt=(2,36.,32)):
    lam=lam_l5/np.sqrt(L); g=H.Grid(Ny,Nx,yex); data=H.Data(lam,A,m0=1.); fb,fa=H.filters(g,*filt); sp=max(1.,yex**3*abs(1-muf*yex**4)/4); dv=min(lam*.125,cfl*(g.y[1]-g.y[0])/sp); n=int(np.ceil(.25/dv)); dv=.25/n
    Z=np.zeros((Ny+1,Nx+1)); st=[Z.copy(),Z.copy(),np.full(Nx+1,-yex),np.zeros(Nx+1)]; v=v0; i=0; t0=time.time(); rows=[]; wmax=-9; vw=0; first=None; n2=[]; end='complete'; ck='ck_%g_%.3g_%g_%d_%d%s.npz'%(L,lam_l5,yex,Ny,Nx,tag)
    if os.path.exists(ck): z=np.load(ck,allow_pickle=True); st=[z['a'],z['b'],z['c'],z['d']]; v=float(z['v']); i=int(z['i']); rows=[tuple(q) for q in z['rows']]; wmax,vw=z['w']; first=None if np.isnan(z['first']) else float(z['first']); print('from',v)
    try:
        while True:
            k1,d=H.rhs(g,st,v,data); W=1+g.Y**3*d['w']; we=float(W[-1].max())
            if we>wmax: wmax,vw=we,v
            if first is None and we>=0: first=v
            if i%n==0 or i%max(1,n//5)==0:
                lo,hi,nz=H.horizon(g,d)
                if nz>1: n2.append(round(v,3))
                if i%n==0:
                    M=-d['w_y'][0]; rows.append((round(v,4),float(cc(Nx)@M),float(M.min()),float(M.max()),float(data.mu_pred(v)),lo,hi,nz,we,float(np.abs(W-(1-data.mu_pred(v)*g.Y**4)).max()),float(d['info']['resx']),float(d['info']['resv'])))
                    if pr: print(' '.join('%.4g'%x for x in rows[-1]),'%.0fs'%(time.time()-t0),flush=True)
            if v>=v_end-1e-9: break
            if time.time()-t0>limit: end='time'; np.savez(ck,a=st[0],b=st[1],c=st[2],d=st[3],v=v,i=i,rows=np.array(rows),w=np.array([wmax,vw]),first=np.nan if first is None else first); break
            if not np.isfinite(st[0]).all() or np.abs(st[3]).max()>1e4: end='not finite'; break
            s2=[a+.5*dv*b for a,b in zip(st,k1)]; k2=H.rhs(g,s2,v+dv/2,data)[0]; s3=[a+.5*dv*b for a,b in zip(st,k2)]; k3=H.rhs(g,s3,v+dv/2,data)[0]; s4=[a+dv*b for a,b in zip(st,k3)]; k4=H.rhs(g,s4,v+dv,data)[0]
            st=[a+dv/6*(b1+2*b2+2*b3+b4) for a,b1,b2,b3,b4 in zip(st,k1,k2,k3,k4)]; st=[fb(st[0]),fb(st[1]),fa(st[2]),fa(st[3])]; v+=dv; i+=1
    except (np.linalg.LinAlgError,FloatingPointError,ValueError) as e: end='failed at %.4f %s'%(v,type(e).__name__)
    r=dict(L=L,lam=lam,yex=yex,rcut=yex**-2,Ny=Ny,Nx=Nx,dv=dv,end=end,v=v,wmax=wmax,v_wmax=vw,first=first,two=n2[:8],rows=rows,sec=time.time()-t0); 
    print({k:r[k] for k in ('L','lam','rcut','Ny','Nx','dv','end','v','wmax','v_wmax','first','two','sec')},flush=True); json.dump(r,open('cut_%g_%.3g_%g_%d_%d%s.json'%(L,lam_l5,yex,Ny,Nx,tag),'w')); return r
if __name__=='__main__':
    a=sys.argv[1:]; run(float(a[0]),LAM_P if a[1]=='P' else float(a[1]),float(a[2]),int(a[3]),int(a[4]),float(a[5]) if len(a)>5 else 4.5,limit=250)
