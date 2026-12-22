"""b3.py -- WP-DN0 task B3': the sources on N0 (LEMMAS fixed D3''), enclosed per sub-box of [xi_lo, xi*] in xi.

    python3 b3.py <case> <case.pkl from caseio.py> <out.pkl> [K] [w]

For every sub-box X (xi-width 2w, inside its element box; blend windows separate) it writes rigorous upper bounds of
  S4[comp]      sup over X x [-1, 1] of |S4| and |d_x S4|, every normalised component (Taylor models, tm.py), and of the
                regular variables U2 = (S4n_11 - 2 S4n_xx)/(1+x), U3 = (S4n_22 - 2 S4n_xx)/(1-x) (derive3.py)
  G^R, G^s      sup of |d_x^j rho_R|, |d_x^j rho_s| (j = 0..3) and of |d_t d_x^j| (j = 0, 1) for the elements met, from
                the l1 norm of the collapsed integers (|T_k^(j)| <= T_k^(j)(1), |T_a'| <= a^2)
with the u-range of X.  S3 itself is (3.6): (S3)_vv = -144 G^R/R_s, (S3)_vx = 3 R_s^2 e^{-2W_s} G^s (b5.py).
Upper bounds are stored exactly as (mantissa, exponent) pairs.  Status: computed (interval arithmetic).
"""
import os, sys, time, pickle, hashlib
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from flint import arb
import seed, caseio, tm


def ex(x):
    """exact (man, exp) of an upper bound of |x|"""
    return tuple(int(q) for q in x.abs_upper().mid().man_exp())


def fl(me):
    import math
    return math.ldexp(float(me[0]), me[1]) if me[0] else 0.0


def l1_bounds(case, i, F):
    """sup over the element box of |d_x^j G| (j = 0..3), |d_t d_x^j G| (j = 0, 1), for iv = 0 (rho at v = 1/2)"""
    B = case.data['blocks'][(i, F)]
    out = {}
    for j in range(4):
        tot = 0
        tott = 0
        for a, row in B['C0'].items():
            for k, val in row.items():
                tk = tm.tk_deriv_at1(k, j)
                tot += abs(val)*tk
                if j <= 1:
                    tott += abs(val)*tk*a*a
        out['x%d' % j] = arb(tot.numerator)/(tot.denominator*B['den'])
        if j <= 1:
            out['t_x%d' % j] = arb(tott.numerator)/(tott.denominator*B['den'])
    return out


def main():
    casename, pkl, outfn = sys.argv[1], sys.argv[2], sys.argv[3]
    K = int(sys.argv[4]) if len(sys.argv) > 4 else 16
    w = Fr(sys.argv[5]) if len(sys.argv) > 5 else Fr(1, 20)
    t0 = time.process_time()
    seed.set_prec(256)
    case = tm.Case(casename, pkl)
    L = case.L
    comps = list(tm.terms('S4N').keys()) + list(tm.terms('S4U').keys())      # + U2, U3 (derive3.py)
    print('case', casename, 'K', K, 'w', w, 'S4 components', comps, 'Nt', case.Nt, 'MX', case.MX, flush=True)
    l1 = {(i, F): l1_bounds(case, i, F) for i in case.elems for F in ('R', 's')}
    for (i, F), d in sorted(l1.items()):
        print('l1', i, F, ' '.join('%s %.3e' % (k, float(v.mid())) for k, v in sorted(d.items())), flush=True)
    phip = tm.Phi_prime_sup(4096)
    print('sup Phi\' <=', phip.str(8), flush=True)
    boxes = tm.subboxes(case, w)
    code_md5 = {f: caseio.md5(os.path.join(HERE, f)) for f in ('tm.py', 'seed.py', 'gen_n0.py', 'gen_u.py', 'b3.py')}
    print('code md5', code_md5, 'TAIL_M', tm.TAIL_M, 'THICK_P', tm.THICK_P, flush=True)
    res = dict(case=casename, pkl_md5=caseio.md5(pkl), src_md5=case.data['src_md5'], K=K, w=(w.numerator, w.denominator),
               code_md5=code_md5, tail_m=tm.TAIL_M, thick_p=tm.THICK_P,
               comps=comps, phip=ex(phip), l1={k: {kk: ex(vv) for kk, vv in d.items()} for k, d in l1.items()}, boxes=[])
    if os.path.exists(outfn):
        old = pickle.load(open(outfn, 'rb'))
        if (old.get('pkl_md5') == res['pkl_md5'] and old.get('K') == K and old.get('w') == res['w']
                and old.get('code_md5') == code_md5):
            res['boxes'] = old['boxes']
            print('resuming after', len(res['boxes']), 'boxes', flush=True)
    for nb, (e, lo, hi, kind) in enumerate(boxes):
        if nb < len(res['boxes']):
            continue
        tb = time.process_time()
        sb = tm.SubBox(case, e, lo, hi, K)
        wa = sb.w
        rec = dict(elem=e, lo=(lo.numerator, lo.denominator), hi=(hi.numerator, hi.denominator), kind=kind)
        ulo, uhi = seed.u_of_xi(tm.A(lo)), seed.u_of_xi(tm.A(hi))
        rec['u'] = (float(ulo.mid()), float(uhi.mid()))
        S4 = {}
        for comp in comps:
            tab = 'S4U' if comp in ('U2', 'U3') else 'S4N'
            for dx in (0, 1):
                if kind == 'pure':
                    b = sb.source(tab, comp, dx=dx).sup(wa)
                    S4[(comp, dx)] = (ex(b), None)
                else:
                    bb = kind[1]
                    A_ = sb.source(tab, comp, dx=dx, elem=bb).sup(wa)
                    B_ = sb.source(tab, comp, dx=dx, elem=bb + 1).sup(wa)
                    Lb = sb.source(tab, comp, dx=dx, only_u=True, diff=(bb, bb + 1)).sup(wa)
                    Au, Bu = A_.abs_upper(), B_.abs_upper()      # exact points: compared exactly
                    tot = Au if Au > Bu else Bu
                    corr = phip/(2*tm.A(L['d']))*Lb
                    S4[(comp, dx)] = (ex(tot + corr), (ex(A_), ex(B_), ex(corr)))
        rec['S4'] = S4
        rec['cpu'] = time.process_time() - tb
        res['boxes'].append(rec)
        pickle.dump(res, open(outfn + '.tmp', 'wb'))
        os.replace(outfn + '.tmp', outfn)
        big = max(S4.items(), key=lambda kv: fl(kv[1][0]))
        print('box %3d/%d elem %d xi [%.4f, %.4f] u [%.4f, %.4f] %s  max S4 %s = %.3e  (%.1f s)' %
              (nb + 1, len(boxes), e, float(lo), float(hi), rec['u'][0], rec['u'][1], kind if kind == 'pure' else 'win',
               big[0], fl(big[1][0]), rec['cpu']), flush=True)
    print('done, cpu %.1f s' % (time.process_time() - t0))
    print([l.strip() for l in open('/proc/self/status') if l.startswith('VmHWM')])


if __name__ == '__main__':
    main()
