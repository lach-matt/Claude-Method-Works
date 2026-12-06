"""RIG-S1: the report's tables from the run records (markdown)"""
import json, os, sys
CASES = [(1, '-2.0', 'D_A'), (2, '-2.0', 'D_A'), (1, '-1.1', 'D*'), (2, '-1.1', 'D*')]
def rec(s, u, v):
    fn = 'levelV_s%d_4_%s_vH_%s.json' % (s, u, v)
    if not os.path.exists(fn):
        return None
    row = list(json.load(open(fn)).values())[0]
    return row
def fr(row):
    r = row['rule']['1|-']; return r
VARS = [('w5lam', 'exact Λ_k, Λ^R_k, growth ratios (lam)'), ('w5mex', '+ exact terms of def:tl5-hfxi-terms (mex)'),
        ('w5zpt', '𝔷 from jets, pointwise (zpt)'), ('w5tilt1', 'D^κ, φ(τ₁, τ₂), LP on τ (tilt1)'), ('w5thr', 'thresholds from bounds (thr)'),
        ('w5gres', 'residual conversion 𝒞_f = 2𝒮₀[𝒢] (gres)'), ('w5allP', 'all of these (allP)')]
print('| change | ' + ' | '.join('(%d, %s)' % (s, d) for s, u, d in CASES) + ' |')
print('|---|' + '---|' * len(CASES))
base = {c: rec(c[0], c[1], 'w5base') for c in CASES}
print('| G0w (base, reproduced) | ' + ' | '.join(('%.4f / %.4f' % tuple(fr(base[c])[1:3])) if base[c] else '—' for c in CASES) + ' |')
for v, lab in VARS:
    cells = []
    for c in CASES:
        r = rec(c[0], c[1], v)
        if r is None or base[c] is None:
            cells.append('—'); continue
        a, b = fr(r), fr(base[c])
        cells.append('%+.3f / %+.3f' % (a[1] - b[1], a[2] - b[2]))
    print('| %s | %s |' % (lab, ' | '.join(cells)))
print()
print('| case | G0w f / ϱ | G0w targets f/10, ϱ_t = ϱ/10 | S1 everything on, δ = 0: f / ϱ | S1 f/10 | S1 ϱ/10 (no factor) | 2 max 𝒢_J | S1 ϱ_t = ϱ/(10 · 2 max 𝒢_J) | ε̄ = δ^Ξ |')
print('|---|---|---|---|---|---|---|---|---|')
for c in CASES:
    b = base[c]; a = rec(c[0], c[1], 'w5allP'); d = rec(c[0], c[1], 'w5allPd0.005')
    if b is None or a is None:
        print('| (%d, %s) | %s | — | — | — | — | — | — | — |' % (c[0], c[2], ('%.3f / %.3f' % tuple(fr(b)[1:3])) if b else '—')); continue
    rb, ra = fr(b), fr(a); g = list(a['rig_gres'].values())[0]; agg = ra[-1]['agg']
    rd = fr(d) if d else None
    eps = min(agg['lclose'], agg['leps_s'])
    fac, facs = g['rho_t_factor'], '10^%.2f' % g['rho_t_factor']
    RF = json.load(open('rowfactor.json')) if os.path.exists('rowfactor.json') else {}
    rf = RF.get(str(c[0])) if c[2] == 'D_A' else None
    if isinstance(rf, dict) and rf['factor_DA'] > fac:
        facs = '10^%.2f (lattice 10^%.2f; the row u = −2 sets it)' % (rf['factor_DA'], fac); fac = rf['factor_DA']
    print('| (%d, %s) | %.3f / %.3f | %.3f / %.3f | %.3f / %.3f | %.3f | %.3f | %s | %.3f | 10^(%.2f) |' % (c[0], c[2], rb[1], rb[2], rb[1] - 1, rb[2] - 1, ra[1], ra[2],
          ra[1] - 1, ra[2] - 1, facs, ra[2] - 1 - fac, eps))
