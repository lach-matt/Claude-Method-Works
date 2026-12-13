"""markdown tables for the report from the *_val.json files (log10 decades)"""
import json, sys, glob, os
SFX = os.environ.get("SFX", "_valw.json")
CASES = [('(1, D_A)', 's1_-2.0'), ('(2, D_A)', 's2_-2.0'), ('(1, D*)', 's1_-1.1'), ('(2, D*)', 's2_-1.1')]
LEAVES = ('SF_o', 'SF_i', 'SM_A', 'SM_B')
NAME = dict(SF_o='S_F, Σ₁ part', SF_i='S_F, Σ₂ part', SM_A='S_M, 𝔠^Mq₁ part', SM_B='S_M, 𝔠^Mq₂ part')


def fmt(x, p=4):
    return ('%+.' + str(p) + 'f') % x


def get(o, k, leaf):
    b = o['B'].get(k, {})
    return b.get(leaf)


for label, tag in CASES:
    fs = sorted(glob.glob('sgdump_%s_*%s' % (tag, SFX)))
    if not fs:
        print('#### %s: no result\n' % label); continue
    o = json.load(open(fs[0]))
    Ks = sorted([k for k in o['B'] if k.startswith('tau')], key=lambda s: int(s.split('|')[1]))
    print('#### %s  (`%s`)\n' % (label, fs[0]))
    hdr = ['leaf', 'E', "E′−E", "Et−E′ (i)", 'Tuv−Et (ii)', 'Ttau−Tuv (iii)'] + ['B(%s)−Ttau' % k.split('|')[1] for k in Ks] + ['B(uv,200)−Tuv', 'B(%s)−E' % Ks[-1].split('|')[1]]
    print('| ' + ' | '.join(hdr) + ' |'); print('|' + '---|' * len(hdr))
    for leaf in LEAVES:
        E = o['E'][leaf]; Ep = o['Erepro'][leaf]; Et = o['Et'].get(leaf, Ep); Tu = o['T']['uv'][leaf]; Tt = o['T']['tau'][leaf]
        row = [NAME[leaf], '%.4f' % E, '%+.0e' % (Ep - E) if Ep != E else '0', fmt(Et - Ep) if leaf.startswith('SM') else '—', fmt(Tu - Et), fmt(Tt - Tu)]
        for k in Ks:
            v = get(o, k, leaf); row.append(fmt(v - Tt) if v is not None else 'n/a')
        v = get(o, 'uv|200', leaf); row.append(fmt(v - Tu) if v is not None else '—')
        last = [k for k in Ks if get(o, k, leaf) is not None]
        row.append(fmt(get(o, last[-1], leaf) - E) + ('' if last[-1] == Ks[-1] else ' (K=%s)' % last[-1].split('|')[1]))
        print('| ' + ' | '.join(row) + ' |')
    print()
    print('cost: ' + '; '.join('%s: S_F %.1f s, S_M %s, cells %d → %d' % (
        k, o['B'][k].get('time_SF', 0), ('%.0f s' % o['B'][k]['time_SM']) if 'time_SM' in o['B'][k] else '—', o['B'][k]['base_cells'], o['B'][k]['cells'])
        for k in Ks + ['uv|200'] if k in o['B']) + '; quadratures T %.0f s; total %.0f s' % (o.get('T_time', 0), o.get('time', 0)))
    if 'T_rows' in o:
        Etd = {lf: o['Et'].get(lf, o['Erepro'][lf]) for lf in LEAVES}
        print('(ii) split: the face (T on the evaluator\'s own rows − Et): ' + ', '.join('%s %+.4f' % (lf, o['T_rows'][lf] - Etd[lf]) for lf in LEAVES)
              + '; the quadrature and the strip (Tuv − T on its rows): ' + ', '.join('%s %+.4f' % (lf, o['T']['uv'][lf] - o['T_rows'][lf]) for lf in LEAVES))
    if 'T_err' in o:
        print('quadrature T: refined t grid; its own error |T(NSUB 16) − T(NSUB 8)| (tau): ' + ', '.join('%s %.1e' % (k, v) for k, v in o['T_err']['tau'].items())
              + ('; T − T on uniform t (first version): ' + ', '.join('%s %+.4f' % (k, o['T']['tau'][k] - o['T_lin']['tau'][k]) for k in o['T']['tau']) if 'T_lin' in o else ''))
    print('refinements: ' + '; '.join('%s: S_F %s, S_M %s' % (k, o['B'][k].get('refinements_SF'), o['B'][k].get('refinements_SM')) for k in Ks))
    print('options: ' + '; '.join('%s: ∘ in %s slabs, form 2 in %s' % (k, o['B'][k].get('n_circ'), o['B'][k].get('n_form2')) for k in Ks if 'n_circ' in o['B'][k]),
          '| evaluator rows', o['rows_choice'], '| text/eval factor ratios (min, median, max)', {k: tuple(round(x, 4) for x in v) for k, v in o['factor_ratio_text_over_eval_rows'].items()},
          '| SMu_check %.1e' % o['SMu_check'], '| grid', o['grid'])
    print()


