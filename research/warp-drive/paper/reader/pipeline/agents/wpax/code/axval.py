"""WP-AX validation: Route A's enclosures on chosen cells against the independent float at points inside them.
  enc SEED KIND CELLS.json OUT.json   the input enclosures on the cells (KIND cpl: cpl.cell_quantities from mods/cpl, the
                                      long run's cplmod tree; KIND cpf: cpfp.cell_F from mods/cpf), TMK, provisional ĝ
  pts SEED CELLS.json ENC_CPL ENC_CPF OUT.jsonl [NGRID] [NPTS]
                                      axmod.outputs on the enclosures -> the cell's upper ends; axfloat (FLOAT) at the cell's
                                      centre and up to four corners 2^-16 inside (NPTS), each true value against them
CELLS.json: [{"tag": ..., "box": [[t0, t1], [s0, s1], [x0, x1]], optional "points": [[t, s, x], ...]}, ...]
(a point shared by several cells is computed once)"""
import sys, os, json, time, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); X = os.path.dirname(HERE)


def enc(seed, kind, cells, out):
    d = os.path.join(X, 'mods', kind)
    sys.path.insert(0, d)
    os.environ.setdefault('WPCPF_MEMCAP_MB', '2400')
    if kind == 'cpl':
        import cpl
    else:
        import memguard, cpfp
    import tmk as TK, cells as CL
    TK.set_order(3)
    bg = CL.Background(seed)
    C = json.load(open(cells))
    bx = np.array([c['box'] for c in C], float)
    c0 = time.process_time()
    if kind == 'cpl':
        r = cpl.cell_quantities(bg, bx, ['%dA' % seed], N=4, mmax=2, want=('M',), batch=4)
        keep = {k: v for k, v in r.items() if k.split('_')[0] in ('M', 'H') and k.count('_') == 1}
    else:
        r = cpfp.cell_F(bg, bx, mmax=2, batch=4, want_FD=True)
        keep = {k: v for k, v in r.items() if k.startswith('FD_')}
        for m in range(3):
            keep['FY_%d' % m] = r['F_%d_0' % m]
    json.dump(dict(cpu=time.process_time() - c0, n=len(bx), vals={k: np.asarray(v, float).tolist() for k, v in keep.items()},
                   vmhwm_kB=int([l for l in open('/proc/self/status') if l.startswith('VmHWM')][0].split()[1])), open(out, 'w'))


CACHE = {}


def pts(seed, cells, ecpl, ecpf, out, ngrid=16, npts=5):
    sys.path.insert(0, HERE)
    import axmod as AXM, axfloat as AF
    C = json.load(open(cells)); P = json.load(open(ecpl))['vals']; F = json.load(open(ecpf))['vals']
    done = set()
    if os.path.exists(out):   # resume after a timeout: rows already written are kept, their points not recomputed
        for l in open(out):
            try:
                r0 = json.loads(l)
            except ValueError:
                continue
            done.add((r0['tag'], r0['corner']))
    for i, c in enumerate(C):
        M = [np.array([P['M_%d' % m][i]]) for m in range(3)]; H = [np.array([P['H_%d' % m][i]]) for m in range(3)]
        FD = [np.array([F['FD_%d' % m][i]]) for m in range(3)]; FY = [np.array([F['FY_%d' % m][i]]) for m in range(3)]
        U = {k: float(v[0]) for k, v in AXM.outputs(M, H, FD, FY).items()}
        b = np.array(c['box'], float)
        cen = b.mean(1); h = (b[:, 1] - b[:, 0]) / 2
        e = 2.0 ** -16
        sg = [(0, 0, 0), (1, 1, 1), (-1, -1, 1), (1, -1, -1), (-1, 1, -1)]
        plist = [tuple(float(v) for v in p) for p in c['points']] if 'points' in c else \
            [tuple(float(cen[a] + s[a] * (h[a] - e)) for a in range(3)) for s in sg[:npts]]
        for q, p in enumerate(plist):
            if not all(b[a, 0] <= p[a] <= b[a, 1] for a in range(3)):
                raise SystemExit('axval: point %s outside the cell %s' % (p, c['tag']))
            if (c['tag'], q) in done:
                continue
            c0 = time.process_time()
            if p not in CACHE:
                CACHE[p] = AF.point_ax(seed, p, 2, ngrid)
            r = CACHE[p]
            T = {}
            for m in range(3):
                for k in ('Mp', 'Hp', 'Fp'):
                    T['%s_%d' % (k, m)] = r['sup'][m][k]['sup']
            T['Maleph'] = r['sup'][0]['Maleph']['sup']
            for k, v in r['A_sup'].items():
                if k[0] != '0':
                    T['A_%s_%s' % (k[0], k[1])] = v
            # the inputs too (family norms, phase invariant): the enclosure's own containment
            for m in range(3):
                T['M_%d' % m] = r['family'][m]['M']; T['H_%d' % m] = r['family'][m]['H']
                T['FD_%d' % m] = r['family'][m]['FD']; T['FY_%d' % m] = r['family'][m]['FY']
            UI = dict(U)
            for m in range(3):
                UI['M_%d' % m] = P['M_%d' % m][i]; UI['H_%d' % m] = P['H_%d' % m][i]
                UI['FD_%d' % m] = F['FD_%d' % m][i]; UI['FY_%d' % m] = F['FY_%d' % m][i]
            ratio = {k: (UI[k] / T[k] if T[k] > 0 else (math.inf if UI[k] > 0 else 1.0)) for k in T if k in UI}
            row = dict(tag=c['tag'], box=c['box'], point=list(p), corner=q, upper=UI, true=T, ratio=ratio,
                       contained=all(UI[k] >= T[k] for k in ratio), worst=min(ratio.values()), cpu=time.process_time() - c0,
                       routeA_point=r['routeA'], A_phase0=r['A_phase0'])
            open(out, 'a').write(json.dumps(row, default=float) + '\n')
            print(c['tag'], q, 'contained' if row['contained'] else 'NOT CONTAINED', 'worst %.6f' % row['worst'], 'cpu %.1f' % row['cpu'], flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'enc':
        enc(int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5])
    else:
        pts(int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6], int(sys.argv[7]) if len(sys.argv) > 7 else 16,
            int(sys.argv[8]) if len(sys.argv) > 8 else 5)
