"""W-DEC: proved runs of W at (1, D_A) over a list of switch settings (wdproved.py), one process, each variant from its
build cache (built and cached first if absent).  Each variant writes out/wdv_<tag>.json: the query history (log10 W per
level, the cell part), the lead at the max cell, the costs (CPU-s of build, switches, query; VmHWM).

usage: wdrun2.py VARIANTS.json      [{"tag": ..., "sw": {...}}, ...]  (switch values as in wdproved.DEF)"""
import sys, os, time, json, math, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import wpfrun as WR
import wdproved as WP

WPF_WS = {(1, 'A'): 11.928497971430184, (2, 'A'): 10.711045}   # WP-F's proved log10 W (text factor), reproduced by the defaults
MUDS = {(1, 'A'): '1e-05', (2, 'A'): '3e-05', (1, 'S'): '1e-06', (2, 'S'): '3e-06'}


def point_sup(E, dom, wt, mu, boxes, log, m=5, key='entry_txtPi1L2'):
    """the same proved code at an m x m x m grid of points (degenerate boxes) in each of the given query boxes (the top
    cells of the query): log10 of the largest mu^-2 e^(phi/2) entry over the points inside D^kappa.  Every cell bound of
    this setting (same cover and tables) is at least the point value at any point of the cell, so this is a floor below
    which no finer query can take W with this cover and these choices (FLOAT only in that the points are a sample)."""
    g = (np.arange(m) + 0.5) / m
    pts = []
    for b_ in np.asarray(boxes, float):
        for a in g:
            for c in g:
                for e in g:
                    p_ = b_[:, 0] + np.array([a, c, e]) * (b_[:, 1] - b_[:, 0])
                    pts.append(np.stack([p_, p_], 1))
    pts = np.array(pts)
    _, sure = dom.flags(pts); pts = pts[sure]
    c0 = time.process_time()
    o, tr = E.terms2(pts)
    lw = (np.log(np.asarray(o[key], float)) - 2 * math.log(mu) + 0.5 * np.asarray(wt.sup_arr(tr[1], tr[3]), float)) / math.log(10)
    i = int(np.argmax(lw))
    res = dict(points=int(len(pts)), log10W_points=float(lw[i]), at=pts[i][:, 0].tolist(),
               at_point={k: float(np.asarray(o[k])[i]) for k in ('CSf3', 'CSh3_g1', 'C1L2', 'C1G_Pi1L2', 'krec_Pi1L2')},
               cpu_s=time.process_time() - c0)
    log('points: log10 W %.6f over %d points in the top query cells; at %s %s' % (res['log10W_points'], len(pts), res['at'], json.dumps(res['at_point'])))
    return res


def nodes_W(E, cs, dom, wt, mu, log, key='entry_txtPi1L2'):
    """the same proved code at every evaluator node provably inside D^kappa (degenerate chart boxes, as wdnodes.py):
    log10 of max over those nodes of mu^-2 e^(phi/2) entry -- the node floor of this setting (FLOAT as a sup over D^kappa;
    each value is a proved bound at its point)"""
    NU, NV, NX = cs.nu, cs.nv, cs.nx
    iu, jv, kx = np.indices((NU, NV, NX)).reshape(3, -1)
    ch = cs.ch
    tt = (np.arcsinh((cs.uu[iu] + 1) / ch.a) - ch.xa) / ch.h - 1
    ss = (2 * cs.vv[jv] - (ch.va + ch.vb)) / (ch.vb - ch.va)
    pts = np.stack([np.stack([tt, tt], 1), np.stack([ss, ss], 1), np.stack([cs.xg[kx], cs.xg[kx]], 1)], 1)
    _, sure = dom.flags(pts)
    sel = np.nonzero(sure & (np.abs(ss) <= 1))[0]
    c0 = time.process_time()
    ent, ph, at = [], [], {k: [] for k in ('CSf3', 'CSh3_g1', 'C1L2', 'C1G_Pi1L2', 'krec_Pi1L2')}
    for b0 in range(0, len(sel), 400):
        o, tr = E.terms2(pts[sel[b0:b0 + 400]])
        ent.append(np.asarray(o[key], float)); ph.append(np.asarray(wt.sup_arr(tr[1], tr[3]), float))
        for k in at: at[k].append(np.asarray(o[k], float))
    ent = np.concatenate(ent); ph = np.concatenate(ph)
    lw = (np.log(ent) - 2 * math.log(mu) + 0.5 * ph) / math.log(10)
    i = int(np.argmax(lw))
    res = dict(nodes=int(len(sel)), log10W_nodes=float(lw[i]), node=[int(x) for x in np.unravel_index(sel[i], (NU, NV, NX))],
               at_node={k: float(np.concatenate(v)[i]) for k, v in at.items()}, cpu_s=time.process_time() - c0)
    log('nodes: log10 W %.6f at node %s over %d inside nodes; %s; cpu %.0fs' % (res['log10W_nodes'], res['node'], len(sel),
        json.dumps(res['at_node']), res['cpu_s']))
    return res


