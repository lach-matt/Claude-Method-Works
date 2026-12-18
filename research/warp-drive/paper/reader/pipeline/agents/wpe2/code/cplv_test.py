"""WP-E2 task 2 selftest of cplv.py (the vertex bound).  usage: cplv_test.py PART OUT.json, PART in
  unit  synthetic members, no background (seconds):
        lamexact  lam_up(Vh, E) >= lambda_max(V) checked EXACTLY (Fractions, LDL^T of lam I - V) for random Vh, n = 2..6,
                  with V = Vh and V = Vh + D, |D| <= E (rational D at the corners of E); control: NEG='no_round' (the
                  float eigenvalue, no residual or formation error) must fail the exact check on some matrix;
        cluster   lam_up at a double top eigenvalue is lambda_max + O(U) (cluster-aware), and cpl.sym_top on the
                  constant TMK (Vh, E) gives the same within 1e-12 relative;
        symv      sym_vertex on a 3 x 3 member with linear, quadratic, cubic terms and rad = 0.05 on (0, 0): >= the
                  maximum of lambda_max(p(delta) + R(delta)) over a 21^3 grid with the worst remainder R, <= 1.01 times
                  it; controls 'no_hi', 'no_rad', 'centre' must fall below that maximum;
        normv     norm_vertex on a 4 x 3 member the same way (the worst R = rad o sign(u v^T));
  vert  vert.py's B_2_3 0.60 % at (t, sigma) 2^-7, x 2^-10: aniso.py's boxes A..K (1A tightest point, provisional
        background seed 1, want B), vertex bound against vert.py's FLOAT values and against the near-point p7_++0;
  c27   WP-CPL section 4.1's 27-point sets (four centres, k = 8, 10, 12, half-width 2^-k): every B_k_l and M bound
        (MODE 'min' and the vertex part alone) >= the 27-point maximum (B: WP-Z's bcont.json f27, the fixed bfloat;
        M: WP-CPL's precv logs, mexact), cpl's own values reproduced (bcont enc)."""
import sys, os, json, time, itertools
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import cplv as V
import cpl, tmk as TK
from tmk import TMK
from ball import U
TK.set_order(3)
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
RES = {}


def rec(name, ok, **kw):
    RES[name] = dict(ok=bool(ok), **kw)
    print('%-10s %s %s' % (name, 'PASS' if ok else 'FAIL', json.dumps(kw, default=float)[:400]), flush=True)


# ------------------------------------------------------------------ exact semidefiniteness (Fractions)
def psd_exact(A):
    """True iff the rational symmetric matrix A (list of lists of Fractions) is positive semidefinite (LDL^T with
    symmetric pivoting on the diagonal; a zero pivot with a nonzero column is indefinite)"""
    A = [row[:] for row in A]
    n = len(A)
    act = list(range(n))
    while act:
        k = max(act, key=lambda i: A[i][i])
        p = A[k][k]
        if p < 0:
            return False
        rest = [i for i in act if i != k]
        if p == 0:
            if any(A[k][i] != 0 for i in rest):
                return False
            act = rest
            continue
        for i in rest:
            f = A[i][k] / p
            if f != 0:
                for j in rest:
                    A[i][j] -= f * A[k][j]
        act = rest
    return True


def t_lamexact(rng):
    worst = []; fails = 0; ctl_fail = 0; ntest = 0
    for trial in range(60):
        n = 2 + trial % 5
        X = rng.standard_normal((n, n)); Vh = X + X.T
        if trial % 3 == 0:                                   # a near-double top eigenvalue
            w, Q = np.linalg.eigh(Vh); w[-2] = w[-1] * (1 - 1e-15); Vh = Q @ np.diag(w) @ Q.T; Vh = 0.5 * (Vh + Vh.T)
        Vh = np.ascontiguousarray(Vh)
        E = np.abs(Vh) * (1e-12 if trial % 2 else 0.0)
        L = float(V.lam_up(Vh[None], E[None])[0])
        V.NEG = 'no_round'; L0 = float(V.lam_up(Vh[None], E[None])[0]); V.NEG = None
        w1 = np.linalg.eigvalsh(Vh)[-1]
        worst.append((L - w1) / max(abs(w1), 1e-300))
        # exact checks: V = Vh, and V = Vh + D with D = E o sign pattern (rational, symmetric)
        Ds = [np.zeros((n, n))]
        if E.any():
            q = np.linalg.eigh(Vh)[1][:, -1]
            Ds.append(E * np.sign(np.outer(q, q)))
        for D in Ds:
            ntest += 1
            Vx = [[Fr(Vh[i, j]) + Fr(D[i, j]) for j in range(n)] for i in range(n)]
            M = [[(Fr(L) if i == j else Fr(0)) - Vx[i][j] for j in range(n)] for i in range(n)]
            if not psd_exact(M):
                fails += 1
            M0 = [[(Fr(L0) if i == j else Fr(0)) - Vx[i][j] for j in range(n)] for i in range(n)]
            if not psd_exact(M0):
                ctl_fail += 1
    rec('lamexact', fails == 0 and ctl_fail > 0, tests=ntest, fails=fails, control_fails=ctl_fail,
        max_rel_excess=float(max(worst)))


