import pickle
from flint import arb, ctx
ctx.prec=256
# [R-WP-DN1 fix] compare every row (the original compared rows[-1] only), and add Z; print the maximum and where it sits
REF=pickle.load(open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn1/../wpdn1/out/t2_conv_56.pkl','rb'))['rows']
DD=pickle.load(open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn1/../wpdn1/out/t2_conv_40.pkl','rb'))['rows']
assert len(REF)==len(DD)
out=[]
for k in ['R','Rv','s','g1u','Wu','Z','bu','rho']:
    d,v=max((max(float(abs(arb(a)-arb(b)).mid()) for a,b in zip(D[k],ref[k])),str(D['v'])[:6]) for D,ref in zip(DD,REF))
    out.append('%s %.1e@v=%s'%(k,d,v))
print('seed2 N40 vs N56, all %d rows:'%len(DD), ' '.join(out))
