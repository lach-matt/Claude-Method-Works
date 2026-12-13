    # ---- end of the verbatim block ----
    return M, dict(ReRs_min=rmin, maxQR=QR, H_balls=nHb, Rmax=Rup, H_rect=[lo_r, hi_r, lo_i, hi_i], nH=nH,
                   nbox=nbox, t_cover=len(Tb), s_cover=len(cert.filled_boxes(rho[1], nbox)))


# ----------------------------------------------------------------------------------------------- N from the tail
def tails(M, rho, N, K, th, sh):
    """E_alpha/(t_h^a1 sigma_h^a2) for |alpha| <= K (eq:appc-ealpha, cert3's formula)"""
    S_all = [[cert.Ssum(rho[d], l, 0) for l in range(K + 1)] for d in range(3)]
    S_gt = [[cert.Ssum(rho[d], l, N[d] + 1) for l in range(K + 1)] for d in range(3)]
    out = {}
    for al in [(a1, a2, a3) for a1 in range(K + 1) for a2 in range(K + 1) for a3 in range(K + 1) if a1 + a2 + a3 <= K]:
        Ea = 16 * M * sum(S_gt[d][al[d]] * np.prod([S_all[e][al[e]] for e in range(3) if e != d]) for d in range(3))
        out[al] = Ea / (th ** al[0] * sh ** al[1]) * (1 + 1e-12)
    return out


def choose_N(M, rho, tol3, th, sh, K=3, nmax=1600):
    """B-SOLV's nchoose2: the least N_d per direction with the other two at 2000 such that every tail of order <= K is
    below tol/3, then checked jointly (and raised by 2 in the worst direction until it holds)"""
    def worst(N):
        return max(tails(M, rho, N, K, th, sh).values())
    def mind(d):
        for n in range(10, nmax, 2):
            NN = [2000, 2000, 2000]; NN[d] = n
            if worst(NN) < tol3 / 3:
                return n
        raise RuntimeError('no N below %d in direction %d' % (nmax, d))
    N = [mind(d) for d in range(3)]
    while worst(N) > tol3:
        d = max(range(3), key=lambda d: worst([N[e] + (2 if e == d else 0) for e in range(3)]) * -1)
        N[d] += 2
    return N, worst(N)


# ----------------------------------------------------------------------------------------------- the node pass
CHUNK_GLOB = 'c_[0-9][0-9][0-9][0-9]_[0-9][0-9][0-9][0-9].npz'   # a finished chunk; a job killed mid-write leaves part_*.npz