def _md5f(fn):
    return hashlib.md5(open(fn, 'rb').read()).hexdigest()


def store_cache_key(btag):
    """WP-PROV2 item 6: what a store run's build depends on, and the sha256 of it (the cache's tag)"""
    pdir = os.environ.get('WPPROV_PATH', os.path.join(HERE, '..', '..', 'prov'))
    sys.path.insert(0, pdir)
    import rundigest
    d = rundigest.store_digest(os.environ['WPPROV_STORE'])
    of = dict(store_digest=d['digest'], store_incomplete=len(d['incomplete']), case=os.environ.get('WPPROV_CASE', '1A'),
              pure=os.environ.get('WPPROV_PURE', '0') == '1', expect=os.environ.get('WPPROV_EXPECT', ''),
              s1_id=WR.S1INFO.get('id'), s1=WR.S1INFO.get('s1'), btag=btag,
              code={f: _md5f(os.path.join(dd, f)) for dd, f in ((HERE, 'wpfrun.py'), (HERE, 'wdproved.py'), (HERE, 'wdrun2.py'),
                                                                (pdir, 'storeprov.py'), (pdir, 'adapters.py'))})
    return dict(of=of, key=hashlib.sha256(json.dumps(of, sort_keys=True).encode()).hexdigest())


def main():
    vf = sys.argv[1]
    V = json.load(open(vf))
    SEED, DOM = int(os.environ.get('WD_SEED', '1')), 'A'
    WR.CASE = (SEED, DOM)
    st = WR.NodeStub(WR.dump_paths(SEED, DOM)[0])
    MUD = MUDS[(SEED, DOM)]
    WPF_W = WPF_WS[(SEED, DOM)]
    lg = open(os.path.join(WR.OUT, 'wdrun2.log'), 'a')
    def log(s):
        print(s, flush=True); lg.write(s + '\n'); lg.flush()
    os.chdir(WR.PB)
    WR.TK.set_order(3)
    bg = WR.CL.Background(SEED); dom = WR.FC.Domain(DOM)
    cs = WR.ChartStub(st)
    ro = WR.PH.PLRate(st.sg['g_uu'], st.sg['g_a_o'], -10.0); ri = WR.PH.PLRate(st.sg['g_vv'], st.sg['g_a_i'], 0.5)
    wt_ev = WR.PH.Weight(ro, ri, dom.ustar, 3.5)
    def weight(rates, grid='eval'):
        """W-L2: 'ev' (default: the evaluator's rates of the dump, WP-F's weight) or an npz of WPE's (pairs, nu, nv, tao_k,
        tai_k: the rates in tau1 from -10 and in tau2 from 1/2, as levelM_wpe.wpe_phi in its 'tau' mode reads them), the pair
        of the dump's (t1, t2); the same PH.Weight (phi = Phi_o(min(tau1, u*)) + Phi_i(min(tau2, v*)))"""
        if rates == 'ev':
            return wt_ev
        Z = np.load(rates if os.path.isabs(rates) else os.path.join(HERE, rates))
        bn = os.path.basename(WR.dump_paths(SEED, DOM)[0]); t1 = float(bn.split('_t')[1].split('_')[0]); t2 = float(bn.split('_t')[1].split('_')[1])
        P = np.asarray(Z['pairs'], float); k = int(np.argmin(np.abs(P[:, 0] - t1) + np.abs(P[:, 1] - t2)))
        assert abs(P[k, 0] - t1) <= 1e-6 * t1 and abs(P[k, 1] - t2) <= 1e-6 * t2, (t1, t2, P)
        if grid == 'own':                                # W-L2: rates on their own knots (WPE-K's V0, V0x: 47 x 70 knots);
            assert -10.0 <= float(Z['nu'][0]) <= -10.0 + 1e-12 and 0.5 <= float(Z['nv'][0]) <= 0.5 + 1e-12   # V0: nu[0] = -10 + 1 ulp;
            # PLRate (exact for any increasing knots) holds a rate constant before its first knot, as wpe_phi does (r[0] (nodes[0] - start))
            assert float(Z['nu'][-1]) <= float(dom.ustar) and float(Z['nv'][-1]) <= 3.5   # constant past the last knot to u*, v*
        else:
            assert np.array_equal(np.asarray(Z['nu'], float), np.asarray(st.sg['g_uu'], float))
            assert np.array_equal(np.asarray(Z['nv'], float), np.asarray(st.sg['g_vv'], float))
        log('rates %s: pair %d (%g, %g), knots %s %d x %d' % (rates, k, P[k, 0], P[k, 1], grid, len(Z['nu']), len(Z['nv'])))
        return WR.PH.Weight(WR.PH.PLRate(Z['nu'], Z['tao_%d' % k], -10.0), WR.PH.PLRate(Z['nv'], Z['tai_%d' % k], 0.5), dom.ustar, 3.5)
    rec = st.scal('w_LSUP') / math.log(10) + math.log10(st.scal('w_qm_'))
    for v in V:
        tag = v['tag']; sw = dict(WP.DEF, **v.get('sw', {}))
        wt = weight(v.get('rates', 'ev'), v.get('rates_grid', 'eval'))
        fn = os.path.join(WR.OUT, ('wdv_%s.json' if SEED == 1 else 'wdv_s%d_%%s.json' % SEED) % tag)
        if os.path.exists(fn) and not v.get('force'):
            log('skip %s (done)' % tag); continue
        C0 = time.process_time(); T0 = time.time()
        prov, L = WR.aleph_providers(st, cs)
        log('=== variant %s: %s' % (tag, json.dumps({k: x for k, x in sw.items() if WP.DEF.get(k) != x})))
        btag = WP.build_tag(sw)
        cache = os.path.join(WR.OUT, 'build_s%d_%s_%s.pkl' % (SEED, DOM, btag))
        # WP-PROV2: the cached build holds cover values formed with the stub's letters and the dump's s1, and its tag
        # names neither: a store run, an s1 other than the dump's, or WD_NOCACHE=1 builds afresh and keeps no cache
        nocache = (os.environ.get('WD_NOCACHE') == '1' or bool(os.environ.get('WPPROV_STORE'))
                   or not WR.S1INFO.get('equal_to_dump', True))
        if nocache:
            log('build: fresh, no cache (%s)' % ('store run' if os.environ.get('WPPROV_STORE') else
                'WD_NOCACHE' if os.environ.get('WD_NOCACHE') == '1' else 's1 not the dump\'s'))
            cache = None
        skey = None
        if os.environ.get('WD_STORE_CACHE') == '1' and os.environ.get('WPPROV_STORE'):   # WP-PROV2 item 6
            skey = store_cache_key(btag)
            cache = os.path.join(WR.OUT, 'build_s%d_%s_%s__prov_%s.pkl' % (SEED, DOM, btag, skey['key'][:16]))
            log('build: store-bound cache %s (%s cached), key of %s' % (os.path.basename(cache), 'already' if os.path.exists(cache) else 'not yet',
                json.dumps(skey['of'], sort_keys=True)))
        if os.environ.get('WD_PHASE') == 'build' and skey is None:
            log('REFUSED WD_PHASE=build needs WD_STORE_CACHE=1 and a store run'); sys.exit(3)
        built = cache is None or not os.path.exists(cache)
        E = WP.build(bg, dom, SEED, DOM, MUD, prov, wt, sw, log, cache=cache, st=st)
        cb = time.process_time() - C0
        log('built%s and switched: %d cover cells, cpu %.0fs' % (' (new build %s)' % btag if built else '', len(E.cover), cb))
        bcache = None if skey is None else dict(path=cache, sha256=hashlib.sha256(open(cache, 'rb').read()).hexdigest(),
                                                key=skey['key'], of=skey['of'], built_here=built)
        if os.environ.get('WD_PHASE') == 'build':
            json.dump(dict(tag=tag, build_cache=bcache, cpu_s=cb, wall_s=time.time() - T0, VmHWM_MB=WR.vmhwm_mb()),
                      open(fn.replace('.json', '_build.json'), 'w'), indent=1, default=float)
            log('WD_PHASE=build: %s %s (sha256 %s); stopping before the queries' % ('built and cached' if built else 'already cached',
                cache, bcache['sha256'][:16]))
            continue
        q = WP.query(E, dom, wt, st.mu, sw, log)
        cq = time.process_time() - C0 - cb
        top = q.pop('top_boxes'); topW = q.pop('top_W')
        nres = nodes_W(E, cs, dom, wt, st.mu, log) if v.get('nodes') is True else None    # W-L2: nodes 'after' = after REF only
        pres = point_sup(E, dom, wt, st.mu, top[:8], log) if v.get('points') else None
        cn = time.process_time() - C0 - cb - cq
        refs = []
        for i_, k_ in enumerate(v.get('ref_steps', [])):         # further cover refinement, a query after each step
            c1 = time.process_time()
            E.refine_ent(lambda a_, b_: wt.sup_arr(a_, b_), int(k_), float(sw.get('RTOL', 0.02)), int(sw.get('MAXC', 60000)), log)
            c2 = time.process_time()
            qr = WP.query(E, dom, wt, st.mu, sw, log); tbr = qr.pop('top_boxes'); qr.pop('top_W')
            refs.append(dict(step=i_ + 1, rounds=int(k_), cover=int(len(E.cover)), log10W=qr['log10W'], vs_WPF=qr['log10W'] - WPF_W,
                             levels=[(h_['cells'], math.log10(h_['entry_txtPi1L2'])) for h_ in qr['levels']], at_W=qr.get('at_W'),
                             at_W_box=qr.get('at_W_box'), top_boxes=np.asarray(tbr)[:8].tolist(), cpu_refine_s=c2 - c1, cpu_query_s=time.process_time() - c2,
                             VmHWM_MB=WR.vmhwm_mb()))
            log('REF step %d: cover %d cells, log10W %.6f (WP-F %+.4f); cpu refine %.0fs query %.0fs; at_W %s' % (
                i_ + 1, len(E.cover), qr['log10W'], qr['log10W'] - WPF_W, c2 - c1, time.process_time() - c2, json.dumps(qr.get('at_W'))))
            json.dump(dict(tag=tag, ref=refs), open(fn.replace('.json', '_ref.json'), 'w'), indent=1, default=float)
        if refs and v.get('nodes'):
            nres = nres or {}
            nres['after_ref'] = nodes_W(E, cs, dom, wt, st.mu, log)
        if refs and v.get('points'):
            pres['after_ref'] = point_sup(E, dom, wt, st.mu, np.array(refs[-1]['top_boxes']), log)
        dq = None
        if v.get('deep_sw'):                                     # W-L2: a deeper plain query after the refinement (e.g. QTOL, QMAX)
            c1 = time.process_time()
            qd = WP.query(E, dom, wt, st.mu, dict(E.sw, **v['deep_sw']), log); tbd = qd.pop('top_boxes'); qd.pop('top_W')
            dq = dict(sw=v['deep_sw'], log10W=qd['log10W'], vs_WPF=qd['log10W'] - WPF_W, at_W=qd.get('at_W'), at_W_box=qd.get('at_W_box'),
                      cells=qd['levels'][-1]['cells'], levels=[(h_['cells'], math.log10(h_['entry_txtPi1L2'])) for h_ in qd['levels']],
                      cpu_s=time.process_time() - c1)
            log('deep query %s: log10W %.6f (WP-F %+.4f), %d levels, %d cells, cpu %.0fs; at_W %s' % (json.dumps(v['deep_sw']), qd['log10W'],
                qd['log10W'] - WPF_W, len(qd['levels']), dq['cells'], dq['cpu_s'], json.dumps(qd.get('at_W'))))
            if v.get('points_deep'):                             # R-W-L2: the point floor of this setting at the deep query's own top cells
                dq['points'] = point_sup(E, dom, wt, st.mu, np.asarray(tbd)[:8], log)
        json.dump(dict(tag=tag, query_log10W=q['log10W'], nodes=nres, ref=refs, points=pres, deep=dq,   # W-L2: partial record before the last query
                       cpu_s=time.process_time() - C0, wall_s=time.time() - T0), open(fn.replace('.json', '_part.json'), 'w'), indent=1, default=float)
        fq = None
        if v.get('final_covq'):                                # a last query with the query cells' own order-2 z1u, z2u, r_sharp
            c1 = time.process_time()
            E.sw = dict(E.sw, O2='covq', **v.get('final_sw', {}))     # W-L2: final_sw (e.g. a deeper QTOL/QMAX) for this query only
            qq = WP.query(E, dom, wt, st.mu, E.sw, log); tbq = qq.pop('top_boxes'); qq.pop('top_W')
            fq = dict(log10W=qq['log10W'], vs_WPF=qq['log10W'] - WPF_W, at_W=qq.get('at_W'), cells=qq['levels'][-1]['cells'],
                      levels=[(h_['cells'], math.log10(h_['entry_txtPi1L2'])) for h_ in qq['levels']], cpu_s=time.process_time() - c1)
            log('final covq query: log10W %.6f (WP-F %+.4f), %d cells, cpu %.0fs; at_W %s' % (qq['log10W'], qq['log10W'] - WPF_W,
                fq['cells'], fq['cpu_s'], json.dumps(qq.get('at_W'))))
            if v.get('points_covq'):                             # R-W-L2: the point floor of the covq setting (each point its own O2) at covq's top cells
                fq['points'] = point_sup(E, dom, wt, st.mu, np.asarray(tbq)[:8], log)
        lead = q.get('at_W', {})
        res = dict(tag=tag, switches=sw, rates=v.get('rates', 'ev'), build=btag, new_build=built, cover=int(len(E.cover)), query=q,
                   record_log10W=rec, over_record=q['log10W'] - rec, vs_WPF=q['log10W'] - WPF_W,
                   cpu_build_and_switch_s=cb, cpu_query_s=cq, cpu_s=time.process_time() - C0, wall_s=time.time() - T0,
                   VmHWM_MB=WR.vmhwm_mb(), n_forms0=int(len(np.unique(E.SEL))), n_forms1=int(len(np.unique(E.SEL1))),
                   top_boxes=top[:8].tolist(), top_W=[float(x) for x in topW[:8]], seed=SEED, nodes=nres,
                   cell_part=(q['log10W'] - nres['log10W_nodes']) if nres and 'log10W_nodes' in nres else None, ref=refs, points=pres, deep=dq, final_covq=fq,
                   build_cache=bcache, s1_used=dict(WR.S1INFO), store=os.environ.get('WPPROV_STORE'), store_pure=os.environ.get('WPPROV_PURE', '0') == '1',
                   store_account=(json.loads(json.dumps(dict(served=WR.WPPROV['letters'].served, fell_back=WR.WPPROV['letters'].fell,
                                                             refusals=WR.WPPROV['letters'].refusals), default=str)) if 'letters' in WR.WPPROV else None))
        json.dump(res, open(fn, 'w'), indent=1, default=float)
        log('DONE %s log10W %.6f (record %.6f, %+.4f; WP-F %+.4f) levels %d cpu %.0fs (query %.0fs) wall %.0fs VmHWM %.0f MB; at_W %s' % (
            tag, q['log10W'], rec, q['log10W'] - rec, q['log10W'] - WPF_W, len(q['levels']), res['cpu_s'], cq, res['wall_s'],
            res['VmHWM_MB'], json.dumps(lead)))
        del E


if __name__ == '__main__':
    main()
