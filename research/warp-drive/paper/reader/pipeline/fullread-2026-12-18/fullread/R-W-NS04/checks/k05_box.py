"""k05: Chapter 49's (D5) box with the orders the second form adds, at every parameter set of lem:fwd-box. Exact
(fractions). For (D5) at (m, s, N): tau = max(1, s+ + N), s_j in [s- - tau, s+], sigma = max(|s- - tau|, |s+|),
K' = ceil(sigma) + m + 2; symbol orders must lie in [-2 sigma - m - 1, 2 sigma + m + 1], Sobolev orders in
[-sigma - N - m - 2, K'], N of (e) at most s+ + N + sigma + m + 2. The box of the lemma is [-71, 71], [-51, 38], 63."""
from fractions import Fraction as Fr
import math
res = []
def ok(name, cond): res.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name)
# (label, m, s+, s-, N, tau printed, sigma printed); sigma None = printed only as a bound (<= 13)
sets = [('(G),(B) (2, s+1, 13)', 2, 12, -9, 13, 25, 34), ('(G),(B) (2, s, 13)', 2, 11, -10, 13, 24, 34),
        ('(Sv) s Step 2 (2, s, 11)', 2, 11, -10, 11, 22, 32), ('(Sv) s Step 4 (2, s, 12)', 2, 11, -10, 12, 23, 33),
        ('(Sv) s Step 3 (2, 13, 0)', 2, 13, 13, 0, None, 13),
        ('(Sv) (i) (2, 2, 9)', 2, 2, 2, 9, None, None), ('(Sv) (i) (2, 2, 11)', 2, 2, 2, 11, None, None),
        ('(Sv) (i) (2, 2, 12)', 2, 2, 2, 12, None, None), ('(Sv) (i) (2, 2, 13)', 2, 2, 2, 13, None, None),
        ('(Sv) s+2 Step 2 (2, s+2, 9)', 2, 13, -8, 9, 22, 30), ('(Sv) s+2 Step 4 (2, s+2, 10)', 2, 13, -8, 10, 23, 31),
        ('(Sv) s+2 Step 3 (2, 11, 0)', 2, 11, 11, 0, None, None)]
R_sets = [('(R) (12, 8)', 2, 12, 4), ('(R) (-10, -13)', 2, -10, 3)]   # (D5) at (2, s, N') with tau := s - s_0
SYM = (-71, 71); SOB = (-51, 38); NMAX = 63
def check(label, m, sp_, sm, tau, N, deltas=(Fr(1, 100), Fr(1, 4))):
    lo = sm - tau; sig = max(abs(lo), abs(sp_)); K = math.ceil(sig) + m + 2
    good = True
    for d in deltas:
        kk = lambda sj: sj - Fr(m - 1, 2)
        sym = []
        for sj in (Fr(lo), Fr(sp_)):
            sym += [kk(sj), sj + d, 2*sj + 2*d, 2*kk(sj),                    # old: a, b_eps, phi0 b^2 phi0, a^2
                    Fr(-1) + d, 2*sj - m + d, 2*sj + d,                       # new: upsilon, q_eps, q_eps ell
                    kk(sj) - 1 + d, kk(sj) - 1 + d + m, 2*kk(sj) - 1 + d,     # partial products of Upsilon_eps
                    -sj]                                                       # parametrix q
        sob = []
        for sj in (Fr(lo), Fr(sp_)):
            sob += [sj - Fr(1, 2) + d, sj - 1 + d, sj - m + 1]                 # new: s_j - 1 + delta
        sob += [Fr(m - 1, 2), Fr(1 - m, 2), Fr(m - 1, 2) - 1 + d, -N, -N - m, -d, K]
        sl, sh = -2*sig - m - 1, 2*sig + m + 1
        bl, bh = -sig - N - m - 2, K
        good &= all(sl <= o <= sh for o in sym) and all(bl <= o <= bh for o in sob)
        good &= SYM[0] <= sl and sh <= SYM[1] and SOB[0] <= bl and bh <= SOB[1]
    nE = sp_ + N + sig + m + 2
    good &= nE <= NMAX
    return good, sig, K
for lab, m, sp_, sm, N, tau_p, sig_p in sets:
    tau = max(1, sp_ + N)
    g, sig, K = check(lab, m, sp_, sm, tau, N)
    printed = (tau_p is None or tau == tau_p) and (sig_p is None or sig == sig_p) and sig <= 34
    ok(f'B {lab}: tau = {tau}, sigma = {sig}, K\' = {K}; printed values agree; all orders in the box', g and printed)
for lab, m, sv, tau in R_sets:
    g, sig, K = check(lab, m, sv, sv, tau, 13)   # N' = 13, the a priori order of (G)
    ok(f'B {lab}: tau = {tau}, sigma = {sig} <= 13; all orders in the box', g and sig <= 13)
ok('B* sigma_* <= 34 gives [-71, 71], [-51, 38] and N <= 63 at (2, s+1, 13)',
   (2*34 + 3, -34 - 13 - 4, 34 + 4, 12 + 13 + 34 + 4) == (71, -51, 38, 63))
# D_0 and d
M100 = 200*100 + 98 + 2
ok('D1 M(100) = 20,100 and D_0 <= M(100) + 4 = 20,104', M100 == 20100 and M100 + 4 == 20104)
ok('D2 d = 20,104 + 49 + 10 + 11 + 1 + 5 = 20,180', 20104 + 49 + 10 + 11 + 1 + 5 == 20180)
inc = {'D5': 2, 'R': 1, 'Gamma': 4, 'Sl': 2, 'Tm': 2, 'St': 2, 'e56b': 2}
ok('D3 the (D5) increment stays 2 (g-tilde has d_0 - 2, as the commutant symbols); max increment 4, at (Gamma)',
   inc['D5'] == 2 and max(inc.values()) == 4)
# negative controls
gN, _, _ = check('ctrl', 2, 12, -10, 25, 13)
ok('N1 control: sigma_* = 35 (s- = -10, tau = 25) breaks the box', not gN)
def bad_order(sig=34, m=2, d=Fr(1, 4)):
    return 2*sig + m + 1 + d <= 71
ok('N2 control: a wrong order 2 s_j + m + 1 + delta for q_eps ell would leave [-71, 71]', not bad_order())
ok('N3 control: the Sobolev order s_j - 1 + delta at sigma_* = 34, N = 13 if N were 16 would leave [-51, 38]',
   not (-34 - 16 - 2 - 2 >= -51))
nf = sum(1 for _, c in res if not c); print(f'{len(res) - nf} PASS, {nf} FAIL'); raise SystemExit(1 if nf else 0)
