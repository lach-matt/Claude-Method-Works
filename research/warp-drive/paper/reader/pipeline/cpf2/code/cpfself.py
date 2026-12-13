"""WP-CPF selftest: every claim of containment, isotony and binding, each with a negative control that must FAIL.

  weights    the stored weights' relative error (cpf.weights_theta, exact rationals) is below WTHETA; control: one Wk
             entry perturbed by 10 U is caught
  gram       the streamed Gram bound (cpf.GramAcc) holds on a member that needs the off-diagonal radius (R-WP-CPL M1);
             control: the bound with the symmetric off-diagonal radius dropped fails on that member
  gram2      (R-WP-CPF) the Gram bound holds on R-WP-CPL's own M1 model Y = [[1, 0], [a d1, 1/2]], a = 1/2, whose
             supremum of lambda_max(Y^T Y) over the cube is (3/2 + sqrt(5/4))/2 = 1.309017; control: the
             radius R-WP-CPL M1 replaced (2 sum |m_ki| r_kj on every entry, not symmetrised) falls below it.
             (The member of `gram` cannot tell the two radii apart: the old one gives 1.693 there.)
  vertex2    (R-WP-CPF) the vertex bound holds on the `vertex` member with a TMK remainder rad = 0.05 on entry (0, 0),
             against a 41^3 grid of the member that realises the remainder as +0.05; control: the remainder left out
             of hi falls below. (The member of `vertex` has rad = 0, so it cannot see a dropped remainder.)
  vertex     the vertex bound (cpf.VertexAcc) is >= ||M(delta)|| at every point of a 41^3 grid of a member with a linear,
             a quadratic and an off-diagonal term; controls: without the degree >= 2 part, and with the vertices replaced
             by the centre, the bound falls below the sampled maximum
  meet       child = min(raw, parent) is isotone (<= parent, <= raw) and a non-finite raw is +inf; control: max is caught
  pin        cpfmod's PIN holds for the code here; control: a wrong md5 in PIN refuses
  refuse     cpfmod loaded as wpd.py loads it refuses (SystemExit) before any write: no env, NAME mismatch, RUN mismatch,
             function not F, engine md5 mismatch; control: the consistent call does not refuse
  bind       a parent sidecar is used only if bound (NAME, module md5, background, chunk sha256, settings); control: the
             bound one passes
  route      point route (cpfp) = recursion route (cpf.Ops) on every complex word, m = 0, one cell: midpoints agree and
             intervals overlap; control: pi of one word scaled by 1 + 1e-6 is caught
  contain    TMK upper ends (m <= 1, chart A; m = 0, chart B) >= the independent float (ffloat) at the centre and two
             corners; control: the TMK centre values lowered by 1e-6 (relative) fail at the centre
  reality    the real words (cpl.word_plan's exact coefficients and the reality rule) give TMK centre values that agree
             with the independent float to 1e-6; control: one reconstruction coefficient changed by 10 % disagrees.
             (The rule's signs and its zeros are invisible to the norms here: diagpar.py measured that flipping the e = 2
             sign, or keeping the odd entries, moves no centre value by more than 1e-15 at m <= 2; so they are not
             used as the control.)
  phase      the float is phase-invariant (q = 0 against q = 7, 1e-12)
usage: python3 cpfself.py [quick]   (quick skips route, contain, reality and phase; exit 1 on any failure)"""
import sys, os, json, time, math, subprocess, tempfile, shutil, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import memguard
import cpf, cpl, tmk as TK
from tmk import TMK
from ball import U
RES = {}


def rec(name, ok, ctrl_failed, info=''):
    RES[name] = dict(ok=bool(ok), control_failed=bool(ctrl_failed), info=info)
    print('%-8s %s  control %s  %s' % (name, 'PASS' if ok else 'FAIL', 'caught' if ctrl_failed else 'NOT CAUGHT', info), flush=True)


def t_weights():
    th = cpf.weights_theta()
    ok = max(th.values()) < cpf.WTHETA / U
    Wk = cpf.WTS['Wk']; i = tuple(np.argwhere(np.abs(Wk) > 0.6)[0])
    old = Wk[i]
    try:
        Wk[i] = old * (1 + 10 * U)
        thc = cpf.weights_theta()
    finally:
        Wk[i] = old
    rec('weights', ok, thc['Wk'] >= cpf.WTHETA / U, 'theta/U %s; control Wk %.2f' % (json.dumps({k: round(v, 6) for k, v in th.items()}), thc['Wk']))


