from ghost3 import slopes, np
from scipy.interpolate import CubicSpline as CS
def prony(t,d,t0,t1,q=20,n=201):
    s=CS(t,d); ts=np.linspace(t0,t1,n); y=s(ts); A=np.array([y[q:-q],y[:-2*q]]).T; w=np.exp(-0*ts[2*q:]); co=np.linalg.lstsq(A,y[2*q:],rcond=None)[0]; return np.log(np.roots([1,-co[0],-co[1]]).astype(complex))/(q*(ts[1]-ts[0]))
if __name__=='__main__':
    for Q,T,n in ((0.,6.,4000),(.1,9.,6000),(.25,14.,9000),(.5,22.,12000)):
        t,d,s=slopes(Q,T,n,3e-4 if Q else 1e-4); e=t[-1]; print(Q,'to',round(e,2),[np.round(prony(t,d,e*a,e),3) for a in (.4,.5,.6)],flush=True)
