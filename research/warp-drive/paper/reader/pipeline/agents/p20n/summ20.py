"""P-GRD20 spot checks: targets of each variant against the main run (_w), what binds, S_F, the lead of s_*'s sup."""
import json, os, math, re, subprocess, sys
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
TAGS = ['_w', '_wconv', '_wkc', '_wk0', '_wtip', '_wL30', '_wL100', '_wLc', '_wall30']
OFF = math.log10(8 * math.sqrt(2))
def load(seed, N, us, tg):
    fn = 'levelV_s%d_%d_%s%s.json' % (seed, N, us, tg)
    return json.load(open(fn))['%.2f' % float(us)] if os.path.exists(fn) else None
for N in (6, 4):
    for seed, us, name in CASES:
        ref = load(seed, N, us, '_w')
        for tg in TAGS:
            J = load(seed, N, us, tg)
            if J is None: continue
            v = J['rule']['1|-']
            P = J.get('patt', {}).get(str(N), {}).get('%g' % v[10], {})
            ss = P.get('ssup', {}).get('%g|%g' % (v[6], v[7]), {}).get('%g' % v[22])
            lead = ('%s by %.3f; next %s' % ({0: 'C_P0', 1: 'C_1', 2: 'entry'}[ss[0]], ss[1], {0: 'C_P0', 1: 'C_1', 2: 'entry'}[max([k for k in range(3) if k != ss[0]], key=lambda k: ss[2 + k])])) if ss else '-'
            gap = v[12]
            g = (v[0] - ref['rule']['1|-'][0]) if ref else float('nan')
            print('L%d %-7s %-8s %.3f (%+.3f) f %.3f rho %.3f | %s %.2f | mu %g x %g | S_F %.2f | lead %s' % (
                N, name, tg, v[0], g, v[1], v[2], 's_* binds, closing' if gap > 0 else 'closing binds, s_*', abs(gap), v[10], v[22], v[23] - OFF, lead))
