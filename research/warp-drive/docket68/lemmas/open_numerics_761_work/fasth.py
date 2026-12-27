"""the record's scheme (hf_mirror5, growth5), read from the repository, with its column solves done in one stroke"""
import sys,os,time; sys.dont_write_bytecode=True; os.environ.setdefault('OMP_NUM_THREADS','1')
import numpy as np
D68='/home/user/REPO/research/warp-drive/docket68'
sys.path.insert(0,D68+'/lemmas'); sys.path.insert(0,D68+'/n1star')
import hf_mirror5 as H
from hf_core5 import y_core
def bsolve_null(Lm,rhs):
    U,S,Vt=np.linalg.svd(Lm); a=np.einsum('jik,ji->jk',U[:,:,:-1],rhs)/S[:,:-1]; return np.einsum('jki,jk->ji',Vt[:,:-1],a),Vt[:,-1]
def slice_fields(g,st,v,data):
    PF,PG,Wex,Qex=st; F0,G0=data.FG(v,g.x); d={"y":g.Y,"x":g.X}; dgx=g.dx
    for nm,A0,PA in (("F",F0,PF),("G",G0,PG)):
        A=A0[None,:]+g.Iy@PA; d[nm]=A; d[nm+"_y"]=PA; d[nm+"_yy"]=g.Dy@PA; d[nm+"_x"]=dgx(A); d[nm+"_xx"]=dgx(A,2); d[nm+"_xy"]=dgx(PA); d[nm+"_xyy"]=dgx(d[nm+"_yy"]); d[nm+"_xxy"]=dgx(PA,2)
    I=np.eye(g.Ny+1); T=lambda a:a.T[:,:,None]
    s0,(cb,cby)=H.split("Eb",d); b=np.linalg.solve(T(cb)*I+T(cby)*g.Dy,-s0.T[:,:,None])[:,:,0].T
    d.update(b=b,b_y=g.Dy@b); d["b_yy"]=g.Dy@d["b_y"]; d["b_x"]=dgx(b); d["b_xx"]=dgx(b,2); d["b_xy"]=dgx(d["b_y"])
    s0,(c0,c1,c2)=H.split("Eq",d); qp,hn=bsolve_null(T(c0)*I+T(c1)*g.Dy+T(c2)*g.Dy2,-s0.T); hn=hn/hn[:,-1:]; q=(qp+(Qex-qp[:,-1])[:,None]*hn).T; qh=hn.T
    d["q"]=q; d["q_y"]=g.Dy@q; d["q_yy"]=g.Dy@d["q_y"]; d["q_yyy"]=g.Dy@d["q_yy"]; d["q_x"]=dgx(q); d["q_xx"]=dgx(q,2); d["q_xy"]=dgx(d["q_y"]); d["q_xyy"]=dgx(d["q_yy"])
    s0,(cw,cwy)=H.split("EW",d); wp,hn=bsolve_null(T(cw)*I+T(cwy)*g.Dy,-s0.T); hn=hn/hn[:,-1:]; w=(wp+(Wex-wp[:,-1])[:,None]*hn).T
    d["w"]=w; d["w_y"]=g.Dy@w; d["w_yy"]=g.Dy@d["w_y"]; d["w_x"]=dgx(w); d["w_xx"]=dgx(w,2); d["w_xy"]=dgx(d["w_y"]); d["qh"],d["wh"]=qh,hn.T
    return d
def install(): H.slice_fields=slice_fields
if __name__=='__main__':
    import cProfile,pstats
    g=H.Grid(20,16,1.5); data=H.Data(.1,1.); Z=np.zeros((21,17)); rng=np.random.default_rng(0)
    st=[Z+.01*np.cos(3*g.Y)*g.X,Z+.01*np.sin(2*g.Y),np.full(17,-1.5),np.zeros(17)]
    H.rhs(g,st,2.,data); t=time.time(); [H.rhs(g,st,2.,data) for _ in range(5)]; t1=(time.time()-t)/5; a=H.rhs(g,st,2.,data)[0]
    install(); t=time.time(); [H.rhs(g,st,2.,data) for _ in range(5)]; t2=(time.time()-t)/5; b=H.rhs(g,st,2.,data)[0]
    print('old %.3f new %.3f s; same to'%(t1,t2),max(np.abs(p-q).max() for p,q in zip(a,b)))
    pr=cProfile.Profile(); pr.enable(); [H.rhs(g,st,2.,data) for _ in range(5)]; pr.disable(); pstats.Stats(pr).sort_stats('cumtime').print_stats(14)
