import json, math
from summarize import G0B, LOGB, fix
CASES = [('s1', '-2.0', 'seed 1, D_A'), ('s2', '-2.0', 'seed 2, D_A'), ('s1', '-1.1', 'seed 1, D*'), ('s2', '-1.1', 'seed 2, D*')]
def L(seed, ust):
    return fix(json.load(open('levelN_%s_34567_%s.json' % (seed, ust)))['%.2f' % float(ust)])
def dec(v):
    return 'GO' if v <= 25 else ('in between' if v <= 35 else 'NO-GO')
D = {c: L(c[0], c[1]) for c in CASES}
def best(rows, f):
    return min([r for k, r in rows.items() if k.startswith('x')], key=f)
print('### P-HF as written (merged closing)\n')
print('| N | ' + ' | '.join(c[2] for c in CASES) + ' |'); print('|---|' + '---|' * 4)
for N in '34567':
    cells = []
    for c in CASES:
        r = best(D[c]['levels'][N], lambda x: -x['logf']); fl = D[c]['levels'][N]['floor1']
        cells.append('F²G %.1f (floor %.1f) · M_w %.1f · f 10^%.1f · ϱ 10^%.0f · μ %g · %s' % (r['logF2G'], fl['logF2G'], r['logMw'], r['logf'], r['logrho'], r['mu'], dec(r['logF2G'])))
    print('| %s | ' % N + ' | '.join(cells) + ' |')
print('\n### rates and constants at the P-HF optimum\n')
print('| N | ' + ' | '.join(c[2] for c in CASES) + ' |'); print('|---|' + '---|' * 4)
for N in '34567':
    cells = []
    for c in CASES:
        r = best(D[c]['levels'][N], lambda x: -x['logf']); fl = D[c]['levels'][N]['floor1']; m = r['med']
        cells.append('F² %.1f (no cross %.1f) · G %.1f · Λ %.0e · 𝔠_N %.0e · 𝔤_N %.0e · k₁ %.0e · C_∞ %.0e · 𝔰₁ %.0e' % (r['L'], fl['L'], r['logG'], m['Lammax'], m['cNmax'], m['gNmax'], m['k1max'], m['Cinfmax'], r['s1']))
    print('| %s | ' % N + ' | '.join(cells) + ' |')
print('\n### best practice: G0b-type nonlinear constant with the level-N rates, mu^-N/2 (and mu^-N)\n')
print('| N | ' + ' | '.join(c[2] for c in CASES) + ' |'); print('|---|' + '---|' * 4)
for N in '34567':
    cells = []
    for c in CASES:
        r = best(D[c]['levels'][N], lambda x: x['g0btype']['Mw_half']); e = best(D[c]['levels'][N], lambda x: x['g0btype']['Mw_full'])
        f = LOGB - r['g0btype']['Mw_half'] - math.log10(r['conv_s']); fe = LOGB - e['g0btype']['Mw_full'] - math.log10(e['conv_s'])
        cells.append('F² %.1f · F²G %.1f · M_w %.1f · f 10^%.1f · μ %g | μ^-N: M_w %.1f, f 10^%.1f' % (r['L'], r['g0btype']['F2G_half'], r['g0btype']['Mw_half'], f, r['mu'], e['g0btype']['Mw_full'], fe))
    print('| %s | ' % N + ' | '.join(cells) + ' |')
print('\n### graded Lambda (lever), and graded + level-matched mu power\n')
for N in '346':
    cells = []
    for c in CASES:
        rows = D[c]['levels'][N]
        g = best(rows, lambda x: -x['graded']['logf'])
        gh = min([(x['graded']['logMw'] - N_ * math.log10(1 / x['mu']), x['graded']['logf'] + N_ * math.log10(1 / x['mu']), x['mu']) for k, x in rows.items() if k.startswith('x') for N_ in [int(N) / 2]], key=lambda t: t[0])
        cells.append('graded M_w %.1f f 10^%.1f 𝔰₁ %.0e | + μ^-N/2: M_w %.1f f 10^%.1f (μ %g)' % (g['graded']['logMw'], g['graded']['logf'], g['graded']['s1'], gh[0], gh[1], gh[2]))
    print('| %s | ' % N + ' | '.join(cells) + ' |')