def node_pass(bl, L, i, j, box, N, prec, odir, chunk=2, lmax=None, verbose=True):
    """values of g_ab at the Lobatto nodes of 𝔅, transformed in (sigma, x) per t-node, stored in chunk files"""
    flint.ctx.prec = prec
    t0 = time.time()
    mx, hx = L['xi'][i]; mv, hv = L['v'][j]
    tc, th, sc, sh = box
    mx_a, hx_a, mv_a, hv_a = (qa(q) for q in (mx, hx, mv, hv))
    tc_a, th_a, sc_a, sh_a = (qa(q) for q in box)
    a_ch = arb(fmpq(1, 500)); one = arb(1)
    n1, n2, n3 = bl['R']['shape']; p = bl['R']['p']
    N1, N2, N3 = N[0] + 1, N[1] + 1, N[2] + 1
    P1, P2, P3 = cert.lobatto(N[0]), cert.lobatto(N[1]), cert.lobatto(N[2])
    tn = [tc_a + th_a * q for q in P1]; sn = [sc_a + sh_a * q for q in P2]
    Ct = cheb_rows(tn, n1); Cs = cheb_rows(sn, n2); Cx = cheb_rows(P3, n3)
    B2 = [arb_mat(Cs[d]) for d in range(3)]                                  # N2 x n2
    sc10 = arb(10) ** (-p)
    B3t = [arb_mat(Cx[d]).transpose() * sc10 for d in range(3)]              # n3 x N3, with the quantum
    del Cs, Cx
    D2, D3t = dct_mat(N[1]), dct_mat(N[2]).transpose()
    os.makedirs(odir, exist_ok=True)
    for f in glob.glob(os.path.join(odir, 'part_*.npz')):                    # left by a job killed mid-write
        os.remove(f)
    done = 0
    for l1a in range(0, N1, chunk):
        l1b = min(N1, l1a + chunk)
        fn = os.path.join(odir, 'c_%04d_%04d.npz' % (l1a, l1b))
        if os.path.exists(fn):
            continue
        if lmax is not None and done >= lmax:
            break
        tq = time.time()
        Vt = arb_mat([Ct[d][l] for l in range(l1a, l1b) for d in range(3)])  # (3c) x n1: T_a, T_a', T_a'' at t_l
        T1 = {F: (Vt * bl[F]['Z']).entries() for F in FN}
        mids = np.empty((len(COMPS), l1b - l1a, N2 * N3)); rads = np.zeros((len(COMPS), l1b - l1a))
        for q, l1 in enumerate(range(l1a, l1b)):
            vals = {}
            for F in FN:
                Sd = [arb_mat(n2, n3, T1[F][(3 * q + d) * n2 * n3:(3 * q + d + 1) * n2 * n3]) for d in range(3)]
                SS = {pr: B2[pr[1]] * Sd[pr[0]] for pr in PAIRS}
                vals[F] = {nm: (SS[(a[0], a[1])] * B3t[a[2]]).entries() for nm, a in DER.items()}
                del Sd, SS
            xi = mx_a + hx_a * tn[l1]; u = -1 + a_ch * xi.sinh(); ch = xi.cosh()
            p1 = 1 / (ch * hx_a * a_ch); p2 = -(p1 * p1) * (xi.sinh() / ch) * hx_a
            g = {ab: [None] * (N2 * N3) for ab in COMPS}
            for l2 in range(N2):
                v = mv_a + hv_a * sn[l2]
                seedJ = cert.seed_jets(u, v)
                vq = v - one / 2
                for l3 in range(N3):
                    idx = l2 * N3 + l3
                    Gd = {F: {nm: vals[F][nm][idx] for nm in DER} for F in FN}
                    J = cert.node_jets(Gd, (p1, p2, 1 / hv_a), seedJ, vq, P3[l3], 1)
                    f = cert.residual_at(J, P3[l3], one)
                    for ab in COMPS:
                        g[ab][idx] = f[ab]
            del vals
            for k, ab in enumerate(COMPS):
                e = (D2 * arb_mat(N2, N3, g[ab]) * D3t).entries()
                m = np.array([float(x.mid()) for x in e])
                r = max(float(x.rad()) for x in e)
                mids[k, q] = m; rads[k, q] = math.nextafter(r, math.inf)
            del g
        del T1
        tmp = os.path.join(odir, 'part_%04d_%04d.npz' % (l1a, l1b))     # not matched by CHUNK_GLOB
        np.savez(tmp, mid=mids, rad=rads, l1=np.array([l1a, l1b]))
        os.replace(tmp, fn)
        done += l1b - l1a
        if verbose:
            print('  t-nodes %d..%d of %d: %.0f s (%s)' % (l1a, l1b - 1, N1, time.time() - tq, s5guard.usage()), flush=True)
    present = sorted(glob.glob(os.path.join(odir, CHUNK_GLOB)))
    covered = sum(int(os.path.basename(f)[7:11]) - int(os.path.basename(f)[2:6]) for f in present)
    return covered == N1, time.time() - t0


