# Evaluate P-UB2's chain at the inputs a scan row gives (numerical, for scoping).
import sys, math
from fractions import Fraction as F
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pub2')
from chain import chain, finish, kstar
from vals import decval
MU_G = F("1.64160217197e-14")
NB = 16747200000000          # bound for the part Lambda_B (h-independent)
INV = F("1125001468750.5")   # 1/(2 d0 d1), upper
NU0 = F("1.69e-6")

def choose_eps(mu):
    """eps_K: mu cut to 5 significant digits (strictly below), eps_+: between."""
    mu = F(mu)
    e = math.floor(math.log10(mu))
    k = math.floor(mu / F(10)**(e-4))
    epsK = F(k) * F(10)**(e-4)
    if epsK >= mu: epsK -= F(10)**(e-4)
    epsP = (epsK + mu)/2
    epsP = F(math.floor(epsP / F(10)**(e-6))) * F(10)**(e-6)
    if epsP <= epsK: epsP = epsK + F(10)**(e-7)
    return epsK, epsP

def nbar(S1, S2, N3):
    S1 = F(S1) + F(1, 10**8); S2 = F(S2) + F(1, 10**8)
    return math.floor(NB + (S2 + 2*NU0*S1 + N3*NU0*NU0)*INV)

def dnm(epsK, epsP, NL):
    r = chain(epsK, epsP, NL, 3, 15000015, 50)
    De = decval(r['FL'], 7)
    o = finish(r, epsK, De)
    D = o['cnat']
    return D, 22*D + 345, kstar(D)

if __name__ == "__main__":
    D, K, Ks = dnm(F("1.6747e-17"), F("1.67478e-17"), 909507124095312)
    print('%.6e %.6e %.6e' % (D, K, Ks))
    print(nbar("1207.93630799295", "793.559258099896", 2629), choose_eps(F("1.6747858e-17")))
