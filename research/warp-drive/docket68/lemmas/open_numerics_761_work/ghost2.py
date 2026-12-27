from ghost import *
for Q in (.75,.9,.97): s=static(Q,10.); print('Q',Q,'x, r, A:',[(x,s(x)[0].round(3),np.exp(s(x)[2]/2).round(3)) for x in (.5,1,2,4,8)])
def rate(Q,T,n,eps,lo=1e-3,hi=2e-2):
    u,v,o=throat(Q,T,n,eps); r=np.diagonal(o[:,0]); u,v,o0=throat(Q,T,n,0.); r0=np.diagonal(o0[:,0]); d=r-r0; m=min(len(d),len(u)); k=np.isfinite(d)&(np.abs(d)>lo)&(np.abs(d)<hi)&(np.abs(r0-1)<3e-3)
    i=np.where(k)[0]; return (np.polyfit(u[i],np.log(np.abs(d[i])),1)[0] if len(i)>5 else np.nan),(u[i][0],u[i][-1]) if len(i) else None, np.nanmax(np.abs(r0-1))
for Q,T,n in ((0.,8.,4000),(.1,12,6000),(.25,16.,6000),(.5,20.,6000),(.75,24.,8000),(.9,20.,10000)):
    print(Q,[rate(Q,T,n,e) for e in (1e-4,-1e-4)],flush=True)
