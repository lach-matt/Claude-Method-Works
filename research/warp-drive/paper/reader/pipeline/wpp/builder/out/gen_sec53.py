"""WPP: section 5.3 of the report from the end-to-end runs (out/e2e_*.json)."""
import json, os
O = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpp/out/'
RUNS = [('(1, D_A)', 'e2e_s1_-2.0_K50_SF'), ('(2, D_A)', 'e2e_s2_-2.0_K50'), ('(1, D*)', 'e2e_s1_-1.1_K50_SF'), ('(2, D*)', 'e2e_s2_-1.1_K50_SF')]
# SLAB-G's refinement counts of S_F with its stub (SLAB-G §5.1), for the projection
SG = {'(1, D_A)': {200: 9504 + 2522, 800: 40795 + 9844}, '(2, D_A)': {200: 4171 + 2390, 800: 17086 + 9517},
      '(1, D*)': {200: 12354 + 2575, 800: 53076 + 10018}, '(2, D*)': {200: 6416 + 2446, 800: 34342 + 9361}}
rows = []; proj = []
for nm, tag in RUNS:
    f = O + tag + '.json'
    if not os.path.exists(f) or os.path.getsize(f) == 0:
        rows.append('| %s | not run | | | | | | | |' % nm); continue
    try:
        d = json.load(open(f)); st = d['steps'][0]
    except Exception:
        st = json.loads(open(f).readline())
    t = open(O + 'time_%s.txt' % tag).read().split()
    r, w = st['ref'], st['wpp']; s = w['stats']
    per_build = w['cpu'] / s['builds']
    ratio = s['builds'] / (r['nref'][0] + r['nref'][1])      # WPP builds per stub refinement at K = 50
    rw = st.get('wpp_rw')
    rows.append('| %s | %+.4f / %+.4f | %d + %d | %d + %d | %.2f s | %.1f s | %s / %s | %.3f s, %.1f | %s + %s s, %s MB |' % (
        nm, st['diff_dec']['SF_o'], st['diff_dec']['SF_i'], r['nref'][0], r['nref'][1], w['nref'][0], w['nref'][1], r['cpu'], w['cpu'],
        format(s['builds'], ','), format(s['built_cells'], ','), per_build, s['built_cells'] / s['builds'], t[3], t[5], t[9]))
    if rw:
        rows.append('|  | 𝔯_w with WPP (no stub reference): R_ϱ = %.4g, R₀ = %.4g (FLOAT) | | %d + %d, %d + %d | | %.1f s | %s / %s | %.3f s | |' % (
            rw['R_rho'], rw['R_0'], rw['nref'][0][0], rw['nref'][0][1], rw['nref'][1][0], rw['nref'][1][1], rw['cpu'],
            format(rw['builds'], ','), format(rw['built_cells'], ','), rw['cpu'] / rw['builds']))
    for K in (200, 800):
        proj.append((nm, K, SG[nm][K], ratio, per_build, SG[nm][K] * ratio * per_build))
L = ['| case | S_F with WPP − stub, Σ₁ / Σ₂ (decades) | stub refinements | WPP refinements | stub CPU | WPP CPU | builds / cells built | per build, cells per build | job CPU (user + sys), peak RSS |',
     '|---|---|---|---|---|---|---|---|---|'] + rows
L += ['', '**Projection (estimated) of the S_F step at K = 200 and K = 800**: SLAB-G\'s stub refinement counts there (SLAB-G §5.1) ×'
      ' the case\'s WPP builds per stub refinement at K = 50 × its CPU per build at K = 50; that is, WPP\'s S_F CPU at K = 50 scaled by the growth of the stub\'s refinements.', '',
      '| case | K | stub refinements | WPP builds per stub refinement at K = 50 | CPU per build | S_F CPU (estimated) |', '|---|---|---|---|---|---|']
for nm, K, n, ra, pb, c in proj:
    L.append('| %s | %d | %s | %.2f | %.3f s | %s s (%.1f h) |' % (nm, K, format(n, ','), ra, pb, format(round(c, -1), ',.0f'), c / 3600))
open(O + 'sec53_table.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
