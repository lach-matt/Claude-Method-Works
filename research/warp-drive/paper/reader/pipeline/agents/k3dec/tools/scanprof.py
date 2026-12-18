#!/usr/bin/env python3
"""K3-DEC: what the proved floor L = 3,791.25 samples, and the level-0 overestimate of p1A's cells where it samples.
Reads (read only) PREFLIGHT's boundary scans S/pflt/k3scan/scan_1A_{glob,fine,final}.npz (T-word lower letters per point on
the boundary u_b(v) of D^kappa, RIG-LIE2's provisional background, seed 1), re-forms k3's proved lower end at p1A's constants
(theta 11/16, mu 1e-5, s_b 1e-4) with rig4l2's k3b (imported read only, bytecode off), and finds, for every sure point, the
level-0 cells of p1A (census.npz) that contain it.  Prints: the x values sampled; the profile max by v band; and per
containing cell the ratio of p1A's stored k3 upper end to the point's k3 lower end (a level-0 overestimate factor r0, up to
the difference between the provisional and the production backgrounds).  Writes scanprof.json.
Labels: point values PROVED lower ends about the provisional background (as PREFLIGHT stored them); cell values PROVED upper
ends about p1A's background; the ratio across backgrounds is ESTIMATED as an overestimate factor."""
import sys, os, json, math
from fractions import Fraction
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
assert os.environ.get('PYTHONDONTWRITEBYTECODE') == '1'
sys.dont_write_bytecode = True
sys.path.insert(0, S + '/rig4l2')
import numpy as np
import k3b as KB, cells as CL
K = S + '/pflt/k3scan'
ch = CL.CHART
def u_of_t(t): return math.sinh((t + 1.0) * ch.h + ch.xa) * ch.a - 1.0
def v_of_s(s): return (s * (ch.vb - ch.va) + (ch.va + ch.vb)) / 2.0
pts = []
for tag in ('glob', 'fine', 'final'):
    z = np.load('%s/scan_1A_%s.npz' % (K, tag))
    fr = Fraction(11, 16); nu = KB.dec(1e-5).pow(fr.numerator / fr.denominator)
    KB.k3(z['L'][0], z['L'][1], z['L'][2], z['LR'], z['H'], KB.dec(1e-4), nu)
    lo = np.asarray(KB.k3.lower, float)
    for i, p in enumerate(z['P']):
        if z['sure'][i]:
            pts.append(dict(tag=tag, t=float(p[0]), s=float(p[1]), x=float(p[2]), u=u_of_t(float(p[0])), v=v_of_s(float(p[1])),
                            k3lo=float(lo[i])))
print('sure points: %d; x values sampled: %s' % (len(pts), sorted(set(round(q['x'], 4) for q in pts))))
q0 = max(pts, key=lambda q: q['k3lo'])
print('max k3 lower end %.2f at u %.4f v %.4f x %g (%s)' % (q0['k3lo'], q0['u'], q0['v'], q0['x'], q0['tag']))
C = np.load(S + '/k3dec/census.npz')
lev0 = C['lev'] == 0; U = C['u']; V = C['v']; B = C['box']; k3 = C['k3']; E = C['elem']
hits = []
for q in pts:
    m = lev0 & (U[:, 0] <= q['u']) & (q['u'] <= U[:, 1]) & (V[:, 0] <= q['v']) & (q['v'] <= V[:, 1]) & \
        (B[:, 2, 0] <= q['x']) & (q['x'] <= B[:, 2, 1])
    for i in np.where(m)[0]:
        hits.append(dict(cell=int(C['id'][i]), elem=E[i].tolist(), u=q['u'], v=q['v'], x=q['x'], tag=q['tag'],
                         k3lo=q['k3lo'], k3cell=float(k3[i]), r0=float(k3[i] / q['k3lo']), vbox=V[i].tolist(),
                         xbox=B[i, 2].tolist()))
print('point-in-cell pairs: %d over %d cells' % (len(hits), len(set((h['cell'], tuple(h['elem'])) for h in hits))))
# per cell: the largest point value it contains, and its r0 against that
best = {}
for h in hits:
    key = (tuple(h['elem']), h['cell'])
    if key not in best or h['k3lo'] > best[key]['k3lo']: best[key] = h
rows = sorted(best.values(), key=lambda h: (h['elem'], h['v'], h['x']))
print('elem   cell  v-box             x-box        max point k3lo  at v      cell k3up   r0')
for h in rows:
    print('%-6s %5d [%.3f, %.3f] [%5.2f,%5.2f] %10.2f  %.4f %10.2f  %6.3f%s' % (
        '%d,%d' % tuple(h['elem']), h['cell'], h['vbox'][0], h['vbox'][1], h['xbox'][0], h['xbox'][1], h['k3lo'], h['v'],
        h['k3cell'], h['r0'], '  HOT' if h['k3cell'] >= 21332.0333 else ''))
r = np.array([h['r0'] for h in rows if h['k3cell'] < 21332.0333])
if len(r):
    print('non-hot cells: r0 min %.3f median %.3f max %.3f (n %d)' % (r.min(), np.median(r), r.max(), len(r)))
json.dump(dict(points=len(pts), max_point=q0, cells=rows), open(S + '/k3dec/scanprof.json', 'w'), indent=1)
