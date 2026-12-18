import json, math
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
L=lambda *xs: math.log10(sum(10**x for x in xs))
l8 = math.log10(8*math.sqrt(2))
T = {'s1_4_-2.0': (+0.0536, +0.0700, +0.0087, +0.0281), 's2_4_-2.0': (+0.0608, +0.0719, -0.0386, -0.0127),
     's1_4_-1.1': (-0.0569, -0.0236, -0.1836, -0.1573), 's2_4_-1.1': (-0.0173, -0.0036, -0.0959, -0.0759)}
B = {'s1_4_-2.0': (+0.0560, +0.0717, +0.0241, +0.0430), 's2_4_-2.0': (+0.0659, +0.0766, -0.0276, -0.0038),
     's1_4_-1.1': (-0.0534, -0.0212, -0.1759, -0.1482), 's2_4_-1.1': (-0.0137, +0.0013, -0.0868, -0.0659)}
for c in T:
    J=json.load(open(S+'/comb27/levelV_%s_vq_dDK_XSC.json'%c)); r=J[list(J)[0]]['rule']['1|-']
    so, si = r[29]['SFoi']; sa, sb = r[29]['SMab'][:2]
    lsf_c = r[23] - l8
    base = L(lsf_c, r[24])
    print(c, 'f %.5f (lf %.5f) rho %.5f by %s  rt1 %.5f rt2 %.5f rt3 %.5f  S_F(closing) %.4f S_M %.4f log(S_F+S_M) %.4f' % (r[0], r[1], r[2], r[3], r[15], r[16], r[17], lsf_c, r[24], base))
    for nm, D in (('Ttau', T[c]), ('B', B[c])):
        lsf = lsf_c + L(so + D[0], si + D[1]) - L(so, si); lsm = L(sa + D[2], sb + D[3])
        d = L(lsf, lsm) - base
        print('   %-4s dS_F %+.4f dS_M %+.4f dlog(S_F+S_M) %+.4f -> f/10 %.5f rho/10 (if rt1) %.5f' % (nm, lsf - lsf_c, lsm - r[24], d, r[0] - 1 - d, r[2] - 1 - d))