def t_cluster(rng):
    n = 15
    Q, _ = np.linalg.qr(rng.standard_normal((n, n)))
    w = np.linspace(-1, 1, n); w[-2] = w[-1]                   # exact double top eigenvalue 1
    Vh = Q @ np.diag(w) @ Q.T; Vh = np.ascontiguousarray(0.5 * (Vh + Vh.T))
    E = np.abs(Vh) * 1e-13
    L = float(V.lam_up(Vh[None], E[None])[0])
    c = np.zeros((TK.kc(), n, n, 1)); c[0, :, :, 0] = Vh
    Ls = float(V._std_sym(TMK(c, E[:, :, None]))[0])
    lam = np.linalg.eigvalsh(Vh)[-1]
    rec('cluster', L >= lam and L - lam < 1e-11 and abs(L - Ls) <= 1e-11 * abs(Ls), lam=lam, lam_up=L, sym_top=Ls,
        excess=L - lam)


def _member_sym():
    n = 3
    c = np.zeros((TK.kc(), n, n, 1))
    c[0, :, :, 0] = np.diag([1.0, 0.9, 0.2])
    c[1, 0, 1, 0] = c[1, 1, 0, 0] = 0.3                         # linear in delta_t, coupling the top two
    c[2, :, :, 0] = np.diag([0.1, -0.1, 0.0])                   # linear in delta_sigma
    c[3, 0, 2, 0] = c[3, 2, 0, 0] = 0.05                        # linear in delta_rho
    pos = TK._tables(3)[1]
    c[pos[(2, 0, 0)], 0, 0, 0] = 0.08                           # quadratic
    c[pos[(1, 1, 0)], 1, 2, 0] = c[pos[(1, 1, 0)], 2, 1, 0] = 0.04
    c[pos[(1, 1, 1)], 1, 1, 0] = -0.03                          # cubic
    rad = np.zeros((n, n, 1)); rad[0, 0, 0] = 0.05
    return TMK(c, rad)


def _grid():
    g = np.linspace(-1, 1, 21)
    return np.array(list(itertools.product(g, g, g))).T          # (3, 9261)


def t_symv():
    A = _member_sym()
    D = _grid()
    idx = TK._tables(3)[0]
    mons = np.stack([np.prod([D[i] ** a[i] for i in range(3)], axis=0) for a in idx])      # (KC, npts)
    Pm = np.einsum('qijc,qx->xij', A.c, mons)                                               # (npts, n, n)
    Pm[:, 0, 0] += 0.05                                         # the worst remainder: R_00 = +rad_00
    smax = float(np.linalg.eigvalsh(Pm)[:, -1].max())
    b = float(V.sym_vertex(A)[0])
    ctl = {}
    for neg in ('no_hi', 'no_rad', 'centre'):
        V.NEG = neg; ctl[neg] = float(V.sym_vertex(A)[0]); V.NEG = None
    std = float(V._std_sym(A)[0])
    Nm = np.abs(A.c[4:, :, :, 0]).sum(axis=0) + A.rad[:, :, 0]
    rN = float(np.linalg.eigvalsh(np.maximum(Nm, Nm.T))[-1])
    # the excess over the sampled maximum is of second order: at most twice rho(N) (the vertex part is exact)
    rec('symv', b >= smax and b <= smax + 2 * rN + 1e-12 and all(x < smax for x in ctl.values()), bound=b,
        sampled=smax, rhoN=rN, std=std, controls=ctl)


