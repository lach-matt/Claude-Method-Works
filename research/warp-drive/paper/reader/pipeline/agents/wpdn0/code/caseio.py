"""caseio.py -- WP-DN0: the cases, their layouts, and the first-row integers collapsed at v = 1/2.

For a case and each xi-element i and field F in (R, m, n, W, s), with the first v-element (j = 1) whose blend psi_1 is
identically 1 near v = 1/2 in every layout used here (c'_1 = 2, d' = 3/80):

    G^F_i1(t, sigma0, x)        = sum_{a,k} C0[a][k] T_a(t) T_k(x) / DEN
    d_sigma G^F_i1(t, sigma0, x) = sum_{a,k} C1[a][k] T_a(t) T_k(x) / DEN

with exact integers C0, C1 and DEN = 10^p (sigma0 = -1, P-APPC2 layouts: T_b(-1) = (-1)^b, T_b'(-1) = (-1)^(b+1) b^2) or
DEN = 10^p Q^B for a rational sigma0 = P/Q (the pilot's old layout, sigma0 = -7688/8543), B the sigma-degree.
d_v = d_sigma / h'_1.  rho_F := sum_i chi_i G^F_i1 at v = 1/2 is then (v - 1/2)^-4 (F - F_s) at v = 1/2 (eq:appc-seedform).

usage: python3 caseio.py <case> <source> <out.pkl>
  case in {'1DA', '2DA', '2Ds', '1Ds', 'pilot'}; source = case.txt (P-APPC2 printed form, 'block i j F p Nt Ns M' and
  'a b z_ab0 ... z_abK' lines) or, for the pilot, B-SOLV's tab_30_z.pkl.  Writes the collapsed integers with the md5 of
  the source.
"""
import sys, os, hashlib, pickle, time
from fractions import Fraction as Fr

FIELDS = ('R', 'm', 'n', 'W', 's')

# def:appc-layouts as printed (P-APPC2 C:47-56; reproduced by PROD-PREP's layouts.py); the pilot: B-SOLV's s2A.cfg boxes
# and napp1 rep.layout('s2A') blends (cxi = -8.01, dxi = 0.055, c'_1 = 2, d' = 3/80).
LAYOUTS = {
    '1DA': dict(seed=1, lam='1', ustar=Fr(-2), cuts=[Fr(-801, 100)], d=Fr(11, 200),
                xi=[(Fr(-1821, 200), Fr(-7891, 1000)), (Fr(-813, 100), Fr(-3421, 500))],
                v1=(Fr(1, 2), Fr(21231, 10000))),
    '2DA': dict(seed=2, lam='1/sqrt10', ustar=Fr(-2), cuts=[Fr(-801, 100)], d=Fr(11, 200),
                xi=[(Fr(-1821, 200), Fr(-7891, 1000)), (Fr(-813, 100), Fr(-3421, 500))],
                v1=(Fr(1, 2), Fr(21231, 10000))),
    '2Ds': dict(seed=2, lam='1/sqrt10', ustar=Fr(-11, 10), cuts=[Fr(-343, 50)], d=Fr(14, 125),
                xi=[(Fr(-1821, 200), Fr(-827, 125)), (Fr(-1421, 200), Fr(-4473, 1000))],
                v1=(Fr(1, 2), Fr(21231, 10000))),
    '1Ds': dict(seed=1, lam='1', ustar=Fr(-11, 10), cuts=[Fr(-761, 100), Fr(-611, 100)], d=Fr(3, 40),
                xi=[(Fr(-1821, 200), Fr(-7447, 1000)), (Fr(-7777, 1000), Fr(-5943, 1000)),
                    (Fr(-6273, 1000), Fr(-4517, 1000))],
                v1=(Fr(1, 2), Fr(21231, 10000))),
    'pilot': dict(seed=2, lam='1/sqrt10', ustar=Fr(-2), cuts=[Fr(-801, 100)], d=Fr(11, 200),
                  xi=[(Fr(-9169, 1000), Fr(-7891, 1000)), (Fr(-813, 100), Fr(-6842, 1000))],
                  v1=(Fr(4145, 10000), Fr(21231, 10000))),
}
VCUT, VD = Fr(2), Fr(3, 80)


def layout(case):
    L = dict(LAYOUTS[case])
    L['mh'] = [((a + b)/2, (b - a)/2) for (a, b) in L['xi']]
    a, b = L['v1']
    L['mv'], L['hv'] = (a + b)/2, (b - a)/2
    L['sigma0'] = (Fr(1, 2) - L['mv'])/L['hv']
    assert VCUT - VD > Fr(1, 2)            # psi_1 = 1 near v = 1/2
    return L


def md5(fn):
    h = hashlib.md5()
    with open(fn, 'rb') as f:
        for blk in iter(lambda: f.read(1 << 20), b''):
            h.update(blk)
    return h.hexdigest()


def cheb_int(P, Q, B):
    """T_b(P/Q) = N_b/Q^b and T_b'(P/Q) = D_b/Q^(b-1) with integers N_b, D_b, b = 0..B."""
    N = [1, P]
    U = [1, 2*P]          # U_n(P/Q) = M_n / Q^n
    while len(N) <= B:
        N.append(2*P*N[-1] - Q*Q*N[-2])
    while len(U) <= B:
        U.append(2*P*U[-1] - Q*Q*U[-2])
    D = [0] + [b*U[b - 1] for b in range(1, B + 1)]
    return N[:B + 1], D


