#!/usr/bin/env python3
"""WP-DN1: the approximant g-hat of Appendix C on the left edge N1 = {u = -10} (xi = xi0), from the canonical string.

def:appc-approximant (C:102-120): G^F_ij(t, sigma, x) = sum z_abk 10^-p T_a(t) T_b(sigma) T_k(x), with
t = (xi - m_i)/h_i, sigma = (v - m'_j)/h'_j (eq:appc-element), xi = arsinh((u + 1)/a), a = 1/500;
R = R_s + (v-1/2)^4 sum chi_i psi_j G^R_ij, W likewise, F = (v-1/2)^4 sum chi_i psi_j G^F_ij for m, n, s.
On N1 only the first xi-element enters: chi_1 = 1, chi_2 = 0 on xi <= c_1 - d (and all their derivatives vanish there).

This module:
  read_blocks(path, i=1)  -> {(j, F): (p, Nt, Ns, Me, rows)} for the first xi-element (stops reading after it)
  digest(block)           -> S1, S2, S0, z000, z100, z010, z001 (eq:appc-sums), for the check against digests.txt
  Collapsed(blocks, t0, D) the t-collapse C^(d)_{b,k} = 10^-p sum_a z_abk T_a^(d)(t0), d <= D, as flint arb_mat
  grid(...)               G^(d,e,f) on a (v, x) grid: T_sigma^(e) C^(d) T_x^(f)^T
Run: ghat.py --selftest   (block sums against digests.txt, with a negative control; t0; a spot value)
"""
import argparse, hashlib, os, sys, time
from flint import arb, arb_mat, ctx, fmpz

CASE_S1A = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep/run_s1A/out'
FIELDS = ['R', 'm', 'n', 'W', 's']


def read_blocks(path, i=1, keep=None):
    """Read the blocks (i, j, F) of case.txt; returns dict (j, F) -> dict(p, Nt, Ns, Me, rows=[(a, b, [z..])], sha)."""
    out = {}
    cur = None
    h = None
    with open(path, 'rb') as fh:
        for line in fh:
            if line.startswith(b'block'):
                if cur is not None:
                    cur['sha'] = h.hexdigest()
                    cur = None
                parts = line.split()
                bi, bj, F = int(parts[1]), int(parts[2]), parts[3].decode()
                if bi > i:
                    break
                if bi == i and (keep is None or (bj, F) in keep):
                    p, Nt, Ns, Me = (int(t) for t in parts[4:8])
                    cur = {'p': p, 'Nt': Nt, 'Ns': Ns, 'Me': Me, 'rows': [], 'header': line}
                    out[(bj, F)] = cur
                    h = hashlib.sha256()
                    h.update(line)
                continue
            if cur is not None:
                h.update(line)
                t = line.split()
                cur['rows'].append((int(t[0]), int(t[1]), [int(z) for z in t[2:]]))
    if cur is not None:
        cur['sha'] = h.hexdigest()
    return out


def digest(blk):
    S1 = S2 = S0 = 0
    z = {}
    nz = 0
    for a, b, zs in blk['rows']:
        for k, zz in enumerate(zs):
            if zz == 0:
                continue
            nz += 1
            S1 += zz
            S2 += zz if (a + b + k) % 2 == 0 else -zz
            if a % 2 == 0 and b % 2 == 0 and k % 2 == 0:
                sgn = (-1) ** ((a + b + k) // 2)
                S0 += sgn * zz
            if (a, b, k) in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)):
                z[(a, b, k)] = zz
    return {'S1': S1, 'S2': S2, 'S0': S0, 'nonzero': nz, 'z000': z.get((0, 0, 0), 0), 'z100': z.get((1, 0, 0), 0),
            'z010': z.get((0, 1, 0), 0), 'z001': z.get((0, 0, 1), 0)}


def parse_digests(path):
    d = {}
    for line in open(path):
        t = line.split()
        if t and t[0] == 'block':
            key = (int(t[1]), int(t[2]), t[3])
            rec = {'sha': t[5]}
            for k in range(6, len(t) - 1, 2):
                rec[t[k]] = int(t[k + 1])
            d[key] = rec
        elif t and t[0] == 'spot':
            d[('spot', ' '.join(t[1:-1]))] = int(t[-1])
    return d