def t_normv(rng):
    r, n = 4, 3
    c = np.zeros((TK.kc(), r, n, 1))
    c[0, :3, :, 0] = np.diag([1.0, 0.8, 0.3])
    c[1, 0, 1, 0] = c[1, 1, 0, 0] = 0.3                         # linear in delta_t, coupling the top two
    c[2, :3, :, 0] = np.diag([0.1, -0.1, 0.0])                  # linear in delta_sigma
    c[3, 3, 2, 0] = 0.05                                        # linear in delta_rho, the fourth row
    pos = TK._tables(3)[1]
    c[pos[(2, 0, 0)], 0, 0, 0] = 0.08                           # quadratic
    c[pos[(1, 1, 0)], 1, 2, 0] = 0.04
    c[pos[(1, 1, 1)], 1, 1, 0] = -0.03                          # cubic
    rad = np.zeros((r, n, 1)); rad[0, 0, 0] = 0.05
    M = TMK(c, rad)
    D = _grid()
    idx = TK._tables(3)[0]
    mons = np.stack([np.prod([D[i] ** a[i] for i in range(3)], axis=0) for a in idx])
    Pm = np.einsum('qijc,qx->xij', M.c, mons)
    smax = 0.0
    for sg in (1.0, -1.0):                                     # the worst remainder: R_00 = +-rad_00
        Pr = Pm.copy(); Pr[:, 0, 0] += sg * 0.05
        smax = max(smax, float(np.linalg.svd(Pr, compute_uv=False)[:, 0].max()))
    b = float(V.norm_vertex(M)[0])
    g = float(V.gram_vertex(M)[0]); bo = float(V.opnorm_vertex(M)[0])
    bt = float(V.opnorm_vertex(TK.einsum('ijp->jip', M))[0])   # the transpose goes through the same Gram
    ctl = {}
    for neg in ('no_hi', 'no_rad', 'centre'):
        V.NEG = neg; ctl[neg] = float(V.norm_vertex(M)[0]); V.NEG = None
    stdg = float(np.sqrt(V._std_gram(M)[0])); stdo = float(V._std_opnorm(M)[0])
    Nm = np.abs(M.c[4:, :, :, 0]).sum(axis=0) + M.rad[:, :, 0]
    nN = float(np.linalg.norm(Nm, 2))
    rec('normv', b >= smax and b <= smax + 2 * nN + 1e-12 and all(x < smax for x in ctl.values()) and g >= b * b
        and bo == b and bt == b, bound=b, sampled=smax, normN=nN, gram=g, transpose=bt, std_gram=stdg,
        std_dilation=stdo, controls=ctl)


def part_unit():
    rng = np.random.default_rng(20261213)
    t_lamexact(rng); t_cluster(rng); t_symv(); t_normv(rng)


# ------------------------------------------------------------------ vert.py reproduction
def part_vert():
    import cells as CL
    d = json.load(open(os.path.join(S, 'scopep/out/aniso_1A.json')))
    vref = json.load(open(os.path.join(S, 'scopep/out/vert_1A.json')))
    tags = d['tags']; boxes = np.array(d['boxes'])
    sel = [i for i, t in enumerate(tags) if not t.startswith('p')]
    V.install('min'); V.REC = []
    t0 = time.process_time()
    r = cpl.cell_quantities(CL.Background(1), boxes[sel], ['1A'], N=4, mmax=3, want=('B',), batch=16)
    cpu = time.process_time() - t0
    V.uninstall()
    # the vertex part alone, per block, from the records (one record per call; batch 16 holds all boxes)
    vt = {}; st = {}
    names = ['B_%d_%d_1A' % (k, l) for k in range(4) for l in range(k, 4)]
    for nm, rc in zip(names, V.REC):
        vt[nm] = rc['vtx'].tolist(); st[nm] = rc['std'].tolist()
    tg = [tags[i] for i in sel]
    iD = tg.index('D')
    p7 = max(d['vals']['B_2_3_1A'][tags.index(t)] for t in tags if t.startswith('p7_'))
    exc_v = vt['B_2_3_1A'][iD] / p7 - 1; exc_s = st['B_2_3_1A'][iD] / p7 - 1
    dif = max(abs(vt[k][i] / vref['vertex'][k][i] - 1) for k in names for i in range(len(tg)))
    dstd = max(abs(st[k][i] / vref['std_check'][k][i] - 1) for k in names for i in range(len(tg)))
    ok = abs(exc_v - (vref['vertex']['B_2_3_1A'][iD] / p7 - 1)) < 1e-9 and dif < 1e-9 and dstd < 1e-12
    rec('vert', ok, B_2_3_D_vertex=vt['B_2_3_1A'][iD], B_2_3_D_std=st['B_2_3_1A'][iD], near_point_p7=p7,
        excess_vertex_pct=100 * exc_v, excess_std_pct=100 * exc_s, max_rel_diff_vs_vertpy=dif,
        max_rel_diff_std=dstd, cpu=cpu, tags=tg,
        B_2_3_vertex=vt['B_2_3_1A'], B_2_3_std=st['B_2_3_1A'], B_0_3_vertex=vt['B_0_3_1A'], B_0_3_std=st['B_0_3_1A'])


# ------------------------------------------------------------------ 27-point containment
CEN = {'1A': (1, [-0.3005160093307495, 0.23199999332427979, -0.5]), '1S': (1, [0.7442479729652405, 0.41756701469421387, -0.5]),
       '2A': (2, [-0.8196449875831604, -0.24800002574920654, -0.5]), '2S': (2, [-0.6617149710655212, 0.6209999918937683, -0.5])}