def t_gram():
    TK.set_order(3)
    c = np.zeros((TK.kc(), 1, 2, 1)); c[0, 0, 0, 0] = 1.0
    rad = np.zeros((1, 2, 1)); rad[0, 1, 0] = 0.5
    M = TMK(c, rad)
    member = 1.0 + 0.25                          # [[1, 0.5]]: lambda_max(M^T M) = 1.25
    def run(drop):
        g = cpf.GramAcc(2, 1)
        g.centre(c[0]); g.fix()
        if drop:
            orig = g.add
            def add(Mx):
                orig(Mx); g.Gr1[...] = 0.0
            g.add = add
        g.add(M)
        return float(g.bound()[0])
    b, bc = run(False), run(True)
    rec('gram', b >= member, bc < member, 'bound %.6f >= 1.25; without the off-diagonal radius %.6f' % (b, bc))


def t_vertex():
    TK.set_order(3)
    pos = TK._tables(3)[1]
    c = np.zeros((TK.kc(), 2, 2, 1))
    c[0, 0, 0, 0] = 1.0; c[0, 1, 1, 0] = 1.0
    c[pos[(1, 0, 0)], 0, 0, 0] = 0.5; c[pos[(1, 0, 0)], 1, 1, 0] = -0.3
    c[pos[(0, 2, 0)], 0, 0, 0] = 0.25
    c[pos[(0, 0, 1)], 0, 1, 0] = 0.1; c[pos[(0, 0, 1)], 1, 0, 0] = 0.1
    M = TMK(c, np.zeros((2, 2, 1)))
    g = np.linspace(-1, 1, 41)
    d0, d1, d2 = np.meshgrid(g, g, g, indexing='ij')
    A = np.empty(d0.shape + (2, 2))
    A[..., 0, 0] = 1 + 0.5 * d0 + 0.25 * d1 ** 2; A[..., 1, 1] = 1 - 0.3 * d0; A[..., 0, 1] = A[..., 1, 0] = 0.1 * d2
    smax = np.linalg.norm(A.reshape(-1, 2, 2), 2, axis=(1, 2)).max()
    def bound(nohi=False, centre=False):
        save = cpf.SIGNS
        if centre:
            cpf.SIGNS = [(0.0, 0.0, 0.0)] * 8
        try:
            va = cpf.VertexAcc(2, 1); va.add(M)
        finally:
            cpf.SIGNS = save
        if nohi:
            va.NG[...] = 0.0
        return float(va.bound()[0])
    b, b1, b2 = bound(), bound(nohi=True), bound(centre=True)
    rec('vertex', b >= smax and b <= smax * 1.01, b1 < smax and b2 < smax,
        'bound %.15f, sampled max %.15f; without degree >= 2: %.6f; centre for vertices: %.6f' % (b, smax, b1, b2))


def t_gram2():
    TK.set_order(3)
    pos = TK._tables(3)[1]
    a = 0.5
    c = np.zeros((TK.kc(), 2, 2, 1)); c[0, 0, 0, 0] = 1.0; c[0, 1, 1, 0] = 0.5; c[pos[(1, 0, 0)], 1, 0, 0] = a
    M = TMK(c, np.zeros((2, 2, 1)))
    # sup over d1 in [-1, 1] of lambda_max([[1 + a^2 d1^2, a d1 / 2], [a d1 / 2, 1/4]]), attained at |d1| = 1
    member = float(np.linalg.eigvalsh(np.array([[1 + a * a, a / 2], [a / 2, 0.25]]))[-1])
    def run(old):
        g = cpf.GramAcc(2, 1)
        g.centre(c[0]); g.fix()
        if old:
            def add(Mx):
                Y = cpl.tein('kip,pij->kjp', Mx, g.Q)
                y1 = Y[:, 0]
                s1 = cpl.tsum(y1 * y1, 0)
                g.a = s1 if g.a is None else g.a + s1
                m = Y.c[0]; r = Y.spread(); am = np.abs(m)
                g.Gm += np.einsum('kip,kjp->ijp', m, m)
                g.Gr1 += 2.0 * np.einsum('kip,kjp->ijp', am, r)      # R-WP-CPL M1's replaced radius
                g.Gr3 += np.einsum('kip,kjp->ijp', r, r)
                g.Gaa += np.einsum('kip,kjp->ijp', am, am)
                g.rows += Mx.shape[0]
            g.add = add
        g.add(M)
        return float(g.bound()[0])
    b, bc = run(False), run(True)
    rec('gram2', b >= member, bc < member, 'R-WP-CPL M1 model: bound %.6f >= %.6f; with the replaced radius %.6f' % (b, member, bc))