def collapse(z, sigma0):
    """z: dict a -> dict b -> list over k (ints).  Returns (C0, C1, extra_den) with
    sum_b z_abk T_b(sigma0) = C0[a][k]/extra_den and sum_b z_abk T_b'(sigma0) = C1[a][k]/extra_den."""
    P, Q = sigma0.numerator, sigma0.denominator
    if Q == 1 and P == -1:
        C0, C1 = {}, {}
        for a, rows in z.items():
            c0, c1 = {}, {}
            for b, row in rows.items():
                s0 = -1 if b % 2 else 1
                s1 = -s0*b*b
                for k, val in enumerate(row):
                    if val:
                        c0[k] = c0.get(k, 0) + s0*val
                        c1[k] = c1.get(k, 0) + s1*val
            C0[a], C1[a] = c0, c1
        return C0, C1, 1
    B = max(b for rows in z.values() for b in rows)
    N, D = cheb_int(P, Q, B)
    w0 = [N[b]*Q**(B - b) for b in range(B + 1)]
    w1 = [D[b]*Q**(B - b + 1) for b in range(B + 1)]
    C0, C1 = {}, {}
    for a, rows in z.items():
        c0, c1 = {}, {}
        for b, row in rows.items():
            for k, val in enumerate(row):
                if val:
                    c0[k] = c0.get(k, 0) + w0[b]*val
                    c1[k] = c1.get(k, 0) + w1[b]*val
        C0[a], C1[a] = c0, c1
    return C0, C1, Q**B


def read_case_txt(fn, jsel=1):
    """blocks (i, F) -> (p, Nt, Ns, M, z) for the first v-element; z: a -> b -> [z_ab0..]."""
    out = {}
    cur = None
    with open(fn) as f:
        for line in f:
            if line.startswith('block'):
                _, i, j, F, p, Nt, Ns, M = line.split()
                i, j = int(i), int(j)
                if j == jsel:
                    cur = (i, F)
                    out[cur] = dict(p=int(p), Nt=int(Nt), Ns=int(Ns), M=int(M), z={})
                else:
                    cur = None
                continue
            if cur is None:
                continue
            tok = line.split()
            a, b = int(tok[0]), int(tok[1])
            out[cur]['z'].setdefault(a, {})[b] = [int(t) for t in tok[2:]]
    return out


def read_pilot_pkl(fn, jsel=0):
    zs = pickle.load(open(fn, 'rb'))
    out = {}
    for key, (p, arr) in zs.items():
        i, j, F = key.split('_')
        if int(j) != jsel:
            continue
        n1, n2, n3 = arr.shape
        z = {}
        for a in range(n1):
            for b in range(n2):
                row = [int(q) for q in arr[a, b]]
                if any(row):
                    z.setdefault(a, {})[b] = row
        out[(int(i) + 1, F)] = dict(p=int(p), Nt=n1 - 1, Ns=n2 - 1, M=n3 - 1, z=z)
    return out


def main():
    case, src, outfn = sys.argv[1], sys.argv[2], sys.argv[3]
    t0 = time.process_time()
    L = layout(case)
    blocks = read_pilot_pkl(src) if src.endswith('.pkl') else read_case_txt(src)
    res = dict(case=case, src=os.path.abspath(src), src_md5=md5(src), sigma0=(L['sigma0'].numerator, L['sigma0'].denominator),
               blocks={})
    for (i, F), B in sorted(blocks.items()):
        C0, C1, ex = collapse(B['z'], L['sigma0'])
        # the S2 digest check (corner t = sigma = x = -1) for the printed form: sum_ab z_abk (-1)^(a+b+k)
        S2 = sum(val*(-1)**(a + b + k) for a, rows in B['z'].items() for b, row in rows.items() for k, val in enumerate(row))
        # effective degrees after the collapse (rows a and modes k actually present)
        Nt_eff = max([a for a in C0 if C0[a] or C1[a]] + [0])
        M_eff = max([k for a in C0 for k in list(C0[a]) + list(C1[a])] + [0])
        mx0 = max([abs(v_) for a in C0 for v_ in C0[a].values()] + [0])
        mx1 = max([abs(v_) for a in C1 for v_ in C1[a].values()] + [0])
        res['blocks'][(i, F)] = dict(p=B['p'], Nt=Nt_eff, Ns=B['Ns'], M=M_eff, Nt_hdr=B['Nt'], M_hdr=B['M'], C0=C0, C1=C1,
                                     den=10**B['p']*ex, S2=S2)
        print('block', i, F, 'p', B['p'], 'Nt', B['Nt'], '(eff %d)' % Nt_eff, 'Ns', B['Ns'], 'M', B['M'], '(eff %d)' % M_eff,
              'S2', S2, 'max|C0|/den %.3e max|C1|/den %.3e' % (mx0/(10**B['p']*ex), mx1/(10**B['p']*ex)), flush=True)
    pickle.dump(res, open(outfn, 'wb'))
    print('wrote', outfn, 'src md5', res['src_md5'], 'cpu %.1f s' % (time.process_time() - t0))
    print([l.strip() for l in open('/proc/self/status') if l.startswith('VmHWM')])


if __name__ == '__main__':
    main()
