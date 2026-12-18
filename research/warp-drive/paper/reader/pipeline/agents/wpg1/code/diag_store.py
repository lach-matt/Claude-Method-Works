"""WP-G1 diagnostic: where R_0 grows on the store copy.

    python3 diag_store.py --s1 S1.json --store RUNDIR --out OUT.json [--top 12]

On every grid rectangle of SLAB-G's stub that meets D^kappa, b_0o (the integrand of R_0's outer part) and its factor
K^D_0 / C_(P,0)^v are formed behind m1 on three bases:
  hyb    WP-PROV2's SlabStore over the store copy: the store's letters (Lk1-3, LR0-3; Lk4, LR4 and H0-3 where served)
         on the store's 16 x pieces, the stub re-read on those pieces for every other name and every refused piece;
  pcs    the same SlabStore with no store name: the stub re-read on the same 16 pieces (isolates the pieces from the
         letters);
  nodes  the stub at its 15 Gauss nodes (what G1_stub_K50 integrated).
Per cell: the sup over x of each, the ratios, and at the cells of largest hyb/pcs which letters the store served and
by how many decades they exceed the stub's on the same piece.  Diagnostic only; nothing here is a bound."""
import os, sys, json, time, argparse, resource
from fractions import Fraction as Fr
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
VW = os.path.join(HERE, 'vendor', 'wpp'); VP = os.path.join(HERE, 'vendor', 'prov')
sys.path[:0] = [HERE, VW, os.path.join(VW, 'lib'), VP]
DATA = os.path.join(HERE, '..', 'data')
WPPDUMP = os.path.join(DATA, 'wppdump_s1_-2.0_mu1e-05_sb0.0003_x0.2.npz')
SGDUMP = os.path.join(DATA, 'sgdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz')
LETTERS = ['Lk1', 'Lk2', 'Lk3', 'Lk4', 'LR0', 'LR1', 'LR2', 'LR3', 'LR4', 'H0', 'H1', 'H2', 'H3']


