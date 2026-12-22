"""RIG-S1: fill the report's placeholders from the run records and assemble RIG-S1.md (re-runnable; templates *.tmpl).
usage: python3 mktables.py > tables.md; python3 fill.py"""
import json, os
CASES = [(1, '-2.0', 'D_A'), (2, '-2.0', 'D_A'), (1, '-1.1', 'D*'), (2, '-1.1', 'D*')]
NM = {c: '(%d, %s)' % (c[0], c[2]) for c in CASES}

def rec(s, u, v):
    fn = 'levelV_s%d_4_%s_vH_%s.json' % (s, u, v)
    return list(json.load(open(fn)).values())[0] if os.path.exists(fn) else None

def fr(row):
    return row['rule']['1|-']

RF = json.load(open('rowfactor.json')) if os.path.exists('rowfactor.json') else {}
D = {}
for c in CASES:
    b, a, g = rec(c[0], c[1], 'w5base'), rec(c[0], c[1], 'w5allP'), rec(c[0], c[1], 'w5gres')
    gg = list(a['rig_gres'].values())[0]
    fac = gg['rho_t_factor']; rf = RF.get(str(c[0])) if c[2] == 'D_A' else None
    facr = rf['factor_DA'] if isinstance(rf, dict) else None
    fuse = max(fac, facr) if facr is not None else fac
    D[c] = dict(df=fr(a)[1] - fr(b)[1], dr=fr(a)[2] - fr(b)[2], gf=fr(g)[1] - fr(b)[1], gr=fr(g)[2] - fr(b)[2],
                cp=gg['conv_prog'], cv=gg['conv'], fac=fac, facr=facr, fuse=fuse,
                rhot=fr(a)[2] - 1 - fuse, rhot0=fr(b)[2] - 1, eps=min(fr(a)[-1]['agg']['lclose'], fr(a)[-1]['agg']['leps_s']))
