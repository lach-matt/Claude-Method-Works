from edgel1b import *
t=time.time()
for par in (0,1):
    z=.003+.34j; h=[]
    for d in (60,55,50,45,40,35,30,26,22,20,18,16,14,12):
        P=P1(np.radians(d),1,q=.015,nin=400,far=25.); g=z if len(h)<2 else z+(h[-1]-h[-2]); q=P.newton(g,par,mx=.05)
        if q is None: print(par,d,'lost'); break
        p='' if not h or z.real<=0 or q.real<=0 else 'power %.2f'%(np.log(q.real/z.real)/np.log(np.sin(np.radians(d))/np.sin(np.radians(last)))); print(par,d,'%.4e %+.5fi'%(q.real,q.imag),p,'band edge %.4f'%(2*np.cos(np.radians(d))**1.5),'%.0fs'%(time.time()-t),flush=True); h.append(q); z=q; last=d
