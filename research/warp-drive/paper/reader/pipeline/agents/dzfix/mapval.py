"""DZ-FIX: encl.py's thin-box bounds at S-RIG's own validation points (rig5w/val_o2d_s<seed>.json, read only), against
the values S-RIG recorded there: DDZmax [lo, hi] at the points where the program's DZ2 fell below it, and max|DZ| [lo, up]
at the points where it exceeded DZ1.  Same chart (t, sigma, x) on both sides.  usage: mapval.py -> mapval.json"""
import sys, json, numpy as np
sys.argv = ['encl.py', '1']
import encl as E
out = []
for seed in (1, 2):
    V = json.load(open('../rig5w/val_o2d_s%d.json' % seed))
    pts = [(r['point'], 'DDZmax', r['DDZmax']) for r in V['DZ2_below_lower']] + \
          [(r['point'], 'DZmax', [r['lower'], r['upper']]) for r in V['DZmax_lower_above_DZ1']]
    if not pts: continue
    P = np.array([p for p, _, _ in pts], float)
    lo, hi = E.thin(P); boxes = np.stack([lo, hi], axis=-1)
    bg = E.CL.Background(seed)
    R = E.bounds(bg, boxes)
    for i, (p, nm, ref) in enumerate(pts):
        up, lw = float(R[nm][0][i]), float(R[nm][1][i])
        d = dict(seed=seed, point=p, name=nm, srig=ref, encl=[lw, up], rel_dev_up=up / ref[1] - 1, rel_dev_lo=lw / ref[0] - 1,
                 overlap=bool(lw <= ref[1] and ref[0] <= up))
        out.append(d); print(json.dumps(d), flush=True)
json.dump(out, open('mapval.json', 'w'), indent=1)
print('max |rel dev| up %.3g lo %.3g, all overlap %s' % (max(abs(d['rel_dev_up']) for d in out), max(abs(d['rel_dev_lo']) for d in out), all(d['overlap'] for d in out)))
