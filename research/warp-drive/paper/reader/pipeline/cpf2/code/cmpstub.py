"""true F_(0,kappa) (ffloat, FLOAT) against the evaluator's product-form inputs at its own nodes (WPE dumps):
F_(0,+-) <-> 2^-1/2 (P2_0 + P1_0), F_(0,par) <-> P2_0 + P1_0, F_(0,0) <-> P3_0 + P0_0.
usage: cmpstub.py SEED USTAR NPTS RNGSEED"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ffloat
S = os.path.abspath(os.path.join(HERE, '..', '..'))
seed, ust, npts, rs = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
mu = {('1', '-2.0'): '1e-05', ('2', '-2.0'): '3e-05', ('1', '-1.1'): '1e-06', ('2', '-1.1'): '3e-06'}[(str(seed), ust)]
Z = np.load(os.path.join(S, 'wpe', 'ev', 'wpe_s%d_4_%s_%s.npz' % (seed, ust, mu)))
nu, nv, nx = [int(v) for v in Z['sh']]
uu, vv = Z['uu'], Z['vv']
def nodes(n): return np.cos(np.pi * np.arange(n) / (n - 1))[::-1]
def gauss(n): return np.cos(np.pi * (np.arange(n) + 0.5) / n)[::-1]
tg, sg, xg = nodes(48), nodes(37), gauss(15)
# u(t) on the chart (-10, -1.1): match the dump's u nodes to t nodes
sys.path.insert(0, os.path.join(HERE, "eng")); import cells as CL
ch = CL.CHART
ut = -1.0 + ch.a * np.sinh(ch.xa + (tg + 1.0) * ch.h)
it = [int(np.argmin(np.abs(ut - u))) for u in uu]
assert np.max(np.abs(ut[it] - uu)) < 1e-9, np.max(np.abs(ut[it] - uu))
vs = (sg * (ch.vb - ch.va) + (ch.va + ch.vb)) / 2.0
assert np.max(np.abs(vs - vv)) < 1e-9
rng = np.random.default_rng(rs)
idx = []
# the last u node (closest to u*) at v near the worst nodes, and random nodes
iv_w = [int(np.argmin(np.abs(vv - v))) for v in (2.34, 2.51, 2.0, 1.6)]
for iv in iv_w:
    for ix in (0, 3, 7, 11, 14):
        idx.append((nu - 1, iv, ix))
while len(idx) < npts:
    idx.append((int(rng.integers(0, nu)), int(rng.integers(0, nv)), int(rng.integers(0, nx))))
pts = [(tg[it[a]], sg[b], xg[c]) for (a, b, c) in idx]
c0 = time.process_time()
r = ffloat.point_F(seed, pts, 0)
rows = []
for k, (a, b, c) in enumerate(idx):
    f = r['%d_0' % k]
    n = (a * nv + b) * nx + c
    sD = Z['P2_0'][n] + Z['P1_0'][n]; sY = Z['P3_0'][n] + Z['P0_0'][n]
    rows.append(dict(u=float(uu[a]), v=float(vv[b]), x=float(xg[c]), F0p=f['F_0_p'], F0m=f['F_0_m'], F0par=f['F_0_par'],
                     F00=f['F_0_0'], FD0=f['FD_0'], stubD=float(sD), stubY=float(sY), P1=float(Z['P1_0'][n]), P2=float(Z['P2_0'][n]),
                     P0=float(Z['P0_0'][n]), P3=float(Z['P3_0'][n]),
                     rp=f['F_0_p'] / (sD / np.sqrt(2)), rm=f['F_0_m'] / (sD / np.sqrt(2)), rpar=f['F_0_par'] / sD, r0=f['F_0_0'] / sY))
print(json.dumps(dict(cpu=time.process_time() - c0, rows=rows)))
