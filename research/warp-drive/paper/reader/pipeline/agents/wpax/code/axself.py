"""WP-AX selftest: every claim of containment, isotony, binding and refusal, each with a negative control that must fail.
  rec       axmod.recursion equals the hand expansion of eq:tl5-hfxi-recursion for N = 4 (87:10079) and lies above the exact
            value; control: the recursion without the H' A term disagrees
  outward   axmod.outputs >= the exact (fraction) values of sqrt7 M, (FD^2 + FY^2)^1/2 and the recursion on 3000 random inputs
            over 1e-300 .. 1e300; control: the same in plain float (no upward step) falls below exact somewhere
  scalar    ||v_Z -> p^2 . R^V v|| = |w_Z| and the Euclidean family norm = ||W||_F (the scalar form used by P-AX2 and by
            axfloat), checked against the explicit 15 x 525 matrix of R^V built slot by slot from lem:tl5-hf-recovery for
            random P, c, |T|; control: the explicit matrix without the exchange D^2Psi(A,1) = D^2Psi(1,A) disagrees
  ineq      at the points of cmpax.jsonl (FLOAT): every true prime (phase supremum) <= its Route-A bound, M^aleph <= M_0,
            A^Xi (true) <= A^Xi (Route A); control: Route A x 0.9 fails at some point
  store     on a copy of the s1xf fixture (after axtest.sh s1xf): axcheck passes; controls (each must make axcheck fail):
            a child's A_3_0 raised far above its parent's (isotony; Q = min(raw, parent) fails with it), an A_2_1_raw lowered below the exact recursion (outward),
            an Hp_0 lowered below H_0 (inputs), a Q not min(raw, parent) (meet), a sidecar's chunk_sha256 changed (binding);
            and A on a child whose parent sidecar names another module md5 refuses (parent binding)
  memory    a child importing axmem and holding 300 MB exits 86 under WPAX_MEMCAP_MB=100; control: exits 0 under 2400
usage: axself.py [quick]"""
import sys, os, json, math, random, shutil, hashlib, subprocess, glob, time
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
X = os.path.dirname(HERE)
sys.path.insert(0, HERE)
os.environ.setdefault('WPAX_MEMCAP_MB', '2400')
import axmod as AXM
import axcheck as AXC

RES = []


def rep(name, ok, ctl_caught, note=''):
    RES.append((name, ok, ctl_caught))
    print('%-8s %s; control %s %s' % (name, 'PASS' if ok else 'FAIL', 'caught' if ctl_caught else 'NOT CAUGHT', note), flush=True)


def hand(M, F, H):
    M0, M1, M2 = M; F0, F1, F2 = F; H0, H1 = H[0], H[1]
    A = {}
    A[(1, 1)] = M0; A[(1, 0)] = F0
    A[(2, 2)] = 2 * M0; A[(2, 1)] = 2 * F0 + 2 * H0 * M0 + M1; A[(2, 0)] = 2 * H0 * F0 + F1
    A[(3, 3)] = 3 * M0; A[(3, 2)] = 3 * F0 + 6 * H0 * M0 + 3 * M1
    A[(3, 1)] = 3 * H0 * A[(2, 1)] + 3 * F1 + 3 * H1 * M0 + M2
    A[(3, 0)] = 3 * H0 * A[(2, 0)] + 3 * H1 * F0 + F2
    return A


def t_rec():
    rng = random.Random(3); worst = 0.0; above = True; ctl = False
    for _ in range(500):
        M = [rng.uniform(0, 50) for _ in range(3)]; F = [rng.uniform(0, 500) for _ in range(3)]; H = [rng.uniform(0, 5) for _ in range(3)]
        A = AXM.recursion([np.array([v]) for v in M], [np.array([v]) for v in F], [np.array([v]) for v in H], 4)
        Hh = hand(M, F, H)
        Fx = hand([Fr(v) for v in M], [Fr(v) for v in F], [Fr(v) for v in H])
        for k, v in Hh.items():
            a = float(A[k][0]); worst = max(worst, abs(a / v - 1))
            above &= Fr(a) >= Fx[k]
        # control: no H' A term
        B = {}
        for j in range(1, 4):
            for jp in range(j + 1):
                B[(j, jp)] = sum(math.comb(j, m + 1) * ((M[m] if jp == j - m else 0) + (F[m] if jp == j - 1 - m else 0)) for m in range(j))
        ctl |= any(abs(B[k] / Hh[k] - 1) > 1e-6 for k in Hh if Hh[k] > 0)
    rep('rec', worst < 1e-12 and above, ctl, '(largest relative difference %.1e)' % worst)


