"""WP-AX: Route A's upper ends on every validation cell from the computed input enclosures (no float)"""
import json, os, sys
import numpy as np
X = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(X, 'code'))
import axmod as AXM
K = ['Maleph', 'A_1_0', 'A_2_0', 'A_2_1', 'A_3_0', 'A_3_1', 'A_3_2']
print('%-12s %8s' % ('cell', 'cpu') + ''.join('%11s' % k for k in K) + '%11s%11s%11s' % ('M_2', 'FD_2', 'FY_2'))
for seed in (1, 2):
    C = json.load(open(os.path.join(X, 'val', 'wcells_s%d.json' % seed)))
    E = json.load(open(os.path.join(X, 'val', 'enc_s%d_cpl.json' % seed))); P = E['vals']
    G = json.load(open(os.path.join(X, 'val', 'enc_s%d_cpf.json' % seed))); F = G['vals']
    print('seed %d: cpl %.1f CPU-s, cpf %.1f CPU-s for %d cells; VmHWM %d, %d MB' % (seed, E['cpu'], G['cpu'], E['n'], E['vmhwm_kB'] // 1024, G['vmhwm_kB'] // 1024))
    for i, c in enumerate(C):
        M = [np.array([P['M_%d' % m][i]]) for m in range(3)]; H = [np.array([P['H_%d' % m][i]]) for m in range(3)]
        FD = [np.array([F['FD_%d' % m][i]]) for m in range(3)]; FY = [np.array([F['FY_%d' % m][i]]) for m in range(3)]
        U = {k: float(v[0]) for k, v in AXM.outputs(M, H, FD, FY).items()}
        print('%-12s %8s' % (c['tag'], '') + ''.join('%11.4g' % U[k] for k in K) + '%11.4g%11.4g%11.4g' % (P['M_2'][i], F['FD_2'][i], F['FY_2'][i]))
