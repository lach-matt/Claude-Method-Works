# R-K3-DEC: scenario K3 tables for the evaluator, from my own copy of L0/1791's stored letters (chunk 58):
# B: K3(theta, s_b) = thr * k3_1791(theta, s_b) / k3_1791(11/16, 1e-4)  (L0/1791's profile; as K3-DEC's Bhigh)
# also the ratio table at (theta, 3e-4) over every hot and every non-hot leaf read, for the profile's spread.
import sys, json; sys.dont_write_bytecode = True
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/rk3dec/eng')
import numpy as np, k3b as KB
from fractions import Fraction
QN = ['L1', 'L2', 'L3', 'LR0', 'LR1', 'LR2', 'LR3', 'H0', 'H1', 'H2']
cfg = json.load(open(S + '/rk3dec/copy/config.json')); THR = cfg['threshold']['1A']
def k3(Z, th, sb, idx=None):
    g = (lambda q: Z[q] if idx is None else Z[q][idx])
    a = (g('L1'), g('L2'), g('L3'), [g('LR%d' % i) for i in range(4)], [g('H%d' % i) for i in range(3)])
    nu = KB.dec('1e-5').pow(th)
    with np.errstate(invalid='ignore', over='ignore'):
        return np.asarray(KB.k3(*a, KB.dec(sb), nu)[0], float)
Z = dict(np.load(S + '/rk3dec/copy/store/L00/c00058.npz')); i = int(np.nonzero(Z['id'] == 1791)[0][0])
one = {q: Z[q][i:i + 1] for q in QN}
base = float(k3(one, 11 / 16, '1e-4')[0]); assert base == float(Z['k3_1A'][i]), (base, Z['k3_1A'][i])
TH = [0.5, 0.625, 0.6875, 0.75, 0.8125, 0.875, 1.0]; SB = ['0.01', '0.001', '0.0003', '0.0001', '1e-06']
tab = {}
for th in TH:
    for sb in SB:
        tab['%g|%g' % (th, float(sb))] = THR * float(k3(one, th, sb)[0]) / base
json.dump(dict(case='1A', mu=1e-05, scenario='B_rk3dec', basis='L0/1791 profile scaled to thr', table=tab), open(S + '/rk3dec/eval/K3_B.json', 'w'), indent=1)
print('L0/1791 k3(11/16,1e-4) = %.6f ; table at (0.6875, 3e-4) = %.6f ; ratio %.6f' % (base, tab['0.6875|0.0003'], tab['0.6875|0.0003'] / THR))
# spread of the ratio k3(theta, 3e-4)/k3(11/16, 1e-4) over every cell read, hot and non-hot
import glob
R = {th: ([], []) for th in (0.625, 0.6875, 0.75)}
for f in sorted(glob.glob(S + '/rk3dec/copy/store/L00/c?????.npz')):
    Z = np.load(f); k0 = Z['k3_1A']; hot = k0 >= THR
    for th in R:
        r = k3(Z, th, '3e-4') / k0
        R[th][0].extend(r[hot].tolist()); R[th][1].extend(r[~hot].tolist())
for th, (h, n) in R.items():
    h = np.array(h); n = np.array(n)
    print('theta %g s_b 3e-4: hot %d ratio median %.4f [%.4f, %.4f]; non-hot %d median %.4f [%.4f, %.4f]' % (th, len(h), np.median(h), h.min(), h.max(), len(n), np.median(n), n.min(), n.max()))
