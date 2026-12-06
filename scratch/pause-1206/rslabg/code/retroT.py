"""recompute the quadratures T of a validation json on the refined t grid (validate.tgrid) at two resolutions, NSUB = 8 and
16, and write them back: T (16), T_nsub8, T_err = |T(16) - T(8)| per leaf and mode, T_lin (the uniform-t first version,
kept).  The slab sums B are not touched."""
import sys, json, math, time
import numpy as np
import validate as V
dump, vj = sys.argv[1], sys.argv[2]
D = V.load(dump); st = V.setup(D)
us = float(D['g_ust']); vs = 3.5
o = json.load(open(vj))
if 'T_lin' not in o:
    o['T_lin'] = o['T']
res = {}
t0 = time.time()
for ns in (8, 16):
    V.NSUB = ns
    res[ns] = {}
    for mode in ('uv', 'tau'):
        sf = V.T_SF(st, us, vs, mode); sm = V.T_SM(st, us, vs, mode)
        res[ns][mode] = dict(SF_o=sf[1], SF_i=sf[2], SM_A=sm['SM_A'], SM_B=sm['SM_B'])
    print('NSUB', ns, json.dumps(res[ns]), '%.0f s' % (time.time() - t0), flush=True)
# the same quadrature on the evaluator's own rows only (t = its u nodes for S_F's Σ₁ and S_M, its v nodes for Σ₂), with the
# evaluator's weight: T_rows - Et is the face part of (ii) (slanted and shorter face, stub interpolation), Tuv - T_rows
# its quadrature and strip part
_tg = V.tgrid
V.tgrid = lambda lo, hi, nodes, nt, nsub=None: np.asarray([x for x in np.asarray(nodes, float) if lo - 1e-12 <= x <= hi + 1e-12])
sf = V.T_SF(st, us, vs, 'uv'); sm = V.T_SM(st, us, vs, 'uv')
V.tgrid = _tg
o['T_rows'] = dict(SF_o=sf[1], SF_i=sf[2], SM_A=sm['SM_A'], SM_B=sm['SM_B'])
print('T_rows', json.dumps(o['T_rows']), flush=True)
o['T'] = res[16]; o['T_nsub8'] = res[8]
o['T_err'] = {m: {k: abs(res[16][m][k] - res[8][m][k]) for k in res[16][m]} for m in res[16]}
o['T_grid'] = 'tgrid: 1200 (S_F) or 500 (S_M) uniform t and every evaluator node interval cut in NSUB = 16 pieces'
V.save(o, vj)
print('T_err', json.dumps(o['T_err']))
print('T - T_lin', json.dumps({m: {k: o['T'][m][k] - o['T_lin'][m][k] for k in o['T'][m]} for m in o['T']}))
