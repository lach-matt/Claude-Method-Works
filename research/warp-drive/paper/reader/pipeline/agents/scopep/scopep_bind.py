"""SCOPE-P: what decides F's W.  Called at the end of a WPF run (wpfrun_w.py, a copy of wpfrun.py with one hook) with the
EntryAleph E, the final query boxes, their terms o, tau ranges tr and per-cell W (wq).  Records, for the query cells
within 0.05 decades of W: every face-table piece (k, j, form c) each reads, and for the tables FT7L2, FT1L2 and FTh3/FTf3
the cover cell attaining that entry and the cover cells within 0.3 decades of it; and for the two s_u scans (k_dir and
k_dir^Lambda, e7) the cover cells attaining the max at the chosen s_u and at s_u = 2.  Writes OUT/fbind.json and
OUT/fbind_cover.npz (cover boxes).  Read only on the store; float, for scoping."""
import json, math, os
import numpy as np


def run(E, boxes, o, tr, wq, out):
    import traceback
    os.makedirs(out, exist_ok=True)
    np.savez_compressed(os.path.join(out, 'fbind_cover.npz'), cover=np.asarray(E.cover, float), inP=np.asarray(E.inP),
                        inL=np.asarray(E.inL), b7L2=np.asarray(E.b7L2, float), qboxes=np.asarray(boxes, float), Wq=np.asarray(wq, float))
    res = dict(su=E.su, su2=E.su2, n_cover=int(len(E.cover)), Wtop=float(np.log10(np.max(wq))),
               inP=float(np.mean(E.inP)), inL=float(np.mean(E.inL)))
    for part in (_cells, _scans):
        try:
            res.update(part(E, boxes, tr, wq))
        except Exception:
            res[part.__name__ + '_error'] = traceback.format_exc()
        json.dump(res, open(os.path.join(out, 'fbind.json'), 'w'))


def _cells(E, boxes, tr, wq):
    import cs3
    bx = E.cover; Qc = E.Qcover
    t1lo, t1hi, t2lo, t2hi = [np.asarray(a) for a in __import__('face').tau_ranges(bx)[:4]]
    lw = np.log10(wq); top = np.nonzero(lw > lw.max() - 0.05)[0]; top = top[np.argsort(-lw[top])][:30]
    tq = [np.asarray(a) for a in tr[:4]]
    v6 = {}
    def f_of(nm, c):
        if c not in v6:
            v0sq = np.asarray(cs3.form_v0w0(Qc, *E.cands[c])[0], float); v6[c] = (v0sq ** 2, v0sq ** 3)
        if nm in ('FTf3', 'FTh3'):
            return v6[c][0] * np.asarray(Qc['If3' if nm == 'FTf3' else 'Ih3'], float)
        b = dict(FT7L2=E.b7L2, FT1L2=E.b1L2)[nm]
        return v6[c][1] * np.asarray(b, float)
    def window(k, j):
        return np.nonzero((t1hi >= E.slabs[k]) & (t1lo <= E.slabs[k + 1]) & (t2lo <= E.bgrid[j]))[0]
    cells = []
    for i in top:
        pcs = E._pieces(tq[0][i], tq[1][i], tq[2][i], tq[3][i])
        rec = dict(q=int(i), log10W=float(lw[i]), box=boxes[i].tolist(), pieces=[])
        for (k, j) in pcs:
            c = int(E.SEL[k, j]); pr = dict(k=int(k), j=int(j), c=c)
            win = window(k, j)
            for nm in ('FT7L2', 'FT1L2', 'FTh3'):
                f = f_of(nm, c)[win]; ok = np.isfinite(f)
                if not ok.any():
                    continue
                m = np.nanmax(f[ok]); a = int(win[np.nanargmax(np.where(ok, f, -np.inf))])
                near = win[ok & (f >= m * 10 ** -0.3)]
                pr[nm] = dict(table=float(E.T3[nm][c][k, j]), recomputed=float(m), argmax=a, n_win=int(len(win)),
                              near=[int(z) for z in near[np.argsort(-f[ok & (f >= m * 10 ** -0.3)])][:300]])
            rec['pieces'].append(pr)
        cells.append(rec)
    return dict(cells=cells)


def _scans(E, boxes, tr, wq):
    I = E.Iface; e1, e7 = E._ells(I); scans = {}
    for nm, kdu in (('kdir', I['kdir']), ('kdirL', I['kdirL'])):
        sc = {}
        for e_ in range(-6, 13):
            sv = 2.0 ** e_
            lb = np.log(np.maximum(np.asarray(E._br(I, I['kdir'][0], kdu, sv, e7), float), 1e-300))
            sc[sv] = lb
        mx = {sv: float(lb.max()) for sv, lb in sc.items()}
        best = min(mx, key=mx.get); rec = dict(max_by_su={repr(k): v / math.log(10) for k, v in mx.items()}, best=best)
        for sv in sorted({best, 2.0, E.su, E.su2}):
            lb = sc[sv] / math.log(10); a = int(np.argmax(lb)); near = np.nonzero(lb >= lb.max() - 0.3)[0]
            rec[repr(sv)] = dict(argmax=a, max=float(lb.max()), near=[int(z) for z in near[np.argsort(-lb[near])][:500]],
                                 n_near=int(len(near)))
        scans[nm] = rec
    return dict(scans=scans)
