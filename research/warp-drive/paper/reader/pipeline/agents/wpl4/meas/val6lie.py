"""WP-L4: negative controls for val6's word check W, formed on the reference side (lie5c only, a few CPU-seconds), at
val6_s1's four points.  W found the engine within 8.9e-11 (relative) of lie5c(seed 1) on every order-six word.
  N2' the other seed: lie5c(seed 2) against lie5c(seed 1).  Where they differ by d >> 1e-10, the engine, which is within
      8.9e-11 of lie5c(seed 1), differs from lie5c(seed 2) by at least d - 8.9e-11 (triangle inequality): W would reject
      the wrong table.
  N1' the top orders: lie5c(seed 1) with the field jets' coefficients of total order >= 6 (then >= 5) set to zero, against
      lie5c(seed 1).  The words that carry six derivatives (G2, G3, R^) must move and the others (P: 4, G1: 5) must not
      at >= 6; at >= 5, G1 must move too.  So W sees the order-six coefficients, and an engine that lost them would be
      off by about that much (FLOAT: what is shown is the reference's sensitivity).
usage: val6lie.py OUT.json"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import val6 as V

TG, SG, XG = [-0.06], [-0.31], [-0.93, -0.81, -0.69, -0.56]
N = 6


def main():
    out = sys.argv[1]
    sys.path.insert(0, V.ENG)
    import tmk as TK
    TK.set_order(3)
    import che as CH, letters6 as L6
    rp = {'R': V.reps('R', 4, False, CH, L6)}
    for k in L6.KINDS:
        rp[k] = V.reps(k, 3, False, CH, L6)
    wanted = {k: set(v.values()) for k, v in rp.items()}
    c0 = time.process_time()
    r1 = V.lie_reference(1, TG, SG, XG, N, wanted)
    r2 = V.lie_reference(2, TG, SG, XG, N, wanted)
    sys.path.insert(0, V.LIE)
    import sources as S0, jets as JT
    orig = S0.approx_from_cheb

    def zeroed(minord):
        def f(*args, **kw):
            F, U, Vv, X = orig(*args, **kw)
            idx = JT.basis(N)[0]
            top = np.array([sum(a) >= minord for a in idx])
            for k in F:
                F[k].c[top] = 0.0
            return F, U, Vv, X
        return f
    rz = {}
    for mo in (6, 5):
        S0.approx_from_cheb = zeroed(mo)
        rz[mo] = V.lie_reference(1, TG, SG, XG, N, wanted)
    S0.approx_from_cheb = orig
    rec = dict(points=dict(tg=TG, sg=SG, xg=XG), N=N, W_engine_vs_lie5c_max_rel=8.877618597366654e-11)

    def cmp(a, b):
        res = {}
        for k, mp in rp.items():
            rels = [float(np.max(np.abs(a[(k,) + raw] - b[(k,) + raw]) / np.maximum(np.abs(b[(k,) + raw]), 1e-300)))
                    for raw in mp.values()]
            res[k] = dict(words=len(rels), max_rel=max(rels), median_rel=float(np.median(rels)), min_rel=min(rels),
                          words_off_by_1e_9=int(sum(x > 1e-9 for x in rels)))
        return res
    rec['N2_seed2_vs_seed1'] = cmp(r2, r1)
    rec['N1_top6_zeroed_vs_full'] = cmp(rz[6], r1)
    rec['N1_top5_zeroed_vs_full'] = cmp(rz[5], r1)
    rec['cpu'] = time.process_time() - c0
    rec['vmhwm_mb'] = V.vm('VmHWM:')
    json.dump(rec, open(out, 'w'), indent=1)
    for key in ('N2_seed2_vs_seed1', 'N1_top6_zeroed_vs_full', 'N1_top5_zeroed_vs_full'):
        print(key)
        for k, v in rec[key].items():
            print('  %-3s words %3d  rel max %.3g median %.3g min %.3g  off by >1e-9: %d' % (
                k, v['words'], v['max_rel'], v['median_rel'], v['min_rel'], v['words_off_by_1e_9']))
    print('cpu %.1f vmhwm %d' % (rec['cpu'], rec['vmhwm_mb']))


if __name__ == '__main__':
    main()