# ----------------------------------------------------------------------------------------------- the transform in t
def reduce_own(N, odir, K=4):
    """|c^(ab)| upper bounds and sum |c^(ab, alpha)| <= sum |c| T^(a1)(1) T^(a2)(1) T^(a3)(1) (lem:tl5-rounding)"""
    N1, N2, N3 = N[0] + 1, N[1] + 1, N[2] + 1
    files = sorted(glob.glob(os.path.join(odir, CHUNK_GLOB)))
    spans = []
    for f in files:
        b = os.path.basename(f); spans.append((int(b[2:6]), int(b[7:11]), f))
    cover = np.zeros(N1, dtype=int)
    for a, b, _ in spans:
        cover[a:b] += 1
    if not (cover == 1).all():
        raise s5case.Refused('t-nodes not covered exactly once: missing %s, repeated %s' % (
            list(np.where(cover == 0)[0][:10]), list(np.where(cover > 1)[0][:10])))
    flint.ctx.prec = 192
    D1a = dct_mat(N[0])
    D1 = np.array([[float(D1a[k, l].mid()) for l in range(N1)] for k in range(N1)])
    D1abs = np.abs(D1) * (1 + 2.0 ** -50)
    gam = 2 * (N1 + 4) * 2.0 ** -52
    W = [[np.array([float(cert.Tl1(n, l)) for n in range(N[d] + 1)]) for l in range(K + 1)] for d in range(3)]
    Wm = [np.array(W[d]) for d in range(3)]                                   # (K+1) x N_d
    main = {}; radp = {}
    for k, ab in enumerate(COMPS):
        MID = np.empty((N1, N2 * N3)); R = np.empty(N1)
        for a, b, f in spans:
            z = np.load(f)
            MID[a:b] = z['mid'][k]; R[a:b] = z['rad'][k]
        C = D1 @ MID
        E = gam * (D1abs @ np.abs(MID)) + (D1abs @ R)[:, None]
        del MID
        Cup = ((np.abs(C) + E) * (1 + 2.0 ** -50)).reshape(N1, N2, N3)
        E = E.reshape(N1, N2, N3)
        del C
        out = []
        for X in (Cup, E):
            X3 = np.tensordot(X, Wm[2], axes=([2], [1]))                  # N1 x N2 x (K+1)   [k1, k2, a3]
            X2 = np.tensordot(X3, Wm[1], axes=([1], [1]))                 # N1 x (K+1) x (K+1) [k1, a3, a2]
            X1 = np.tensordot(X2, Wm[0], axes=([0], [1]))                 # (K+1)^3            [a3, a2, a1]
            out.append(X1 * (1 + 1e-12))
        main[ab] = out[0]; radp[ab] = out[1]
        del Cup, E
    return main, radp


# ----------------------------------------------------------------------------------------------- jobs
def element_setup(rundir, i, j):
    cfg, case = open_run(rundir)
    L = s5layout.layout(); s5layout.check_against_bsolv()
    if (i, j) not in s5layout.elements():
        raise s5case.Refused('element (%d,%d) is not an element of the layout of row %s' % (i + 1, j + 1, s5layout.ROW))
    box = s5layout.box_B(i, j)
    return cfg, case, L, box