def t_outward():
    rng = random.Random(7); ok = True; ctl = False
    for _ in range(3000):
        e = rng.uniform(-300, 300) / 3
        M = [10 ** (e + rng.uniform(-1, 1)) for _ in range(3)]; H = [10 ** rng.uniform(-3, 1) for _ in range(3)]
        FD = [10 ** (e + rng.uniform(-1, 1)) for _ in range(3)]; FY = [10 ** (e + rng.uniform(-1, 1)) for _ in range(3)]
        o = AXM.outputs([np.array([v]) for v in M], [np.array([v]) for v in H], [np.array([v]) for v in FD], [np.array([v]) for v in FY])
        for m in range(3):
            Mp, Fp = Fr(float(o['Mp_%d' % m][0])), Fr(float(o['Fp_%d' % m][0]))
            ok &= Mp * Mp >= 7 * Fr(M[m]) ** 2 and Fp * Fp >= Fr(FD[m]) ** 2 + Fr(FY[m]) ** 2
        ex = AXC.exact_rec([Fr(float(o['Mp_%d' % m][0])) for m in range(3)], [Fr(float(o['Fp_%d' % m][0])) for m in range(3)],
                           [Fr(float(o['Hp_%d' % m][0])) for m in range(3)], 4)
        for (j, jp), v in ex.items():
            if j >= 1:
                ok &= Fr(float(o['A_%d_%d' % (j, jp)][0])) >= v
        # control: plain float
        Mp = [math.sqrt(7) * v for v in M]; Fp = [math.hypot(a, b) for a, b in zip(FD, FY)]
        exm = [math.sqrt(7) for v in M]
        if any(Fr(Mp[m]) ** 2 < 7 * Fr(M[m]) ** 2 or Fr(Fp[m]) ** 2 < Fr(FD[m]) ** 2 + Fr(FY[m]) ** 2 for m in range(3)):
            ctl = True
    rep('outward', ok, ctl)


def recovery_matrix(P, c, nT, exchange=True):
    """the explicit map v = (v_Z(F_A))_(Z,A) in S_p (7 x 5 x 15 = 525 inputs) -> p^2 . R^V v in S_p (15), slot by slot"""
    M = np.zeros((15, 7, 5, 15))
    I = np.eye(15)
    # D2(A, B) as a linear map of v: D2[A][B] = (7, 5, 15, 15) coefficient block
    def zero():
        return np.zeros((7, 5, 15, 15))
    D2 = [[zero() for _ in range(5)] for _ in range(5)]
    KAB = ['K12', 'K34', 'K13', 'K14', 'K23', 'K24']; RL = ['T', 'K12', 'K34', 'K13', 'K14', 'K23', 'K24']
    for A in range(5):
        D2[A][0][0, A] += I / nT
        for j in range(3):
            for i, nm in enumerate(KAB):
                D2[A][2 + j][RL.index(nm), A] += c[j, i] * I
    for A in range(5):
        if A != 1 and exchange:
            D2[A][1] = D2[1][A].copy()
    D2[1][1] = D2[0][0] - D2[2][2] - D2[3][3] - D2[4][4]
    for A in range(5):
        for B in range(5):
            M += P[A, B] * np.einsum('zaij->izaj', D2[A][B])
    return M.reshape(15, 525)


