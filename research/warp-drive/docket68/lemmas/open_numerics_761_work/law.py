from edge4 import *
# how fast the two-lobed ripple's growth falls as the dust gets thinner
z=.0016+1.7908j; h=[]; t=time.time()
for d in (20,18,16,14,12,10,9,8,7,6):
    P=Prob(np.radians(d),2,q=.01,nin=800,far=30.); g=z if len(h)<2 else z+(h[-1]-h[-2])*.9; q=P.newton(g,mx=.02); 
    if q is None: print('lost',d); break
    p='' if not h else 'power %.2f'%(np.log(q.real/z.real)/np.log(np.sin(np.radians(d))/np.sin(np.radians(last)))); print(d,'%.3e %+.6fi'%(q.real,q.imag),p,'(2-w)/th %.4f'%((2-q.imag)/np.radians(d)),'%.0fs'%(time.time()-t),flush=True); h.append(q); z=q; last=d