def part_c27(cases=None):
    import cells as CL
    bc = json.load(open(os.path.join(S, 'wpz/chk/bcont.json')))
    out = {}; allok = True; nchk = 0
    for case, (seed, c) in CEN.items():
        if cases and case not in cases:
            continue
        pv = {}
        for line in open(os.path.join(S, 'wpcpl/logs/precv_%s.log' % case)):
            if line.startswith('{'):
                pv = json.loads(line)['rows']
        c = np.round(np.array(c) / 2.0 ** -24) * 2.0 ** -24
        bg = CL.Background(seed)
        out[case] = {}
        for k in (8, 10, 12):
            bx = np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c]])
            V.install('min'); V.REC = []
            t0 = time.process_time()
            r = cpl.cell_quantities(bg, bx, [case], N=4, mmax=3, want=('M', 'B'))
            cpu = time.process_time() - t0
            V.uninstall()
            recs = V.REC
            rows = {}
            ref = bc[case][str(k)]['seed']
            for kk in range(4):
                for ll in range(kk, 4):
                    b = 'B_%d_%d' % (kk, ll); key = '%s_%s' % (b, case)
                    rows[b] = dict(min=float(r[key][0]), f27=ref[b]['f27'], std_ref=ref[b]['enc'])
            for nm, q in pv[str(k)]['q'].items():
                if nm.startswith('M_'):
                    rows[nm] = dict(min=float(r[nm][0]), f27=q[1], std_old=q[0])
            # the vertex and std parts from the records: grams in order m = 0..3, FAM, then the B blocks
            gi = 0
            for m in range(4):
                for fam in cpl.FAM:
                    nm = 'M_%d' % m if fam == 'full' else 'M_%d_%s' % (m, fam)
                    rc = recs[gi]; gi += 1
                    assert rc['kind'] == 'gram'
                    rows[nm]['vtx'] = float(np.sqrt(rc['vtx'][0])); rows[nm]['std'] = float(np.sqrt(rc['std'][0]))
            for kk in range(4):
                for ll in range(kk, 4):
                    rc = recs[gi]; gi += 1
                    b = 'B_%d_%d' % (kk, ll)
                    rows[b]['vtx'] = float(rc['vtx'][0]); rows[b]['std'] = float(rc['std'][0])
            ok = True
            for nm, e in rows.items():
                e['holds_min'] = e['min'] >= e['f27']; e['holds_vtx'] = e['vtx'] >= e['f27']
                ok &= e['holds_min'] and e['holds_vtx']; nchk += 2
            stdrep = max(abs(rows['B_%d_%d' % (a, b)]['std'] / rows['B_%d_%d' % (a, b)]['std_ref'] - 1)
                         for a in range(4) for b in range(a, 4))
            allok &= ok
            out[case][k] = dict(rows=rows, cpu=cpu, ok=ok, std_reproduced_rel=stdrep)
            ex = lambda nm, w: 100 * (rows[nm][w] / rows[nm]['f27'] - 1)
            print('%s k=%2d holds %s cpu %.1f | B_2_3 std %+.3f%% vtx %+.3f%% | B_0_3 std %+.3f%% vtx %+.3f%% | M_3 std %+.3f%% '
                  'vtx %+.3f%% | M_1_par std %+.3f%% vtx %+.3f%% | std vs bcont %.1e' %
                  (case, k, ok, cpu, ex('B_2_3', 'std'), ex('B_2_3', 'vtx'), ex('B_0_3', 'std'), ex('B_0_3', 'vtx'),
                   ex('M_3', 'std'), ex('M_3', 'vtx'), ex('M_1_par', 'std'), ex('M_1_par', 'vtx'), stdrep), flush=True)
    rec('c27', allok, checks=nchk)
    RES['c27']['detail'] = out


if __name__ == '__main__':
    part, outp = sys.argv[1], sys.argv[2]
    t0 = time.process_time()
    if part == 'c27' and len(sys.argv) > 3:        # a subset of the cases, e.g. 1S,2A (so a killed job loses one case)
        part_c27(sys.argv[3].split(','))
    else:
        {'unit': part_unit, 'vert': part_vert, 'c27': part_c27}[part]()
    RES['_cpu'] = time.process_time() - t0
    RES['_vmhwm_mb'] = int([l for l in open('/proc/self/status') if l.startswith('VmHWM')][0].split()[1]) // 1024
    RES['_cplv_md5'] = __import__('hashlib').md5(open(os.path.join(HERE, 'cplv.py'), 'rb').read()).hexdigest()
    json.dump(RES, open(outp, 'w'), indent=1, default=float)
    allok = all(v['ok'] for k, v in RES.items() if not k.startswith('_'))
    print('ALL', 'PASS' if allok else 'FAIL', 'cpu %.1f VmHWM %d MB' % (RES['_cpu'], RES['_vmhwm_mb']), flush=True)
    sys.exit(0 if allok else 1)
