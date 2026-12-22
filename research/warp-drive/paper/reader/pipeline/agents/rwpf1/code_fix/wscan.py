"""wscan.py (WP-F1; fixed by R-WP-F1 2026-12-13: OUT made absolute before the chdir into the provider; the hook is
uninstalled in a finally; the C_inf refinement and the saved cells carry k_sharp K_rec per cell (ksharp, lf3 at u = 1),
which is the k1 of C_((inf,rho),nu) (87:8802-8803), in place of K_rec^r): the scan of W over s_u = 2^k, on the frozen provider (prov_p1A, code.md5 1eed1752) unaltered.

One process builds F's entry once (wpfrun.EntryAleph on the store hybrid, exactly as wpfrun.py main does: the cover, the
face tables and the old Pi tables do not depend on su2), then for each candidate s_u re-forms PORT-B's ported tables
(EntryPi3.port: the brackets with k_dir^Lambda in the u1 rule, Sigma^Pi, s_Pi, FT1L2, FT7L2, FTrL2) and reruns wpfrun's
query loop (the same code, copied) to get W = sup mu^-2 e^(phi/2) entry_txtPi1L2.  The candidates:
  'auto'   PORT-B's float scan of the bracket maximum (reproduces wpfrun.py; on the 46-chunk copy W = 12.471568),
  2^k      k = -6..12, a constant through sufix's hook (the form 'const'),
  'seam'   (optional) sufix's continuous s_u(p): s_seam on the seam cells, s_off elsewhere, linear across a band.
Per candidate it records W, the query history, W's cell and leading term, the top cells, CrL2 (the letter-free part of
C_(1,rho)^Pi) and the entry on the seam cells and off them; at 'auto' and at the chosen constant also the cell-over-node
ratios against the evaluator (as wpfrun.py).  Writes OUT/wscan_TAG.jsonl (one line per candidate, resumable) and, for
the candidates named in WSCAN_SAVE, OUT/wscan_TAG_<cand>_cells.npz (the query cells and every term, for cinf.py).

usage: wscan.py TAG          env: WPPROV_STORE (store dir), WSCAN_CANDS (default auto,2^-6..2^12), WSCAN_SEAM (1: add the
       seam candidate after the constants; WSCAN_SEAM_S, WSCAN_SEAM_OFF, WSCAN_BAND), WSCAN_SAVE (candidates to save),
       WSCAN_CHOICE, WSCAN_CHOICE_SHA (the candidate 'choice': sufix's choice file, loaded only if its sha256 agrees),
       WSCAN_CREF (levels: refine the saved candidates' query cells by cinf's C_((inf,rho),nu), the top 16 per level,
       stopping when s_rho moves < 0.1 %; WSCAN_THETA nu = mu^theta, default 0.6875; WSCAN_XZ x^z, default the dump's x),
       WPF1_PROV (the provider directory, default ../prov_p1A; WP-PROV2's prov_p1A2 also works and then reads s1 from
       WPPROV_S1), WSCAN_OUT (output directory, default ../out).
Each saved cells file carries 'meta' (JSON: s1 exactly, its source, mu, x, fx, the store's rundigest, provider md5s) and
the provider table's z' and r_sharp on the query cells, which cinf.py reads.  The run on the 46-chunk copy (c46) was made
with the earlier version old/wscan_c39d8203.py (no meta, no table columns; the same computation otherwise)."""
import sys, os, time, json, math, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
PROV = os.environ.get('WPF1_PROV', os.path.join(HERE, '..', 'prov_p1A'))
WPF = os.path.join(PROV, 'cons', 'wpf')
sys.path.insert(0, HERE)
sys.path.insert(0, WPF)
os.environ.setdefault('WPPROV_PATH', os.path.join(PROV, 'prov'))
import numpy as np
import wpfrun as WR
import sufix as SX
import cinf as CI
PR, EP2, CL, FC, PH, TK, PXF = WR.PR, WR.EP2, WR.CL, WR.FC, WR.PH, WR.TK, WR.PXF
OUTD = os.path.abspath(os.environ.get('WSCAN_OUT', os.path.join(HERE, '..', 'out')))   # R-WP-F1: main() chdirs into the provider
KEYS = ('entry_txtPi1L2', 'entry_txtPi1L', 'entry_Pi1L2', 'entry_Pi1L', 'entry_txtold', 'entry_old')


