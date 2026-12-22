"""R-WP-Z: the fixed cpl.py on side B (x > 0), which none of WP-Z's checks reaches.  At k = 12 cells about the precv centres
mirrored to x = +0.5, and two cells near x = +1 (1S x = 0.995, 2S x = 0.995): every bulk / weight / scalar enclosure
against the fixed bfloat (FLOAT) at the 27 points centre + 0.9 2^-k {-1,0,1}^3; and cpl's side-B div Z enclosure against
bfloat's remark formula at the centre."""
import sys, os, json, itertools, time
import numpy as np
CODE = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpz/run/code'
sys.path.insert(0, CODE)
import cpl, bfloat as BF
import tmk as TK, cells as CL
TK.set_order(3)
CEN = [('1A', 1, [-0.3005160093307495, 0.23199999332427979, 0.5]), ('1S', 1, [0.7442479729652405, 0.41756701469421387, 0.5]),
       ('2A', 2, [-0.8196449875831604, -0.24800002574920654, 0.5]), ('2S', 2, [-0.6617149710655212, 0.6209999918937683, 0.5]),
       ('1S', 1, [0.7442479729652405, 0.41756701469421387, 0.995]), ('2S', 2, [-0.6617149710655212, 0.6209999918937683, 0.995])]
BK = ['B_%d_%d' % (k, l) for k in range(4) for l in range(k, 4)]
k = 12; out = []; allok = True; BG = {}
for case, seed, c in CEN:
    c = np.round(np.array(c) / 2.0 ** -24) * 2.0 ** -24
    if seed not in BG: BG[seed] = CL.Background(seed)
    bg = BG[seed]
    d = 0.9 * 2.0 ** -k
    pts = [tuple(c + d * np.array(s)) for s in itertools.product((-1, 0, 1), repeat=3)]
    bx = np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c]])
    assert bx[0, 2, 0] > 0
    row = dict(case=case, c=list(map(float, c)))
    for w in ('seed', 'approx'):
        cpl.WEIGHTS = w
        r = cpl.cell_quantities(bg, bx, [case], N=4, want=('B',))
        fl = BF.run(seed, pts, [case], weights=w)
        bad = []
        for b in BK:
            key = '%s_%s' % (b, case)
            if not r[key][0] >= max(p[key] for p in fl): bad.append(key)
        for b in ('Eo_3', 'Ei_3', 'Eo_0', 'Ei_1'):
            key = '%s_%s' % (b, case)
            if key in r and key in fl[0] and not r[key][0] <= min(p[key] for p in fl): bad.append(key)
        if not r['sqcO3'][0] >= max(p['sqcO3'] for p in fl): bad.append('sqcO3')
        if not r['T_lo'][0] <= min(p['T'] for p in fl): bad.append('T_lo')
        cpl.TRACE = []
        cpl.side_quantities(bg, bx, 'B', [case], N=4, want=('B',))
        dz = cpl.TRACE[0]['divZ']; cpl.TRACE = None
        g = BF.geometry(seed, [tuple(c)])[0]
        rem, cov, xt = BF.divz(g, BF.par_of(case), w)
        dlo, dhi = float(dz.lower()[0]), float(dz.upper()[0])
        row[w] = dict(bad=bad, divZ=[dlo, dhi], rem=rem, cov=cov, xterm=xt, divZ_holds_rem=bool(dlo <= rem <= dhi),
                      divZ_holds_cov=bool(dlo <= cov <= dhi), B33=float(r['B_3_3_%s' % case][0]),
                      Eo3=float(r['Eo_3_%s' % case][0]), Ei3=float(r['Ei_3_%s' % case][0]),
                      fl_B33_max=max(p['B_3_3_%s' % case] for p in fl), fl_Eo3_min=min(p['Eo_3_%s' % case] for p in fl))
    cpl.WEIGHTS = 'seed'
    allok &= row['seed']['bad'] == [] and row['seed']['divZ_holds_rem']
    out.append(row)
    s, a = row['seed'], row['approx']
    print('%s %s seed: bad %s, divZ [%.6e, %.6e] holds rem %s (%.6e) | approx: bad %s, divZ holds rem %s, holds cov %s (xterm %.3e)'
          % (case, row['c'], s['bad'], s['divZ'][0], s['divZ'][1], s['divZ_holds_rem'], s['rem'], a['bad'], a['divZ_holds_rem'],
             a['divZ_holds_cov'], a['xterm']), flush=True)
print('SIDE B ALL HOLD (seed):', allok)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sideb.json'), 'w'), indent=1, default=float)
