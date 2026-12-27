from ghost import *
def slopes(Q,T,n,eps=1e-4,js=None):
    a=[np.diagonal(throat(Q,T,n,e)[2][:,0]) for e in (eps,-eps)]; m=min(map(len,a)); t=np.linspace(0,T,len(a[0]))[:m]; d=(a[0][:m]-a[1][:m])/2/eps; av=(a[0][:m]+a[1][:m])/2-1
    ok=np.isfinite(d)&(np.abs(av)<.01)&(np.abs(d*eps)<.01); i=np.where(ok)[0]; t=t[i]; d=d[i]; s=np.gradient(np.log(np.abs(d)),t); return t,d,s
if __name__=="__main__":
  for Q,T,n in ((0.,6.,6000),(.1,10,6000),(.25,14.,8000),(.5,16.,8000),(.75,18.,10000)):
      t,d,s=slopes(Q,T,n); k=[np.argmin(abs(t-x)) for x in np.linspace(t[-1]*.3,t[-1],8)]; print(Q,'until',t[-1].round(2),'d/eps',d[-1].round(2),'slopes',s[k].round(3),flush=True)
