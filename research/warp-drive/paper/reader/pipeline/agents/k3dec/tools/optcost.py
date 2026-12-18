#!/usr/bin/env python3
"""K3-DEC: CPU, wall time and disk of each option from striptree.json's cell counts (ESTIMATED).
Unit costs (read): letters 20.5 CPU-s per cell, cpl 12.7, cpf2 45.5 (MMAX 3: 155.4), ax 0.002 (R-WP-PROV s5, WP-AX's
measurements); L4 0 on new levels (042da6c7 `enable --l4 0`: levels other than 0 take the parent's values; read in the
code); CF and G^rho per element, 0 per new cell.  Wall: letters on p1A's two workers; cpl and cpf2 as addq, one serial
process each, run alone and in sequence after DONE (R-SCOPE-W m8, the reader-confirmed recipes).  Disk: about 1 KB per
cell of letters (WP-D, computed on chunks of 32) plus about 14 KB per cell of sidecars (the rwpax pilot's cpl, cplb,
cplc, cpf2 and ax files on 8-cell chunks: 111 KB per chunk), so 15 KB per cell, an upper figure.
Writes optcost.json.  Optional arguments: IN.json OUT.json (default striptree.json, optcost.json)."""
import json, sys
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
LET, CPL, CPF2, CPF3, AX = 20.5, 12.7, 45.5, 155.4, 0.002
NW = 2
def cost(n, cpf=CPF2):
    if n is None: return None
    cpu = n * (LET + CPL + cpf + AX) / 3600.0
    wall = n * (LET / NW + CPL + cpf + AX) / 86400.0
    return dict(cells=n, cpu_h=round(cpu), wall_days=round(wall, 1), disk_GB=round(n * 15e3 / 1e9, 2),
                letters_days=round(n * LET / NW / 86400.0, 1), addq_days=round(n * (CPL + cpf) / 86400.0, 1))
IN = sys.argv[1] if len(sys.argv) > 1 else S + '/k3dec/striptree.json'
OUT = sys.argv[2] if len(sys.argv) > 2 else S + '/k3dec/optcost.json'
d = json.load(open(IN))
out = []
print('model row (T, c, r0) | thr adds | retol 0.8 (B\') | retol 0.25 | retol 0.08 (A)   [cells; CPU-h; wall days (letters + serial addq); disk GB]')
for r in d['rows']:
    if r.get('thr_cells') == '>budget': continue
    row = dict(T=r['T'], c=r['c'], r0=r['r0'], thr=cost(r['thr_cells']), thr_complete=r['thr_complete'], thr_max=r['thr_max'],
               opts={t: cost(v) for t, v in r['retol'].items()},
               opts_mmax3={t: cost(v, CPF3) for t, v in r['retol'].items()})
    out.append(row)
    f = lambda c: 'no end' if c is None else '%d; %d; %.1f (%.1f+%.1f); %.2f' % (c['cells'], c['cpu_h'], c['wall_days'], c['letters_days'], c['addq_days'], c['disk_GB'])
    print('%5d %2d %.1f | %s%s | %s' % (r['T'], r['c'], r['r0'], f(row['thr']), '' if r['thr_complete'] else ' (thr not complete)',
          ' | '.join('%s: %s' % (t, f(c)) for t, c in row['opts'].items())))
json.dump(dict(units=dict(letters=LET, cpl=CPL, cpf2=CPF2, cpf_mmax3=CPF3, ax=AX, workers=NW, disk_per_cell_B=15e3), rows=out),
          open(OUT, 'w'), indent=1)
