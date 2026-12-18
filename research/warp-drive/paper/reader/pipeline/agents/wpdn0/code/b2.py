"""b2.py -- WP-DN0 task B2: the corner S = {u = -10, v = 1/2}.

    python3 b2.py <case> <case.pkl from caseio.py> <out.pkl>

E4 := d_v^4 (g_N - ghat)(S) = DV4[Delta] with Delta_F(x) = rho^N_F(x) - G^F_11(t0, sigma0, x), where rho^N_F is the
data's fourth v-coefficient on N1 at S (eq:cone-data: rho^N_m = h(x) (lam/2) r_s^-3/2 (pi/3)^4 cos(1/(2 lam)),
rho^N_n the same with sin; rho^N_R = rho^N_W = rho^N_s = 0, LEMMAS D1 proof (1.3) (i)-(ii) and W = W_s on N1), t0 = t(xi0).
M(E4) of (3.3) by the generated table MDV4N; Phi4(S) = M(E4) - 3 c(-10) Om2(-10) S3(S) (LEMMAS fixed D3 (c));
check Psi_TTTT(S) = Phi4(S) + c D_e3 Pi(S) = M(E4) - 4 c Om2 S3(S), D_e3 Pi(S) = -Om2 S3(S) (D3 (a), Pi(S) = 0).
Checks of the generated DV4 against LEMMAS D1 (1.3) at S: gamma^AB E_AB = 144 Delta_R/R_s and E_ux = -6 R_s^2 Delta_s.

Functions of x are Chebyshev series sum_k c_k T_k(x) (arb coefficients) plus a rigorous sup error; h(x) =
sqrt(2/(1+x^2)) by interpolation at N+1 Chebyshev extreme points with the error bound 4 M rho^-N/(rho-1) (Trefethen, ATAP
Thm 8.2; M = sqrt2/(1-b) on the Bernstein ellipse E_rho, b = (rho - 1/rho)/2 < 1) and, for d/dx, the coefficient bound
|c_k| <= 2 M rho^-k with the aliasing of the extreme-point interpolant.  Status: computed (interval arithmetic).
"""
import os, sys, time, pickle
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from flint import arb, ctx
import seed, caseio, tm

COMPS = ['uu', 'uv', 'vv', 'ux', 'vx', 'xx', '11', '22']


class Cheb(object):
    """sum c_k T_k(x) + e(x), |e| <= err, |e'| <= derr on [-1, 1]"""
    def __init__(self, c, err=None, derr=None):
        self.c = list(c)
        self.err = arb(0) if err is None else err
        self.derr = arb(0) if derr is None else derr

    def n(self):
        return len(self.c)

    def pad(self, n):
        return Cheb(self.c + [arb(0)]*(n - len(self.c)), self.err, self.derr)

    def __add__(self, o):
        n = max(self.n(), o.n())
        a, b = self.pad(n), o.pad(n)
        return Cheb([p + q for p, q in zip(a.c, b.c)], a.err + b.err, a.derr + b.derr)

    def __sub__(self, o):
        return self + o.scale(arb(-1))

    def scale(self, s):
        sa = s.abs_upper()
        return Cheb([s*q for q in self.c], self.err*sa, self.derr*sa)

    def xmul(self):
        """x * f: x T_0 = T_1, x T_k = (T_(k-1) + T_(k+1))/2; |x e| <= err, |(x e)'| <= err + derr"""
        n = self.n() + 1
        out = [arb(0)]*n
        for k, q in enumerate(self.c):
            if k == 0:
                out[1] += q
            else:
                out[k - 1] += q/2
                out[k + 1] += q/2
        return Cheb(out, self.err, self.err + self.derr)

    def deriv(self):
        """the derivative's Chebyshev coefficients (the error of the derivative is carried as err of the result)"""
        n = self.n()
        d = [arb(0)]*max(n, 1)
        for k in range(n - 1, 0, -1):
            # c'_(k-1) = c'_(k+1) + 2 k c_k
            d[k - 1] = (d[k + 1] if k + 1 < n else arb(0)) + 2*k*self.c[k]
        if n > 0:
            d[0] = d[0]/2
        return Cheb(d[:max(n - 1, 1)], self.derr, None)

    def sup(self):
        tot = self.err
        for q in self.c:
            tot += q.abs_upper()
        return tot


