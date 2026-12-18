#!/usr/bin/env python3
"""W-L2: the joint run's table from jointH's output (markdown rows).  usage: tabH.py out.json spec.json"""
import json, sys
d = json.load(open(sys.argv[1]))
sp = {x['name']: x for x in json.load(open(sys.argv[2]))}
print('| case | W (stage) | ΔW vs record | own split: pins (ρ_t, f), by | margin21 / with allowance | swept: pins, by | margin21 / with allowance | f, ϱ | F1 rows (own/swept) | adm. |')
print('|---|---|---|---|---|---|---|---|---|---|')
for c in d:
    o, s = c['own_split'], c['swept']
    st = sp[c['name']].get('W_stage') or 'record'
    print('| %s | %.6f (%s) | %+.6f | (%.2f, %.2f), %s | %.4f / %.4f | (%.2f, %.2f), %s | %.4f / %.4f | %.5f, %.5f | %s/%s | %s/%s |' % (
        c['name'], c['log10W'], st, c['delta_W'], o['pin_rho_t'], o['pin_f'], o['by_eps'], o['margin21'], o['margin21_allow'],
        s['pin_rho_t'], s['pin_f'], s['by_eps'], s['margin21'], s['margin21_allow'], o['f'], o['rho'], o['F1_rows'], s['F1_rows'],
        o['admissible'], s['admissible']))
