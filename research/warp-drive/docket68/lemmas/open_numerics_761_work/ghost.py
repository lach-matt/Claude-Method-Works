from hole import *
def static(Q,X):
    """thick throat of a ghost field with lines, r=1 at the throat, alike on both sides; x: ds^2=A^2(-dt^2+dx^2)+r^2dOm"""
    q2=1-Q; f=lambda x,y:[y[1],2*y[0]*q2/y[0]**6+y[1]*y[3],y[3],-3*(2*y[0]*q2/y[0]**6+y[1]*y[3])/y[0]+6*q2/y[0]**6+8*Q*np.exp(y[2])/y[0]**6,np.sqrt(q2)/y[0]**3]
    s=solve_ivp(f,(0,X),[1,0,0,0,0],rtol=1e-12,atol=1e-13,dense_output=True).sol; 
    y=s(X); con=6*y[0]**2*0
    return s
def throat(Q,T,n,eps=0.,P=None,E=None,js=None,light=None,light2=None,t0=1.,w=.5,squash=0.):
    s=static(Q,T); n=int(n); u=v=np.linspace(0,T,n+1); sg=lambda k:(lambda x:np.sign(x)*s(np.abs(x)/2)[k]); a=lambda x:s(np.abs(x)/2)[2]
    G1=lambda x:sg(4)(x)+eps*np.exp(-((x-t0)/w)**2); L1=light or z; L2=light2 or z; B1=(lambda x:squash*np.exp(-((x-t0)/w)**2)) if squash else z
    js=js or max(1,n//400); o=evolve(u,v,Q,dict(a=a,B=z,P=L2,G=lambda x:-sg(4)(x)),dict(a=a,B=B1,P=L1,G=G1),1.,0.,0.,js,js)
    return u[::js],v[::js],o
def thr(o):  # the throat: least r on each slice u+v=const, against its own clock at the middle
    r=o[:,0]; n=len(r); return np.array([np.nanmin(np.array([r[k-j,j] for j in range(k+1)])) if np.isfinite(r[k//2,k-k//2]) else np.nan for k in range(n)])
if __name__=='__main__':
    # static stays: second order in the step
    for Q in (0.,.5,.9):
        e=[]
        for n in (400,800,1600):
            u,v,o=throat(Q,8.,n); s=static(Q,8.); U,V=np.meshgrid(u,v,indexing='ij'); e.append(np.nanmax(np.abs(o[:,0]-s(np.abs(V-U).ravel()/2)[0].reshape(U.shape))))
        print('Q',Q,'static kept to',['%.1e'%x for x in e],'q',np.sqrt(1-Q))
    for Q in (0.,.25,.5,.75,.9,.97):
        for eps in (1e-5,-1e-5):
            T={0:14.,.25:16,.5:20,.75:28,.9:44,.97:80}[Q]; u,v,o=throat(Q,T,4000,eps); r=np.diagonal(o[:,0]); s=u; d=r-1; k=np.isfinite(d)&(np.abs(d)>3e-4)&(np.abs(d)<2e-2); 
            rate=np.polyfit(s[k],np.log(np.abs(d[k])),1)[0] if k.sum()>5 else np.nan
            print('Q',Q,'eps',eps,'rate at the throat clock %.4f'%rate,'n',k.sum(),'end',r[np.isfinite(r)][-1].round(3),'at',s[np.isfinite(r)][-1].round(2))