def cheb_h(N=200, rho=Fr(23, 10)):
    """h(x) = sqrt(2/(1+x^2)) as Cheb with rigorous err and derr"""
    xs = [(arb.pi()*j/N).cos() for j in range(N + 1)]
    hv = [(2/(1 + x*x)).sqrt() for x in xs]
    c = []
    for k in range(N + 1):
        s = arb(0)
        for j in range(N + 1):
            wgt = arb(1)/2 if j in (0, N) else arb(1)
            s += wgt*hv[j]*(arb.pi()*j*k/N).cos()
        s = 2*s/N
        if k in (0, N):
            s = s/2
        c.append(s)
    r = arb(rho.numerator)/rho.denominator
    b = (r - 1/r)/2
    assert b < 1
    M = arb(2).sqrt()/(1 - b)
    err = 4*M*r**(-N)/(r - 1)
    # derivative: aliasing |ct_k - c_k| <= 4 M rho^-(2N-k)/(1 - rho^-2) for k <= N, tail |c_k| <= 2 M rho^-k for k > N
    q = 1/r
    alias = arb(0)
    for k in range(N + 1):
        alias += k*k*4*M*q**(2*N - k)/(1 - q*q)
    tail = 2*M*(N + 1)**2*q**(N + 1)*(1 + q)/(1 - q)**3
    return Cheb(c, err, alias + tail)