def cmd_scan(rundir, i, j, rhos, tol3, prec=192):
    s5guard.start()
    cfg, case, L, box = element_setup(rundir, i, j)
    bl = load_element(case, i, j)
    t0 = time.time()
    cache = os.path.join(rundir, 'scan_%d%d.partial.json' % (i + 1, j + 1))
    BQ, RQ = majorant_sums(bl, L, i, j, box, rhos, prec=prec, cache=cache)
    t1 = time.time()
    th, sh = fdown(box[1]), fdown(box[3])
    res = []
    for r in rhos:
        try:
            M, info = majorant_from_BQ(BQ[r], L, i, j, box, r)
            N, w = choose_N(M, r, tol3, th, sh)
            nodes = (N[0] + 1) * (N[1] + 1) * (N[2] + 1)
            res.append(dict(rho=list(r), M=M, info=info, N=N, worst_tail3=w, nodes=nodes,
                            BQ=BQ[r], radius_share={F: max(RQ[r][F][nm] / max(BQ[r][F][nm], 1e-300) for nm in DER) for F in FN}))
            print('rho %s: M = %.3e, r_s = %.3f, q_R = %.3e; N = %s (%.2fM nodes), worst tail_3 %.2e' % (
                r, M, info['ReRs_min'], info['maxQR'], N, nodes / 1e6, w), flush=True)
        except Exception as ex:
            res.append(dict(rho=list(r), failed='%s: %s' % (type(ex).__name__, ex), BQ=BQ[r],
                            radius_share={F: max(RQ[r][F][nm] / max(BQ[r][F][nm], 1e-300) for nm in DER) for F in FN}))
            print('rho %s failed: %s (q_R %.3e, s_S %.3e, q_W %.3e)' % (r, res[-1]['failed'], BQ[r]['R'][''], BQ[r]['s'][''],
                                                                     BQ[r]['W']['']), flush=True)
    keys = [(i + 1, j + 1, F) for F in FN]
    out = dict(kind='scan', element=[i + 1, j + 1], binding=case.binding(keys), box=[str(q) for q in box], tol3=tol3,
               prec=prec, results=res, secs=dict(sums=t1 - t0, total=time.time() - t0), resources=s5guard.usage(),
               code=code_md5s())
    fn = os.path.join(rundir, 'scan_%d%d.json' % (i + 1, j + 1))
    json.dump(out, open(fn + '.tmp', 'w'), indent=1); os.replace(fn + '.tmp', fn)
    if os.path.exists(cache):
        os.remove(cache)
    return out


def from_scan(rundir, case, i, j, box, rho, prec, tol3):
    """the majorant sums of this element's scan (s5own.py scan) when RUNDIR holds one bound to this case: rho 'best' is
    the scanned rho with the fewest nodes at this tol3; the sums are reused and M is recomputed from them"""
    sfile = os.path.join(rundir, 'scan_%d%d.json' % (i + 1, j + 1))
    if not os.path.exists(sfile):
        if rho == 'best':
            raise s5case.Refused('rho "best" needs scan_%d%d.json (s5own.py scan) in the run directory' % (i + 1, j + 1))
        return tuple(rho), None, None
    sc = json.load(open(sfile))
    s5case.check_binding(sc, case)
    if sc.get('kind') != 'scan' or sc['element'] != [i + 1, j + 1] or sc['box'] != [str(q) for q in box] or sc['prec'] != prec:
        raise s5case.Refused('scan_%d%d.json was formed for another element, box or precision' % (i + 1, j + 1))
    good = [r for r in sc['results'] if 'failed' not in r]
    if rho == 'best':
        if sc['tol3'] != tol3 or not good:
            raise s5case.Refused('rho "best": the scan was at tol3 %g (not %g) or found no rho' % (sc['tol3'], tol3))
        r = min(good, key=lambda r: r['nodes'])
        return tuple(r['rho']), r, md5(sfile)
    for r in good:
        if tuple(r['rho']) == tuple(rho):
            return tuple(rho), r, md5(sfile)
    return tuple(rho), None, None


