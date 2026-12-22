"""R-SLAB-G: how far f and rho of the record move at the record's own choice when the evaluator's leaves are replaced
by the text's (slab bounds B at K, mode tau).  Uses levelM_dz.py's formulas (2566-2588) with the record row's stored
pieces; S_F and S_M moves from the report's per-leaf B - E (or Ttau - E); r_w, r_M, eps_M, conv from validate_r json.
usage: fullmove.py CASE VALR.json KEY"""
import json, math, sys
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
L = lambda *xs: math.log10(sum(10 ** x for x in xs))
l8 = math.log10(8 * math.sqrt(2))
case, vfn, key = sys.argv[1], sys.argv[2], sys.argv[3]
T = {'s1_4_-2.0': (+0.0536, +0.0700, +0.0087, +0.0281), 's2_4_-2.0': (+0.0608, +0.0719, -0.0386, -0.0127),
     's1_4_-1.1': (-0.0569, -0.0236, -0.1836, -0.1573), 's2_4_-1.1': (-0.0173, -0.0036, -0.0959, -0.0759)}
B = {'s1_4_-2.0': (+0.0560, +0.0717, +0.0241, +0.0430), 's2_4_-2.0': (+0.0659, +0.0766, -0.0276, -0.0038),
     's1_4_-1.1': (-0.0534, -0.0212, -0.1759, -0.1482), 's2_4_-1.1': (-0.0137, +0.0013, -0.0868, -0.0659)}
J = json.load(open(S + '/comb27/levelV_%s_vq_dDK_XSC.json' % case)); r = J[list(J)[0]]['rule']['1|-']
V = json.load(open(vfn)); E = V['E']; Bv = V['B'][key]
f, rho, by = r[0], r[2], r[3]; leta0 = r[4]; t1, t2, rr, sp, s1, eta_ = r[6], r[7], r[8], r[11], r[13], r[14]
rt1, rt2, rt3 = r[15], r[16], r[17]; lcrcvr, leMceta = r[18], r[19]
so, si = r[29]['SFoi']; sa, sb = r[29]['SMab'][:2]
lsf_c = r[23] - l8; base = L(lsf_c, r[24])
eta0 = 10 ** leta0
print(case, key, 'record f %.5f rho %.5f (by %d) eta0 10^%.4f; rt1 %.4f rt2 %.4f rt3 %.4f; closing-s* %.4f' % (f, rho, by, leta0, rt1, rt2, rt3, r[12]))
print('  eta0 terms: 0.5 s1 = 10^%.4f, (r/2)/(R0+rM0) = 10^%.4f (E)' % (math.log10(0.5 * s1), math.log10(rr / 2 / (E['R0'] + E['rM0']))))
for nm, D in (('Ttau', T[case]), ('B', B[case])):
    dS = L(lsf_c + L(so + D[0], si + D[1]) - L(so, si), L(sa + D[2], sb + D[3])) - base
    # f = log10 sp + leps/LN - log10 conv_s ; the closing binds (r[12] < 0) so leps moves by -dS (it binds harder when dS > 0)
    dleps = -dS if r[12] < 0 else min(0.0, r[12] - dS) if dS > 0 else 0.0
    for cs_nm in ('conv_s_w', 'conv_s'):
        dcs = math.log10(Bv[cs_nm] / E['conv_s'])
        fn = f + dleps - dcs
        # rho: rt1 = log(1-sp) + leps - log(cr cvr + eMc eta0); cvr scales with conv_r; eMc with eps_M; eta0 may move
        cr_nm = 'conv_r_w' if cs_nm == 'conv_s_w' else 'conv_r'
        crcvr = 10 ** lcrcvr * Bv[cr_nm] / E['conv_r']
        e0n = min(eta0, rr / 2 / (Bv['R0'] + Bv['rM0'])) if (rr / 2 / (E['R0'] + E['rM0'])) <= eta0 * (1 + 1e-9) else eta0
        # (if eta0 was not set by the r-budget term it stays unless the new term falls below it)
        e0n = min(e0n, rr / 2 / (Bv['R0'] + Bv['rM0']))
        eMe = Bv['eMc'] * e0n
        rt1n = rt1 + dleps - math.log10(crcvr + eMe) + math.log10(10 ** lcrcvr + 10 ** leMceta)
        rt2n = math.log10(rr / 2 / (Bv['Rrho'] + Bv['rMr']))
        rhon = min(rt1n, rt2n, rt3)
        print('  %-4s S_F+S_M %+.4f | eps as %-8s: f %.5f (%+.4f)  rho %.5f (%+.4f) [rt1 %.4f rt2 %.4f rt3 %.4f]  eta0 10^%.4f  min(f, rho) %+.4f'
              % (nm, dS, cs_nm, fn, fn - f, rhon, rhon - rho, rt1n, rt2n, rt3, math.log10(e0n), min(fn, rhon) - min(f, rho)))
