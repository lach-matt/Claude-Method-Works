import json, math
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
L=lambda *xs: math.log10(sum(10**x for x in xs))
# report §4 table: Ttau-E and B-E per leaf (SF_o, SF_i, SM_A, SM_B)
T = {'s1_4_-2.0': (+0.0536, +0.0700, +0.0087, +0.0281), 's2_4_-2.0': (+0.0608, +0.0719, -0.0386, -0.0127),
     's1_4_-1.1': (-0.0569, -0.0236, -0.1836, -0.1573), 's2_4_-1.1': (-0.0173, -0.0036, -0.0959, -0.0759)}
B = {'s1_4_-2.0': (+0.0560, +0.0717, +0.0241, +0.0430), 's2_4_-2.0': (+0.0659, +0.0766, -0.0276, -0.0038),
     's1_4_-1.1': (-0.0534, -0.0212, -0.1759, -0.1482), 's2_4_-1.1': (-0.0137, +0.0013, -0.0868, -0.0659)}
for c in T:
    J=json.load(open(S+'/comb27/levelV_%s_vq_dDK_XSC.json'%c)); r=J[list(J)[0]]['rule']['1|-']
    so, si = r[29]['SFoi']; sa, sb = r[29]['SMab'][:2]
    off = r[23] - L(so, si)          # qm 8 sqrt2
    assert abs(L(sa, sb) - r[24]) < 1e-9, (L(sa,sb), r[24])
    base = L(r[23], r[24])
    out = []
    for nm, D in (('Ttau', T[c]), ('B', B[c])):
        lsf = off + L(so + D[0], si + D[1]); lsm = L(sa + D[2], sb + D[3])
        out.append('%s dlSF %+.4f dlSM %+.4f dlog(SF+SM) %+.4f' % (nm, lsf - r[23], lsm - r[24], L(lsf, lsm) - base))
    print(c, 'f %.5f rho %.5f lSF %.4f lSM %.4f off %.4f' % (r[0], r[2], r[23], r[24], off)); print('   ', out[0]); print('   ', out[1])
