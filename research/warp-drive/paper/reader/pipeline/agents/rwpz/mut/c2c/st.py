"""WP-Z selftest: every claim of the WP-Z report, each with a negative control that must fail.
usage: python3 wpz_selftest.py   (exit 0 iff every check passes; about half a CPU-minute, under 1 GB)

Claims checked:
  C1  seedr.py's three functions are prodbg.py's (lines 596-650) verbatim; a one-character change is caught.
  C2  seedr's TMK seed radius (seed_tmk, seed_jets) encloses the float seed (sources.seed: R, R_u, R_v) on thin cells,
      has no x-dependence, and does not enclose the approximant's R where the two differ.
  C3  the float evaluator's weights (WPE's dump, case 1S) are the seed-radius weights, not the approximant's.
  C4  div Z (FLOAT): the covariant divergence from the Christoffels equals the remark's formula for the (u, v) weights;
      for the old weights it differs by exactly b d_x zb, which is not zero.
  C5  div Z (Ball): cpl.py's own C.cov trace minus the remark's formula (BJet) contains 0 on a cell for the (u, v)
      weights and excludes 0 for the old ones.
  C6  the fixed cpl.py's bulk enclosures hold the fixed bfloat at the 27 points of a 2^-12 cell (1S); the same
      enclosures miss the old weights' floats there.
  C7  the fixed cpl.py's lower ends of E_o, E_i hold WPE's dump at a node (1S, x = 0.995) and the old ones lie above it.
  C8  G0's level-0 objective L0 at final3's parameters with the (u, v) weights reproduces final3's stored L0 (seed 1,
      u* = -2.00 and -1.10); the same computation with k_o moved by 0.01 does not (the check is not vacuous).
  C9  PORT-B's fixed files differ from the originals only in the weights' log R line; wz.logR('approx') is the original
      expression; the seed branch encloses log R_s.
  C10 cplmod.py's PIN holds every pinned file of the fixed tree; a PIN naming another md5 is refused.
  C11 the re-run records: WPF's four cases have the old W cell and query-level cell counts, W-L2's two finals the old
      covers, W cell and covq cells, with W changes of at most 1.1e-6 (WPF) and 3e-7 (W-L2, every stage) decades; the
      same comparison against another case's record fails.
  C12 the joint run: every W of spec_wpz.json is the rounded-up W of its source (a re-run record, or W-L2's W plus the
      measured shift); out_wpz.json has W-L2's pins, bindings and printed margins in all 33 entries; H re-run here on
      the rule row reproduces them; the same row with W raised by 0.002 decades lowers its pin."""
import sys, os, json, hashlib, difflib, itertools, importlib.util
import numpy as np
S_ = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
CODE = os.path.join(S_, 'rwpz', 'mut', 'c2c', 'code')
G0R = os.path.join(CODE, '..', 'ref', 'mex', 'g0')
sys.path.insert(0, CODE)
import cpl, seedr as SR, bfloat as BF
import tmk as TK, bjet as BJ, cells as CL
TK.set_order(3)
sys.path.insert(0, G0R)
import sources as SRC
RES = []


def chk(name, ok, detail=''):
    RES.append(bool(ok))
    print('%s  %s%s' % ('PASS' if ok else 'FAIL', name, ('  [' + detail + ']') if detail else ''), flush=True)


def ctl(name, failed, detail=''):
    chk('negative control: ' + name, failed, detail)


G24 = 2.0 ** -24
def nodes(n): return np.cos(np.pi * np.arange(n) / (n - 1))[::-1]
def gauss(n): return np.cos(np.pi * (np.arange(n) + 0.5) / n)[::-1]
def box(c, k): return np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c]])
def snap(c): return np.round(np.array(c) / G24) * G24


# ---------------------------------------------------------------- C1 verbatim copy
src = open(os.path.join(CODE, 'prodbg.py')).read().splitlines(keepends=True)[595:650]
mine = open(os.path.join(CODE, 'seedr.py')).read()
body = mine[mine.index('def _Gfun'):]
chk('C1 seedr.py functions = prodbg.py lines 596-650 verbatim (prodbg md5 %s)' % hashlib.md5(open(os.path.join(CODE, 'prodbg.py'), 'rb').read()).hexdigest()[:8],
    body == ''.join(src))
ctl('C1 a one-character change of the copy is caught', body.replace('K + 3', 'K + 2') != ''.join(src))

