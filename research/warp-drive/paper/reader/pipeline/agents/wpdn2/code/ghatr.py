#!/usr/bin/env python3
"""WP-DN2: the approximant g-hat on N1 for the PROVED route.

prep (once per case):  ghatr.py --prep --case DIR --layout 1A --out PREP.pkl
  reads the first xi-element of case.txt (ghat.read_blocks), checks case.txt's md5 and every block's sha256 and sums
  against digests.txt (refuses on any mismatch), collapses t at t0 (u = -10), and stores for every (j, F) the
  matrices C^(d)_{b,k} (d = 0: value, d = 1: d_t) with 72 significant digits (each an enclosure), plus the absolute
  sums A^(d)_{e,f} = sum_{b,k} |C^(d)_{bk}| b^{2e} k^{2f}  (Markov: |T_b^(e)| <= b^{2e} on [-1, 1]), which bound the
  G-part and its sigma- and x-derivatives over any cell.
HatNode (per Chebyshev node, inside devr's node job):
  every v-step: G_j^(d,f)(t0, sigma_j(v_k + tau), x_i) is an exact polynomial in tau (T_b(sigma) by the recurrence on
  arb_poly), times w^4 = (v_k - 1/2 + tau)^4 -- so the hat side needs no remainder.  e-ranges: for each quantity q
  and x-jet f, sup_{v in step} |e_q^(f)(v, x_i)| <= sum_{j<N} |ds_j - hat_j| h^j + sum_{j>=N} |hat_j| h^j + h^N |rem|,
  ds = dev - seed Taylor coefficients, rem = devr's remainder enclosure.  On the two blend steps
  [157/80, 2], [2, 163/80]: sum psi_j G_j = G_1 + psi_2 (G_2 - G_1), 0 <= psi_2 <= 1, so the blend term adds
  sup|w^4 D| (D = G_2 - G_1, exact polynomial) and, for v-derivatives, sup|(w^4 D)'| + Psi' sup|w^4 D|,
  Psi' = sup Phi' / (2 d') proved by phi_prime_bound().
"""
import argparse, hashlib, os, pickle, sys, time
from fractions import Fraction as Fr
from flint import arb, arb_mat, arb_poly, ctx
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'base'))
import ghat

CASE_MD5 = {'1A': 'a9c98c1523842281c351d7647805a5c0'}
LAYOUTS = {'1A': {'xi1': (Fr(-1821, 200), Fr(-7891, 1000)), 'vbox': [(Fr(1, 2), Fr(21231, 10000)),
                                                                         (Fr(18769, 10000), Fr(7171, 2000))]}}
QH = ['R', 'Rv', 'Ru', 'm', 'mv', 'n', 'nv', 's', 'sv', 'su', 'Pu', 'Qu', 'W', 'Wv', 'Wu']
BLEND = (Fr(157, 80), Fr(163, 80))
DPRIME = Fr(3, 80)


def Q(q):
    q = Fr(q)
    return arb(q.numerator) / q.denominator


def ub(a):
    a = abs(a)
    return a.mid() + a.rad()


