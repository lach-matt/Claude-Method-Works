# K3-DEC: why R-SCOPE-P M1 counts 34 (2,1) leaves above 1.08 L where the stored k3 gives 31: count side 0 of (2,1)
# (chunks 48-59, the chunks R-SCOPE-P read) at the run's constants (s_b 1e-4, stored) and at the case row's s_flat 3e-4.
import sys, numpy as np
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/wpdp/code/eng'); sys.dont_write_bytecode = True
import k3b as KB
from fractions import Fraction
Z = np.load(S + '/k3dec/census.npz'); let = Z['let']; e = Z['elem']; ch = Z['chunk']
m = (e[:, 0] == 2) & (e[:, 1] == 1) & (ch >= 48) & (ch <= 59) & Z['leaf'] & Z['may'] & (Z['k3'] < 21332.0333)
a = (let[:, 0], let[:, 1], let[:, 2], [let[:, 3 + i] for i in range(4)], [let[:, 7 + i] for i in range(3)])
mu = KB.dec('1e-5'); nu = mu.pow(float(Fraction(11, 16)))
L = 3791.25
for sb in ('1e-4', '3e-4'):
    with np.errstate(invalid='ignore', over='ignore'):
        k = np.asarray(KB.k3(*a, KB.dec(sb), nu)[0], float)
    kk = k[m]
    print('s_b %s: n %d, median %.1f, > 2749.65 %d, > L %d, > 1.08L %d, > 1.25L %d, > 5000 %d, max %.2f' % (
        sb, m.sum(), np.median(kk), (kk > 2749.65).sum(), (kk > L).sum(), (kk > 1.08 * L).sum(), (kk > 1.25 * L).sum(), (kk > 5000).sum(), kk.max()))
    print('   values in (1.07 L, 1.09 L]:', np.round(np.sort(kk[(kk > 1.07 * L) & (kk <= 1.09 * L)]), 1))