def t_scalar():
    rng = np.random.default_rng(11); ok = True; ctl = False; worst = 0.0
    import axfloat as AF
    for _ in range(20):
        P = rng.normal(size=(5, 5)); P = P + P.T; c = rng.normal(size=(3, 6)); nT = float(rng.uniform(0.3, 3))
        R = recovery_matrix(P, c, nT)
        w = AF.rv_weights(P, nT, c)
        for z in range(7):
            n = np.linalg.svd(R.reshape(15, 7, 75)[:, z, :], compute_uv=False)[0]
            worst = max(worst, abs(n / max(np.linalg.norm(w[z]), 1e-300) - 1))
        nf = np.linalg.svd(R, compute_uv=False)[0]
        worst = max(worst, abs(nf / np.linalg.norm(w) - 1))
        # control: the explicit matrix without the exchange D2(A,1) = D2(1,A) must differ from the weights
        Rc = recovery_matrix(P, c, nT, exchange=False)
        ctl |= abs(np.linalg.svd(Rc, compute_uv=False)[0] / np.linalg.norm(w) - 1) > 1e-6
    ok = worst < 1e-10
    rep('scalar', ok, ctl, '(largest relative difference %.1e)' % worst)


def t_ineq():
    fn = os.path.join(X, 'cmp', 'cmpax.jsonl')
    if not os.path.exists(fn):
        rep('ineq', False, False, '(no cmp/cmpax.jsonl)'); return
    rows = [json.loads(l) for l in open(fn)]
    ok = True; ctl = False; n = 0
    for r in rows:
        mm = len(r['family']) - 1
        RA = r['routeA']
        for m in range(mm + 1):
            s = r['sup'][str(m)]
            ok &= s['Mp']['sup'] <= RA['Mp'][m] * (1 + 1e-12) and s['Fp']['sup'] <= RA['Fp'][m] * (1 + 1e-12) and s['Hp']['sup'] <= RA['Hp'][m] * (1 + 1e-12)
            ctl |= s['Mp']['sup'] > 0.9 * RA['Mp'][m] or s['Fp']['sup'] > 0.9 * RA['Fp'][m] or s['Hp']['sup'] > 0.9 * RA['Hp'][m]
        ok &= r['sup']['0']['Maleph']['sup'] <= RA['Maleph'] * (1 + 1e-12)
        ctl |= r['sup']['0']['Maleph']['sup'] > 0.9 * RA['Maleph']
        for k, v in r['A_sup'].items():
            if k in RA['A'] and v > 0:
                ok &= v <= RA['A'][k] * (1 + 1e-12)
        n += 1
    rep('ineq', ok, ctl, '(%d points)' % n)


def run_check(st, md5, out=False):
    r = subprocess.run([sys.executable, os.path.join(HERE, 'axcheck.py'), st, 'ax', md5, 'cpl', 'cpf'], capture_output=True, text=True)
    return (r.returncode, r.stdout + r.stderr) if out else r.returncode


def resha(fn):
    open(fn + '.sha256', 'w').write(hashlib.sha256(open(fn, 'rb').read()).hexdigest() + '  x\n')


def tamper(fn, fun):
    E = {k: v for k, v in np.load(fn).items()}
    fun(E)
    np.savez(fn[:-4], **E); resha(fn)