bg1 = CL.Background(1)
# ---------------------------------------------------------------- C3 the evaluator's weights
Z = np.load(os.path.join(S_, 'wpe', 'ev', 'wpe_s1_4_-1.1_1e-06.npz'))
par = cpl.case_par('1S'); k_i, k_o, e_i, e_o, l_v, l_u = par
C = np.load(os.path.join(CODE, 'g0', 'appC_R528_264_40_48.npz')); ch = SRC.Chart(-10.0, -1.1, 0.5, 3.5)
F, U, V, X = SRC.approx_from_cheb({k: C[k] for k in C.files}, ch, nodes(48), nodes(37), gauss(15), 1)
iu = np.nonzero(U[:, 0, 0] <= -1.1 + 1e-9)[0]
Ur, Vr = U[iu], V[iu]
Rs = SRC.seed(Ur, Vr, X[iu], 1)['R'].val; Ra = F['R'].val[iu]
zbs = np.exp(k_o) * Rs ** (-e_o) * np.exp(-l_u * (Ur + 10)); zba = np.exp(k_o) * Ra ** (-e_o) * np.exp(-l_u * (Ur + 10))
zbd = (Z['Eo4'][:, 3] / (2 * Z['O2'])).reshape(Ur.shape)
ds, da = float(np.max(np.abs(zbd / zbs - 1))), float(np.max(np.abs(zbd / zba - 1)))
chk('C3 WPE dump (1S) zb = seed-radius zb at all %d nodes (max rel %.1e)' % (zbd.size, ds), ds < 1e-14)
ctl('C3 the approximant-radius zb does not match the dump (max rel %.3f)' % da, da > 1e-3)

tn, sn, xn = nodes(48), nodes(37), gauss(15)
sh = (len(iu), 37, 15)
n = int(np.argmax(np.abs((Ra / Rs) ** (-e_o) - 1)))
i, j, l = np.unravel_index(n, sh)
PMAX = tuple(float(v_) for v_ in snap((tn[iu[i]], sn[j], xn[l])))      # the 1S node where the old and new zb differ most
print('      (1S node of largest weight change: (t, sigma, x) = (%.6f, %.6f, %.6f), R/R_s = %.5f)' % (PMAX + (float((Ra / Rs).ravel()[n]),)))

# ---------------------------------------------------------------- C2 seed radius enclosure
okc, dx_ok, miss_app = True, True, False
first = True
for p in [PMAX, (-0.03, -0.27, -0.9), (0.5, 0.9, 0.3)]:
    c = snap(p)
    F, Ut, Vt, Xt, rho = cpl.jets_rho(bg1, box(c, 20), 'A' if c[2] < 0 else 'B', 4)
    uj = BJ.BJet.var(0, Ut, 4)
    Rj = SR.seed_jets(Ut, Vt, uj, 4)[0]
    U0, V0 = float(Ut.c[0][0]), float(Vt.c[0][0])
    Rf = SRC.seed(np.array([[[U0]]]), np.array([[[V0]]]), np.array([[[c[2]]]]), 2)['R']
    for a, fv in (((0, 0, 0), Rf.val.ravel()[0]), ((1, 0, 0), Rf.deriv_value((1, 0, 0)).ravel()[0]), ((0, 1, 0), Rf.deriv_value((0, 1, 0)).ravel()[0])):
        t = Rj.deriv_value(a)
        lo, hi = float(t.lower()[0]), float(t.upper()[0])
        okc &= lo - 1e-12 * abs(fv) <= fv <= hi + 1e-12 * abs(fv)
    t = Rj.deriv_value((0, 0, 1)); dx_ok &= bool(np.all(t.c == 0.0) and np.all(t.rad == 0.0))     # (lower()/upper() print the TMK floor +-2e-300)
    Ra = F['R'].c[0]
    if first and not (float(Ra.upper()[0]) >= float(Rj.c[0].lower()[0]) and float(Ra.lower()[0]) <= float(Rj.c[0].upper()[0])):
        miss_app = True
    first = False
chk('C2 seed_jets encloses sources.seed (R, R_u, R_v; to 1e-12 rel. for the float centre) on 2^-20 cells at 3 points', okc)
chk('C2 the seed radius jet has d_x R = 0 exactly (every coefficient and radius 0)', dx_ok)
t = F['R'].deriv_value((0, 0, 1))
ctl('C2 the approximant R jet has d_x R != 0 on the same cell', not (np.all(t.c == 0.0) and np.all(t.rad == 0.0)))
ctl('C2 the seed radius enclosure does not hold the approximant R at that 1S node', miss_app)