def t_vertex2():
    TK.set_order(3)
    pos = TK._tables(3)[1]
    c = np.zeros((TK.kc(), 2, 2, 1))
    c[0, 0, 0, 0] = 1.0; c[0, 1, 1, 0] = 1.0
    c[pos[(1, 0, 0)], 0, 0, 0] = 0.5; c[pos[(1, 0, 0)], 1, 1, 0] = -0.3
    c[pos[(0, 2, 0)], 0, 0, 0] = 0.25
    c[pos[(0, 0, 1)], 0, 1, 0] = 0.1; c[pos[(0, 0, 1)], 1, 0, 0] = 0.1
    rad = np.zeros((2, 2, 1)); rad[0, 0, 0] = 0.05
    g = np.linspace(-1, 1, 41)
    d0, d1, d2 = np.meshgrid(g, g, g, indexing='ij')
    A = np.empty(d0.shape + (2, 2))
    A[..., 0, 0] = 1 + 0.5 * d0 + 0.25 * d1 ** 2 + 0.05; A[..., 1, 1] = 1 - 0.3 * d0; A[..., 0, 1] = A[..., 1, 0] = 0.1 * d2
    smax = np.linalg.norm(A.reshape(-1, 2, 2), 2, axis=(1, 2)).max()
    def bound(drop_rad):
        va = cpf.VertexAcc(2, 1); va.add(TMK(c, np.zeros_like(rad) if drop_rad else rad))
        return float(va.bound()[0])
    b, bc = bound(False), bound(True)
    rec('vertex2', b >= smax and b <= smax * 1.01, bc < smax,
        'bound %.6f, sampled max of a member %.6f; remainder left out of hi %.6f' % (b, smax, bc))


def t_meet():
    import cpfmod
    rng = np.random.default_rng(3)
    ok = True
    for _ in range(2000):
        r, p = rng.choice([rng.uniform(0, 10), math.inf, math.nan]), rng.uniform(0, 10)
        q = cpfmod.meet(r, p)
        ok &= q <= p and (not math.isfinite(r) or q <= r) and (q == min(r, p) if math.isfinite(r) else q == p)
    bad = lambda r, p: max(r, p)
    caught = any(not (bad(r, p) <= p) for r, p in [(2.0, 1.0), (1.0, 2.0)])
    rec('meet', ok, caught, '2000 random pairs; max(raw, parent) exceeds the parent')


def t_pin():
    import cpfmod
    ok = True
    try:
        cpfmod._pin_check()
    except SystemExit:
        ok = False
    save = dict(cpfmod.PIN)
    try:
        k = sorted(save)[0]
        cpfmod.PIN[k] = '0' * 32
        try:
            cpfmod._pin_check(); caught = False
        except SystemExit:
            caught = True
    finally:
        cpfmod.PIN.clear(); cpfmod.PIN.update(save)
    rec('pin', ok and len(save) > 10, caught, '%d files pinned' % len(save))


def _load_as(tmp, name, env, argv, cfg):
    """cpfmod loaded as wpd.py's addq loads it, in a subprocess; returns (exit code, stderr tail)"""
    run = os.path.join(tmp, 'run')
    os.makedirs(run, exist_ok=True)
    json.dump(cfg, open(os.path.join(run, 'config.json'), 'w'))
    code = ('import sys, importlib.util; sys.argv = %r; spec = importlib.util.spec_from_file_location(%r, %r); '
            'm = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); print("LOADED")'
            % ([a.replace('RUN', run) for a in argv], 'wpd_extra_' + name, os.path.join(HERE, 'cpfmod.py')))
    e = dict(os.environ); [e.pop(k, None) for k in ('WPCPF_RUN', 'WPCPF_NAME', 'WPCPF_MMAX', 'WPCPF_FINE')]
    e.update({k: v.replace('RUN', run) for k, v in env.items()})
    p = subprocess.run([sys.executable, '-c', code], env=e, capture_output=True, text=True, timeout=600)
    return p.returncode, (p.stdout + p.stderr).strip().splitlines()[-1:] if (p.stdout + p.stderr).strip() else ['']


