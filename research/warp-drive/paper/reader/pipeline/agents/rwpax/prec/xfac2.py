"""R-WP-AX: enc/stub factors at every evaluator node inside each validation cell (WP-AX's enclosures, axmod.outputs; the
stub = WPF's NodeStub), per key, max over the nodes in the cell. No float. usage: xfac.py SEED DOM PREFIXES OUT.json [CELLS.json ENC.json] (ENC: myval enc output)"""
import sys, os, json
import numpy as np
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/rwpax/code'); sys.path.insert(0, S + '/wpax/wpfx'); sys.path.insert(0, S + '/wpax/wpfx/pb'); sys.path.append(S + '/wpax/wpfx/g0')
import axmod as AXM
from wprov import NodeStub, dump_paths
import progx as PXF
import sources as S0
seed, dom, pre, out = int(sys.argv[1]), sys.argv[2], sys.argv[3].split(','), sys.argv[4]
st = NodeStub(dump_paths(seed, dom)[0])
uu = np.asarray(st.sg['g_uu'], float); vv = np.asarray(st.sg['g_vv'], float); xg = np.asarray(PXF.egrid()[2], float)
ch = S0.Chart(-10.0, -1.1, 0.5, 3.5)
tt = (np.arcsinh((uu + 1) / ch.a) - ch.xa) / ch.h - 1
ss = (2 * vv - (ch.va + ch.vb)) / (ch.vb - ch.va)
A = st.A(); SM = st.M()
C = json.load(open(sys.argv[5])) if len(sys.argv) > 5 else json.load(open(S + '/wpax/val/wcells_s%d.json' % seed))
P = F = json.load(open(sys.argv[6])) if len(sys.argv) > 6 else None
if P is None: P = json.load(open(S + '/wpax/val/enc_s%d_cpl.json' % seed))['vals']; F = json.load(open(S + '/wpax/val/enc_s%d_cpf.json' % seed))['vals']
OFF = ['10', '20', '21', '30', '31', '32']
res = {}
for i, c in enumerate(C):
    if not any(c['tag'].startswith(p) for p in pre):
        continue
    b = np.array(c['box'])
    I = np.where((tt >= b[0, 0]) & (tt <= b[0, 1]))[0]; J = np.where((ss >= b[1, 0]) & (ss <= b[1, 1]))[0]; K = np.where((xg >= b[2, 0]) & (xg <= b[2, 1]))[0]
    n = np.array([(ii * len(vv) + jj) * len(xg) + kk for ii in I for jj in J for kk in K], int)
    M = [np.array([P['M_%d' % m][i]]) for m in range(3)]; H = [np.array([P['H_%d' % m][i]]) for m in range(3)]
    FD = [np.array([F['FD_%d' % m][i]]) for m in range(3)]; FY = [np.array([F['FY_%d' % m][i]]) for m in range(3)]
    U = {k: float(v[0]) for k, v in AXM.outputs(M, H, FD, FY).items()}
    if len(n) == 0:
        res[c['tag']] = dict(nodes=0); print(c['tag'], 'no node inside'); continue
    km = float(np.max(U['Maleph'] / SM[n]))
    kaj = {k: float(np.max(U['A_%s_%s' % (k[0], k[1])] / A[int(k[0])][int(k[1])][n])) for k in OFF}
    res[c['tag']] = dict(nodes=int(len(n)), KM=km, KAJ=kaj)
    print('%-12s nodes %4d KM %7.3f KAJ %s' % (c['tag'], len(n), km, ','.join('%s=%.4g' % (k, v) for k, v in kaj.items())))
json.dump(res, open(out, 'w'), indent=1)
