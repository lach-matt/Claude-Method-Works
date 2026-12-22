#!/bin/bash
cd "$(dirname "$0")"
./job.sh 20 ../out/t2_conv_40.log python3 dev_n1.py --seed 2 --x 0.3 --N 40 --h 0.05 --nout 1 --out ../out/t2_conv_40.pkl
./job.sh 20 ../out/t2_conv_56.log python3 dev_n1.py --seed 2 --x 0.3 --N 56 --h 0.05 --nout 1 --out ../out/t2_conv_56.pkl
python3 - <<'PY'
import pickle
from flint import arb, ctx
ctx.prec=256
# [R-WP-DN1 fix] compare every row (the original compared rows[-1] only), and add Z; print the maximum and where it sits
REF=pickle.load(open('../out/t2_conv_56.pkl','rb'))['rows']
DD=pickle.load(open('../out/t2_conv_40.pkl','rb'))['rows']
assert len(REF)==len(DD)
out=[]
for k in ['R','Rv','s','g1u','Wu','Z','bu','rho']:
    d,v=max((max(float(abs(arb(a)-arb(b)).mid()) for a,b in zip(D[k],ref[k])),str(D['v'])[:6]) for D,ref in zip(DD,REF))
    out.append('%s %.1e@v=%s'%(k,d,v))
print('seed2 N40 vs N56, all %d rows:'%len(DD), ' '.join(out))
PY
