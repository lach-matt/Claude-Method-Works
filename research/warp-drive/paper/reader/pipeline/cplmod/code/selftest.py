"""WP-CPL selftest: every claim of containment, isotony and binding, each with a negative control that must fail.
usage: python3 selftest.py [--fixture RUN]   (RUN: a store to which both cplmod functions were added as cplc / cplb,
with a level 1; default ../pilot/s1x).  Exit 0 iff every check passes."""
import sys, os, io, json, math, glob, hashlib, tempfile, shutil, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cpl, cplmod, bfloat as BF
import tmk as TK, cells as CL, che as CH
from tmk import TMK
from fractions import Fraction as Fr
TK.set_order(3)
W = os.path.dirname(HERE)
FIX = sys.argv[sys.argv.index('--fixture') + 1] if '--fixture' in sys.argv else os.path.join(W, 'pilot', 's1x')
RES = []


def chk(name, ok, detail=''):
    RES.append(bool(ok))
    print('%s  %s%s' % ('PASS' if ok else 'FAIL', name, ('  [' + detail + ']') if detail else ''), flush=True)


def ctl(name, failed):
    """a negative control: the check, run on wrong input, must fail"""
    chk('negative control: ' + name, failed)


G24 = 2.0 ** -24
C0 = np.round(np.array([-0.03, -0.27, -0.9]) / G24) * G24
bg = CL.Background(1)


