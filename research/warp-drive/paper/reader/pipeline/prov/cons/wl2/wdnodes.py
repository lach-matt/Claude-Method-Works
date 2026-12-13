"""W-DEC: PORT-B's proved code (WP-F's EntryAleph over pb/, unaltered) evaluated at EVERY evaluator node provably inside
D^kappa (degenerate chart boxes, as WP-F's node stage), with the pieces and forms each node uses; and PORT-B's integrand
ingredients (wdingr.ingredients) and C_1 face terms at every evaluator node.  The base setting is WP-F's (rule C, Z0 6.7,
y0h 0.01 mu^-2, h 2e-4, face grid 64,32,8, nref 12, rtol 0.02, max_cells 60000, sflat 3e-4); a variant passes
WD_* switches through wdproved.py (whose defaults are the base).

usage: wdnodes.py SEED DOM TAG     writes out/wdnodes_sSEED_DOM_TAG.npz and .json"""
import sys, os, time, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import wpfrun as WR
import wdproved as WP
import cells3 as C3, cs3
import wdingr as GI


def main():
    SEED, DOM, TAG = int(sys.argv[1]), sys.argv[2], sys.argv[3]
    T0 = time.time(); C0 = time.process_time()
    st = WR.NodeStub(WR.dump_paths(SEED, DOM)[0])
    MUD = {(1, 'A'): '1e-05', (2, 'A'): '3e-05', (1, 'S'): '1e-06', (2, 'S'): '3e-06'}[(SEED, DOM)]
    lg = open(os.path.join(WR.OUT, 'wdnodes_s%d_%s_%s.log' % (SEED, DOM, TAG)), 'a')
    def log(s):
        print(s, flush=True); lg.write(s + '\n'); lg.flush()
    os.chdir(WR.PB)
    WR.TK.set_order(3)
    bg = WR.CL.Background(SEED); dom = WR.FC.Domain(DOM)
    cs = WR.ChartStub(st)
    prov, L = WR.aleph_providers(st, cs)
    ro = WR.PH.PLRate(st.sg['g_uu'], st.sg['g_a_o'], -10.0); ri = WR.PH.PLRate(st.sg['g_vv'], st.sg['g_a_i'], 0.5)
    wt = WR.PH.Weight(ro, ri, dom.ustar if DOM == 'A' else -1.1, 3.5)
    if DOM == 'S': wt.us = WR.PH._fr(dom.US_HI)
    sw = WP.switches_from_env()
    log('W-DEC wdnodes (%d, %s) tag %s switches %s' % (SEED, DOM, TAG, json.dumps(sw)))
    E = WP.build(bg, dom, SEED, DOM, MUD, prov, wt, sw, log, cache=os.path.join(WR.OUT, 'build_s%d_%s_base.pkl' % (SEED, DOM)))
    log('built: %d cover cells, %.0fs wall, cpu %.0fs' % (len(E.cover), time.time() - T0, time.process_time() - C0))
    if os.environ.get('WD_QUERY', '1') == '1':
        q = WP.query(E, dom, wt, st.mu, sw, log)
        log('query: log10 W %.6f (text factor) %s; at_W %s' % (q['log10W'], json.dumps(q['log10W_all']), json.dumps(q['at_W'])))
        np.savez_compressed(os.path.join(WR.OUT, 'wdnodes_s%d_%s_%s_query.npz' % (SEED, DOM, TAG)), top_boxes=q['top_boxes'], top_W=q['top_W'])
        q.pop('top_boxes'); q.pop('top_W')
    else:
        q = None
    # ---- the nodes
    NU, NV, NX = cs.nu, cs.nv, cs.nx
    iu, jv, kx = np.indices((NU, NV, NX)).reshape(3, -1)
    ch = cs.ch
    tt = (np.arcsinh((cs.uu[iu] + 1) / ch.a) - ch.xa) / ch.h - 1
    ss = (2 * cs.vv[jv] - (ch.va + ch.vb)) / (ch.vb - ch.va)
    pts = np.stack([np.stack([tt, tt], 1), np.stack([ss, ss], 1), np.stack([cs.xg[kx], cs.xg[kx]], 1)], 1)
    _, sure = dom.flags(pts)
    sel = np.nonzero(sure & (np.abs(ss) <= 1))[0]
    out = dict(sel=sel, sure=sure, pts=pts)
    c0 = time.process_time()
    keys = None; vals = {}
    for b0 in range(0, len(sel), 400):
        o, tr = E.terms2(pts[sel[b0:b0 + 400]])
        if keys is None:
            keys = [k for k in o if np.size(o[k]) == len(o['CSf3'])]
            vals = {k: [] for k in keys}; vals.update(t1hi=[], t2hi=[], t1lo=[], t2lo=[])
        for k in keys: vals[k].append(np.asarray(o[k], float))
        vals['t1lo'].append(tr[0]); vals['t1hi'].append(tr[1]); vals['t2lo'].append(tr[2]); vals['t2hi'].append(tr[3])
    for k, v in vals.items(): out['n_' + k] = np.concatenate(v)
    log('terms2 at %d inside nodes: cpu %.0fs' % (len(sel), time.process_time() - c0))
    out['phi'] = wt.sup_arr(out['n_t1hi'], out['n_t2hi'])
    # pieces used per node (k, j, c), first two
    pk = np.full((len(sel), 2, 3), -1, int)
    for m in range(len(sel)):
        for q, (k, j) in enumerate(E._pieces(out['n_t1lo'][m], out['n_t1hi'][m], out['n_t2lo'][m], out['n_t2hi'][m])[:2]):
            pk[m, q] = (k, j, int(E.SEL[k, j]))
    out['pieces'] = pk
    # ---- PORT-B's zeroth-order ingredients at every node (degenerate boxes; a batch whose enclosure fails goes point by point)
    c0 = time.process_time()
    def ingr(p):
        F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, p, 1)
        T2b = cs3.T2shim.cell_bounds(bg, p, N=1, F=(F, (Ut, Vt, Xt)))
        G = GI.ingredients(F, Xt, Ut, Vt, T2b, E.par)
        Qp = cs3.cell_terms(F, Xt, Ut, Vt, T2b, E.par, E.mu_up, E.y0h * (1 + 2 * WR.UR), E.rule, E.Z0)
        n = len(p)
        for k in ('If', 'Ih', 'If3', 'Ih3'):
            G[k] = WR.PR._bc(Qp[k], n)
        G['u0C'] = WR.PR._bc(Qp['u0c'][0], n); G['u0C_lo'] = WR.PR._bc(Qp['u0c'][1], n)
        return G
    G_all = {}; nfail = 0
    def put(off, G):
        for k, v in G.items():
            v = np.asarray(v, float)
            if k not in G_all:
                G_all[k] = np.full((len(pts),) + v.shape[:-1], np.nan)
            G_all[k][off:off + v.shape[-1]] = np.moveaxis(v, -1, 0) if v.ndim > 1 else v
    for b0 in range(0, len(pts), 256):
        p = pts[b0:b0 + 256]
        try:
            put(b0, ingr(p))
        except AssertionError:
            for i in range(len(p)):
                try:
                    put(b0 + i, ingr(p[i:i + 1]))
                except AssertionError:
                    nfail += 1
    for k, v in G_all.items(): out['g_' + k] = v
    log('ingredients at %d nodes: cpu %.0fs, failed %d' % (len(pts), time.process_time() - c0, nfail))
    # ---- C_1 face terms at the inside nodes (letters through the stub at the node's own values)
    c0 = time.process_time()
    P = pts[sel]
    I = E.face_terms(P)
    e1, e7 = E._ells(I)
    kL = I['kdirL']
    u1, u1i = E._u1(I, kL, E.su2)
    b7 = E._br(I, kL[0], kL, E.su2, e7); b1 = E._br(I, kL[0], kL, E.su2, e1)
    for k in ('K', 'kX', 'dgam', 'dg1', 'Ddg', 'iR3', 'k2j', 'zp', 'rs', 'varpi'):
        out['c_' + k] = np.asarray(I[k], float)
    out['c_kdirL'] = np.asarray(kL[0], float); out['c_kdir'] = np.asarray(I['kdir'][0], float)
    out['c_k2p'] = np.asarray(I['k2p'][0], float); out['c_k2p_lo'] = np.asarray(I['k2p'][1], float)
    for nm, ee in (('e1', e1), ('e7', e7)):
        for i, a in enumerate(('lD', 'lJ', 'lDP', 'lJP')): out['c_%s_%s' % (nm, a)] = np.asarray(ee[i], float)
    out['c_u1'] = u1; out['c_u1inv'] = u1i; out['c_b7L2'] = b7; out['c_b1L2'] = b1
    log('C_1 face terms at %d nodes: cpu %.0fs' % (len(P), time.process_time() - c0))
    # ---- the tables
    used = sorted(int(c) for c in np.unique(E.SEL))
    out['SEL'] = E.SEL; out['cands'] = np.array(E.cands); out['slabs'] = E.slabs; out['bgrid'] = E.bgrid; out['used'] = np.array(used)
    for nm in ('FTf3', 'FTh3', 'FT1L2', 'FT7L2'):
        out['T_' + nm] = np.array([E.T3[nm][c] for c in used])
    out['T_FTf'] = E.FTf[used]; out['T_FTh'] = E.FTh[used]
    sc = dict(CE0f=E.CE0f, CE0h=E.CE0h, g1=E.g1, y0h=E.y0h, mu_up=E.mu_up, su=E.su, su2=E.su2, s1=prov['s1'].up(),
              xpsiq=prov['xpsiq'].up(), cover=len(E.cover), HMAX=st.scal('w_HMAX'), qm_=st.scal('w_qm_'))
    for k, v in sc.items(): out['s_' + k] = np.asarray(v, float)
    fn = os.path.join(WR.OUT, 'wdnodes_s%d_%s_%s.npz' % (SEED, DOM, TAG))
    np.savez_compressed(fn, **out)
    res = dict(tag=TAG, switches=sw, query=q, cover=len(E.cover), nodes_inside=int(len(sel)), wall_s=time.time() - T0,
               cpu_s=time.process_time() - C0, VmHWM_MB=WR.vmhwm_mb(), file=fn)
    json.dump(res, open(fn.replace('.npz', '.json'), 'w'), indent=1, default=float)
    log('DONE %s' % json.dumps(res, default=float))


if __name__ == '__main__':
    main()
