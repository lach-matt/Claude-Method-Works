"""SCOPE-P: how concentrated is S_F?  S_F = sum over slabs k of M_k * w_k (M_k the max over the cells meeting slab k of the
bracket's upper bound, w_k the bound of the weight integral over the slab), on each face.  Reports, for SLAB-G's stub
(reference) and, with WPPROV_STORE set and G=1, for WPP in the loop over the store hybrid: per face the slab contributions
c_k = M_k w_k, how many slabs carry 50/90/99 % of the face's total, the share of the top 1 % and 10 % of slabs, and the
arg-max cell of each leading slab (its (u, v) box).  FLOAT throughout (the stub's and the store hybrid's FLOAT inputs).
usage: gconc.py WPPDUMP SGDUMP K OUT.json   (run in S/scopep/w/cons/wpp)"""
import sys, os, json, math, time
sys.dont_write_bytecode = True
W = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopep/w/cons/wpp'
sys.path.insert(0, W); sys.path.insert(0, W + '/lib')
from fractions import Fraction as Fr
import numpy as np
import wpp_e2e as E
import wpp as WP
import wpp_validate as WV
import sg_validate as V
import integrals as IG
from slabg import Domain


def face(A, r, S, which, lmu, top=12):
    M = r['Mo'] if which == 1 else r['Mi']
    w = np.array([A.wint(S, k, which) for k in range(S.K)])
    c = np.asarray(M.M, float) * w
    tot = c.sum(); o = np.argsort(-c); cum = np.cumsum(c[o]) / tot
    n = lambda q: int(np.searchsorted(cum, q) + 1)
    K = S.K
    lead = []
    for k in o[:top]:
        i = int(M.arg[k])
        u0, u1, v0, v1 = (float(x[0]) for x in A.C.boxes([i])) if i >= 0 else (None,) * 4
        lead.append(dict(slab=int(k), share=float(c[k] / tot), log10_Mk=float(math.log10(M.M[k])) if M.M[k] > 0 else None,
                         cell=i, box=[u0, u1, v0, v1], depth=int(A.C.depth[i]) if i >= 0 else None))
    return dict(K=K, log10_total=float(math.log10(tot)) + lmu, n50=n(0.5), n90=n(0.9), n99=n(0.99),
                top1pct=float(cum[max(0, int(math.ceil(0.01 * K)) - 1)]), top10pct=float(cum[max(0, int(math.ceil(0.1 * K)) - 1)]),
                contrib=[float(x) for x in c], lead=lead)


def main(wfn, sfn, K, out):
    t0 = time.process_time()
    Dw = WV.load(wfn); Ds = V.load(sfn)
    cs = WV.case_of(wfn); c = WV.CASES[cs]
    st = V.setup(Ds)
    us_f = float(Ds['g_ust']); us_fr = Fr(-2) if abs(us_f + 2) < 1e-12 else Fr(-11, 10)
    lmu = -1.5 * math.log10(st['mu'])
    S1, S2 = E.slabs(st, us_fr, us_f, K)
    res = dict(case=c['name'], K=K)
    A0 = IG.Assembly(st['P'], Domain(us_fr), st['uu'], st['vv'], mode='tau', dmax=6)
    r0 = IG.S_F(A0, S1, S2)
    res['ref'] = dict(o=face(A0, r0, S1, 1, lmu), i=face(A0, r0, S2, 2, lmu), cells=len(A0.C), cpu=time.process_time() - t0)
    print('ref', json.dumps({f: {k: v for k, v in res['ref'][f].items() if k not in ('contrib', 'lead')} for f in 'oi'}), flush=True)
    if os.environ.get('G', '0') == '1':
        base = E.base_provider(Dw, c, st, 'E')
        wp = WP.WPPProvider(base, c['sb'], c['mu'], float(c['theta']), zeroth='direct', keep=('ao', 'ai', 'bro', 'bri', 'b0o', 'b0i'))
        t1 = time.process_time()
        A1 = IG.Assembly(wp, Domain(us_fr), st['uu'], st['vv'], mode='tau', dmax=6)
        r1 = IG.S_F(A1, S1, S2)
        res['hyb'] = dict(o=face(A1, r1, S1, 1, lmu), i=face(A1, r1, S2, 2, lmu), cells=len(A1.C), cpu=time.process_time() - t1,
                          store=os.environ.get('WPPROV_STORE', ''))
        if 'base' in E.WPPROV:
            res['hyb']['account'] = E.WPPROV['base'].account()
        print('hyb', json.dumps({f: {k: v for k, v in res['hyb'][f].items() if k not in ('contrib', 'lead')} for f in 'oi'}), flush=True)
    json.dump(res, open(out, 'w'), indent=1, default=str)
    print('cpu %.1f' % (time.process_time() - t0), flush=True)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4])
