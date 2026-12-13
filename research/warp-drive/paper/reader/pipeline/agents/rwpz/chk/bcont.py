"""WP-Z items 4-5: the bulk matrix 2 Omega^2 (b_kl) and the diagonals of E_o, E_i at WP-CPL's four precv test cells
(centres of precv_{1A,1S,2A,2S}.log, half-widths 2^-k, k = 8, 10, 12), new (u, v) weights against WP-CPL's old ones:
  * containment (the item-5 requirement): the fixed cpl.py's enclosures (B_k_l upper, Eo_3/Ei_3 lower, T_lo lower,
    sqcO3 upper) against the fixed bfloat (FLOAT, independent) at the 27 points centre + 0.9 2^-k {-1, 0, 1}^3, both on
    the new weights; and the old cpl.py's route (WEIGHTS='approx') against bfloat's old weights, as a regression check;
  * negative control: the new enclosures against the OLD weights' float at 1S, where the weights differ by percents,
    must miss (an enclosure that holds both would not resolve the weights);
  * the change: new - old at the centre (FLOAT, bfloat) and of the enclosures."""
import sys, os, json, itertools, time
import numpy as np
CODE = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpz/run/code'
sys.path.insert(0, CODE)
import cpl, bfloat as BF
import tmk as TK, cells as CL
TK.set_order(3)
CEN = {'1A': (1, [-0.3005160093307495, 0.23199999332427979, -0.5]), '1S': (1, [0.7442479729652405, 0.41756701469421387, -0.5]),
       '2A': (2, [-0.8196449875831604, -0.24800002574920654, -0.5]), '2S': (2, [-0.6617149710655212, 0.6209999918937683, -0.5])}
KS = (8, 10, 12)
BK = ['B_%d_%d' % (k, l) for k in range(4) for l in range(k, 4)]
out = {}; allok = True; negok = True
for case, (seed, c) in CEN.items():
    c = np.round(np.array(c) / 2.0 ** -24) * 2.0 ** -24
    bg = CL.Background(seed)
    out[case] = {}
    for k in KS:
        d = 0.9 * 2.0 ** -k
        pts = [tuple(c + d * np.array(s)) for s in itertools.product((-1, 0, 1), repeat=3)]
        bx = np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c]])
        rec = {}
        for w in ('seed', 'approx'):
            cpl.WEIGHTS = w
            t0 = time.process_time()
            r = cpl.cell_quantities(bg, bx, [case], N=4, want=('B',))
            tc = time.process_time() - t0
            fl = BF.run(seed, pts, [case], weights=w)
            ctr = fl[13]                                   # (0, 0, 0)
            q = {}
            for b in BK:
                key = '%s_%s' % (b, case)
                q[b] = dict(enc=float(r[key][0]), f27=max(p[key] for p in fl), fc=ctr[key])
            for b in ('Eo_3', 'Ei_3'):
                key = '%s_%s' % (b, case)
                q[b] = dict(enc=float(r[key][0]), f27=min(p[key] for p in fl), fc=ctr[key], lower=True)
            q['sqcO3'] = dict(enc=float(r['sqcO3'][0]), f27=max(p['sqcO3'] for p in fl), fc=ctr['sqcO3'])
            q['T_lo'] = dict(enc=float(r['T_lo'][0]), f27=min(p['T'] for p in fl), fc=ctr['T'], lower=True)
            for nm, e in q.items():
                e['holds'] = bool(e['enc'] <= e['f27']) if e.get('lower') else bool(e['enc'] >= e['f27'])
            rec[w] = dict(q=q, cpu=tc, fl=fl)
        cpl.WEIGHTS = 'seed'
        okn = all(e['holds'] for e in rec['seed']['q'].values()); oko = all(e['holds'] for e in rec['approx']['q'].values())
        allok &= okn and oko
        # negative control: the new enclosures of the weight-dependent rows against the old weights' floats
        miss = []
        for b in ['B_3_3', 'Eo_3', 'Ei_3', 'B_0_3', 'B_1_3', 'B_2_3']:
            e = rec['seed']['q'][b]['enc']; lower = b.startswith(('Eo', 'Ei'))
            fo = (min if lower else max)(p['%s_%s' % (b, case)] for p in rec['approx']['fl'])
            miss.append((b, bool(e > fo) if lower else bool(e < fo)))
        nmiss = sum(m for _, m in miss)
        if case == '1S':
            negok &= nmiss > 0
        row = {w: {b: {kk: vv for kk, vv in e.items()} for b, e in rec[w]['q'].items()} for w in rec}
        row['cpu'] = {w: rec[w]['cpu'] for w in rec}; row['neg_miss'] = miss
        out[case][k] = row
        n, o = rec['seed']['q'], rec['approx']['q']
        print('%s k=%2d new holds %s, old holds %s | B_3_3 enc new %.9g old %.9g (rel %+.3e) | Eo_3 %.6g/%.6g (%+.3e) Ei_3 %.6g/%.6g (%+.3e) | B_0_0 %.6g/%.6g | new vs old floats missed %d/6 (%.1f+%.1f s)'
              % (case, k, okn, oko, n['B_3_3']['enc'], o['B_3_3']['enc'], n['B_3_3']['enc'] / o['B_3_3']['enc'] - 1,
                 n['Eo_3']['enc'], o['Eo_3']['enc'], n['Eo_3']['enc'] / o['Eo_3']['enc'] - 1,
                 n['Ei_3']['enc'], o['Ei_3']['enc'], n['Ei_3']['enc'] / o['Ei_3']['enc'] - 1,
                 n['B_0_0']['enc'], o['B_0_0']['enc'], nmiss, rec['seed']['cpu'], rec['approx']['cpu']), flush=True)
print('ALL CONTAINMENT', allok, '| NEGATIVE CONTROL (1S: new enclosures miss the old floats)', negok)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bcont.json'), 'w'), indent=1)