def cmd_run(rundir, i, j, rho, N=None, tol3=1e-28, prec=192, K=4, chunk=2, lmax=None):
    s5guard.start()
    tstart = time.time()
    cfg, case, L, box = element_setup(rundir, i, j)
    keys = [(i + 1, j + 1, F) for F in FN]
    edir = os.path.join(rundir, 'own_%d%d' % (i + 1, j + 1))
    os.makedirs(edir, exist_ok=True)
    rho, sr, smd5 = from_scan(rundir, case, i, j, box, rho, prec, tol3)
    bl = load_element(case, i, j)
    th, sh = fdown(box[1]), fdown(box[3])
    mfile = os.path.join(edir, 'majorant.json')
    if os.path.exists(mfile):
        mj = json.load(open(mfile))
        s5case.check_binding(mj, case)
        if mj['rho'] != list(rho) or mj['box'] != [str(q) for q in box]:
            raise s5case.Refused('majorant.json was formed for another rho or box; remove it to recompute')
        M, minfo = mj['M'], mj['info']
    elif sr is not None:
        tq = time.time()
        M, minfo = majorant_from_BQ(sr['BQ'], L, i, j, box, tuple(rho))
        if abs(M / sr['M'] - 1) > 1e-12:
            raise s5case.Refused('the scan\'s M (%.6e) is not reproduced from its sums (%.6e)' % (sr['M'], M))
        mj = dict(binding=case.binding(keys), rho=list(rho), box=[str(q) for q in box], M=M, info=minfo,
                  BQ=sr['BQ'], radius_share=sr['radius_share'], from_scan=smd5, secs=time.time() - tq)
        json.dump(mj, open(mfile + '.tmp', 'w'), indent=1); os.replace(mfile + '.tmp', mfile)
    else:
        tq = time.time()
        cache = os.path.join(edir, 'majorant.partial.json')
        BQ, RQ = majorant_sums(bl, L, i, j, box, [tuple(rho)], prec=prec, cache=cache)
        M, minfo = majorant_from_BQ(BQ[tuple(rho)], L, i, j, box, tuple(rho))
        mj = dict(binding=case.binding(keys), rho=list(rho), box=[str(q) for q in box], M=M, info=minfo,
                  BQ=BQ[tuple(rho)], RQ=RQ[tuple(rho)], secs=time.time() - tq)
        json.dump(mj, open(mfile + '.tmp', 'w'), indent=1); os.replace(mfile + '.tmp', mfile)
        os.remove(cache)
    print('element (%d,%d): M = %.3e at rho = %s (r_s = %.3f, q_R = %.3e)' % (i + 1, j + 1, M, rho, minfo['ReRs_min'], minfo['maxQR']), flush=True)
    if N is None:
        N, w = choose_N(M, tuple(rho), tol3, th, sh)
    N = list(N)
    conf = dict(binding=case.binding(keys), element=[i + 1, j + 1], box=[str(q) for q in box], rho=list(rho), N=N,
                prec=prec, K=K, chunk=chunk, M=M, tol3=tol3)
    cfile = os.path.join(edir, 'config.json')
    if os.path.exists(cfile):
        old = json.load(open(cfile))
        for kk in ('binding', 'element', 'box', 'rho', 'N', 'prec', 'chunk'):
            if old[kk] != conf[kk]:
                raise s5case.Refused('resume refused: %s differs from the interrupted run (%s vs %s)' % (kk, old[kk], conf[kk]))
    else:
        json.dump(conf, open(cfile, 'w'), indent=1)
    complete, secs = node_pass(bl, L, i, j, box, N, prec, os.path.join(edir, 'chunks'), chunk=chunk, lmax=lmax)
    del bl
    if not complete:
        print('element (%d,%d): stopped with t-nodes still to do (resume with the same command)' % (i + 1, j + 1), flush=True)
        return None
    return finish(rundir, i, j, case=case, tstart=tstart)


