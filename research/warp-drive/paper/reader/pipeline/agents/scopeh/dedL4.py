"""SCOPE-H: level four, from a ZS record and round 24's: Z alone and S alone at round 24's parameters (deduced, fixed
parameters, so lower figures of the re-optimised gains), and the closing / s_* split after ZS. usage: dedL4.py [SUF]"""
import json, math, sys
L = math.log10; suf = sys.argv[1] if len(sys.argv) > 1 else '_ZS'
lg = lambda *a: L(sum(10 ** x for x in a))
for s, u, nm in ((1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')):
    try:
        b = json.load(open('base/levelV_s%d_4_%s_vq_dDK_w5s.json' % (s, u))); v = json.load(open('levelV_s%d_4_%s_vq_dDK%s.json' % (s, u, suf)))
    except FileNotFoundError:
        print(nm, '-'); continue
    b = b[list(b)[0]]['rule']['1|-']; v = v[list(v)[0]]['rule']['1|-']
    c8 = L(8 * 2 ** 0.5); SF0, SM0, g0 = b[23] - c8, b[24], b[12]; SF1, SM1, g1 = v[23] - c8, v[24], v[12]; ab = v[29]['SMab']
    dSM = lg(ab[0], ab[1]) - lg(ab[2], ab[3]); dSF = SF1 - SF0
    tot0 = lg(SF0, SM0)
    dZ = tot0 - lg(SF0 + dSF, SM0); dS = tot0 - lg(SF0, SM0 + dSM)
    gS = min(dS, -g0) if g0 < 0 else 0.0
    print('%-6s base %.4f  ZS %.4f (%+.4f) | base SF %.3f SM %.3f (SM-SF %+.3f) gap %+.4f | ZS SF %.3f SM %.3f (SM-SF %+.3f) gap %+.4f | dSM %+.3f dSF %+.3f'
          % (nm, b[0], v[0], v[0] - b[0], SF0, SM0, SM0 - SF0, g0, SF1, SM1, SM1 - SF1, g1, dSM, dSF))
    print('        at round 24 params: Z alone lifts the closing by %.4f (%s); S alone lifts it by %.4f -> gain %.4f (%s)'
          % (dZ, 'closing binds before and after' if g0 < 0 else 's_* binds: 0', dS, gS, 'capped by the s_* gap' if g0 < 0 and dS > -g0 else ('s_* binds' if g0 >= 0 else 'closing')))