# ---------------------------------------------------------------- C4 div Z, FLOAT
PTS = [('1A', (-0.03, -0.27, -0.9)), ('1S', (0.744248, 0.417567, -0.5)), ('2A', (-0.819645, -0.248, -0.5))]
ok4, bad4 = True, True
for case, p in PTS:
    g = BF.geometry(int(case[0]), [p])[0]
    rem, cov, xt = BF.divz(g, BF.par_of(case), 'seed')
    ok4 &= abs(cov - rem) <= 1e-14 * max(abs(cov), 1.0) and xt == 0.0
    rem, cov, xt = BF.divz(g, BF.par_of(case), 'approx')
    bad4 &= abs(cov - rem) > 1e-11 * max(abs(cov), 1e-300) and abs((cov - rem) - xt) <= 1e-14 * max(abs(cov), 1.0)
chk('C4 covariant div Z (Christoffels) = remark formula for the (u, v) weights at 3 points (1e-14)', ok4)
ctl('C4 old weights: covariant - remark = b d_x zb != 0 at the same points', bad4)

# ---------------------------------------------------------------- C5 div Z, Ball, cpl's own divergence
def remark(F, Ut, Vt, Xt, case, w, N=4):
    uj = BJ.BJet.var(0, Ut, N); vj = BJ.BJet.var(1, Vt, N); xj = BJ.BJet.var(2, Xt, N)
    Rj = SR.seed_jets(Ut, Vt, uj, N)[0] if w == 'seed' else F['R']
    k_i, k_o, e_i, e_o, l_v, l_u = cpl.case_par(case)
    lR = Rj.log()
    zj = (lR * (-e_i) + vj * (-l_v) + 0.5 * l_v + k_i).exp(); zbj = (lR * (-e_o) + uj * (-l_u) + (-10.0 * l_u) + k_o).exp()
    L = F['W'] * 2.0 + F['R'].log() * 3.0; b = (1.0 - xj * xj) * F['s']
    return (zj.trunc(N - 1) * L.d(1) + zbj.trunc(N - 1) * (L.d(0) + b.d(2) + b.trunc(N - 1) * L.d(2)) + zj.d(1) + zbj.d(0)).c[0]


c = snap((0.744248, 0.417567, -0.5)); bx = box(c, 16)
F, Ut, Vt, Xt, rho = cpl.jets_rho(bg1, bx, 'A', 4)
D = {}
for w in ('seed', 'approx'):
    cpl.WEIGHTS = w; cpl.TRACE = []
    cpl.side_quantities(bg1, bx, 'A', ['1S'], N=4, want=('B',))
    d_ = cpl.TRACE[0]['divZ'] - remark(F, Ut, Vt, Xt, '1S', w)
    D[w] = (float(d_.lower()[0]), float(d_.upper()[0]))
cpl.WEIGHTS = 'seed'; cpl.TRACE = None
chk('C5 cpl divZ - remark contains 0 for the (u, v) weights (1S, 2^-16): [%.2e, %.2e]' % D['seed'], D['seed'][0] <= 0 <= D['seed'][1] and D['seed'][1] - D['seed'][0] < 1e-10)
ctl('C5 old weights: cpl divZ - remark excludes 0: [%.4e, %.4e]' % D['approx'], not (D['approx'][0] <= 0 <= D['approx'][1]))

# ---------------------------------------------------------------- C6 bulk enclosures against bfloat
c = snap((0.7442479729652405, 0.41756701469421387, -0.5)); k = 12; d = 0.9 * 2.0 ** -k
pts = [tuple(c + d * np.array(s)) for s in itertools.product((-1, 0, 1), repeat=3)]
r = cpl.cell_quantities(bg1, box(c, k), ['1S'], N=4, want=('B',))
fn, fo = BF.run(1, pts, ['1S'], weights='seed'), BF.run(1, pts, ['1S'], weights='approx')
hold = True; miss = 0
for key in [kk for kk in fn[0] if kk.startswith('B_') and 'noxterm' not in kk]:
    hold &= r[key][0] >= max(p[key] for p in fn); miss += r[key][0] < max(p[key] for p in fo)
for key in ('Eo_3_1S', 'Ei_3_1S'):
    hold &= r[key][0] <= min(p[key] for p in fn); miss += r[key][0] > min(p[key] for p in fo)