def md5(path):
    h = hashlib.md5()
    with open(path, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def phi_prime_bound(n=2000):
    """rigorous upper bound of Phi'(s) on [0, 1], Phi = a/(a+b), a = e^{-1/s}, b = e^{-1/(1-s)}:
    Phi' = (1/s^2 + 1/(1-s)^2) q/(1+q)^2, q = a/b = exp(1/(1-s) - 1/s) increasing; symmetric under s -> 1-s.
    On (0, s1]: q/(1+q)^2 <= q(s1) and q(s)/s^2 is increasing there (d/ds log = 1/(1-s)^2 + 1/s^2 - 2/s > 0 for
    s < 1/2), so Phi' <= q(s1)/s1^2 + 4 q(s1).  On [s1, 1/2]: interval evaluation on n subintervals."""
    s1 = arb(1) / 100
    q1 = (1 / (1 - s1) - 1 / s1).exp()
    best = q1 / (s1 * s1) + 4 * q1
    lo = s1
    step = (arb(1) / 2 - s1) / n
    for i in range(n):
        s = lo + step * i
        I = s.union(s + step)
        q = (1 / (1 - I) - 1 / I).exp()
        val = (1 / (I * I) + 1 / ((1 - I) * (1 - I))) * q / ((1 + q) * (1 + q))
        best = best if ub(val) < best else ub(val)
    return best


def prep(case_dir, layout, out, prec=256, expect_md5=None):
    ctx.prec = prec
    t = time.process_time()
    path = os.path.join(case_dir, 'case.txt')
    cm = md5(path)
    want = expect_md5 or CASE_MD5[layout]
    if cm != want:
        raise SystemExit('REFUSED: case.txt md5 %s, expected %s' % (cm, want))
    dg = ghat.parse_digests(os.path.join(case_dir, 'digests.txt'))
    blocks = ghat.read_blocks(path, 1)
    for (j, F), blk in sorted(blocks.items()):
        d = ghat.digest(blk)
        ref = dg[(1, j, F)]
        if blk['sha'] != ref['sha'] or any(d[k] != ref[k] for k in ('S1', 'S2', 'S0', 'nonzero')):
            raise SystemExit('REFUSED: block (1,%d,%s) disagrees with digests.txt' % (j, F))
    L = LAYOUTS[layout]
    lo, hi = (Q(s) for s in L['xi1'])
    m1, h1 = (lo + hi) / 2, (hi - lo) / 2
    t0 = (ghat.xi0() - m1) / h1
    col = ghat.Collapsed(blocks, t0, 1)
    a = arb(1) / 500
    dtdu = 1 / (h1 * (a * a + 81).sqrt())
    C, A, meta = {}, {}, {}
    for key, mats in col.C.items():
        p, Nt, Ns, Me = col.meta[key]
        meta[key] = (p, Nt, Ns, Me)
        C[key] = [[[mats[d][b, k].str(72, radius=True) for k in range(Me + 1)] for b in range(Ns + 1)] for d in (0, 1)]
        for d in (0, 1):
            absC = arb_mat([[abs(mats[d][b, k]) for k in range(Me + 1)] for b in range(Ns + 1)])
            for e in range(3):
                wb = arb_mat([[arb(b) ** (2 * e) for b in range(Ns + 1)]])
                for f in range(9):
                    wk = arb_mat([[arb(k) ** (2 * f)] for k in range(Me + 1)])
                    A[(key, d, e, f)] = ub((wb * absC * wk)[0, 0]).str(30, radius=True)
    res = {'meta': {'case_md5': cm, 'digests_md5': md5(os.path.join(case_dir, 'digests.txt')), 'layout': layout,
                    'sha': {str(k): b['sha'] for k, b in blocks.items()}, 't0': t0.str(60, radius=True),
                    'dtdu': dtdu.str(60, radius=True), 'blocks': {str(k): v for k, v in meta.items()},
                    'Psi_prime': (phi_prime_bound() / (2 * Q(DPRIME))).str(30, radius=True),
                    'code_md5': md5(os.path.abspath(__file__)), 'ghat_md5': md5(os.path.join(HERE, 'base', 'ghat.py'))},
           'C': C, 'A': A, 'vbox': [(str(a_), str(b_)) for a_, b_ in L['vbox']]}
    tmp = out + '.tmp'
    with open(tmp, 'wb') as fh:
        pickle.dump(res, fh)
    os.replace(tmp, out)
    print('prep done: %d blocks, cpu %.1f s, Psi\' <= %s' % (len(C), time.process_time() - t, res['meta']['Psi_prime']))


class HatNode:
    def __init__(self, prep_path, x, K):
        d = pickle.load(open(prep_path, 'rb'))
        self.meta = dict(d['meta'])
        self.meta['prep_md5'] = md5(prep_path)
        self.K = K
        self.x = x
        self.dtdu = arb(d['meta']['dtdu'])
        self.Psi = arb(d['meta']['Psi_prime'])
        self.vbox = [(Fr(a), Fr(b)) for a, b in d['vbox']]
        self.Ns = {}
        self.CV = {}
        for key, mats in d['C'].items():
            Ns, Me = len(mats[0]) - 1, len(mats[0][0]) - 1
            T = ghat.cheb_derivs(x, Me, K)
            fact = [arb(1)]
            for f in range(1, K + 1):
                fact.append(fact[-1] * f)
            Tx = arb_mat([[T[f][k] / fact[f] for f in range(K + 1)] for k in range(Me + 1)])
            for dd in (0, 1):
                M = arb_mat([[arb(z) for z in row] for row in mats[dd]])
                self.CV[(key, dd)] = (M * Tx).transpose()      # (K+1) x (Ns+1): row f = x-Taylor coefficient f
            self.Ns[key] = Ns
        del d

    def tpolys(self, j, vk):
        """T_b(sigma_j(v_k + tau)), b = 0..Ns, as the rows of an arb_mat of tau-coefficients"""
        lo, hi = self.vbox[j - 1]
        mv, hv = Q((lo + hi) / 2), Q((hi - lo) / 2)
        ns = set(n for (jj, F), n in self.Ns.items() if jj == j)
        assert len(ns) == 1, 'blocks of one v-element with different N_sigma'
        Ns = ns.pop()
        s = arb_poly([(vk - mv) / hv, 1 / hv])
        T = [arb_poly([1]), s]
        for b in range(1, Ns):
            T.append(2 * s * T[b] - T[b - 1])
        deg = Ns
        return arb_mat([[(T[b].coeffs() + [arb(0)] * (deg + 1))[i] for i in range(deg + 1)] for b in range(Ns + 1)])

    def gpolys(self, a, b):
        """for the step [a, b]: H[(j, F, d)] = list over f of arb_poly in tau of w^4 G_j^(d, f) (d = 1 times dtdu)"""
        vk = Q(a)
        w4 = arb_poly([vk - arb(1) / 2, 1]) ** 4
        js = [1] if b <= BLEND[0] else ([2] if a >= BLEND[1] else [1, 2])
        H = {}
        for j in js:
            TB = self.tpolys(j, vk)
            for F in ghat.FIELDS:
                for dd in (0, 1):
                    P = self.CV[((j, F), dd)] * TB
                    rows = []
                    for f in range(self.K + 1):
                        p = arb_poly([P[f, i] for i in range(P.ncols())]) * w4
                        rows.append(p * self.dtdu if dd == 1 else p)
                    H[(j, F, dd)] = rows
        return js, H

    def combos(self, H, j):
        """hat polynomials per quantity and x-jet (Taylor coefficients) for G_j alone"""
        x = self.x
        K = self.K
        out = {}
        g = lambda F, dd: H[(j, F, dd)]
        for F, q in (('R', 'R'), ('m', 'm'), ('n', 'n'), ('s', 's'), ('W', 'W')):
            out[q] = g(F, 0)
            out[q + 'v'] = [p.derivative() for p in g(F, 0)]
        out['Ru'], out['su'], out['Wu'] = g('R', 1), g('s', 1), g('W', 1)
        mu, nu = g('m', 1), g('n', 1)
        z = arb_poly([0])
        sh = lambda L_, f: L_[f - 1] if f >= 1 else z
        out["Pu"] = [(2 * ((1 + x) * mu[f] + sh(mu, f)) - ((1 - x) * nu[f] - sh(nu, f))) * (arb(1) / 3) for f in range(K + 1)]
        out["Qu"] = [(2 * ((1 - x) * nu[f] - sh(nu, f)) - ((1 + x) * mu[f] + sh(mu, f))) * (arb(1) / 3) for f in range(K + 1)]
        return out

    @staticmethod
    def absum(p, h, start=0):
        s = arb(0)
        hp = h ** start
        for c in p.coeffs()[start:]:
            s += abs(c) * hp
            hp = hp * h
        return s

    def erange(self, k, a, b, out, dev):
        h = Q(b - a)
        N = len(out['coeffs']['R'][0])
        js, H = self.gpolys(a, b)
        hats = self.combos(H, js[0])
        blend = len(js) == 2
        if blend:
            h2 = self.combos(H, 2)
            Dp = {q: [h2[q][f] - hats[q][f] for f in range(self.K + 1)] for q in QH}
        res = {}
        hN = h ** N
        for q in QH:
            if q in ('W', 'Wv'):
                cs, rem = None, None
                L = self.K + 1
            else:
                cs, rem = out['coeffs'][q], out['rem'][q]
                L = min(len(cs), len(rem))
            row = []
            for f in range(L):
                hp = hats[q][f]
                hc = hp.coeffs()
                if cs is None:
                    bound = self.absum(hp, h)
                else:
                    bound = arb(0)
                    hj = arb(1)
                    for i in range(N):
                        hv = hc[i] if i < len(hc) else arb(0)
                        bound += abs(cs[f][i] - hv) * hj
                        hj = hj * h
                    bound += self.absum(hp, h, N) + hN * abs(rem[f])
                if blend:
                    D = Dp[q][f]
                    if q.endswith('v'):
                        Dw = Dp[q[:-1]][f]          # D for the value: the v-quantity's D is its derivative
                        bound += self.absum(D, h) + self.Psi * self.absum(Dw, h)
                    else:
                        bound += self.absum(D, h)
                row.append(ub(bound).str(20, radius=True))
            res[q] = row
        return res


def cell_bounds(prep_d, a, b, f_max=1):
    """crude enclosures over the step [a, b] x [-1, 1] of the G-sum sum psi_j G_j and its derivatives, per F:
    returns dict F -> {'G', 'Gv', 'Gx', 'Gu'} (upper bounds of |.|); blend steps take the convex combination's bound
    plus Psi' (A_1 + A_2) in the v-derivative."""
    A = {k: arb(v) for k, v in prep_d['A'].items()}
    dtdu = arb(prep_d['meta']['dtdu'])
    Psi = arb(prep_d['meta']['Psi_prime'])
    vbox = [(Fr(x), Fr(y)) for x, y in prep_d['vbox']]
    js = [1] if b <= BLEND[0] else ([2] if a >= BLEND[1] else [1, 2])
    out = {}
    for F in ghat.FIELDS:
        per = []
        for j in js:
            hv = Q((vbox[j - 1][1] - vbox[j - 1][0]) / 2)
            per.append({'G': A[((j, F), 0, 0, 0)], 'Gv': A[((j, F), 0, 1, 0)] / hv, 'Gx': A[((j, F), 0, 0, 1)],
                        'Gu': A[((j, F), 1, 0, 0)] * dtdu, 'Gvv': A[((j, F), 0, 2, 0)] / (hv * hv),
                        'Gxx': A[((j, F), 0, 0, 2)]})
        o = {k: max(p[k] for p in per) for k in per[0]}
        if len(js) == 2:
            o['Gv'] = o['Gv'] + Psi * (per[0]['G'] + per[1]['G'])
        out[F] = o
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--prep', action='store_true')
    ap.add_argument('--case', default=ghat.CASE_S1A)
    ap.add_argument('--layout', default='1A')
    ap.add_argument('--expect-md5', default=None)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    if a.prep:
        prep(a.case, a.layout, a.out, expect_md5=a.expect_md5)


if __name__ == '__main__':
    main()
