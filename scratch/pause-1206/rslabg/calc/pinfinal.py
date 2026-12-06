"""R-SLAB-G: the moves of the closing's needs of f and rho in D_A when the record's leaves are replaced by the text's
integrals of the same stub.  S_F + S_M: Ttau (the text's integral, the report's §4.3 quadrature) and B (the bound at
the largest K run).  conv_s, conv_r (weight 1 = S_0): the limit of the slab bound (given on the command line as
log10 limit - E; None where not measured).  f = log sp + leps - log conv_s; rt1 = log(1 - sp) + leps - log(cr cvr + eMc eta0)
with cvr proportional to conv_r; leps = lclose = log(0.1/Kc) - log(S_F + S_M) where the closing binds.
usage: pinfinal.py CASE dCs dCr  (dCs, dCr in decades or 'na')"""
import json, math, sys
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
L = lambda *xs: math.log10(sum(10 ** x for x in xs))
l8 = math.log10(8 * math.sqrt(2))
T = {'s1_4_-2.0': (+0.0536, +0.0700, +0.0087, +0.0281), 's2_4_-2.0': (+0.0608, +0.0719, -0.0386, -0.0127)}
B = {'s1_4_-2.0': (+0.0560, +0.0717, +0.0241, +0.0430), 's2_4_-2.0': (+0.0659, +0.0766, -0.0276, -0.0038)}
PIN = {'s1_4_-2.0': (-20.47, -20.62), 's2_4_-2.0': (-19.41, -19.53)}
case = sys.argv[1]; dCs = None if sys.argv[2] == 'na' else float(sys.argv[2]); dCr = None if sys.argv[3] == 'na' else float(sys.argv[3])
J = json.load(open(S + '/comb27/levelV_%s_vq_dDK_XSC.json' % case)); r = J[list(J)[0]]['rule']['1|-']
f, rho, sstar = r[0], r[2], r[12]
so, si = r[29]['SFoi']; sa, sb = r[29]['SMab'][:2]
lsf_c = r[23] - l8; base = L(lsf_c, r[24])
crcvr, emc = r[18], r[19]
pr, pf = PIN[case]
print('%s record f %.5f rho %.5f s* %+.4f; pins rho_t %.2f f %.2f -> pin/need now: f 1/%.2f rho 1/%.2f' % (case, f, rho, sstar, pr, pf, 10 ** (f - pf), 10 ** (rho - pr)))
for nm, D in (('Ttau', T[case]), ('B', B[case])):
    dS = L(lsf_c + L(so + D[0], si + D[1]) - L(so, si), L(sa + D[2], sb + D[3])) - base
    dl = -dS if sstar < 0 else min(0.0, sstar - dS)
    df = dl - (dCs or 0.0)
    # rho via rt1: the c_r cvr term dominates (eMc eta0 is 10^-11 of it)
    dr = dl - (L(crcvr + (dCr or 0.0), emc) - L(crcvr, emc))
    print('  %-4s dlog(S_F+S_M) %+.4f | need of f %+.4f%s -> f target/need 1/%.2f | need of rho (S_0) %+.4f%s -> 1/%.2f'
          % (nm, dS, df, '' if dCs is not None else ' (S only)', 10 ** (f + df - pf), dr, '' if dCr is not None else ' (S only)', 10 ** (rho + dr - pr)))
