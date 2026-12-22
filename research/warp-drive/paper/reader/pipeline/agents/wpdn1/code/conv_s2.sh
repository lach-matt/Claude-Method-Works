#!/bin/bash
cd "$(dirname "$0")"
./job.sh 20 ../out/t2_conv_40.log python3 dev_n1.py --seed 2 --x 0.3 --N 40 --h 0.05 --nout 1 --out ../out/t2_conv_40.pkl
./job.sh 20 ../out/t2_conv_56.log python3 dev_n1.py --seed 2 --x 0.3 --N 56 --h 0.05 --nout 1 --out ../out/t2_conv_56.pkl
python3 - <<'PY'
import pickle
from flint import arb, ctx
ctx.prec=256
ref=pickle.load(open('../out/t2_conv_56.pkl','rb'))['rows'][-1]
D=pickle.load(open('../out/t2_conv_40.pkl','rb'))['rows'][-1]
print('seed2 N40 vs N56', ' '.join('%s %.1e'%(k,max(float(abs(arb(a)-arb(b)).mid()) for a,b in zip(D[k],ref[k]))) for k in ['R','Rv','s','g1u','Wu','bu','rho']))
PY
