from evc import *
print(newton(3,.25+1.8j,n=3000),newton(3,.25+1.8j,n=6000,dl=.2))
# follow the root in l
for sgn in (-1,1):
    s=.2536+1.8012j; l=3.
    for k in range(60):
        l+=sgn*.05; q=newton(l,s,n=2000)
        if q is None or abs(q-s)>.3: print('lost',l,q); break
        s=q
        if k%4==3: print(round(l,2),np.round(s,4),flush=True)
        if l<1.6 or l>6: break
t=time.time()
for l in (2,3,4,5,6,8,10,14,20,30):
    N=3000 if l<12 else 6000
    e,o=dets(box(.01,2.5,.02,3.7,m=1500),l,30.,N); print(l,'even',wind(e),'odd',wind(o),'%.0fs'%(time.time()-t),flush=True)