def t_refuse():
    tmp = tempfile.mkdtemp(dir=os.path.join(HERE, '..'))
    try:
        eng = {'code/' + f: hashlib.md5(open(os.path.join(HERE, f), 'rb').read()).hexdigest() for f in ('cpl.py', 'elements.py')}
        cfg = dict(extras={'cpfx': dict(md5='x')}, engine=eng, background='b', K=3)
        argv = ['wpd.py', 'addq', 'RUN', 'cpfx', 'cpfmod.py', 'F']
        good = dict(WPCPF_RUN='RUN', WPCPF_NAME='cpfx')
        cases = {
            'no env': ('cpfx', {}, argv, cfg),
            'NAME mismatch': ('cpfx', dict(WPCPF_RUN='RUN', WPCPF_NAME='other'), argv, cfg),
            'RUN mismatch': ('cpfx', dict(WPCPF_RUN='/nonexistent', WPCPF_NAME='cpfx'), argv, cfg),
            'function not F': ('cpfx', good, argv[:5] + ['G'], cfg),
            'engine md5': ('cpfx', good, argv, dict(cfg, engine={'code/cpl.py': '0' * 32})),
            'MMAX out of range': ('cpfx', dict(good, WPCPF_MMAX='4'), argv, cfg),
        }
        res = {}
        for nm, (name, env, av, cf) in cases.items():
            rc, tail = _load_as(tmp, name, env, av, cf)
            res[nm] = (rc, tail[0][:90])
        rc_good, tail_good = _load_as(tmp, 'cpfx', good, argv, cfg)
        ok = all(rc != 0 for rc, _ in res.values())
        rec('refuse', ok, rc_good == 0 and tail_good[0] == 'LOADED',
            '; '.join('%s: rc %d' % (k, v[0]) for k, v in res.items()) + '; consistent call: rc %d %s' % (rc_good, tail_good[0][:40]))
    finally:
        shutil.rmtree(tmp)


def t_bind():
    import cpfmod
    tmp = tempfile.mkdtemp(dir=os.path.join(HERE, '..'))
    try:
        run = os.path.join(tmp, 'run'); os.makedirs(os.path.join(run, 'store', 'L00'))
        json.dump(dict(background='bgX'), open(os.path.join(run, 'config.json'), 'w'))
        ch = os.path.join(run, 'store', 'L00', 'c00000.npz')
        np.savez(ch, x=np.arange(3))
        sha = hashlib.sha256(open(ch, 'rb').read()).hexdigest()
        open(ch + '.sha256', 'w').write(sha + '\n')
        mmax, fine, _ = cpfmod._settings()
        def E(**kw):
            meta = dict(name='nm', module_md5=cpfmod.SELF_MD5, background='bgX', chunk_sha256=sha)
            meta.update(kw)
            return dict(meta=np.array(json.dumps(meta)), cpf_mmax=np.array([float(mmax)]), cpf_fine=np.array([float(fine)]))
        def tries(e):
            try:
                cpfmod._parent_bound(run, 'nm', 'f', e, 0, 0); return True
            except SystemExit:
                return False
        bad = dict(name=E(name='other'), md5=E(module_md5='0' * 32), background=E(background='bgY'), chunk=E(chunk_sha256='0' * 64))
        e2 = E(); e2['cpf_mmax'] = np.array([float(mmax + 1)]); bad['settings'] = e2
        refused = {k: not tries(v) for k, v in bad.items()}
        rec('bind', all(refused.values()), tries(E()), 'refused: %s; bound sidecar accepted' % ', '.join(k for k, v in refused.items() if v))
    finally:
        shutil.rmtree(tmp)


def _cell(seed, c, k, N, side):
    import cells as CL, che as CH
    bx = np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c]])
    bg = CL.Background(seed)
    F, Ut, Vt, Xt, rho = cpl.jets_rho(bg, bx, side, N)
    C = CH.Chart(F, Ut, Xt, N, side=side); V0 = cpl.P0(C, rho); Fm, cof, g, nX2 = cpl.frame(C, V0)
    return bg, bx, C, V0, Fm, cof