def md5(p):
    return hashlib.md5(open(p, 'rb').read()).hexdigest()


def query(E, dom, wt, st, log, QMIN=3):
    """wpfrun.py main's query loop, unchanged (QG = 8, at least QMIN levels, bisect the infinite and the top 16)"""
    pref = 1.0 / (st.mu * st.mu) * (1 + 6 * PR.U53)
    t0, t1 = dom.t_range()
    QG = 8
    boxes = FC.grid_boxes(t0, t1, QG, QG, QG)
    may, _ = dom.flags(boxes); boxes = boxes[may]
    def W(o_, tr_, key):
        ph = wt.sup_arr(tr_[1], tr_[3])
        return pref * np.exp(0.5 * ph) * (1 + 4 * PR.U53) * o_[key] * (1 + 4 * PR.U53)
    o, tr = E.terms2(boxes)
    hist = []
    for lev in range(9):
        wm = W(o, tr, 'entry_txtPi1L2'); fin = np.isfinite(wm)
        hist.append(dict(level=lev, cells=len(boxes), infinite=int((~fin).sum()),
                         **{k: (float(np.max(W(o, tr, k))) if fin.all() else float('inf')) for k in KEYS}))
        if (lev >= QMIN and fin.all()) or lev == 8: break
        hot = ~fin
        fi = np.nonzero(fin)[0]
        hot[fi[np.argsort(-wm[fi])[:16]]] = True
        top = np.nonzero(hot)[0][:1024]
        hb = boxes[top]; m = CL.snap(0.5 * (hb[:, :, 0] + hb[:, :, 1]))
        kids = []
        for bits in range(8):
            c_ = hb.copy()
            for ax in range(3):
                if (bits >> ax) & 1: c_[:, ax, 0] = m[:, ax]
                else: c_[:, ax, 1] = m[:, ax]
            kids.append(c_)
        kids = np.concatenate(kids); mk, _ = dom.flags(kids); kids = kids[mk]
        ok_, tk_ = E.terms2(kids)
        keep = np.ones(len(boxes), bool); keep[top] = False
        boxes = np.concatenate([boxes[keep], kids])
        o = {k: np.concatenate([o[k][keep], ok_[k]]) for k in o}
        tr = tuple(np.concatenate([a[keep], b]) for a, b in zip(tr, tk_))
    return boxes, o, tr, hist, W


def bisect(E, dom, boxes, o, tr, top):
    """replace the cells `top` by their 8 children (the query loop's rule) and evaluate the children"""
    hb = boxes[top]; m = CL.snap(0.5 * (hb[:, :, 0] + hb[:, :, 1]))
    kids = []
    for bits in range(8):
        c_ = hb.copy()
        for ax in range(3):
            if (bits >> ax) & 1: c_[:, ax, 0] = m[:, ax]
            else: c_[:, ax, 1] = m[:, ax]
        kids.append(c_)
    kids = np.concatenate(kids); mk, _ = dom.flags(kids); kids = kids[mk]
    ok_, tk_ = E.terms2(kids)
    keep = np.ones(len(boxes), bool); keep[top] = False
    return (np.concatenate([boxes[keep], kids]), {k: np.concatenate([o[k][keep], ok_[k]]) for k in o},
            tuple(np.concatenate([a[keep], b]) for a, b in zip(tr, tk_)))


def ksharp_cells(E, bx):
    """k_sharp K_rec, upper end per cell: lf3.item4 with u = 1 on the order-0 jets entry_pi2._krecr uses for K_rec^r
    (lf3's K_sharp at u = 1 is max(k_sharp |T|^-1, k_sharp lam_M^-1/2) = k_sharp K_rec, 87:4219), h = E.h >= s1"""
    import cells3 as C3, lf3
    bx = np.asarray(bx, float)
    def one(b):
        try:
            F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(E.bg, b, 0)
            I4 = lf3.item4(lf3.item3(F, Xt, Ut), E._dummy(len(b)), E.h, 1.0)
            return np.ravel(np.broadcast_to(np.asarray(I4['Ksharp'][0], float), (len(b),)))
        except AssertionError:
            if len(b) == 1:
                return np.array([np.inf])
            h_ = len(b) // 2
            return np.concatenate([one(b[:h_]), one(b[h_:])])
    return np.concatenate([one(bx[i:i + 256]) for i in range(0, len(bx), 256)]) if len(bx) else np.zeros(0)