def finish(rundir, i, j, case=None, tstart=None):
    if case is None:
        cfg, case = open_run(rundir)
    edir = os.path.join(rundir, 'own_%d%d' % (i + 1, j + 1))
    conf = json.load(open(os.path.join(edir, 'config.json')))
    mj = json.load(open(os.path.join(edir, 'majorant.json')))
    s5case.check_binding(conf, case); s5case.check_binding(mj, case)
    N, rho, K, M = conf['N'], tuple(conf['rho']), conf['K'], conf['M']
    box = tuple(Fr(q) for q in conf['box'])
    if box != s5layout.box_B(i, j) or conf['element'] != [i + 1, j + 1]:
        raise s5case.Refused('config of element (%d,%d) names another element or box' % (i + 1, j + 1))
    t0 = time.time()
    main, radp = reduce_own(N, os.path.join(edir, 'chunks'), K)
    th, sh = fdown(box[1]), fdown(box[3])
    tl = tails(M, rho, N, K, th, sh)
    bounds = {}
    for ab in COMPS:
        bounds[ab] = {}
        for al, tv in tl.items():
            s = (th ** al[0] * sh ** al[1])
            bounds[ab][''.join(map(str, al))] = dict(main=float(main[ab][al[2], al[1], al[0]]) / s * (1 + 1e-12), tail=tv,
                                                    radius_part=float(radp[ab][al[2], al[1], al[0]]) / s * (1 + 1e-12))
    by_order = {}
    for k in range(K + 1):
        by_order[k] = dict(bound=max(v['main'] + v['tail'] for ab in COMPS for kk, v in bounds[ab].items() if sum(map(int, kk)) == k),
                           main=max(v['main'] for ab in COMPS for kk, v in bounds[ab].items() if sum(map(int, kk)) == k),
                           tail=max(v['tail'] for ab in COMPS for kk, v in bounds[ab].items() if sum(map(int, kk)) == k),
                           radius_part=max(v['radius_part'] for ab in COMPS for kk, v in bounds[ab].items() if sum(map(int, kk)) == k))
    L = s5layout.layout()
    out = dict(kind='own', element=[i + 1, j + 1], binding=conf['binding'],
               box=dict(tc=str(box[0]), th=str(box[1]), sc=str(box[2]), sh=str(box[3]),
                        t=[str(box[0] - box[1]), str(box[0] + box[1])], sigma=[str(box[2] - box[3]), str(box[2] + box[3])]),
               element_box=dict(xi=[str(L['xi'][i][0] - L['xi'][i][1]), str(L['xi'][i][0] + L['xi'][i][1])],
                                v=[str(L['v'][j][0] - L['v'][j][1]), str(L['v'][j][0] + L['v'][j][1])]),
               rho=list(rho), N=N, nodes=(N[0] + 1) * (N[1] + 1) * (N[2] + 1), prec=conf['prec'], K=K, M=M,
               analytic=dict(r_s=mj['info']['ReRs_min'], q_R=mj['info']['maxQR'], H_rect=mj['info']['H_rect'],
                             H_balls=mj['info']['H_balls'], nH=mj['info']['nH'], nbox=mj['info']['nbox'],
                             t_cover=mj['info']['t_cover'], s_cover=mj['info']['s_cover'], Rmax=mj['info']['Rmax']),
               bounds=bounds, by_order=by_order, reduce_secs=time.time() - t0,
               total_secs=(time.time() - tstart) if tstart else None, resources=s5guard.usage(), code=code_md5s())
    fn = os.path.join(rundir, 'own_%d%d.json' % (i + 1, j + 1))
    json.dump(out, open(fn + '.tmp', 'w'), indent=1); os.replace(fn + '.tmp', fn)
    for k in range(K + 1):
        b = by_order[k]
        print('  |alpha| = %d: own bound %.3e (interpolant %.3e, tail %.3e, radius share %.1e)' % (k, b['bound'], b['main'], b['tail'], b['radius_part']), flush=True)
    return out


def parse_rho(s):
    return tuple(float(q) for q in s.split(','))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['scan', 'run', 'reduce'])
    ap.add_argument('rundir'); ap.add_argument('i', type=int); ap.add_argument('j', type=int)
    ap.add_argument('rhos', nargs='*')
    ap.add_argument('--rho'); ap.add_argument('--N'); ap.add_argument('--tol3', type=float, default=1e-28)
    ap.add_argument('--prec', type=int, default=192); ap.add_argument('--K', type=int, default=4)
    ap.add_argument('--chunk', type=int, default=2); ap.add_argument('--lmax', type=int)
    a = ap.parse_args()
    i, j = a.i - 1, a.j - 1
    try:
        if a.cmd == 'scan':
            cmd_scan(a.rundir, i, j, [parse_rho(r) for r in a.rhos], a.tol3, a.prec)
        elif a.cmd == 'run':
            cmd_run(a.rundir, i, j, 'best' if a.rho == 'best' else parse_rho(a.rho), N=[int(q) for q in a.N.split(',')] if a.N else None, tol3=a.tol3,
                    prec=a.prec, K=a.K, chunk=a.chunk, lmax=a.lmax)
        else:
            finish(a.rundir, i, j)
    except s5case.Refused as ex:
        print('REFUSED:', ex, flush=True)
        sys.exit(2)
