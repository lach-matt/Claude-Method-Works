import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flint import arb, ctx
ctx.prec = 256; ctx.cap = 400
import gjets, source, ghat
t0 = time.process_time()
P = int(sys.argv[1]) if len(sys.argv) > 1 else 8
xs = ['0.0922683594633020']
G = gjets.GhatJets(ghat.CASE_S1A, '1A', xs, P=P, LU=7)
t1 = time.process_time(); print('init', t1 - t0, flush=True)
fs = source.ricci_funcs()
t2 = time.process_time(); print('lambdify', t2 - t1, flush=True)
v = arb('3.5')
c = G.corr(v); t3 = time.process_time(); print('corr', t3 - t2, flush=True)
f = G.fields(v, 0, corr=c); t4 = time.process_time(); print('fields', t4 - t3, flush=True)
R = source.ricci_jets(fs, f); t5 = time.process_time(); print('ricci', t5 - t4, flush=True)
for k, q in R.items():
    print(k, len(q.c), [len(s.coeffs()) for s in q.c][:3], q.c[0].coeffs()[0].str(5), q.c[0].coeffs()[1].str(5) if len(q.c[0].coeffs())>1 else '')