# the slab slack B(K) - Ttau with uniform slabs (the first runs, *_val.json) beside equal-mass slabs (*_valw.json)
print('@@SLACK@@ Slack against K: uniform slabs against equal-mass slabs (mix 0.2), log10 B(K) − Ttau\n')
print('| case | leaf | ' + ' | '.join('uniform %d | weighted %d' % (K, K) for K in (50, 200, 800)) + ' |')
print('|' + '---|' * 8)
for label, tag in CASES:
    fu = sorted(glob.glob('sgdump_%s_*_val.json' % tag)); fw = sorted(glob.glob('sgdump_%s_*_valw.json' % tag))
    if not fu or not fw:
        continue
    ou = json.load(open(fu[0])); ow = json.load(open(fw[0]))
    for leaf in LEAVES:
        Tt = ow['T']['tau'][leaf]
        row = [label, NAME[leaf]]
        for K in (50, 200, 800):
            for o in (ou, ow):
                v = get(o, 'tau|%d' % K, leaf); row.append(fmt(v - Tt) if v is not None else 'n/a')
        print('| ' + ' | '.join(row) + ' |')
print()

# the side: where the text's tau-integral is larger (Ttau > E) the slab sum must be >= E
print('@@SIDES@@ The side of every leaf at the largest K run\n')
print('| case | leaf | Ttau − E | K | B − E | B − Ttau | reading |')
print('|---|---|---|---|---|---|---|')
for label, tag in CASES:
    fs = sorted(glob.glob('sgdump_%s_*%s' % (tag, SFX)))
    if not fs:
        continue
    o = json.load(open(fs[0]))
    Ks = sorted([k for k in o['B'] if k.startswith('tau')], key=lambda s: int(s.split('|')[1]))
    for leaf in LEAVES:
        E = o['E'][leaf]; Tt = o['T']['tau'][leaf]
        last = [k for k in Ks if get(o, k, leaf) is not None]
        if not last:
            continue
        B = get(o, last[-1], leaf)
        if Tt > E:
            r = 'text larger: B ≥ E required, ' + ('holds' if B >= E else '**FAILS**')
        else:
            r = 'text smaller (%s): B ' % ('(i), (ii)' if leaf.startswith('SM') else '(ii)') + ('≥ E' if B >= E else '< E, allowed')
        print('| %s | %s | %s | %s | %s | %s | %s |' % (label, NAME[leaf], fmt(Tt - E), last[-1].split('|')[1], fmt(B - E), fmt(B - Tt), r))
print()

# the cost per case and K (equal-mass slabs)
print('@@COST@@\n')
print('| case | base cells | K | S_F time | S_F refinements (Σ₁, Σ₂) | S_M time | S_M refinements | cells made in the step | quadratures T | case total (to its last step) |')
print('|---|---|---|---|---|---|---|---|---|---|')
for label, tag in CASES:
    fs = sorted(glob.glob('sgdump_%s_*%s' % (tag, SFX)))
    if not fs:
        continue
    o = json.load(open(fs[0]))
    Ks = sorted([k for k in o['B'] if k.startswith('tau')], key=lambda s: int(s.split('|')[1])) + (['uv|200'] if 'uv|200' in o['B'] else [])
    for j, k in enumerate(Ks):
        b = o['B'][k]
        print('| %s | %d | %s | %s | %s | %s | %s | %s | %s | %s |' % (
            label if j == 0 else '', b['base_cells'], k.replace('tau|', '').replace('uv|', 'uv ') ,
            '%.1f s' % b['time_SF'] if 'time_SF' in b else '—', '%s, %s' % tuple(b['refinements_SF']) if 'refinements_SF' in b else '—',
            '%.0f s' % b['time_SM'] if 'time_SM' in b else '—', '{:,}'.format(b['refinements_SM']) if 'refinements_SM' in b else '—',
            '{:,}'.format(b['cells']), ('%.0f s' % o.get('T_time', 0)) if j == 0 else '', ('%.0f s' % o.get('time', 0)) if j == 0 else ''))
print()
