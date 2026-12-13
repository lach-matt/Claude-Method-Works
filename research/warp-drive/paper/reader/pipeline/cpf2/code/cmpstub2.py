"""true F_(0,kappa) (ffloat, FLOAT) against the evaluator's product-form inputs at the dump nodes nearest a given (t, s):
the 2 x 2 nearest (u, v) nodes and all x nodes.  F_(0,+-) <-> 2^-1/2 (P2_0 + P1_0), F_(0,par) <-> P2_0 + P1_0,
F_(0,0) <-> P3_0 + P0_0.   usage: cmpstub2.py SEED USTAR t,s"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'eng'))
import ffloat, cells as CL
S = os.path.abspath(os.path.join(HERE, '..', '..'))
seed, ust = int(sys.argv[1]), sys.argv[2]
t0, s0 = [float(v) for v in sys.argv[3].split(',')]
mu = {('1', '-2.0'): '1e-05', ('2', '-2.0'): '3e-05', ('1', '-1.1'): '1e-06', ('2', '-1.1'): '3e-06'}[(str(seed), ust)]
Z = np.load(os.path.join(S, 'wpe', 'ev', 'wpe_s%d_4_%s_%s.npz' % (seed, ust, mu)))
nu, nv, nx = [int(v) for v in Z['sh']]
uu, vv = Z['uu'], Z['vv']
def nodes(n): return np.cos(np.pi * np.arange(n) / (n - 1))[::-1]
def gauss(n): return np.cos(np.pi * (np.arange(n) + 0.5) / n)[::-1]
tg, sg, xg = nodes(48), nodes(37), gauss(15)
ch = CL.CHART
ut = -1.0 + ch.a * np.sinh(ch.xa + (tg + 1.0) * ch.h)
it = [int(np.argmin(np.abs(ut - u))) for u in uu]
assert np.max(np.abs(ut[it] - uu)) < 1e-9
tt = tg[it]
ia = sorted(np.argsort(np.abs(tt - t0))[:2]); ib = sorted(np.argsort(np.abs(sg - s0))[:2])
idx = [(a, b, c) for a in ia for b in ib for c in range(nx)]
pts = [(tt[a], sg[b], xg[c]) for (a, b, c) in idx]
c0 = time.process_time()
r = ffloat.point_F(seed, pts, 0)
rows = []
for k, (a, b, c) in enumerate(idx):
    f = r['%d_0' % k]
    n = (a * nv + b) * nx + c
    sD = Z['P2_0'][n] + Z['P1_0'][n]; sY = Z['P3_0'][n] + Z['P0_0'][n]
    rows.append(dict(t=float(tt[a]), s=float(sg[b]), u=float(uu[a]), v=float(vv[b]), x=float(xg[c]), F0p=f['F_0_p'], F0m=f['F_0_m'],
                     F0par=f['F_0_par'], F00=f['F_0_0'], stubD=float(sD), stubY=float(sY),
                     rp=f['F_0_p'] / (sD / np.sqrt(2)), rm=f['F_0_m'] / (sD / np.sqrt(2)), rpar=f['F_0_par'] / sD, r0=f['F_0_0'] / sY))
print(json.dumps(dict(cpu=time.process_time() - c0, target=[t0, s0], rows=rows)))
