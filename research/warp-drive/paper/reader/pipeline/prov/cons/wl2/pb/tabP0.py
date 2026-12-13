"""RIG-S3: the table of the production W_P0 runs (r12 files)"""
import json, glob
CASES = [(1, 'A', 1e-05, 0.08), (2, 'S', 3e-06, 0.85), (1, 'S', 1e-06, 0.6), (2, 'A', 3e-05, 0.12)]
print('| case | μ | 𝔲₀ rule | t | W_P0^♭ (proved, rates FLOAT) | gap | end | U/(1 − 𝔵), 𝔵 FLOAT | time |')
print('|---|---|---|---|---|---|---|---|---|')
for s, d, mu, x in CASES:
    for fn in sorted(glob.glob('W_s%d_%s_mu%g_P0_*_r12.json' % (s, d, mu))):
        R = json.load(open(fn))
        st = R['entry_status']; rule = 'C (Z₀ 6.7)' if 'rule C' in st else 'A'
        t = st.split('y0h = ')[1].split(' mu')[0]
        end = 'complete' if R['done'] else ('cell cap' if R['levels'][-1]['hot'] * 8 > 400000 else 'stall/level cap')
        print('| (%d, %s) | %g | %s | %s | [%.4e, %.4e] | %.1f %% | %s | %.3e | %.0f s |' % (s, 'D_A' if d == 'A' else 'D*', mu, rule, t,
              R['lower'], R['upper'], 100 * R['gap'], end, R['upper'] / (1 - x), R['total_s']))
