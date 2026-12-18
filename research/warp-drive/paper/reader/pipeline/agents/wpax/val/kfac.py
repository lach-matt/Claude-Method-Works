"""WP-AX: the factor by which each cell enclosure exceeds WPF's stub at the W node it contains (FLOAT stub; computed
enclosure), per entry, so that W can be run with exactly those factors (wpfrun.py WPAX_KM, WPAX_KAJ).
usage: kfac.py            prints, per W cell and level, KM = Maleph / stub M and KAJ = "ij=A_ij / stub A_ij,..."
"""
import json, os, sys
import numpy as np
X = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(X, 'code'))
import axmod as AXM

NODE = {}   # case -> the cmpax W node (stub values there)
for l in open(os.path.join(X, 'cmp', 'cmpax.jsonl')):
    r = json.loads(l)
    if r['tag'] == 'W':
        NODE.setdefault('%d%s' % tuple(r['case']), []).append(r)
OFF = ['10', '20', '21', '30', '31', '32']
CELLS = {'1A': ('W1A', 1), '1S': ('W1S', 1), '2A': ('W2A', 2), '2S': ('W2S', 2),
         '1A:WL2wpf': ('WL2wpf', 1), '1A:WL2rc7': ('WL2rc7', 1)}
out = {}
for case, (pre, seed) in CELLS.items():
    C = json.load(open(os.path.join(X, 'val', 'wcells_s%d.json' % seed)))
    if not os.path.exists(os.path.join(X, 'val', 'enc_s%d_cpf.json' % seed)):
        continue
    P = json.load(open(os.path.join(X, 'val', 'enc_s%d_cpl.json' % seed)))['vals']
    F = json.load(open(os.path.join(X, 'val', 'enc_s%d_cpf.json' % seed)))['vals']
    cs = case.split(':')[0]
    for i, c in enumerate(C):
        if not c['tag'].startswith(pre + '_'):
            continue
        b = np.array(c['box'])
        ins = [n for n in NODE[cs] if all(b[a, 0] <= n['pt'][a] <= b[a, 1] for a in range(3))]
        nodes = ins or NODE[cs]; inside = bool(ins)
        M = [np.array([P['M_%d' % m][i]]) for m in range(3)]; H = [np.array([P['H_%d' % m][i]]) for m in range(3)]
        FD = [np.array([F['FD_%d' % m][i]]) for m in range(3)]; FY = [np.array([F['FY_%d' % m][i]]) for m in range(3)]
        U = {k: float(v[0]) for k, v in AXM.outputs(M, H, FD, FY).items()}
        km = max(U['Maleph'] / n['stubM'] for n in nodes)
        kaj = {k: max(U['A_%s_%s' % (k[0], k[1])] / n['stub'][k] for n in nodes) for k in OFF}
        out[c['tag']] = dict(case=cs, KM=km, KAJ=kaj, node_inside=inside, enc={k: U['A_%s_%s' % (k[0], k[1])] for k in OFF},
                             Maleph=U['Maleph'])
        print('%-12s %s  KM %8.3g  KAJ %s  %s' % (c['tag'], cs, km, ','.join('%s=%.4g' % (k, v) for k, v in kaj.items()),
                                                 'node in cell' if inside else 'nearest W node (not in cell)'))
json.dump(out, open(os.path.join(X, 'val', 'kfac.json'), 'w'), indent=1)
