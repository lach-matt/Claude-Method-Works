import sys, json, numpy as np
import assemble_f as A
case = sys.argv[1]
SRC = sys.argv[2]; A.SRCMODE['enlarged'] = SRC == 'prov2'; meta = json.load(open('%s_%s.json' % (SRC, case))); p = meta['p']; Z = dict(np.load('%s_%s.npz' % (SRC, case)))
rng = np.random.default_rng(2)
n = 6000
U = rng.uniform(-10, -2, n); V = rng.uniform(0.5, 3.5, n); X = rng.uniform(-1, 1, n)
F = A.field_jets(case, Z, p, U, V, X); f = A.residual(F, X)
mx = np.max(np.abs(np.stack([f[ab] for ab in f])), axis=0)
o = np.argsort(-mx)[:12]
for i in o:
    ab = max(f, key=lambda k: abs(f[k][i]))
    print('u %.3f v %.3f x %+.4f  max %.2e (%s)' % (U[i], V[i], X[i], mx[i], ab))
for lab, sel in (('|x|<0.9', np.abs(X) < 0.9), ('|x|>0.99', np.abs(X) > 0.99), ('v<0.6', V < 0.6), ('v>3.4', V > 3.4), ('u<-9.8', U < -9.8), ('interior', (np.abs(X) < 0.9) & (V > 0.6) & (V < 3.4) & (U > -9.8))):
    print('%-10s n %5d  max %.2e median %.2e' % (lab, sel.sum(), mx[sel].max(), np.median(mx[sel])))
