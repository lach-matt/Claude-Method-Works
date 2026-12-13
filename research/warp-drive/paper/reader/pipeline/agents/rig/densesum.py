"""RIG-S1: the dense node set against G0w's grid, per aggregate (log10 decades; positive = larger on the dense nodes, i.e.
under-sampled on G0w's grid for a sup).  Pairs: (dense, G0w-grid baseline) with the same choices fixed in advance.
usage: densesum.py [D=dA2]  -> prints a markdown table, writes dense_table.md and dense_sum.json"""
import json, os, sys
D = sys.argv[1] if len(sys.argv) > 1 else 'dA2'
PAIRS = [('the program (G0w\'s formulas and choices)', 'levelV_s1_4_-2.0_vH_%s_node.json' % D, 'levelV_s1_4_-2.0_vH_w5base.json'),
         ('everything on (allP, its own choices)', 'levelV_s1_4_-2.0_vH_%s_allP.json' % D, 'levelV_s1_4_-2.0_vH_w5allPsv.json')]
AGG = [('lsupW', 'W (sup of the pointwise factor)'), ('lStot', 'S_tot'), ('lSF', 'S_F (face sup)'), ('lSM', 'S_M'), ('conv', '𝒞_f'),
       ('Rrho', 'R_ϱ'), ('lclose', 'closing ε'), ('leps_s', 'ε_s'), ('eta0', 'η₀')]
out = {}; lines = []
for lab, fd, fb in PAIRS:
    if not (os.path.exists(fd) and os.path.exists(fb)):
        lines.append('(%s: %s not yet run)' % (lab, fd if not os.path.exists(fd) else fb)); continue
    rd = list(json.load(open(fd)).values())[0]; rb = list(json.load(open(fb)).values())[0]
    res = {}
    for key in ('1|-', '0.1|-'):
        a, b = rd['rule'].get(key), rb['rule'].get(key)
        if not a or not b:
            continue
        ga, gb = a[-1].get('agg', {}), b[-1].get('agg', {})
        res[key] = dict(f=(a[1], b[1], a[1] - b[1]), rho=(a[2], b[2], a[2] - b[2]),
                        agg={k: (ga.get(k), gb.get(k), (ga[k] - gb[k]) if ga.get(k) is not None and gb.get(k) is not None else None) for k, _ in AGG},
                        same_choice=(a[4:8] == b[4:8]))
    adm = {}
    for nm, r in (('dense', rd), ('grid', rb)):
        m = r.get('rig_adm')
        if m:
            m = list(m.values())[0]
            adm[nm] = dict(nodes=max(v['nodes'] for v in m.values()), tilt=max(v.get('tilt', 0.0) for v in m.values()) or None)
    z = {nm: r.get('rig_z') for nm, r in (('dense', rd), ('grid', rb))}
    out[lab] = dict(rows=res, adm=adm, z=z, kappa={nm: {k: r['kappa'].get(k) for k in ('face_opt_CS_max', 'face4_max', 'merged_w4v4_max')} for nm, r in (('dense', rd), ('grid', rb))})
    lines.append('**%s** (%s against %s)\n' % (lab, fd, fb))
    lines.append('| quantity | ' + ' | '.join('row %s: dense / grid / Δ' % k for k in res) + ' |')
    lines.append('|---|' + '---|' * len(res))
    lines.append('| log₁₀ f | ' + ' | '.join('%.3f / %.3f / %+.3f' % v['f'] for v in res.values()) + ' |')
    lines.append('| log₁₀ ϱ | ' + ' | '.join('%.3f / %.3f / %+.3f' % v['rho'] for v in res.values()) + ' |')
    for k, nm in AGG:
        cells = []
        for v in res.values():
            x = v['agg'][k]
            cells.append('—' if x[2] is None else '%.3f / %.3f / %+.3f' % x)
        lines.append('| %s | %s |' % (nm, ' | '.join(cells)))
    if adm:
        lines.append('| admissibility factor λ_max (nodes%s) | %s |' % (', D^κ' if any(v.get('tilt') for v in adm.values()) else '',
                     ' ; '.join('%s %.4f%s' % (nm, v['nodes'], (' / D^κ %.4f' % v['tilt']) if v.get('tilt') else '') for nm, v in adm.items())))
    lines.append('')
txt = '\n'.join(lines)
print(txt)
open('dense_table.md', 'w').write(txt + '\n')
json.dump(out, open('dense_sum.json', 'w'), indent=1, default=str)