chk('C6 fixed cpl bulk enclosures (10 B, Eo_3, Ei_3) hold the fixed bfloat at 27 points (1S, 2^-12)', hold)
ctl('C6 the same enclosures miss the old weights\' floats (%d of 12 miss)' % miss, miss > 0)

# ---------------------------------------------------------------- C7 E lower ends against WPE's dump
c = np.array(PMAX)
q = {}
for w in ('seed', 'approx'):
    cpl.WEIGHTS = w
    q[w] = cpl.cell_quantities(bg1, box(c, 16), ['1S'], N=4, want=('B',))
cpl.WEIGHTS = 'seed'
eo, ei = float(Z['Eo4'][n, 3]), float(Z['Ei4'][n, 3])
chk('C7 new Eo_3, Ei_3 lower ends <= WPE dump at the node of largest weight change (x = %.3f), within 1e-4' % c[2],
    q['seed']['Eo_3_1S'][0] <= eo and q['seed']['Ei_3_1S'][0] <= ei and q['seed']['Eo_3_1S'][0] > eo * (1 - 1e-4))
ctl('C7 the old lower end of Eo_3 lies above the dump value (by %.1f %%)' % (100 * (q['approx']['Eo_3_1S'][0] / eo - 1)),
    q['approx']['Eo_3_1S'][0] > eo)

# ---------------------------------------------------------------- C8 L0 reproduction
G0 = os.path.join(S_, 'g0')
sys.path.insert(0, G0)
import lemmaF as LF, drive0 as D0, final as FN
C = np.load(os.path.join(CODE, 'g0', 'appC_R528_264_40_48.npz'))
F, U, V, X = SRC.approx_from_cheb({k_: C[k_] for k_ in C.files}, ch, nodes(48), nodes(37), gauss(15), 3)
geo_all = LF.pointwise(F, U, V, X, N=2, full=True)
Fs = SRC.seed(U, V, X, 2)
J = json.load(open(os.path.join(G0, 'final3_s1.json')))
u = U[:, 0, 0]; v = V[0, :, 0]


def L0(ust, p):
    iu_ = np.nonzero(u <= ust + 1e-9)[0]; jv = np.arange(len(v)); sl = np.ix_(iu_, jv)
    geo = FN.restrict(geo_all, iu_, jv)
    Rs_, Rsv, Rsu = Fs['R'].val[sl], Fs['R'].deriv_value((0, 1, 0))[sl], Fs['R'].deriv_value((1, 0, 0))[sl]
    zL, zLb = D0.weights(p, U[sl], V[sl], Rs_); k_i, k_o, e_i, e_o, l_v, l_u = p
    BV, Eo, Ei = LF.assemble(geo, zL.ravel(), zLb.ravel(), (zL * (-e_i * Rsv / Rs_ - l_v)).ravel(), (zLb * (-e_o * Rsu / Rs_ - l_u)).ravel(), full=False)
    ar = LF.ray_rates(BV, Eo, Ei, D0.TS).reshape((len(D0.TS),) + U[sl].shape).max(axis=3)
    a_o, a_i, A, B = LF.lp_rates(ar, D0.TS, u[iu_], v)
    return (A + B) / np.log(10) + np.log10(2)


ok8 = True; bad8 = True
for ust in (-2.0, -1.1):
    key = '%.2f' % ust; p = np.array(J[key]['par'])
    ok8 &= L0(ust, p) == J[key]['L0']
    p2 = p.copy(); p2[1] += 0.01
    bad8 &= L0(ust, p2) != J[key]['L0']
chk('C8 L0 at final3_s1 parameters with the (u, v) weights = final3 stored L0 exactly (u* = -2.00, -1.10)', ok8)
ctl('C8 k_o + 0.01 gives another L0', bad8)

# ---------------------------------------------------------------- C9 PORT-B patch
ok9 = True
for tree_new, tree_old, files in ((os.path.join(S_, 'wpz', 'wpf', 'pb'), os.path.join(S_, 'wpf', 'pb'), ('cs.py', 'cs3.py', 'portrun.py', 'entry_pi2.py')),
                                  (os.path.join(S_, 'wpz', 'wl2', 'code'), os.path.join(S_, 'wl2', 'code'), ('wdzeta.py', 'wdingr.py', 'pb/cs.py', 'pb/cs3.py', 'pb/portrun.py', 'pb/entry_pi2.py'))):
    for f in files:
        a = open(os.path.join(tree_old, f)).read().splitlines(); b = open(os.path.join(tree_new, f)).read().splitlines()
        dl = [x for x in difflib.unified_diff(a, b, lineterm='', n=0) if x[:1] in '+-' and not x.startswith(('+++', '---'))]
        rem_ = [x for x in dl if x.startswith('-')]; add_ = [x for x in dl if x.startswith('+')]
        ok9 &= len(rem_) == len(add_) and all('lR = ' in x and ('Rr.log()' in x or "S['R'].log()" in x) for x in rem_) \
            and all("__import__('wz').logR(" in x for x in add_)
