"""print the validation tables (log10 decades) from *_val.json"""
import json, sys


def f(b, leaf, ref, fmt='%+.4f'):
    return (fmt % (b[leaf] - ref)) if leaf in b else 'n/a'


for fn in sys.argv[1:]:
    o = json.load(open(fn))
    print('##', fn.split('/')[-1])
    print('checks', {k: '%.2e' % v for k, v in o['checks'].items()}, 'SMu_check %.2e' % o['SMu_check'], 'grid', o['grid'])
    Ks = sorted(o['B'], key=lambda s: (s.split('|')[0] != 'tau', int(s.split('|')[1])))
    kt = [k for k in Ks if k.startswith('tau')]
    hdr = ['leaf', 'E', "E'-E", "Et-E'", 'Tuv-Et', 'Ttau-Tuv'] + ['B(%s)-Ttau' % k for k in Ks] + ['B(%s)-E' % kt[-1]]
    print(' | '.join(hdr))
    for leaf in ('SF_o', 'SF_i', 'SM_A', 'SM_B'):
        E = o['E'][leaf]; Ep = o['Erepro'][leaf]; Et = o['Et'].get(leaf, Ep); Tu = o['T']['uv'][leaf]; Tt = o['T']['tau'][leaf]
        row = [leaf, '%.5f' % E, '%+.1e' % (Ep - E), '%+.4f' % (Et - Ep), '%+.4f' % (Tu - Et), '%+.4f' % (Tt - Tu)]
        row += [f(o['B'][k], leaf, Tt) for k in Ks]
        row += [f(o['B'][kt[-1]], leaf, E)]
        print(' | '.join(row))
    for k in Ks:
        b = o['B'][k]
        print(k, 'cells %d->%d ref SF %s SM %s circ %s form2 %s tSF %s tSM %s label %s' % (
            b['base_cells'], b['cells'], b.get('refinements_SF'), b.get('refinements_SM'), b.get('n_circ'), b.get('n_form2'),
            '%.1f' % b['time_SF'] if 'time_SF' in b else '-', '%.1f' % b['time_SM'] if 'time_SM' in b else '-', b['label']))
    print('T_time %.1f total %.1f' % (o.get('T_time', 0), o.get('time', 0)))
    print('factor ratio text/eval (rows)', o['factor_ratio_text_over_eval_rows'], o['rows_choice'])
    print()
