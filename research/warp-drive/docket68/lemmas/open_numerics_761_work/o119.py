import sys,time,os; sys.dont_write_bytecode=True; os.environ['OMP_NUM_THREADS']='1'
sys.path.insert(0,'/home/user/REPO/research/warp-drive/docket68/lemmas')
import brane_modes as bm, json
t=time.time(); H=bm.Hole(1,12,11,10); print('wide',H.wide,'%.0fs'%(time.time()-t),flush=True); out={}
for l,rates in ((0,(1,2,2.25,2.5,2.75,3,3.25,3.5,4,5,6,8,12)),(1,(1,2,2.5,3,4,6,10)),(2,(1,2,3,4,6)),(5,(0,1,2)),(8,(0,1))):
    for q in rates:
        w=H.levels(l,True,5,q); out['%d %g'%(l,q)]=w; ok=[x for x in w if bm.true(x)]
        print(l,q,'lowest %.3f%+.3fi xi %.2f tr %.2f'%tuple(w[0]),'| lowest true',['%.3f'%x[0] for x in ok[:2]],'%.0fs'%(time.time()-t),flush=True)
json.dump(out,open('o119.json','w'))
