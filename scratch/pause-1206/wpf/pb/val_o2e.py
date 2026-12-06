"""RIG-S3-A2: the program's float DZ2 = HS max(nX, Kmax) (levelJ.py:90) and frak z' (levelJ.py:757, record ZT, DZ1) at the
points where supbb.py's order-2 run placed its proved LOWER bounds (sup_sSEED_DOM_o2.json, L_point), against those lower
bounds.  usage: val_o2e.py SEED DOM"""
import sys, json, numpy as np
import cells as CL, progfloat as PF
SEED, DOM = int(sys.argv[1]), sys.argv[2]
J = json.load(open('sup_s%d_%s_o2.json' % (SEED, DOM)))
DZ1 = {1: 2.19, 2: 1.78}[SEED]; ZT = {1: 1.41, 2: 0.93}[SEED]
out = dict(seed=SEED, dom=DOM, points={})
for k, pt in J['L_point'].items():
    if pt is None: continue
    t, s, x = (np.array([v]) for v in pt)
    g = PF.geom_points(t, s, x, SEED)
    hs = float(np.sqrt(np.sum(g['Rf'] ** 2)))
    Kmax = float(g['R'][0] * max(np.exp(-(g['P'][0] + g['Q'][0])), np.exp(g['P'][0]), np.exp(g['Q'][0])))
    nX = float(2 * np.sqrt(g['c'][0] * g['E2W'][0]))
    DZ2p = hs * max(nX, Kmax)
    zpp = float(np.sqrt(9 * (ZT ** 2 + 6 * DZ1 ** 2) + 28 * DZ2p ** 2))
    out['points'][k] = dict(point=pt, proved_lower=J['L'][k], HS_program=hs, DZ2_program=DZ2p, zp_program=zpp)
print(json.dumps(out, indent=1))
json.dump(out, open('val_o2e_s%d_%s.json' % (SEED, DOM), 'w'), indent=1)