chk('C9 the fixed PORT-B / W-L2 files differ from the originals only in the log R line (10 files)', ok9)
spec = importlib.util.spec_from_file_location('wz_t', os.path.join(S_, 'wpz', 'wpf', 'pb', 'wz.py'))
WZ = importlib.util.module_from_spec(spec); spec.loader.exec_module(WZ)
F, (Ut, Vt, Xt) = __import__('cells3').cell_jets_tmk_shared(bg1, box(np.array(PMAX), 12), 1)
Rr = F['R'].c[0]
WZ.WEIGHTS = 'approx'; la = WZ.logR(Rr, Ut, Vt); lo_ = Rr.log()
WZ.WEIGHTS = 'seed'; ls = WZ.logR(Rr, Ut, Vt)
U0, V0 = float(Ut.c[0][0]), float(Vt.c[0][0])
lsf = float(np.log(SRC.seed(np.array([[[U0]]]), np.array([[[V0]]]), np.array([[[0.0]]]), 1)['R'].val.ravel()[0]))
chk("C9 wz.logR('approx') is Rr.log() bit for bit", np.array_equal(la.c, lo_.c) and np.array_equal(la.rad, lo_.rad))
chk("C9 wz.logR('seed') encloses log R_s at the cell centre", float(ls.lower()[0]) <= lsf <= float(ls.upper()[0]))
ctl("C9 the old log R (approximant) does not enclose log R_s there", not (float(lo_.lower()[0]) <= lsf <= float(lo_.upper()[0])))

# ---------------------------------------------------------------- C10 pins
import re, ast
s = open(os.path.join(CODE, 'cplmod.py')).read()
PIN = ast.literal_eval(re.search(r'PIN = (\{[^\n]*\})', s).group(1))
good = all(hashlib.md5(open(os.path.join(CODE, rel), 'rb').read()).hexdigest() == m for rel, m in PIN.items())
chk('C10 cplmod PIN holds all %d pinned files (cpl.py %s, seedr.py %s)' % (len(PIN), PIN['cpl.py'][:8], PIN['seedr.py'][:8]), good and 'seedr.py' in PIN)
PIN2 = dict(PIN, **{'cpl.py': '39db23ad7f7c34be9c487ed82f1c7a49'})
ctl('C10 a PIN naming the old cpl.py md5 does not hold', not all(hashlib.md5(open(os.path.join(CODE, rel), 'rb').read()).hexdigest() == m for rel, m in PIN2.items()))

# ---------------------------------------------------------------- C11 the re-run records
import math
WZ_, WO_ = os.path.join(S_, 'wpz'), S_


def jl(*a):
    return json.load(open(os.path.join(*a)))


ok11, bad11 = True, False
for c in ('s1_A', 's2_A', 's1_S', 's2_S'):
    n_, o_ = jl(WZ_, 'wpf', 'out', 'wpfrun_%s.json' % c), jl(WO_, 'wpf', 'out', 'wpfrun_%s.json' % c)
    ok11 &= n_['at_W_box'] == o_['at_W_box'] and [q['cells'] for q in n_['query_levels']] == [q['cells'] for q in o_['query_levels']] and max(abs(n_['log10W'][k] - o_['log10W'][k]) for k in o_['log10W']) <= 1.1e-6
o2 = jl(WO_, 'wpf', 'out', 'wpfrun_s1_A.json'); n2 = jl(WZ_, 'wpf', 'out', 'wpfrun_s2_A.json')
bad11 |= not (n2['at_W_box'] == o2['at_W_box'] and max(abs(n2['log10W'][k] - o2['log10W'][k]) for k in o2['log10W']) <= 1.1e-6)
for t in ('ad_wpf', 'ad_rc7cr'):
    n_, o_ = jl(WZ_, 'wl2', 'code', 'out', 'wdv_%s.json' % t), jl(WO_, 'wl2', 'code', 'out', 'wdv_%s.json' % t)
    st = [(n_['query']['log10W'], o_['query']['log10W'])] + [(a['log10W'], b['log10W']) for a, b in zip(n_['ref'], o_['ref'])] + \
         [(n_['deep']['log10W'], o_['deep']['log10W']), (n_['final_covq']['log10W'], o_['final_covq']['log10W'])]
    ok11 &= all(abs(a - b) <= 3e-7 for a, b in st) and [r['cover'] for r in n_['ref']] == [r['cover'] for r in o_['ref']] \
        and n_['deep']['at_W_box'] == o_['deep']['at_W_box'] and n_['final_covq']['cells'] == o_['final_covq']['cells']
