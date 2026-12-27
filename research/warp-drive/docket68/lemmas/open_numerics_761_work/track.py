from edge4 import *
t=time.time()
for l,z,degs in ((3,.0811+2.0207j,(25,23,22,21,20,19,18,16,14,12,10)),(2,.0441+1.2525j,(50,47,44,41,38,35,32,29,26,23,20,17,14,11,8))):
    h=[]
    for d in degs:
        P=Prob(np.radians(d),l,q=.015,nin=500,far=20.); g=z if len(h)<2 else z+(h[-1]-h[-2]); q=P.newton(g,mx=.05)
        if q is None: print(l,d,'lost'); break
        h.append(q); z=q; print(l,d,'%.5f %+.4fi'%(q.real,q.imag),'edge of the dust band %.4f'%(2*np.cos(np.radians(d))**1.5),'%.0fs'%(time.time()-t),flush=True)