def t_route():
    import cpfp
    TK.set_order(3)
    bg, bx, C, V0, Fm, cof = _cell(1, (-0.0625, -0.3125, -0.5), 12, 5, 'A')
    vr = cpf.all_words(C, V0, Fm, cof, 0)
    def cmp(vp):
        worst, ov = 0.0, True
        for key in vr:
            for a, b in zip(vr[key], vp[key]):
                d = np.abs(a.c[0] - b.c[0]).max(); sc = max(np.abs(a.c[0]).max(), 1e-300)
                worst = max(worst, d / sc)
                ov &= bool(np.all((a.upper() >= b.lower()) & (b.upper() >= a.lower())))
        return worst, ov
    w, ov = cmp(cpfp.point_words(C, V0, Fm, 0))
    orig = cpfp.word_inputs
    def pert(*a, **k):
        h, Dh, DDh = orig(*a, **k)
        return h * (1 + 1e-6), Dh * (1 + 1e-6), DDh * (1 + 1e-6)
    cpfp.word_inputs = pert
    try:
        wc, ovc = cmp(cpfp.point_words(C, V0, Fm, 0))
    finally:
        cpfp.word_inputs = orig
    rec('route', w < 1e-12 and ov, wc > 1e-8, 'max rel. midpoint difference %.2e, overlap %s; control %.2e' % (w, ov, wc))


def t_contain_parity_phase():
    import cpfp, ffloat
    TK.set_order(3)
    import cells as CL
    out = {}
    for side, c, mm in (('A', (-0.0625, -0.3125, -0.5), 1), ('B', (-0.0625, -0.3125, 0.5), 0)):
        k = 10
        bx = np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c]])
        bg = CL.Background(1)
        U_ = cpfp.cell_F(bg, bx, mmax=mm, batch=1)
        Cc = cpfp.cell_F(bg, bx, mmax=mm, batch=1, centres=True)
        h = 0.9 * 2.0 ** -k
        jb, rc, rk = cpl.rho_plan(bx, side)                # the TMK's centre is rho = rc: x = 2 rc^2 - 1 (A), 1 - 2 rc^2 (B)
        xr = 2 * rc[0] ** 2 - 1 if side == 'A' else 1 - 2 * rc[0] ** 2
        assert abs(xr - c[2]) < 2.0 ** -k
        pts = [(c[0], c[1], xr), tuple(ci + h for ci in c), (c[0] - h, c[1] + h, c[2] - h)]
        fl = ffloat.point_F(1, pts, mm, phases=(0, 7) if side == 'A' else (0,))
        ok = all(U_[q][0] >= fl['%d_0' % i][q] for q in U_ for i in range(3))
        ctrl = any(Cc[q][0] * (1 - 1e-6) < fl['0_0'][q] for q in Cc)
        agree = max(abs(Cc[q][0] / fl['0_0'][q] - 1) for q in Cc)
        rec('contain' + side, ok, ctrl, 'm <= %d, %d quantities x 3 points; centre agreement %.1e' % (mm, len(U_), agree))
        if side == 'A':
            ph = max(abs(fl['%d_7' % i][q] / fl['%d_0' % i][q] - 1) for q in U_ for i in range(3))
            rec('phase', ph < 1e-12, True, 'q = 7 against q = 0: max rel. %.1e (FLOAT; no control: an invariance)' % ph)
            save = {mx: cpl.word_plan(mx) for mx in range(mm + 1)}
            try:
                for mx, (cw, A, par, names) in save.items():
                    A2 = A.copy(); A2.data[0] *= 1.1
                    cpl._WPLAN[mx] = (cw, A2, par, names)
                Cf = cpfp.cell_F(bg, bx, mmax=mm, batch=1, centres=True)
            finally:
                cpl._WPLAN.update(save)
            dis = max(abs(Cf[q][0] / fl['0_0'][q] - 1) for q in Cf)
            rec('reality', agree < 1e-6, dis > 1e-4, 'agreement %.1e; one coefficient x 1.1: %.2e' % (agree, dis))


if __name__ == '__main__':
    quick = len(sys.argv) > 1 and sys.argv[1] == 'quick'
    t0 = time.process_time()
    t_weights(); t_gram(); t_gram2(); t_vertex(); t_vertex2(); t_meet(); t_pin(); t_refuse(); t_bind()
    if not quick:
        t_route(); t_contain_parity_phase()
    allok = all(v['ok'] and v['control_failed'] for v in RES.values())
    print(json.dumps(dict(all_pass=allok, cpu=time.process_time() - t0, results=RES)))
    sys.exit(0 if allok else 1)