rng = lambda xs, f='%.2f': (f % min(xs)) if f % min(xs) == f % max(xs) else (f + '–' + f) % (min(xs), max(xs))
V = list(D.values())
tab = open('tables.md').read().strip().split('\n\n')
X = {
 'SEED2-BASE': '(2, D_A) −19.5655 / −19.4569 (= g0w/levelV_s2_4_-2.0_vH_w5.json) and (2, D*) −24.6323 / −24.3382 (G0w\'s headline rows; the\nrecord\'s cr = 0.1 rows of that case come from G0w\'s multi-μ file and are not compared)',
 'TABLE-SWITCHES': tab[0] + '\n\n(f / ϱ: log₁₀ of the rule\'s f and ϱ before the division by 10; "—": not run in that case. The D_A rows of gres and allP are\nruns with 𝒢 interpolated as a ratio to the program\'s G_j.)',
 'TABLE-TARGETS': tab[1],
 'DELTA-MORE': '| (2, D_A), everything on (allP) | −0.0030 | −0.0147 | −0.0295 | 0.030 |',
 'CF-RANGE': rng([d['cv'] - d['cp'] for d in V]),
 'CF-LIST': ', '.join('%s %.3f → %.3f (%+.2f)' % (NM[c], d['cp'], d['cv'], d['cv'] - d['cp']) for c, d in D.items()),
 'GRES-READ': ', '.join('%+.2f / %+.2f at %s' % (d['gf'], d['gr'], NM[c]) for c, d in D.items()) + ' (log₁₀ 𝒞_f in §4)',
 'GF-RANGE': rng([-d['gf'] for d in V]) + ' decades',
 'ALLP-LIST': ', '.join('%+.2f / %+.2f %s' % (d['df'], d['dr'], NM[c]) for c, d in D.items()),
 'F-RANGE': rng([-d['df'] for d in V]), 'R-RANGE': rng([-d['dr'] for d in V]),
 'S5-F': ', '.join('%.2f %s' % (-d['df'], NM[c]) for c, d in D.items()),
 'S5-R': ', '.join('%.2f' % -d['dr'] for d in V),
 'RHOT-RANGE': rng([d['rhot0'] - d['rhot'] for d in V], '%.1f'),
 'FAC-DA': ' and '.join(sorted(set('10^%.1f' % d['fuse'] for c, d in D.items() if c[2] == 'D_A'))),
 'FAC-DS': '–'.join('10^%.1f' % x for x in sorted(set(round(d['fuse'], 1) for c, d in D.items() if c[2] == 'D*'))),
 'FACD-DA': rng([d['fuse'] for c, d in D.items() if c[2] == 'D_A'], '%.1f'),
 'FACD-DS': rng([d['fuse'] for c, d in D.items() if c[2] == 'D*'], '%.1f'),
 'FAC-LIST': ', '.join('10^%.2f %s' % (d['fuse'], NM[c]) for c, d in D.items())
             + (' (D_A with the row u = −2, where the maximum sits; the lattice alone gives 10^%.2f)' % D[CASES[0]]['fac'] if RF else ''),
 'EPS1A': '10^(%.2f)' % D[CASES[0]]['eps'],
}
if RF and all(isinstance(RF.get(k), dict) for k in ('1', '2')):
    r1, r2 = RF['1'], RF['2']
    dmu = [x for r in (r1, r2) for m, v in r['row_minus_interp'].items() if m != '1' for x in (v['min'], v['max'])]
    d1 = [x for r in (r1, r2) for x in (r['row_minus_interp']['1']['min'], r['row_minus_interp']['1']['max'])]
    X['G2ROW'] = ('The lattice\'s last D_A node is u = −2.4995; a row at u = −2 itself (g2row.npz: 10 v-nodes × 9 x-nodes, both seeds; gres2row/) '
                  'gives 10^%.2f for both seeds against the lattice\'s 10^%.2f, so D_A\'s factor is under-sampled by %.2f decades on the lattice, and '
                  'the table uses the row. At the row, 𝒢_j\'s ratio to the program\'s G_j differs from the lattice\'s interpolation by at most %.3f '
                  'decades at the μ of 𝒞_f (and by %+.2f to %+.2f at μ = 1), so 𝒞_f\'s interpolation stands.'
                  % (max(r1['factor_row'], r2['factor_row']), max(r1['factor_lattice'], r2['factor_lattice']),
                     max(r1['factor_row'], r2['factor_row']) - max(r1['factor_lattice'], r2['factor_lattice']), max(abs(x) for x in dmu), min(d1), max(d1)))
if os.path.exists('dense_fill.json'):
    X.update(json.load(open('dense_fill.json')))
import re as _re
X = {k: _re.sub(r'(?<![\w.])-(?=\d)', '−', v) for k, v in X.items()}
parts = ['RIG-S1.head.tmpl', 'RIG-S1.built.tmpl', 'RIG-S1.sections.tmpl', 'RIG-S1.s5.tmpl', 'RIG-S1.s6.tmpl', 'RIG-S1.s7.tmpl', 'RIG-S1.tail.tmpl',
         'RIG-S1.files.md']
out = []
for p in parts:
    if not os.path.exists(p):
        continue
    t = open(p).read()
    for _ in range(2):
        for k, v in X.items():
            t = t.replace(k, v)
    out.append(t.strip('\n'))
txt = '\n\n'.join(out) + '\n'
open('RIG-S1.md', 'w').write(txt)
import re
left = sorted(set(re.findall(r'\b(?:[A-Z0-9]+-){1,3}[A-Z0-9]+\b', txt)) - {'RIG-S1', 'S-RIG', 'P-RIG0', 'RIG-S1.md', 'G0w', 'C1'})
left = [k for k in left if not re.match(r'^(RIG|S\d|G0|P-|W-|C\d|D\d)', k) and k.isupper()]
print('written RIG-S1.md, %d lines; placeholders left: %s' % (txt.count('\n'), left))
