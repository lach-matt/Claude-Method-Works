# Rank scan rows by the resulting d_NM (P-UB2 chain), and give the d0-dropped comparison.
import sys
from fractions import Fraction as F
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/shpt')
from post import choose_eps, nbar, dnm, MU_G
EPS_UPS = F("1.4619e-10")
NB_FLAT = 59377257
JP = 765000816
def rows(fn):
    for line in open(fn):
        f = line.rstrip('\n').split('\t')
        g = int(f[0]); N3 = int(f[1]); Nc = int(f[2]); S1 = F(f[3]); S2 = F(f[4])
        mu = F(f[5]); lmu = int(f[6]); p = int(f[7]); q = int(f[8]); nxt = F(f[9]); lnx = int(f[10])
        mu1 = F(f[11]); l1 = int(f[12]); nx1 = F(f[13]); ab = F(f[15]); lab = int(f[16]); Nfl = int(f[17])
        yield dict(g=g, N3=N3, Nc=Nc, S1=S1, S2=S2, mu=mu, lmu=lmu, p=p, q=q, nxt=nxt, lnx=lnx, mu1=mu1, l1=l1,
                   nx1=nx1, ab=ab, lab=lab, Nfl=Nfl)
def evaluate(r, base=None):
    h = F(1, r['g'])
    above_v = 5*h/(1 + 6*h)            # vector root at l = 2 lies above 3 + this (P-TR)
    mu_eff = min(r['mu'], MU_G, r['ab'], above_v)
    epsK, epsP = choose_eps(mu_eff)
    NL = nbar(r['S1'], r['S2'], r['N3'])
    D, K, Ks = dnm(epsK, epsP, NL)
    # d0 dropped: eps_K capped near 0.998 eps_Upsilon
    mu1 = min(r['mu1'], r['ab'])
    eK1 = min(F(998, 1000)*EPS_UPS, mu1*(1 - F(1, 10**5)))
    N1 = NB_FLAT + r['Nfl']
    D1 = 2*JP*N1*N1/(F(998001, 10**6)*eK1)
    return dict(mu_eff=mu_eff, epsK=epsK, epsP=epsP, NL=NL, D=D, K=K, Ks=Ks, eK1=eK1, N1=N1, D1=D1)
if __name__ == "__main__":
    fn = sys.argv[1]; top = int(sys.argv[2]) if len(sys.argv) > 2 else 15
    R = list(rows(fn))
    E = [(r, evaluate(r)) for r in R]
    b = [e for r, e in E if r['g'] == 1000000]
    D0 = b[0]['D'] if b else F("7.572445e55"); D10 = b[0]['D1'] if b else None
    E.sort(key=lambda t: t[1]['D'])
    print('gammaC  h  N3  S2  mu_Z  (l,p,q)  next(l)  next/mu  NbarL  epsK  D_NM  gain  K  K*')
    for r, e in E[:top]:
        print(r['g'], '%.6e' % (1/r['g']), r['N3'], '%.3f' % float(r['S2']), '%.4e' % float(e['mu_eff']),
              (r['lmu'], r['p'], r['q']), '%.4e(%d)' % (float(r['nxt']), r['lnx']), '%.3f' % float(r['nxt']/r['mu']),
              e['NL'], '%.4e' % float(e['epsK']), '%.5e' % float(e['D']), '%.1f' % float(D0/e['D']),
              '%.5e' % float(e['K']), '%.5e' % float(e['Ks']))
    import statistics
    mus = sorted(float(r['mu']) for r in R)
    print('rows', len(R), 'median mu_Z %.3e' % statistics.median(mus), 'max %.3e' % mus[-1])
    print('d0-dropped: rows with mu1 > eps_Ups:', sum(1 for r in R if r['mu1'] > EPS_UPS), 'of', len(R))
    E.sort(key=lambda t: t[1]['D1'])
    print('d0-dropped best:')
    for r, e in E[:6]:
        print(r['g'], 'mu1 %.4e (l=%d) next %.4e' % (float(r['mu1']), r['l1'], float(r['nx1'])), 'N1', e['N1'],
              'D1 %.4e' % float(e['D1']), 'vs h=1e-6: %.3f' % (float(D10/e['D1']) if D10 else 0))
    if b: print('h=1e-6 d0-dropped: D1 %.4e' % float(D10), 'N1', b[0]['N1'])