def main():
    casename, pkl, outfn = sys.argv[1], sys.argv[2], sys.argv[3]
    t0 = time.process_time()
    seed.set_prec(256)
    case = tm.Case(casename, pkl)
    L = case.L
    G = seed._gen()
    S = seed.seed(-10)
    rs = S.R
    lam = arb(1) if L['lam'] == '1' else 1/arb(10).sqrt()
    pi = arb.pi()
    Kfac = lam/2*rs**(arb(-3)/2)*(pi/3)**4
    Km, Kn = Kfac*(1/(2*lam)).cos(), Kfac*(1/(2*lam)).sin()
    xi0 = seed.xi_of_u(-10)
    m1, h1 = L['mh'][0]
    t0v = (xi0 - tm.A(m1))/tm.A(h1)
    print('case', casename, 'r_s', rs.str(15), 'xi0', xi0.str(12), 't0', t0v.str(12), 'K_m', Km.str(10), 'K_n', Kn.str(10))
    # G^F_11(t0, sigma0, x) as Chebyshev series in x
    Tt = [arb(1), t0v]
    for a in range(1, case.Nt + 1):
        Tt.append(2*t0v*Tt[a] - Tt[a - 1])
    Gx = {}
    for F in ('R', 'm', 'n', 'W', 's'):
        B = case.data['blocks'][(1, F)]
        c = [arb(0)]*(B['M'] + 1)
        for a, row in B['C0'].items():
            for k, val in row.items():
                c[k] += Tt[a]*val
        Gx[F] = Cheb([q/B['den'] for q in c])
    hc = cheb_h()
    print('h(x): N = 200, err %s, derr %s' % (hc.err.str(3), hc.derr.str(3)))
    Delta = {'m': hc.scale(Km) - Gx['m'], 'n': hc.scale(Kn) - Gx['n'],
             'R': Gx['R'].scale(arb(-1)), 'W': Gx['W'].scale(arb(-1)), 's': Gx['s'].scale(arb(-1))}
    for F in Delta:
        print('Delta_%s(x) at S: sup <= %s ; sup |G^%s(t0,sigma0,.)| = %s' % (F, Delta[F].sup().str(5), F, Gx[F].sup().str(5)))

    def apply(table):
        out = {}
        for comp, terms in getattr(G, table).items():
            acc = Cheb([arb(0)])
            for (jet, q, exs) in terms:
                F = tm.parse_jet(jet)[0]
                coef = seed.compile_expr(exs)(S.R, S.u, arb(0))
                f = Delta[F]
                for _ in range(q):
                    f = f.xmul()
                acc = acc + f.scale(coef)
            out[comp] = acc
        return out
    E4 = apply('DV4N')
    ME4 = apply('MDV4N')
    GU = tm.gen_u()

    def applyU(table):
        out = {}
        for comp, terms in getattr(GU, table).items():
            acc = Cheb([arb(0)])
            for (jet, q, exs) in terms:
                F = tm.parse_jet(jet)[0]
                coef = seed.compile_expr(exs)(S.R, S.u, arb(0))
                f = Delta[F]
                for _ in range(q):
                    f = f.xmul()
                acc = acc + f.scale(coef)
            out[comp] = acc
        return out
    ME4.update(applyU('MDV4U'))         # U2, U3 of M(E4) (exact quotients, derive3.py)
    E4.update(applyU('DV4U'))
    # checks against LEMMAS D1 (1.3): gamma^AB E_AB = (4 En_xx + 2 En_11 + 2 En_22)/R^2 = 144 Delta_R / R
    zero = Cheb([arb(0)])
    tr = (E4.get('xx', zero).scale(arb(4)) + E4.get('11', zero).scale(arb(2)) + E4.get('22', zero).scale(arb(2))).scale(1/(rs*rs))
    d1 = tr - Delta['R'].scale(144/rs)
    d2 = E4.get('ux', zero) + Delta['s'].scale(6*rs*rs)
    ok_tr = all(q.contains(0) for q in d1.pad(1).c)
    ok_ux = all(q.contains(0) for q in d2.pad(1).c)
    print('CHECK generated DV4 vs LEMMAS D1 (1.3) at S: gamma^AB E_AB = 144 Delta_R/R_s :', ok_tr,
          '; E_ux = -6 R_s^2 Delta_s :', ok_ux)
    # S3(S): vv = -144 G^R/R, vx = 3 R^2/Om2 G^s
    S3S = {'vv': Gx['R'].scale(-144/rs), 'vx': Gx['s'].scale(3*rs*rs/S.Om2)}
    cfac = 3*S.c*S.Om2
    Phi4S, PsiS = {}, {}
    for comp in COMPS + ['U2', 'U3']:
        base = ME4.get(comp, zero)
        s3 = S3S.get(comp, zero)
        Phi4S[comp] = base - s3.scale(cfac)
        PsiS[comp] = base - s3.scale(4*S.c*S.Om2)
    # Psi_TTTT(S) = Phi4(S) + c D_e3 Pi(S) with D_e3 Pi(S) = a*0 - Om2 S3(S)
    ok_psi = True
    for comp in COMPS:
        alt = Phi4S[comp] - S3S.get(comp, zero).scale(S.c*S.Om2)
        dd = alt - PsiS[comp]
        ok_psi &= all(q.contains(0) for q in dd.pad(1).c)
    print('CHECK Psi_TTTT(S) = Phi4(S) + c D_e3 Pi(S) = M(E4) - 4 c Om2 S3(S):', ok_psi)
    res = dict(case=casename, pkl_md5=caseio.md5(pkl), src_md5=case.data['src_md5'], checks=dict(tr=ok_tr, ux=ok_ux, psi=ok_psi))
    ex = lambda x: tuple(int(q) for q in x.abs_upper().mid().man_exp())
    tab = {}
    for name, T in (('E4', E4), ('ME4', ME4), ('S3S', S3S), ('Phi4S', Phi4S), ('PsiS', PsiS), ('Delta', Delta)):
        for comp, f in T.items():
            s0 = f.sup()
            s1 = f.deriv().sup()
            tab[(name, comp)] = (ex(s0), ex(s1))
            print('%-6s %-3s sup|.| <= %-12s sup|d_x .| <= %s' % (name, comp, s0.str(4), s1.str(4)))
    res['sup'] = tab
    pickle.dump(res, open(outfn, 'wb'))
    print('wrote', outfn, 'cpu %.1f s' % (time.process_time() - t0))
    print([l.strip() for l in open('/proc/self/status') if l.startswith('VmHWM')])


if __name__ == '__main__':
    main()
