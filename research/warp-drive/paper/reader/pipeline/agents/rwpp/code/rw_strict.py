"""R-WPP: T3 and T5 of wpp_tests with strict containment counted (the tests accept 'contained or within 1e-14 / 1e-12
relative'); same inputs and seeds as the tests."""
import json
import numpy as np
import wpp as W
import wpp_tests as T
from wpp import P1, products, qxi

out = {}
rng = np.random.default_rng(7); n = 4000
H = [np.exp(rng.uniform(-4, 6, n)) for _ in range(4)]
qb = qxi(H); qf = T.evaluator_qq(H)
miss = {('%d%d' % (j, jj)): int(np.sum(~qb[j][jj].contains(qf[j][jj]))) for j in range(5) for jj in range(j + 1)}
out['T3_not_contained'] = {k: v for k, v in miss.items() if v}
out['T3_points_x_entries'] = n * 15
for nm, seed, sbs, mus, sc in (('1S', 21, '3e-4', '1e-6', 'S'), ('2A', 22, '1e-4', '3e-5', 'A')):
    Lk, LR, H, qq, I = T.random_products_inputs(3000, seed, sc)
    p = P1(Lk, LR, H, sbs, mus, 0.75)
    Ib = {k: v for k, v in I.items() if k not in W.ZEROTH_TEXT}
    o = products(Ib, p)
    sb, mu = float(sbs), float(mus)
    aD, bD, bK27 = T.evaluator_sums(Lk, LR, sb, mu, qq)
    E = T.evaluator_products(I, aD, bD, bK27, 1 + 2 * sb)
    res = {}
    for k in ('fx', 'kA', 'kB', 'CPv', 'CPr', 'CPp', 'CPz', 'K', 'Kr', 'K0', 'Kp', 'KD', 'KD0', 'KDr', 'Kal', 'ao', 'ai', 'bro', 'b0o'):
        f = E[k]; b = o[k]
        bad = ~b.contains(f)
        if np.any(bad):
            rel = np.abs(f - b.mid) / np.maximum(np.abs(f), 1e-300)
            wid = (b.upper() - b.lower()) / np.maximum(np.abs(b.mid), 1e-300)
            res[k] = dict(not_contained=int(bad.sum()), max_rel_outside=float(rel[bad].max()), relwidth_there=float(np.median(wid[bad])))
    out['T5_' + nm + '_not_contained'] = res
print(json.dumps(out, indent=1))
