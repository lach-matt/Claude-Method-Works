#!/usr/bin/env python3
"""K3-DEC: the cover's K3 at every (theta, s_b) of the evaluator's rule grid, from the stored letters (census.npz, i.e. the
complete chunks copied from p1A), by k3b.k3 in Ball arithmetic at mu = 1e-5, nu = mu^theta (theta exact dyadic).
K3 here = max over leaves with may_1A that are NOT hot under 'thr' (k3 at the run's constants < 21,332.03), i.e. the
leaves 'thr' never refines; the seam children are not in it (unknown until DONE).  Also per element.  Writes
k3table_cover.json (PF_K3T format: {'table': {'th|sb': K3}}) and prints the ratio to PREFLIGHT's L table.
Labels: each per-cell value is an upper end proved about p1A's background (k3 nondecreasing in every letter); the max over
the copy is computed (a lower bound of what 'thr' leaves, since unread chunks and seam children can only raise it)."""
import sys, json
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/wpdp/code/eng'); sys.dont_write_bytecode = True
import numpy as np
import k3b as KB
from fractions import Fraction
Z = np.load(S + '/k3dec/census.npz')
THR = 21332.03333333333
k3run = Z['k3']; leaf = Z['leaf']; may = Z['may']; e = Z['elem']; let = Z['let']
sel = leaf & may & (k3run < THR)
L = json.load(open(S + '/pflt/k3scan/L_1A.json'))['table']
THS = ['0.5', '0.625', '0.6875', '0.75', '0.8125', '0.875', '1']; SBS = ['0.01', '0.001', '0.0003', '0.0001', '1e-06']
mu = KB.dec('1e-5')
a = (let[:, 0], let[:, 1], let[:, 2], [let[:, 3 + i] for i in range(4)], [let[:, 7 + i] for i in range(3)])
out = {}; rec = {}
print('theta s_b | cover K3 (non-hot leaves) | argmax elem, id | L (PREFLIGHT) | cover/L | per element max')
for th in THS:
    t = float(Fraction(th)); nu = mu.pow(t)
    for sb in SBS:
        with np.errstate(invalid='ignore', over='ignore'):
            k = np.asarray(KB.k3(*a, KB.dec(sb), nu)[0], float)
            ps = np.asarray(KB.k3psi(*a, KB.dec(sb), mu)[0], float)
        k[~np.isfinite(k)] = np.inf
        kk = np.where(sel, k, -np.inf); i = int(np.argmax(kk))
        key = '%g|%g' % (float(th), float(sb))
        out[key] = float(kk[i])
        pe = {}
        for el in ((1, 1), (1, 2), (2, 1), (2, 2)):
            m = sel & (e[:, 0] == el[0]) & (e[:, 1] == el[1])
            if m.any(): pe['%d%d' % el] = round(float(k[m].max()), 2)
        psm = float(np.where(sel, ps, -np.inf).max())
        rec[key] = dict(K3=out[key], elem=e[i].tolist(), id=int(Z['id'][i]), L=L[key], ratio=out[key] / L[key], per_elem=pe, psi_max=psm)
        print('%-6s %-6s | %10.2f | %s %4d | %9.2f | %.4f | %s' % (th, sb, out[key], tuple(e[i]), Z['id'][i], L[key], out[key] / L[key], pe))
json.dump(dict(case='1A', mu=1e-5, source='K3-DEC cover: non-hot leaves of the complete p1A chunks copied', n_leaves=int(sel.sum()), table=out),
          open(S + '/k3dec/k3table_cover.json', 'w'), indent=1)
json.dump(rec, open(S + '/k3dec/k3table_cover_rec.json', 'w'), indent=1)
print('leaves used:', int(sel.sum()))
