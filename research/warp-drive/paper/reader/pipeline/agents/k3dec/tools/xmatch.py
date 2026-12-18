#!/usr/bin/env python3
"""K3-DEC: the evaluator's front points of two levelV JSONs (levelM_pf7c.py) at one (theta, split), matched by x.
Prints, per x, f and rho_t (R-PREFLIGHT's printed convention: JSON log10 minus 1) of each file and the change, and the
K3 floor each file used at that theta.  usage: xmatch.py REF.json NEW.json THETA SPLIT"""
import json, sys
def load(fn, th, spl):
    e = json.load(open(fn))['-2.00']
    pts = {round(q[6], 6): (q[0] - 1, q[1] - 1, q[7]) for q in e['pfront'] if abs(q[2] - th) < 1e-9 and abs(q[5] - spl) < 1e-9}
    kf = e['pflt'].get('k3floor') or {}
    k3 = [v['floor'] for k, v in kf.items() if abs(float(k.split('|')[0]) - th) < 1e-9]
    return pts, (k3[0] if k3 else None)
ref, new, th, spl = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
A, ka = load(ref, th, spl); B, kb = load(new, th, spl)
print('theta %g split %g: K3 floor %s (ref) and %s (new); ratio %s' % (th, spl, ka, kb, (kb / ka) if ka and kb else '-'))
print('%-7s | %-22s | %-22s | %s' % ('x', 'ref f, rho', 'new f, rho', 'd f, d rho'))
for x in sorted(set(A) | set(B)):
    a = A.get(x); b = B.get(x)
    fa = '%.5f, %.5f' % a[:2] if a else 'not on front'
    fb = '%.5f, %.5f' % b[:2] if b else 'not on front'
    d = '%+.4f, %+.4f' % (b[0] - a[0], b[1] - a[1]) if a and b else ''
    print('%-7g | %-22s | %-22s | %s' % (x, fa, fb, d))
# matched rho and matched f along the two fronts (linear interpolation along each front, sorted by x)
import numpy as np
def curve(P):
    xs = sorted(P); return np.array([P[x][0] for x in xs]), np.array([P[x][1] for x in xs])
fa, ra = curve(A); fb, rb = curve(B)
print('at the reference front\'s rho, the new front\'s f (interpolated in rho; the new front has rho falling as f rises):')
for x in sorted(A):
    r = A[x][1]; o = np.argsort(rb)
    if rb.min() - 1e-12 <= r <= rb.max() + 1e-12:
        fn = float(np.interp(r, rb[o], fb[o])); print('   ref x %-6g f %.5f rho %.5f -> new f %.5f (d f %+.4f)' % (x, A[x][0], r, fn, fn - A[x][0]))
print('at the new front\'s f, the reference front\'s rho (interpolated in f):')
for x in sorted(B):
    f = B[x][0]; o = np.argsort(fa)
    if fa.min() - 1e-12 <= f <= fa.max() + 1e-12:
        rr = float(np.interp(f, fa[o], ra[o])); print('   new x %-6g f %.5f rho %.5f -> ref rho %.5f (d rho %+.4f)' % (x, f, B[x][1], rr, B[x][1] - rr))