def overlaps(bx, B):
    """bool per box of bx: meets the union of the closed boxes B"""
    if len(B) == 0: return np.zeros(len(bx), bool)
    a = bx[:, None, :, :]; b = B[None, :, :, :]
    return np.any(np.all((a[..., 0] <= b[..., 1]) & (b[..., 0] <= a[..., 1]), axis=2), axis=1)


def main():
    TAG = sys.argv[1]
    st_ = os.environ.get('WPPROV_STORE', '')                # R-WP-F1: never write into the store
    if st_ and os.path.commonpath([os.path.realpath(OUTD), os.path.realpath(st_)]) == os.path.realpath(st_):
        raise SystemExit('REFUSED: WSCAN_OUT %s is inside the store %s' % (OUTD, st_))
    os.makedirs(OUTD, exist_ok=True)
    T0 = time.time(); C0 = time.process_time()
    lg = open(os.path.join(OUTD, 'wscan_%s.log' % TAG), 'a')
    def log(s):
        print(s, flush=True); lg.write(s + '\n'); lg.flush()
    SEED, DOM = 1, 'A'
    st = WR.NodeStub(WR.dump_paths(SEED, DOM)[0])
    MUD = '1e-05'
    assert abs(float(MUD) / st.mu - 1) < 1e-12
    pmd5 = {k: md5(os.path.join(WPF, k)) for k in ('wpfrun.py', 'pb/portrun.py', 'pb/entry_pi2.py', 'wpf.py')}
    pmd5['code.md5'] = md5(os.path.join(PROV, 'code.md5')); pmd5['storeprov.py'] = md5(os.path.join(PROV, 'prov', 'storeprov.py'))
    pmd5['sufix.py'] = md5(os.path.join(HERE, 'sufix.py')); pmd5['wscan.py'] = md5(os.path.abspath(__file__))
    store = os.environ.get('WPPROV_STORE', '')
    log('wscan %s start %s; store %s; provider md5s %s' % (TAG, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), store, json.dumps(pmd5)))
    os.chdir(WR.PB)
    TK.set_order(3)
    bg = CL.Background(SEED); dom = FC.Domain(DOM)
    cs = WR.ChartStub(st)
    if hasattr(WR, 'CASE'):
        WR.CASE = (SEED, DOM)                     # WP-PROV2's wpfrun (s1 from WPPROV_S1) reads the case from here
    prov, L = WR.aleph_providers(st, cs)
    s1 = prov['s1'].up()
    s1info = dict(getattr(WR, 'S1INFO', {}) or {})
    sdig = None
    if store:
        sys.path.insert(0, os.environ['WPPROV_PATH'])
        import rundigest
        dg = rundigest.store_digest(store); sdig = dict(digest=dg['digest'], n_files=dg['n_files'], incomplete=len(dg['incomplete']))
    META = dict(TAG=TAG, s1=s1, s1_hex=float(s1).hex(), s1_used=s1info, mu=st.mu, x=float(st.x), fx=float(st.scal('x_fx')),
                xpsi=prov['xpsi'].up(), xpsiq=prov['xpsiq'].up(), store=store, store_digest=sdig, provider_md5=pmd5,
                dump=WR.dump_paths(SEED, DOM)[0])
    log('meta: s1 %r (%s) store digest %s' % (s1, s1info.get('path') or 'the dump k_s1', sdig))
    log('s1 %.6g x^psi %.6g x^psi_q %.6g; providers: %s' % (s1, prov['xpsi'].up(), prov['xpsiq'].up(),
        '; '.join('%s %s (%s)' % (n, p.status, p.source) for n, p in prov.items())))
    ro = PH.PLRate(st.sg['g_uu'], st.sg['g_a_o'], -10.0); ri = PH.PLRate(st.sg['g_vv'], st.sg['g_a_i'], 0.5)
    wt = PH.Weight(ro, ri, dom.ustar, 3.5)
    E = WR.EntryAleph(bg, dom, (64, 32, 8), SEED, MUD, 3e-4, prov, 'sup_s%d_S_o2.npz' % SEED, h='2e-4', rule='C', Z0=6.7,
                      y0h_frac=WR.YF[(SEED, DOM)], phi_sup=lambda a_, b_: wt.sup_arr(a_, b_), nref=12, rtol=0.02,
                      max_cells=60000, log=log)
    cpu_build = time.process_time() - C0
    log('EntryAleph built: %d cover cells, su (old tables) %g, cpu %.0fs, wall %.0fs, VmHWM %.0f MB'
        % (len(E.cover), E.su, cpu_build, time.time() - T0, WR.vmhwm_mb()))
    cands = os.environ.get('WSCAN_CANDS', 'auto,' + ','.join('%g' % 2.0 ** k for k in range(-6, 13))).split(',')
    save = set(os.environ.get('WSCAN_SAVE', 'auto,2').split(','))
    fn = os.path.join(OUTD, 'wscan_%s.jsonl' % TAG)
    done = set()
    if os.path.exists(fn):
        for ln in open(fn):
            try: done.add(json.loads(ln)['cand'])
            except Exception: pass
    I = E.Iface; e7 = E._ells(I)[1]
    # the bracket maximum PORT-B's scan minimises, at each constant (cover cells, k_dir^Lambda in the u1 rule)
    def bracket_scan(sv):
        return np.log10(np.maximum(E._br(I, I['kdir'][0], I['kdirL'], sv, e7), 1e-300))
    lb2 = bracket_scan(2.0); near2 = np.nonzero(lb2 >= lb2.max() - 0.3)[0]
    seamB = E.cover[near2]
    log('bracket (b7, k_dir^Lambda) at s_u = 2: max log10 %.4f; %d cover cells within 0.3 decades (the seam set)' % (lb2.max(), len(near2)))
    np.savez_compressed(os.path.join(OUTD, 'wscan_%s_seam.npz' % TAG), near2=near2, boxes=seamB, lb2=lb2[near2])
    res_all = []
    AUTO_SU2 = [None]
    for ln in (open(fn) if os.path.exists(fn) else []):
        try:
            r_ = json.loads(ln)
            if r_['cand'] == 'auto': AUTO_SU2[0] = r_['su2']
        except Exception: pass
    def run(cand):
        c0 = time.process_time(); w0 = time.time()
        SX.uninstall(PR)
        if cand == 'auto':
            spec = None
        elif cand == 'choice':                    # the production form: a frozen choice file bound by its sha256
            spec = SX.load(os.environ['WSCAN_CHOICE'], os.environ['WSCAN_CHOICE_SHA'])
        elif cand == 'seam':
            sS = os.environ.get('WSCAN_SEAM_S', 'auto'); sS = AUTO_SU2[0] if sS == 'auto' else float(sS)
            sO = float(os.environ.get('WSCAN_SEAM_OFF', '2'))
            bw = float(os.environ.get('WSCAN_BAND', '2'))
            wd = E.cover[:, :, 1] - E.cover[:, :, 0]
            scale = np.median(wd[near2], axis=0) if len(near2) else np.median(wd, axis=0)
            d = dict(form='seam', s_seam=sS, s_off=sO, band=bw, scale=scale.tolist(), boxes=seamB.tolist())
            h = SX.write(d, os.path.join(OUTD, 'su_choice_%s_seam.json' % TAG)); spec = SX.load(os.path.join(OUTD, 'su_choice_%s_seam.json' % TAG), h)
        else:
            spec = SX.from_dict(dict(form='const', value=float(cand)))
        if spec is not None:
            SX.install(spec, PR)
        E.port(log)
        if cand == 'auto':
            AUTO_SU2[0] = float(E.su2)
        boxes, o, tr, hist, W = query(E, dom, wt, st, log)
        wq = W(o, tr, 'entry_txtPi1L2'); i_ = int(np.argmax(wq))
        seam_q = overlaps(boxes, seamB)
        r = dict(cand=cand, su2=float(E.su2), su_spec=(spec.info() if spec else None), su_old=float(E.su),
                 W=float(wq.max()), log10W=math.log10(float(wq.max())), levels=hist,
                 W_sup={k: float(W(o, tr, k).max()) for k in KEYS},
                 at_W={k: float(o[k][i_]) for k in ('CSf3', 'CSh3_g1', 'C1L2', 'C1G_Pi1L2', 'krec_Pi1L2', 'entry_txtPi1L2', 'CrL2')},
                 at_W_box=boxes[i_].tolist(), at_W_seam=bool(seam_q[i_]),
                 inL=float(E.inL.mean()), query_cells=int(len(boxes)),
                 seam_query_cells=int(seam_q.sum()),
                 W_seam=(float(wq[seam_q].max()) if seam_q.any() else None),
                 W_off=(float(wq[~seam_q].max()) if (~seam_q).any() else None),
                 CrL2_max=float(np.max(o['CrL2'])), CrL2_at=boxes[int(np.argmax(o['CrL2']))].tolist(),
                 CrL2_seam=(float(o['CrL2'][seam_q].max()) if seam_q.any() else None),
                 entry_max=float(np.max(o['entry_txtPi1L2'])),
                 entry_seam=(float(o['entry_txtPi1L2'][seam_q].max()) if seam_q.any() else None),
                 entry_off=(float(o['entry_txtPi1L2'][~seam_q].max()) if (~seam_q).any() else None),
                 C1L2_max=float(np.max(o['C1L2'])), krec_max=float(np.max(o['krec_Pi1L2'])),
                 bracket_max_log10=float(bracket_scan(float(E.su2)).max()) if spec is None or spec.form == 'const' else None,
                 top=[dict(W=float(wq[j]), box=boxes[j].tolist(), seam=bool(seam_q[j])) for j in np.argsort(-wq)[:8]],
                 lead=dict(zip(('g1CSh', 'CSf', 'C1', 'krec'), [float(np.mean(np.argmax(np.stack([o['CSh3_g1'], o['CSf3'], o['C1L2'], o['krec_Pi1L2']]), axis=0) == k)) for k in range(4)])))
        if cand in save and int(os.environ.get('WSCAN_CREF', '0')) > 0:
            # refine the query cells by cinf.py's C_((inf,rho),nu) (the top 16 bisected per level) so that s_rho is read
            # on cells sized for it; W is unchanged by a refinement (it can only fall) and is recomputed on the new cells
            th = float(os.environ.get('WSCAN_THETA', '0.6875')); nu = st.mu ** th
            sd = 1.0; y0, y1 = st.mu ** (-2 * sd), st.mu ** (-sd)
            Tn = CI.tfrak(nu, y0, y1); k2z = float(CI.rup(float(np.max(st.raw('w_q1'))) / float(CI.rdn(1 - s1, 1)), 2))
            R3 = float(CI.rup(float(np.max(st.raw('w_R'))) ** 3, 4)); xz = float(os.environ.get('WSCAN_XZ', st.x)); fxv = float(st.scal('x_fx'))
            KSH = [ksharp_cells(E, boxes)]
            def cobj(bx_, o_, tr_):
                tb_ = E.tab2.upper(bx_, ['zp', 'rsharp'])
                Kr_ = CI.rup(o_['C1G_Pi1L2'] / CI.rdn(o_['C1GL2'], 1), 2)
                Ks_ = np.maximum(KSH[0], Kr_)                  # k_sharp K_rec (not K_rec^r: 87:8802-8803)
                C1r_ = CI.c1rho(o_['CrL2'], Tn, k2z, xz, CI.face_int(tr_[3], R3))
                return CI.cinf_rho(C1r_, CI.k1_0(Ks_, tb_['zp'], tb_['rsharp'], nu, s1), k2z, fxv)
            hc = []
            for lev in range(int(os.environ['WSCAN_CREF']) + 1):
                cv = cobj(boxes, o, tr); fin_ = np.isfinite(cv)
                hc.append(dict(level=lev, cells=len(boxes), s_rho=float(nu ** -2 * cv[fin_].max()), infinite=int((~fin_).sum())))
                log('  cinf refine %d: %d cells, s_rho %.6g' % (lev, len(boxes), hc[-1]['s_rho']))
                if lev == int(os.environ['WSCAN_CREF']) or (lev >= 2 and abs(hc[-1]['s_rho'] / hc[-2]['s_rho'] - 1) < 1e-3):
                    break
                fi_ = np.nonzero(fin_)[0]; hot_ = ~fin_; hot_[fi_[np.argsort(-cv[fi_])[:16]]] = True
                top_ = np.nonzero(hot_)[0][:1024]; nb_ = len(boxes); keep_ = np.ones(nb_, bool); keep_[top_] = False
                boxes, o, tr = bisect(E, dom, boxes, o, tr, top_)
                KSH[0] = np.concatenate([KSH[0][keep_], ksharp_cells(E, boxes[int(keep_.sum()):])])
            wq = W(o, tr, 'entry_txtPi1L2'); seam_q = overlaps(boxes, seamB)
            r['cinf_refine'] = hc; r['W_after_cref'] = float(wq.max())
        if cand in save:
            ev = {}
            for key, nk in (('krec_Pi1L2', 'x_krec'), ('C1L2', 'x_C1'), ('CP0_txt', 'x_CP0v'), ('entry_txtPi1L2', 'x_CP')):
                nm = cs.node_max_in(np.asarray(st.raw(nk), float), boxes)
                ok = np.isfinite(nm) & np.isfinite(o[key]); rr = o[key][ok] / nm[ok]
                ev[key + '/' + nk] = dict(cells=int(ok.sum()), min=float(rr.min()), med=float(np.median(rr)), max=float(rr.max()),
                                          below_1=int(np.sum(rr < 1)), above_1=int(np.sum(rr > 1)))
            r['cell_over_evaluator_nodes'] = ev
            tb = E.tab2.upper(boxes, ['zp', 'rsharp'])
            ksh = ksharp_cells(E, boxes)
            np.savez_compressed(os.path.join(OUTD, 'wscan_%s_%s_cells.npz' % (TAG, cand)), boxes=boxes, tr=np.stack(tr[:4]), Ksharp_tab=ksh,
                                Wq=wq, seam=seam_q, su_spec=json.dumps(r['su_spec']), zp_tab=tb['zp'], rsharp_tab=tb['rsharp'],
                                meta=json.dumps(dict(META, cand=cand, su2=r['su2'], W=r['W'], tab=E.tab2.fn), default=float), **o)
        r.update(cpu_s=time.process_time() - c0, wall_s=time.time() - w0, VmHWM_MB=WR.vmhwm_mb())
        log('cand %s: su2 %g W %.9f (log10 %.6f) at %s seam %s; W_seam %s W_off %s; CrL2 max %.4g; inL %.3f; cpu %.1fs'
            % (cand, r['su2'], r['W'], r['log10W'], np.round(r['at_W_box'], 4).tolist(), r['at_W_seam'], r['W_seam'], r['W_off'],
               r['CrL2_max'], r['inL'], r['cpu_s']))
        with open(fn, 'a') as f:
            f.write(json.dumps(dict(r, provider_md5=pmd5, store=store, store_digest=sdig, s1=s1, s1_used=s1info,
                                    prov_status={n_: p_.status for n_, p_ in prov.items()}), default=float) + '\n')
        return r
    try:
        for cand in cands:
            if cand in done:
                log('cand %s already done' % cand); continue
            res_all.append(run(cand))
        if os.environ.get('WSCAN_SEAM', '0') == '1' and 'seam' not in done:
            res_all.append(run('seam'))
    finally:
        SX.uninstall(PR)                          # R-WP-F1: leave PORT-B's methods as found, also on an exception
    log('DONE wscan %s cpu %.0fs (build %.0fs) wall %.0fs VmHWM %.0f MB' % (TAG, time.process_time() - C0, cpu_build, time.time() - T0, WR.vmhwm_mb()))


if __name__ == '__main__':
    main()