nx, ox = jl(WZ_, 'wl2', 'code', 'out', 'wdv_ad_rc7cr.json'), jl(WO_, 'wl2', 'code', 'out', 'wdv_ad_wpf.json')
bad11 |= not abs(nx['final_covq']['log10W'] - ox['final_covq']['log10W']) <= 3e-7
chk('C11 re-run records: WPF same W cell and query-level cell counts, W-L2 same covers, W cell and covq cells; W changes <= 1.1e-6 (WPF), <= 3e-7 (W-L2, every stage)', ok11)
ctl('C11 the same comparison against another case\'s record fails (WPF 2A vs 1A, W-L2 rc7cr vs wpf)', bad11)

# ---------------------------------------------------------------- C12 the joint run
H_ = os.path.join(WZ_, 'wl2', 'h')
sys.path.insert(0, H_)
import jointH as JH


def up6(w):
    return math.ceil(w * 1e6 - 1e-9) / 1e6


STG = {'covq': 'final_covq', 'deep query': 'deep'}
spw, sp0 = jl(H_, 'spec_wpz.json'), jl(H_, 'spec_final.json')
ok12 = len(spw) == len(sp0)
for a, b in zip(spw, sp0):
    if b.get('W') is None:
        ok12 &= a.get('W') is None
        continue
    fn = os.path.join(WZ_, 'wl2', 'code', 'out', 'wdv_%s.json' % b['W_tag'])
    if os.path.exists(fn):
        ok12 &= a['W'] == up6(jl(fn)[STG[b['W_stage']]]['log10W']) and a['W_how'] == 'computed'
    else:
        ok12 &= a['W'] == up6(a['W_unrounded']) and abs(a['W_unrounded'] - a['W_old_unrounded']) <= 3e-7 and a['W_how'].startswith('estimated')
ow, o0 = jl(H_, 'out_wpz.json'), jl(H_, 'out_final.json')


def key(x):
    return (x['pin_rho_t'], x['pin_f'], x['by_eps'], x['admissible'], x['A1_at_targets'], x['F1_rows'],
            math.floor(x.get('margin21', 0) * 1e4 + 1e-9), math.floor(x.get('margin21_allow', 0) * 1e4 + 1e-9))


ok12b = len(ow) == len(o0) == 33 and all(key(a[k]) == key(b[k]) for a, b in zip(ow, o0) for k in ('own_split', 'swept'))
rr = [e for e in spw if e['name'] == 'rule row (RC7cr th .75 x .17), ev'][0]
r1 = JH.one(rr)
rr2 = dict(rr, W=rr['W'] + 0.002); r2 = JH.one(rr2)
o_rr = [e for e in o0 if e['name'] == rr['name']][0]
chk('C12 spec_wpz W = rounded-up W of each source (computed: the re-run record; estimated: W-L2 + measured shift)', ok12)
chk('C12 out_wpz.json: W-L2\'s pins, bindings, A1, F1 and printed margins in all 33 entries (own split, swept)', ok12b)
chk('C12 H re-run on the rule row (W %.6f) reproduces W-L2\'s pins (%.2f, %.2f), margin %.4f' % (rr['W'], r1['own_split']['pin_rho_t'], r1['own_split']['pin_f'], r1['own_split']['margin21']),
    key(r1['own_split']) == key(o_rr['own_split']) and key(r1['swept']) == key(o_rr['swept']))
ctl('C12 the rule row with W + 0.002 decades: pin_rho_t %.2f, below W-L2\'s %.2f' % (r2['own_split']['pin_rho_t'], o_rr['own_split']['pin_rho_t']),
    r2['own_split']['pin_rho_t'] < o_rr['own_split']['pin_rho_t'])

print('WP-Z selftest: %d checks, %d passed' % (len(RES), sum(RES)))
sys.exit(0 if all(RES) else 1)