def box(c, k):
    return np.array([[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c])


# ---------------------------------------------------------------- 1. the frame is orthonormal on the cell
F, Ut, Vt, Xt, rho = cpl.jets_rho(bg, box(C0, 10)[None], 'A', 4)
C = CH.Chart(F, Ut, Xt, 4, side='A'); V0 = cpl.P0(C, rho)
Fm, cof, g, nX2 = cpl.frame(C, V0)
def gram_frame(Fm_):
    return cpl.to_frame(C.g, [Fm_, Fm_], [cpl.PF, cpl.PF], V0)
def contains_eta(Gf):
    ok = True
    for A in range(5):
        for B in range(5):
            t = Gf[A, B]; lo, hi = t.lower()[0], t.upper()[0]
            e = cpl.ETAV[A] if A == B else 0.0
            ok &= lo <= e <= hi
    return ok
chk('frame: g(F_A, F_B) encloses eta_AB over a cell of half-width 2^-10', contains_eta(gram_frame(Fm)))
Fbad = Fm.copy() if hasattr(Fm, 'copy') else None
Fbad = cpl.tstack([Fm[A] * (1.0 + 1e-6 * (A == 2)) for A in range(5)], 0)
ctl('f_1 scaled by 1 + 1e-6 no longer encloses eta', not contains_eta(gram_frame(Fbad)))

# ---------------------------------------------------------------- 2. containment of mexact's M and H (FLOAT points)
MEX = os.path.join(W, 'ref', 'mex', 'rig', 'out')
mx = {}; cen = {}
for c in range(3):
    Z = np.load(os.path.join(MEX, 's1_grid_c1_c%04d.npz' % c))
    for k in ('Mf', 'Mp', 'Mm', 'Mpar', 'H'):
        mx[k] = np.maximum(mx.get(k, 0), Z[k].max(1))
        if c == 1:
            cen[k] = Z[k][:, 4]
r = cpl.cell_quantities(bg, np.array([box(C0, 12), box(C0, 16)]), ['1A'], N=4, mmax=3, want=('M',))
mp = {'Mf': 'M_%d', 'Mp': 'M_%d_p', 'Mm': 'M_%d_m', 'Mpar': 'M_%d_par', 'H': 'H_%d'}
ok12 = ok16 = True; bad12 = bad16 = True; nq = 0
for k, f in mp.items():
    for m in range(4):
        e = r[f % m]; nq += 1
        ok12 &= e[0] >= mx[k][m]; ok16 &= e[1] >= cen[k][m]
        bad12 &= e[0] * (1 - 2e-3) >= mx[k][m]; bad16 &= e[1] * (1 - 5e-4) >= cen[k][m]
chk('containment: %d coupling enclosures on the 2^-12 box hold mexact at its 27 points' % nq, ok12)
chk('containment: %d coupling enclosures on the 2^-16 box hold mexact at the centre' % nq, ok16)
ctl('enclosures lowered by 0.2 % (2^-12) / 0.05 % (2^-16) miss a point', (not bad12) and (not bad16))

# ---------------------------------------------------------------- 3. containment of the exact bulk matrix (bfloat, FLOAT)
d12 = 0.9 * 2.0 ** -12
pts = [tuple(C0)] + [tuple(C0 + d12 * np.array(s)) for s in itertools.product((-1, 1), repeat=3)]
fl = BF.run(1, pts, ['1A', '1S'])
rb = cpl.cell_quantities(bg, np.array([box(C0, 12), box(C0, 16)]), ['1A', '1S'], N=4, mmax=0, want=('B',))
keys = [k for k in fl[0] if k.startswith('B_') and 'noxterm' not in k] + ['Eo_3_1A', 'Ei_3_1A', 'Eo_3_1S', 'Ei_3_1S', 'sqcO3']
okb = True; badb = True
for k in keys:
    lower = k.startswith(('Eo', 'Ei'))
    vmax = max(p[k] for p in fl); vmin = min(p[k] for p in fl); v0 = fl[0][k]
    e12, e16 = rb[k][0], rb[k][1]
    if lower:
        okb &= e12 <= vmin and e16 <= v0; badb &= e16 * (1 + 5e-4) <= v0
    else:
        okb &= e12 >= vmax and e16 >= v0; badb &= e16 * (1 - 5e-4) >= v0
okb &= rb['T_lo'][1] <= fl[0]['T']
chk('containment: %d bulk / weight / scalar enclosures hold the independent float at 9 points' % (len(keys) + 1), okb)
ctl('the same enclosures moved 0.05 % inward miss the centre', not badb)

# ---------------------------------------------------------------- 4. the eigenvalue bounds
rng = np.random.default_rng(7)
def tmk_mat(shape, eps):
    d = TK.var(np.zeros(1), np.ones(1), 0)
    A0 = rng.normal(size=shape); A1 = rng.normal(size=shape) * eps
    T = cpl.tzeros(shape + (1,))
    for idx in itertools.product(*[range(s) for s in shape]):
        T[idx] = d * A1[idx] + A0[idx]
    return T, A0, A1
ok = True; bad = True
for trial in range(5):
    Mt, A0, A1 = tmk_mat((7, 5), 0.05)
    up = float(cpl.gram_top(Mt)[0])
    samp = max(np.linalg.eigvalsh((A0 + s * A1).T @ (A0 + s * A1))[-1] for s in np.linspace(-1, 1, 41))
    cen_ = np.linalg.eigvalsh(A0.T @ A0)[-1]
    ok &= up >= samp; bad &= cen_ >= samp
    St, S0, S1 = tmk_mat((6, 6), 0.05)
    St = (St + TK.einsum('ijp->jip', St)) * 0.5; S0 = (S0 + S0.T) / 2; S1 = (S1 + S1.T) / 2
    up = float(cpl.sym_top(St)[0])
    ok &= up >= max(np.linalg.eigvalsh(S0 + s * S1)[-1] for s in np.linspace(-1, 1, 41))
    Bt, B0, B1 = tmk_mat((4, 6), 0.05)
    up = float(cpl.opnorm_top(Bt)[0])
    ok &= up >= max(np.linalg.norm(B0 + s * B1, 2) for s in np.linspace(-1, 1, 41))
chk('eigen bounds: gram_top, sym_top, opnorm_top above the sampled maxima of 5 random TMK matrices each', ok)
ctl('the centre value alone is not an upper end over the cell', not bad)
# R-WP-CPL: random matrices with small spreads cannot see an off-diagonal radius error; this one can (column 0 dominant at
# the centre, its spread meeting column 1's centre): the old radius 2|m_ki| r_kj gives 1 + a^2, the maximum is larger
d1 = TK.var(np.zeros(1), np.ones(1), 0)
okg = True
for a_ in (0.5, 0.05):
    A0g = np.array([[1.0, 0.0], [0.0, 0.5]]); A1g = np.array([[0.0, 0.0], [a_, 0.0]])
    Tg = cpl.tzeros((2, 2, 1))
    for idx in itertools.product(range(2), range(2)):
        Tg[idx] = d1 * A1g[idx] + A0g[idx]
    sg = max(np.linalg.eigvalsh((A0g + x_ * A1g).T @ (A0g + x_ * A1g))[-1] for x_ in np.linspace(-1, 1, 2001))
    okg &= float(cpl.gram_top(Tg)[0]) >= sg
chk('eigen bounds: gram_top above the maximum of [[1, 0], [a d, 1/2]] (a = 0.5, 0.05), where off-diagonal radii decide', okg)
ctl('1 + a^2 (the bound the one-sided radius gives) is below that maximum', 1 + 0.25 < max(np.linalg.eigvalsh(np.array([[1.25, 0.25], [0.25, 0.25]]))))

# ---------------------------------------------------------------- 5. the rho cover, in exact arithmetic
def rho_ok(bx, side, shrink=1.0):
    jb, rc, rk = cpl.rho_plan(bx[None], side)
    lo, hi = bx[2]
    X = (Fr(1 + lo) / 2, Fr(1 + hi) / 2) if side == 'A' else (Fr(1 - hi) / 2, Fr(1 - lo) / 2)
    L, H = Fr(rc[0]) - Fr(rk[0] * shrink), Fr(rc[0]) + Fr(rk[0] * shrink)
    return L >= 0 and L * L <= X[0] and H * H >= X[1]
okr = all(rho_ok(np.array([[0, .1], [0, .1], [a, b]]), s) for (a, b, s) in
          [(-1, -0.875, 'A'), (-0.5, -0.25, 'A'), (-0.125, 0.0, 'A'), (0.0, 0.0625, 'B'), (0.875, 1.0, 'B')])
chk('rho cover: [rho_c - k, rho_c + k] covers rho over 5 cells (axis, interior, x = 0 faces) exactly', okr)
ctl('k shrunk by 0.999 no longer covers', not rho_ok(np.array([[0, .1], [0, .1], [-0.5, -0.25]]), 'A', 0.999))

# ---------------------------------------------------------------- 6. isotony (child within parent) on the fixture
def sha(fn): return hashlib.sha256(open(fn, 'rb').read()).hexdigest()
def isotone(run, name, mutate=None):
    L1 = np.load(os.path.join(run, 'levels', 'L01.npz'))
    probs = 0; n = 0
    for f in sorted(glob.glob(os.path.join(run, 'store', 'L01', 'c?????.%s.npz' % name))):
        E = dict(np.load(f))
        if mutate: mutate(E)
        for i, cid in enumerate(E['id']):
            p = int(L1['parent'][cid]); P0_ = np.load(os.path.join(run, 'levels', 'L00.npz'))
            pf = os.path.join(run, 'store', 'L00', 'c%05d.%s.npz' % (int(P0_['chunk'][p]), name))
            PE = np.load(pf); j = list(PE['id']).index(p)
            for k in E:
                if k.endswith('_raw') or k in ('id', 'meta') or k.startswith('cpl_'):
                    continue
                n += 1
                if cplmod.is_lower(k):
                    probs += not (E[k][i] >= E[k + '_raw'][i] and E[k][i] >= PE[k][j])
                else:
                    probs += not (E[k][i] <= E[k + '_raw'][i] and E[k][i] <= PE[k][j])
    return probs, n
XN = [nm for nm in ('cplc', 'cplb', 'cpl') if nm in json.load(open(os.path.join(FIX, 'config.json'))).get('extras', {})]
for nm in XN:
    pr, n = isotone(FIX, nm)
    chk('isotony: %s at level 1 of the fixture: child <= its raw end and <= the parent (>= for lower ends), %d values' % (nm, n), pr == 0 and n > 0)
def raise_one(E):
    E['M_0' if 'M_0' in E else 'B_0_0_1A'] = E['M_0' if 'M_0' in E else 'B_0_0_1A'] + 1e3
ctl('a child raised above its parent is flagged', isotone(FIX, 'cplc', raise_one)[0] > 0)
# the intersection binds where the parent is smaller, and refuses without its context
tmp = tempfile.mkdtemp(dir=W)
try:
    os.makedirs(os.path.join(tmp, 'store', 'L00'))
    open(os.path.join(tmp, 'config.json'), 'w').write(json.dumps(dict(background='test:0')))
    def wr(fn, **a):
        b_ = io.BytesIO(); np.savez(b_, **a); dat = b_.getvalue()
        open(fn, 'wb').write(dat); open(fn + '.sha256', 'w').write(hashlib.sha256(dat).hexdigest() + '  x\n')
    cfn = os.path.join(tmp, 'store', 'L00', 'c00003.npz'); wr(cfn, id=np.array([0, 1]))
    csha = open(cfn + '.sha256').read().split()[0]
    fn = os.path.join(tmp, 'store', 'L00', 'c00003.cplc.npz')
    def parent(md5):
        wr(fn, id=np.array([0, 1]), M_0=np.array([0.5, 0.7]), T_lo=np.array([0.9, 0.8]),
           meta=np.array(json.dumps(dict(name='cplc', module_md5=md5, background='test:0', chunk_sha256=csha))))
    parent(cplmod.SELF_MD5)
    out = cplmod.intersect(tmp, 'cplc', {'M_0': np.array([0.6, 0.6, np.nan]), 'T_lo': np.array([0.85, 0.85, 0.85])},
                           [(0, 0, 3), (1, 0, 3), None])
    chk('intersection: min with the parent for upper ends, max for lower, +inf for a failed cell',
        np.allclose(out['M_0'], [0.5, 0.6, np.inf]) and np.allclose(out['T_lo'], [0.9, 0.85, 0.85]) and np.allclose(out['M_0_raw'][:2], [0.6, 0.6]))
    parent('0' * 32)
    try:
        cplmod.intersect(tmp, 'cplc', {'M_0': np.array([0.6])}, [(0, 0, 3)]); refused = False
    except SystemExit:
        refused = True
    ctl('a parent sidecar written by another module md5 is refused (independent of wpd.py verify)', refused)
    parent(cplmod.SELF_MD5)
    open(fn + '.sha256', 'w').write('0' * 64 + '  x\n')
    try:
        cplmod.intersect(tmp, 'cplc', {'M_0': np.array([0.6])}, [(0, 0, 3)]); refused = False
    except SystemExit:
        refused = True
    ctl('a parent sidecar whose checksum does not match is refused', refused)
finally:
    shutil.rmtree(tmp)
env = {k: os.environ.pop(k) for k in ('WPCPL_RUN', 'WPCPL_NAME') if k in os.environ}
try:
    cplmod._ctx(); refused = False
except SystemExit:
    refused = True
ctl('the module refuses to run without WPCPL_RUN / WPCPL_NAME', refused)
os.environ.update(env)
env = {k: os.environ.get(k) for k in ('WPCPL_RUN', 'WPCPL_NAME')}
os.environ['WPCPL_RUN'] = FIX; os.environ['WPCPL_NAME'] = 'cplc'
L0 = np.load(os.path.join(FIX, 'levels', 'L00.npz'))
try:
    cplmod.couplings(bg, L0['box'][:2], np.array([[0, 0], [0, 1]]), None); refused = False
except SystemExit:
    refused = True
ctl('the module refuses a chunk whose cells lie in two elements', refused)
for k, v in env.items():
    if v is None: os.environ.pop(k, None)
    else: os.environ[k] = v

# ---------------------------------------------------------------- 7. binding of every sidecar to its chunk
def bound(run, corrupt=False):
    bad = 0; n = 0
    for f in sorted(glob.glob(os.path.join(run, 'store', 'L??', 'c?????.cpl?.npz'))):
        ch = f.rsplit('.', 2)[0] + '.npz'
        E = np.load(f); m = json.loads(str(E['meta'])); Z = np.load(ch)
        dig = sha(ch)
        if corrupt:
            dig = hashlib.sha256(open(ch, 'rb').read() + b'\0').hexdigest()
        n += 1
        bad += not (m['chunk_sha256'] == dig == open(ch + '.sha256').read().split()[0] and np.array_equal(E['id'], Z['id']))
    return bad, n
b, n = bound(FIX)
chk('binding: every sidecar names its chunk\'s sha256 and the chunk\'s cell ids (%d sidecars)' % n, b == 0 and n > 0)
ctl('a changed chunk is no longer bound', bound(FIX, corrupt=True)[0] > 0)

# the reader-side check (cplcheck.py), which does not rely on wpd.py verify checking an extra's module md5
import cplcheck as CC
for nm in XN:
    pb = CC.check(FIX, nm, cplmod.SELF_MD5, out=lambda *a: None)
    chk('cplcheck: %s in the fixture: registered md5 = this module, every sidecar complete, bound, isotone' % nm, pb == [], '; '.join(pb[:2]))
tmp = tempfile.mkdtemp(dir=W)
try:
    cp = os.path.join(tmp, 'fx'); shutil.copytree(FIX, cp)
    f = sorted(glob.glob(os.path.join(cp, 'store', 'L01', 'c?????.cplc.npz')))[0]
    E = dict(np.load(f)); m = json.loads(str(E['meta'])); m['module_md5'] = '0' * 32; E['meta'] = np.array(json.dumps(m))
    E['M_0'] = E['M_0'] + 1e3; E['M_0_raw'] = E['M_0_raw'] + 1e3
    b_ = io.BytesIO(); np.savez(b_, **E); dat = b_.getvalue()
    open(f, 'wb').write(dat); open(f + '.sha256', 'w').write(hashlib.sha256(dat).hexdigest() + '  x\n')
    pb = CC.check(cp, 'cplc', cplmod.SELF_MD5, out=lambda *a: None)
    ctl('cplcheck flags a sidecar (checksum rewritten) whose meta names another module md5, and its child above its parent',
        any('meta disagrees in module_md5' in x for x in pb) and any('not within its parent' in x for x in pb))
    ctl('cplcheck flags a registered md5 other than the one expected', CC.check(FIX, 'cplc', '1' * 32, out=lambda *a: None) != [])
finally:
    shutil.rmtree(tmp)

# one pass (both, NAME cpl) writes what couplings and bulk write apart, value for value
if 'cpl' in XN:
    neq = 0; nv = 0
    for f in sorted(glob.glob(os.path.join(FIX, 'store', 'L??', 'c?????.cpl.npz'))):
        A = np.load(f)
        for part in ('cplc', 'cplb'):
            P_ = np.load(f[:-8] + '.' + part + '.npz')
            for k in P_.files:
                if k in ('meta', 'cpl_cpu', 'cpl_mmax'):
                    continue
                nv += 1; neq += not np.array_equal(A[k], P_[k])
    chk('both (one pass) equals couplings and bulk run apart, %d arrays compared exactly' % nv, neq == 0 and nv > 0, '%d differ' % neq)

# ---------------------------------------------------------------- 8. K_rec^r at h = 0 is nondecreasing in |T|^-2 and 1/lambda_M
K2 = lambda a, b: a + 2 * b + np.sqrt(a * a - a * b + 4 * b * b)
a = np.geomspace(1e-3, 1e3, 60)
A, B = np.meshgrid(a, a, indexing='ij'); V = K2(A, B)
chk('K_rec^r (h = 0) closed form nondecreasing in a = |T|^-2 and b = 1/lambda_M on a 60 x 60 grid',
    np.all(np.diff(V, axis=0) >= 0) and np.all(np.diff(V, axis=1) >= 0))
Kb = lambda a, b: np.sqrt(a * a - a * b + 4 * b * b) - b
Vb = Kb(A, B)
ctl('a form decreasing in b (sqrt(a^2 - ab + 4b^2) - b) is caught by the same check', not (np.all(np.diff(Vb, axis=0) >= 0) and np.all(np.diff(Vb, axis=1) >= 0)))

print('selftest: %d checks, %d failed' % (len(RES), RES.count(False)))
sys.exit(0 if all(RES) else 1)