def cheb_derivs(t, n, D):
    """T_a^(d)(t) for a = 0..n, d = 0..D, as list of lists [d][a] (arb)."""
    T = [[arb(0)] * (n + 1) for _ in range(D + 1)]
    T[0][0] = arb(1)
    if n >= 1:
        T[0][1] = arb(t)
        if D >= 1:
            T[1][1] = arb(1)
    for a in range(1, n):
        for d in range(D + 1):
            v = 2 * t * T[d][a] - T[d][a - 1]
            if d >= 1:
                v += 2 * d * T[d - 1][a]
            T[d][a + 1] = v
    return T


class Collapsed:
    """C^(d)[(j,F)] = arb_mat (Ns+1) x (Me+1) of 10^-p sum_a z_abk T_a^(d)(t0)."""

    def __init__(self, blocks, t0, D):
        self.C = {}
        self.meta = {}
        for key, blk in blocks.items():
            Nt, Ns, Me, p = blk['Nt'], blk['Ns'], blk['Me'], blk['p']
            T = cheb_derivs(t0, Nt, D)
            byb = {}
            for a, b, zs in blk['rows']:
                byb.setdefault(b, []).append((a, zs))
            scale = arb(10) ** (-p)
            mats = [arb_mat(Ns + 1, Me + 1) for _ in range(D + 1)]
            for b, lst in byb.items():
                Z = arb_mat([[int(z) for z in zs] + [0] * (Me + 1 - len(zs)) for a, zs in lst])
                Tm = arb_mat([[T[d][a] for a, zs in lst] for d in range(D + 1)])
                P = Tm * Z
                for d in range(D + 1):
                    for k in range(Me + 1):
                        mats[d][b, k] = P[d, k] * scale
            self.C[key] = mats
            self.meta[key] = (p, Nt, Ns, Me)


def tmat(points, n, E):
    """[e] -> arb_mat (len(points) x (n+1)) of T_b^(e)(point)."""
    rows = [cheb_derivs(pt, n, E) for pt in points]
    return [arb_mat([[rows[i][e][b] for b in range(n + 1)] for i in range(len(points))]) for e in range(E + 1)]


def xi0():
    return -arb(4500).asinh()


def t0_first(case='1A'):
    lo, hi = arb(-1821) / 200, arb(-7891) / 1000
    m, h = (lo + hi) / 2, (hi - lo) / 2
    return (xi0() - m) / h, m, h


def selftest(case_dir=CASE_S1A):
    ctx.prec = 512
    t = time.time()
    path = os.path.join(case_dir, 'case.txt')
    dg = parse_digests(os.path.join(case_dir, 'digests.txt'))
    blocks = read_blocks(path, 1)
    ok = True
    lines = []
    for (j, F), blk in sorted(blocks.items()):
        d = digest(blk)
        ref = dg[(1, j, F)]
        good = all(d[k] == ref[k] for k in ('S1', 'S2', 'S0', 'nonzero', 'z000', 'z100', 'z010', 'z001'))
        shaok = blk['sha'] == ref['sha']
        lines.append('block 1 %d %s: sums %s, sha256 %s' % (j, F, 'agree' if good else 'DIFFER',
                                                           'agrees' if shaok else 'differs (format of the hashed text)'))
        ok &= good and shaok  # [R-WP-DN1 fix] a sha256 mismatch now fails the selftest
    # negative control: change one integer by 1 and the sums must move
    blk = blocks[(1, 'R')]
    a, b, zs = blk['rows'][7]
    zs2 = list(zs)
    zs2[3] += 1
    blk2 = dict(blk)
    blk2['rows'] = list(blk['rows'])
    blk2['rows'][7] = (a, b, zs2)
    d2 = digest(blk2)
    neg = d2['S1'] != dg[(1, 1, 'R')]['S1']
    lines.append('negative control (one integer + 1): S1 %s' % ('detects it' if neg else 'DOES NOT detect it'))
    ok &= neg
    # xi0 and a spot value (units 2^-320)
    two320 = arb(2) ** 320
    sx = arb(dg[('spot', 'xi0')]) / two320
    lines.append('spot xi0 / 2^320 = %s ; -arsinh 4500 = %s' % (sx.str(25), xi0().str(25)))
    t0, m, h = t0_first()
    lines.append('t0 = (xi0 - m1)/h1 = %s' % t0.str(40))
    lines.append('selftest %s in %.1f s' % ('PASS' if ok else 'FAIL', time.time() - t))
    return ok, lines


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--case', default=CASE_S1A)
    a = ap.parse_args()
    if a.selftest:
        ok, lines = selftest(a.case)
        print('\n'.join(lines))
        sys.exit(0 if ok else 1)