def t_store():
    src = os.path.join(X, 'pilot', 's1xf')
    md5 = AXM.SELF_MD5
    if not glob.glob(os.path.join(src, 'store', 'L01', 'c?????.ax.npz')):
        rep('store', False, False, '(the s1xf fixture has no ax sidecars: run axtest.sh s1xf first)'); return
    tmp = os.path.join(X, 'tmp_self'); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    base = os.path.join(tmp, 's1x'); shutil.copytree(src, base)
    ok = run_check(base, md5) == 0
    child = sorted(glob.glob(os.path.join(base, 'store', 'L01', 'c?????.ax.npz')))[0]
    l0 = sorted(glob.glob(os.path.join(base, 'store', 'L00', 'c?????.ax.npz')))
    caught = []
    def ctl(label, fun, target=None):
        d = os.path.join(tmp, label); shutil.rmtree(d, ignore_errors=True); shutil.copytree(base, d)
        f = (target or child).replace(base, d)
        tamper(f, fun)
        rc, out = run_check(d, md5, True)
        named = {'isotony': 'isotony', 'outward': 'below the exact recursion', 'inputs': 'below H_0', 'meet': 'not min(raw, parent)',
                 'binding': 'not bound'}[label] in out
        caught.append(rc == 1 and named)
        print('   control %-10s rc %d (must be 1), problem named: %s' % (label, rc, named), flush=True)
        shutil.rmtree(d, ignore_errors=True)
    def raise_iso(E):
        # far above any parent's value (a child's own value is typically well below its parent's, so a small raise is
        # not an isotony violation); Q = raw keeps the outward check satisfied; the checker must name isotony
        E['A_3_0'] = E['A_3_0'].copy(); E['A_3_0'][0] = E['A_3_0'][0] * 1e6; E['A_3_0_raw'] = E['A_3_0_raw'].copy(); E['A_3_0_raw'][0] = E['A_3_0'][0]
    def lower_out(E):
        E['A_2_1_raw'] = E['A_2_1_raw'].copy(); E['A_2_1_raw'][0] = np.nextafter(E['A_2_1_raw'][0] * (1 - 1e-9), 0); E['A_2_1'] = np.minimum(E['A_2_1'], E['A_2_1_raw'])
    def lower_in(E):
        E['Hp_0_raw'] = E['Hp_0_raw'].copy(); E['Hp_0_raw'][0] *= 0.99; E['Hp_0'] = np.minimum(E['Hp_0'], E['Hp_0_raw'])
    def break_meet(E):
        E['Mp_1'] = E['Mp_1'].copy(); E['Mp_1'][0] *= 0.5
    def break_bind(E):
        m = json.loads(str(E['meta'])); m['chunk_sha256'] = '0' * 64; E['meta'] = np.array(json.dumps(m))
    ctl('isotony', raise_iso); ctl('outward', lower_out); ctl('inputs', lower_in); ctl('meet', break_meet); ctl('binding', break_bind)
    # parent binding: the parent sidecar of the child names another module md5 -> A refuses on the child
    d = os.path.join(tmp, 'parent'); shutil.rmtree(d, ignore_errors=True); shutil.copytree(base, d)
    for f in glob.glob(os.path.join(d, 'store', 'L00', 'c?????.ax.npz')):
        def other(E):
            m = json.loads(str(E['meta'])); m['module_md5'] = 'f' * 32; E['meta'] = np.array(json.dumps(m))
        tamper(f, other)
    cf = child.replace(base, d)
    os.remove(cf); os.remove(cf + '.sha256')
    env = dict(os.environ, WPAX_RUN=d, WPAX_NAME='ax', PYTHONDONTWRITEBYTECODE='1')
    r = subprocess.run([sys.executable, os.path.join(X, 'mods', 'wpdlike', 'wpd.py'), 'addq', d, 'ax', os.path.join(HERE, 'axmod.py'), 'A'],
                       capture_output=True, text=True, env=env)
    pb = r.returncode != 0 and 'not bound' in (r.stdout + r.stderr) and not os.path.exists(cf)
    print('   control parent     rc %d, refused: %s' % (r.returncode, pb), flush=True)
    caught.append(pb)
    shutil.rmtree(tmp, ignore_errors=True)
    rep('store', ok, all(caught), '(%d controls)' % len(caught))


def t_mem():
    """the memory guard: a child that imports axmem and holds 300 MB exits 86 under a 100 MB cap; control: under the
    default 2400 MB cap the same child exits 0"""
    code = ('import sys, time; sys.path.insert(0, %r); import axmem; import numpy as np; '
            'a = np.ones(300 * 2 ** 17); time.sleep(1.0); print("survived")') % HERE
    def run(cap):
        env = dict(os.environ, WPAX_MEMCAP_MB=str(cap), PYTHONDONTWRITEBYTECODE='1')
        return subprocess.run([sys.executable, '-c', code], capture_output=True, text=True, env=env).returncode
    rc_low, rc_def = run(100), run(2400)
    rep('memory', rc_low == 86, rc_def == 0, '(cap 100 MB: rc %d; cap 2400 MB: rc %d)' % (rc_low, rc_def))


if __name__ == '__main__':
    c0 = time.process_time()
    t_rec(); t_outward(); t_scalar(); t_ineq(); t_mem()
    if not (len(sys.argv) > 1 and sys.argv[1] == 'quick'):
        t_store()
    good = all(ok and cc for _, ok, cc in RES)
    print('axself: %d of %d pass with their controls caught; %.1f CPU-s' % (sum(ok and cc for _, ok, cc in RES), len(RES), time.process_time() - c0))
    sys.exit(0 if good else 1)