class GridCells:
    def __init__(self, u0, u1, v0, v1):
        from slabg import Domain
        self._B = np.stack([u0, u1, v0, v1], 1).astype(float)
        self.u0, self.u1, self.v0, self.v1 = [list(self._B[:, k]) for k in range(4)]
        self.dom = Domain(Fr(-2))

    def boxes(self, ids):
        B = self._B[np.asarray(ids, int)]
        return B[:, 0], B[:, 1], B[:, 2], B[:, 3]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--s1', required=True); ap.add_argument('--store', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--top', type=int, default=12)
    a = ap.parse_args()
    os.environ['WPPROV_PATH'] = VP; os.environ['WPPROV_S1'] = os.path.abspath(a.s1)
    os.environ['WPPROV_STORE'] = os.path.abspath(a.store); os.environ['WPPROV_CASE'] = '1A'
    os.environ['WPPROV_TRACE'] = '0'; os.environ['WPPROV_COMPARE'] = '0'
    import wpp as W, wpp_validate as WV, sg_validate as V, wpp_e2e as E, adapters as AD
    from slabg import IV
    import m1 as M1
    t0 = time.process_time()
    Dw = WV.load(WPPDUMP); Ds = V.load(SGDUMP); cs = WV.case_of(WPPDUMP); c = WV.CASES[cs]
    s1u = E.s1_check(Dw, Ds, cs)
    st = V.setup(Ds)
    hyb = E.base_provider(Dw, c, st, 'E')
    gp = hyb.fb
    pcs = AD.SlabStore(hyb.S, {}, fallback=gp, xg=hyb.xg, IV=IV)
    uu, vv = np.asarray(st['uu'], float), np.asarray(st['vv'], float)
    U0, V0 = np.meshgrid(uu[:-1], vv[:-1], indexing='ij'); U1, V1 = np.meshgrid(uu[1:], vv[1:], indexing='ij')
    u0, u1, v0, v1 = U0.ravel(), U1.ravel(), V0.ravel(), V1.ravel()
    Ca = GridCells(u0, u1, v0, v1)
    keep = np.array([bool(Ca.dom.polygon(u0[i], u1[i], v0[i], v1[i])) for i in range(len(u0))])
    C = GridCells(u0[keep], u1[keep], v0[keep], v1[keep]); n = int(keep.sum()); ids = np.arange(n)
    T = M1.BoxTable()
    res = {}; prov = {}
    for nm, b in (('hyb', hyb), ('pcs', pcs), ('nodes', gp)):
        mb = M1.M1Provider(b, T, f2form='j')
        wp = W.WPPProvider(mb, c['sb'], c['mu'], float(c['theta']), zeroth='direct', keep=('b0o', 'KD0', 'CPz'))
        tt = time.process_time()
        r = {}
        for k in ('b0o', 'KD0', 'CPz'):
            r[k] = np.asarray(wp.cell(k, C, ids).hi, float)
        r['f2o'] = np.asarray(mb.cell('f2o', C, ids).hi, float)
        r['cpu'] = time.process_time() - tt
        res[nm] = r; prov[nm] = mb
    sup = {nm: res[nm]['b0o'].max(axis=1) for nm in res}
    kd1 = {nm: (res[nm]['KD0'] / res[nm]['CPz']).max(axis=1) for nm in res}
    lr = lambda x, y: np.log10(x / y)
    out = dict(schema='WPG1-DIAG/1', s1=s1u['s1'], store=os.path.abspath(a.store), cells=n, grid=[len(uu), len(vv)],
               pieces=hyb.m, cpu={nm: res[nm]['cpu'] for nm in res})
    def stats(x):
        x = x[np.isfinite(x)]
        return dict(min=float(x.min()), q10=float(np.percentile(x, 10)), med=float(np.median(x)),
                    q90=float(np.percentile(x, 90)), max=float(x.max()))
    out['sup_b0o'] = {nm: float(sup[nm].max()) for nm in sup}
    out['log10_sup_b0o'] = {'hyb_over_pcs': stats(lr(sup['hyb'], sup['pcs'])), 'pcs_over_nodes': stats(lr(sup['pcs'], sup['nodes']))}
    out['log10_KD1'] = {'hyb_over_pcs': stats(lr(kd1['hyb'], kd1['pcs'])), 'pcs_over_nodes': stats(lr(kd1['pcs'], kd1['nodes']))}
    # letters on the same pieces: store (hyb) against the stub re-read (pcs)
    let = {}
    for k in LETTERS:
        h = np.asarray(hyb.cell(k, C, ids).hi, float); p = np.asarray(pcs.cell(k, C, ids).hi, float)
        with np.errstate(divide='ignore', invalid='ignore'):
            let[k] = np.log10(h / p)
    out['store_account'] = {k: v for k, v in hyb.account().items() if k != 'log10_store_over_stub'}
    order = np.argsort(-lr(sup['hyb'], sup['pcs']))[:a.top]
    top = []
    for i in order:
        jp = int(np.argmax(res['hyb']['b0o'][i]))
        top.append(dict(box=[float(C._B[i, k]) for k in range(4)], sup_b0o=dict(hyb=float(sup['hyb'][i]), pcs=float(sup['pcs'][i]),
                        nodes=float(sup['nodes'][i])), piece_of_max=jp, x_piece=[float(t) for t in hyb.pieces[jp]],
                        KD1=dict(hyb=float(kd1['hyb'][i]), pcs=float(kd1['pcs'][i])),
                        letters_log10_store_over_stub_at_piece={k: (None if not np.isfinite(let[k][i, jp]) else round(float(let[k][i, jp]), 3))
                                                                for k in LETTERS if abs(let[k][i, jp]) > 1e-9}))
    out['top_cells'] = top
    ib = int(np.argmax(sup['hyb'])); jb = int(np.argmax(res['hyb']['b0o'][ib]))
    out['argmax_hyb'] = dict(box=[float(C._B[ib, k]) for k in range(4)], piece=jb, x_piece=[float(t) for t in hyb.pieces[jb]],
                             sup_b0o=dict(hyb=float(sup['hyb'][ib]), pcs=float(sup['pcs'][ib]), nodes=float(sup['nodes'][ib])),
                             letters_log10_store_over_stub={k: (None if not np.isfinite(let[k][ib, jb]) else round(float(let[k][ib, jb]), 3))
                                                            for k in LETTERS})
    out['cpu_total'] = time.process_time() - t0
    out['ru_maxrss_MB'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024
    json.dump(out, open(a.out, 'w'), indent=1, default=str)
    print(json.dumps({k: out[k] for k in ('cells', 'sup_b0o', 'log10_sup_b0o', 'log10_KD1', 'argmax_hyb', 'cpu_total', 'ru_maxrss_MB')}, default=str))


if __name__ == '__main__':
    main()
