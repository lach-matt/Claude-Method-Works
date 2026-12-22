"""R-WP-AX: reproduce one of WP-AX's point rows (val/pts_s1.jsonl, read): the float at its point (axfloat, frozen copy)
against the upper ends from this reader's enclosures (val/enc_r1.json) through the frozen axmod.  usage: onept.py TAG CORNER"""
import sys, os, json, time
import numpy as np
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'; R = S + '/rwpax'
sys.path.insert(0, R + '/code')
import axmod as AXM, axfloat as AF
tag, corner = sys.argv[1], int(sys.argv[2])
row = [json.loads(l) for l in open(S + '/wpax/val/pts_s1.jsonl') if json.loads(l)['tag'] == tag and json.loads(l)['corner'] == corner][0]
C = json.load(open(R + '/val/cells_r1.json')); E = json.load(open(R + '/val/enc_r1.json')); i = [c['tag'] for c in C].index(tag)
M = [np.array([E['M_%d' % m][i]]) for m in range(3)]; H = [np.array([E['H_%d' % m][i]]) for m in range(3)]
FD = [np.array([E['FD_%d' % m][i]]) for m in range(3)]; FY = [np.array([E['FY_%d' % m][i]]) for m in range(3)]
U = {k: float(v[0]) for k, v in AXM.outputs(M, H, FD, FY).items()}
c0 = time.process_time(); r = AF.point_ax(1, tuple(row['point']), 2, 8)
T = {'Maleph': r['sup'][0]['Maleph']['sup']}
for k, v in r['A_sup'].items():
    if k[0] != '0': T['A_%s_%s' % (k[0], k[1])] = v
for k in sorted(T):
    print('%-7s true %.10g (WP-AX %.10g)  upper/true %.4f (WP-AX %.4f)' % (k, T[k], row['true'][k], U[k] / T[k], row['ratio'][k]))
print('cpu %.1f' % (time.process_time() - c0))
