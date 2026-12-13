"""R-WP-AX: containment at points, from enclosures computed here (frozen p1A copies of cplmod's cpl.py and cpfmod's cpfp.py,
provisional background, mmax 2) through axmod.outputs (frozen axmod 995444fe), against axfloat (FLOAT) at points.
usage: myval.py enc SEED CELLS.json OUT.json        (enclosures only; CELLS: [{"tag", "box"}])
       myval.py pts SEED CELLS.json ENC.json OUT.jsonl NGRID TAGS   (TAGS: comma list; points: centre, and corner (+,+,+) 2^-16 inside)"""
import sys, os, json, time
import numpy as np
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
R = S + '/rwpax'


def enc(seed, cells, out):
    C = json.load(open(cells)); bx = np.array([c['box'] for c in C], float)
    os.environ.setdefault('WPCPF_MEMCAP_MB', '2400')
    res = {}
    for kind, d in (('cpl', R + '/cplmod_p1A/code'), ('cpf', R + '/cpfmod_p1A/code')):
        sys.path.insert(0, d); sys.path.insert(0, d + '/eng'); sys.path.insert(0, d + '/g0')
        for mname in list(sys.modules):
            if mname in ('cpl', 'cpfp', 'cpf', 'tmk', 'cells', 'ball', 'bjet', 'cells3', 'che', 'letters', 'memguard', 'tm', 'k3b'):
                del sys.modules[mname]
        import tmk as TK, cells as CL
        TK.set_order(3); bg = CL.Background(seed)
        c0 = time.process_time()
        if kind == 'cpl':
            import cpl
            r = cpl.cell_quantities(bg, bx, ['%dA' % seed], N=4, mmax=2, want=('M',), batch=4)
            for m in range(3):
                res['M_%d' % m] = np.asarray(r['M_%d' % m], float).tolist(); res['H_%d' % m] = np.asarray(r['H_%d' % m], float).tolist()
        else:
            import memguard, cpfp
            r = cpfp.cell_F(bg, bx, mmax=2, batch=4, want_FD=True)
            for m in range(3):
                res['FD_%d' % m] = np.asarray(r['FD_%d' % m], float).tolist(); res['FY_%d' % m] = np.asarray(r['F_%d_0' % m], float).tolist()
        res['cpu_' + kind] = time.process_time() - c0
        sys.path.pop(0); sys.path.pop(0); sys.path.pop(0)
    res['tags'] = [c['tag'] for c in C]
    json.dump(res, open(out, 'w'))
    print('enc', len(C), 'cells', 'cpl %.1f cpf %.1f CPU-s' % (res['cpu_cpl'], res['cpu_cpf']))


def pts(seed, cells, encf, out, ngrid, tags):
    sys.path.insert(0, R + '/code')
    import axmod as AXM, axfloat as AF
    C = json.load(open(cells)); E = json.load(open(encf))
    for i, c in enumerate(C):
        if c['tag'] not in tags:
            continue
        M = [np.array([E['M_%d' % m][i]]) for m in range(3)]; H = [np.array([E['H_%d' % m][i]]) for m in range(3)]
        FD = [np.array([E['FD_%d' % m][i]]) for m in range(3)]; FY = [np.array([E['FY_%d' % m][i]]) for m in range(3)]
        U = {k: float(v[0]) for k, v in AXM.outputs(M, H, FD, FY).items()}
        for m in range(3):
            U['M_%d' % m] = E['M_%d' % m][i]; U['H_%d' % m] = E['H_%d' % m][i]; U['FD_%d' % m] = E['FD_%d' % m][i]; U['FY_%d' % m] = E['FY_%d' % m][i]
        b = np.array(c['box'], float); cen = b.mean(1); h = (b[:, 1] - b[:, 0]) / 2; e = 2.0 ** -16
        for q, p in enumerate([tuple(cen), tuple(cen + (h - e))]):
            c0 = time.process_time()
            r = AF.point_ax(seed, tuple(float(v) for v in p), 2, ngrid)
            T = {'Maleph': r['sup'][0]['Maleph']['sup']}
            for m in range(3):
                for k in ('Mp', 'Hp', 'Fp'):
                    T['%s_%d' % (k, m)] = r['sup'][m][k]['sup']
                T['M_%d' % m] = r['family'][m]['M']; T['H_%d' % m] = r['family'][m]['H']; T['FD_%d' % m] = r['family'][m]['FD']; T['FY_%d' % m] = r['family'][m]['FY']
            for k, v in r['A_sup'].items():
                if k[0] != '0':
                    T['A_%s_%s' % (k[0], k[1])] = v
            ratio = {k: U[k] / T[k] for k in T if k in U and T[k] > 0}
            row = dict(tag=c['tag'], point=list(p), corner=q, upper=U, true=T, ratio=ratio, contained=all(U[k] >= T[k] for k in T if k in U),
                       worst=min(ratio.values()), cpu=time.process_time() - c0)
            open(out, 'a').write(json.dumps(row, default=float) + '\n')
            off = ['A_1_0', 'A_2_0', 'A_2_1', 'A_3_0', 'A_3_1', 'A_3_2']
            print(c['tag'], q, 'contained' if row['contained'] else 'NOT CONTAINED', 'worst %.4f (%s)' % (row['worst'], min(ratio, key=ratio.get)),
                  'off-diag upper/true max %.4g' % max(ratio[k] for k in off), 'Maleph %.4g' % ratio['Maleph'], 'cpu %.1f' % row['cpu'], flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'enc':
        enc(int(sys.argv[2]), sys.argv[3], sys.argv[4])
    else:
        pts(int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5], int(sys.argv[6]), sys.argv[7].split(','))
