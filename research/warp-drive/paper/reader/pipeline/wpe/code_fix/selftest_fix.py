"""WPE R2 selftest (no dump needed): the certificate, the interval Cholesky, the recursion, and the negative controls.
Exit 1 on any failure."""
import sys, math, numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpe/code_fix')
from ratetest import *
from provider import GridFloatProvider
from phi import PLRate
rng = np.random.default_rng(20261206)
FAIL = []
def check(name, ok, info=''):
    print('%-62s %s %s' % (name, 'PASS' if ok else 'FAIL', info)); (None if ok else FAIL.append(name))

# 1. certificate against eigh on random Metzler matrices (n = 20), scaled to lambda_max in [0.9, 1.1]
worst_lo, worst_hi = 0.0, 0.0
for t in range(400):
    n = 20; M = rng.random((n, n)) * (rng.random((n, n)) < 0.3); M = M + M.T
    M[np.arange(n), np.arange(n)] = rng.normal(0, 1, n)
    D = rng.random(n) + 0.1
    s = 1 / np.sqrt(D); lam_e = np.linalg.eigvalsh(s[:, None] * M * s[None, :])[-1]
    M = M / lam_e * rng.uniform(0.9, 1.1); lam_e = np.linalg.eigvalsh(s[:, None] * M * s[None, :])[-1]
    lc = float(certify(M[None], D[None])[0])
    worst_lo = min(worst_lo, (lc - lam_e) / lam_e); worst_hi = max(worst_hi, (lc - lam_e) / lam_e)
check('certificate >= lambda_max (400 random Metzler 20x20)', worst_lo >= -1e-13, 'min rel %.1e' % worst_lo)
check('certificate == lambda_max at the Perron vector (rel 1e-8)', worst_hi <= 1e-8, 'max rel %.1e' % worst_hi)

# 2. negative control: not PSD must fail, PSD must pass (certificate and interval Cholesky)
n = 20; M = rng.random((n, n)) * (rng.random((n, n)) < 0.3); M = M + M.T; M[np.arange(n), np.arange(n)] = rng.normal(0, 1, n)
D = rng.random(n) + 0.1; s = 1 / np.sqrt(D); lam_e = np.linalg.eigvalsh(s[:, None] * M * s[None, :])[-1]
for f, want in ((1.001, False), (1.00001, False), (0.999, True), (0.99999, True)):
    Mf = M / lam_e * f
    lc = float(certify(Mf[None], D[None])[0]); ch = bool(chol_iv(Mf[None], D[None])[0])
    U = np.diag(D) - Mf; mineig = np.linalg.eigvalsh(U)[0]
    check('lambda %.5f: PSD=%s -> certificate %s, Cholesky %s' % (f, want, lc <= 1, ch), (lc <= 1) == want and ch == want,
          'cert %.7f, min eig of U %.2e' % (lc, mineig))
# a 2x2 non-PSD Z-matrix written out
M2 = np.array([[1.0, 2.0], [2.0, 1.0]]); D2 = np.array([2.0, 2.0])        # U = [[1, -2], [-2, 1]], eigenvalues 3, -1
check('2x2: U = [[1,-2],[-2,1]] (not PSD) fails both', certify(M2[None], D2[None])[0] > 1 and not chol_iv(M2[None], D2[None])[0])
D3 = np.array([3.0, 3.0])                                                     # U = [[2,-2],[-2,2]]: PSD, singular
lb = certify(M2[None], D3[None])[0]
check('2x2: U = [[2,-2],[-2,2]] (PSD, singular, margin 0): lam = 1 to rounding, not certified', abs(lb - 1) <= 4e-16 * 4 and lb > 1,
      'lam %.17g; outward rounding cannot certify a margin of 0, as it should not (Cholesky: %s)' % (lb, chol_iv(M2[None], D3[None])[0]))

# 3. the recursion, N = 2, against the formula written out by hand
names = {'M_0_0', 'M_0_1', 'M_0_2', 'M_1_0', 'M_1_1', 'M_1_2', 'FD_0', 'FY_0', 'FD_1', 'FY_1', 'H_0', 'H_1'}
vals = {k: rng.random((5, 3)) for k in names}
Cx = couplings_up(lambda k: vals[k], 2, names)
M0 = np.stack([vals['M_0_0'], vals['M_0_1'], vals['M_0_2'], 0 * vals['H_0']], -1); M1 = np.stack([vals['M_1_0'], vals['M_1_1'], vals['M_1_2'], 0 * vals['H_0']], -1)
r2 = 1 / math.sqrt(2)
F0 = np.stack([r2 * vals['FD_0'], r2 * vals['FD_0'], vals['FD_0'], vals['FY_0']], -1); F1 = np.stack([r2 * vals['FD_1'], r2 * vals['FD_1'], vals['FD_1'], vals['FY_1']], -1)
H0 = vals['H_0'][..., None]
ref = {(1, 1): M0, (1, 0): F0, (2, 2): 2 * M0, (2, 1): 2 * F0 + M1 + 2 * H0 * M0, (2, 0): F1 + 2 * H0 * F0}
err = max(np.max(np.abs(Cx[j][jj] - r) / np.maximum(r, 1e-300)) for (j, jj), r in ref.items())
low = min(np.min(Cx[j][jj] - r) for (j, jj), r in ref.items())
check('recursion N = 2 = the hand formula (rounded up, rel 1e-14)', err < 1e-14 and low >= 0, 'max rel %.1e, min diff %.1e' % (err, low))
check('C^Xi_(00k) = 0 and C^Xi_(jj) = j M_(0,k) at j = 1, 2', np.all(Cx[0][0] == 0) and np.allclose(Cx[2][2], 2 * M0))

# 4. a synthetic problem on a small grid through the provider: admissible with 2 % margin; a planted rate drop and a planted
#    coupling must be caught where they are planted, and nowhere else
uu = np.linspace(-10.0, -2.0, 9); vv = np.linspace(0.5, 3.5, 7); nx = 3
U, V = np.meshgrid(uu, vv, indexing='ij')
ao = 1.0 + 0.1 * (uu + 10); ai = 0.5 + 0.2 * (vv - 0.5)
def synth(N, gam):
    A = {}
    Om2 = np.ones((len(uu), len(vv), nx)); c = 0.5 * Om2
    Eo = [c * Om2, 0 * Om2, c * Om2, 2 * Om2 * 0.3]; Ei = [0 * Om2, Om2, Om2, 2 * Om2 * 0.4]
    for k in range(4):
        A['Eo_%d' % k] = Eo[k]; A['Ei_%d' % k] = Ei[k]
    A['sqcO3'] = np.sqrt(c) * Om2 ** 1.5
    # B: diagonal at 98 % of the smallest diagonal the rates give anywhere in the cell around, small couplings among blocks
    for k in range(4):
        for l in range(k, 4):
            A['B_%d_%d' % (k, l)] = (0.02 if k != l else 0.0) * Om2
    for m in range(N):
        for k in range(3):
            A['M_%d_%d' % (m, k)] = gam * 0.01 * Om2
        A['FD_%d' % m] = gam * 0.01 * Om2; A['FY_%d' % m] = gam * 0.01 * Om2; A['H_%d' % m] = 0.1 * Om2
    return A
def run(A, ao_, ai_, N, target=1.0, dmax=3):
    P = GridFloatProvider(uu, vv, A, {}, (PLRate(uu, ao_, -10), PLRate(vv, ai_, 0.5)), leaf='nodes')
    T = RateTest(P, N, Fr(1, 10 ** 5), Fr(0), Fr(0), Fr(-2))
    C, _ = grid_cells(T.dom, uu, vv)
    return T, C, T.cover(C, range(len(C)), target=target, dmax=dmax, chol=True)
for N in (0, 1):
    A = synth(N, 1.0)
    # set the diagonal of B so that lambda_max is about 0.98 at the rates' lower envelope in every cell
    P0 = GridFloatProvider(uu, vv, A, {}, (PLRate(uu, ao, -10), PLRate(vv, ai, 0.5)))
    T0 = RateTest(P0, N, Fr(1, 10 ** 5), Fr(0), Fr(0), Fr(-2))
    lo_ao = ao.min(); lo_ai = ai.min()
    for k, (eo, ei) in enumerate(((0.5, 0), (0, 1), (0.5, 1), (0.6, 0.8))):
        A['B_%d_%d' % (k, k)] = (0.80 * (lo_ao * eo + lo_ai * ei) - 0.1) * np.ones((len(uu), len(vv), nx))
    T, C, r = run(A, ao, ai, N)
    base_max = float(r['lam'].max())
    check('synthetic N=%d: admissible, every cell passes (cert and Cholesky)' % N, base_max <= 1 and bool(np.all(r['chol'])), 'max lam %.4f' % base_max)
    # planted rate drop: a_o at node 4 down to 10 %
    ao2 = ao.copy(); ao2[4] *= 0.1
    T, C, r2_ = run(A, ao2, ai, N, dmax=0)
    bad = [C.u0[i] for i, l in zip(r2_['leaves'], r2_['lam']) if l > 1]
    ok = len(bad) > 0 and all(uu[3] - 0.3 <= b <= uu[4] + 1e-12 for b in bad)
    check('synthetic N=%d: planted rate drop at u = %.1f caught there only' % (N, uu[4]), ok, '%d cells fail, u0 in %s' % (len(bad), sorted(set(bad))))
    # planted bulk entry: B_0_2 at one node x 40
    A2 = {k: v.copy() for k, v in A.items()}; A2['B_0_2'][6, 2, 1] *= 40
    T, C, r3_ = run(A2, ao, ai, N, dmax=0)
    bad = [(C.u0[i], C.v0[i]) for i, l in zip(r3_['leaves'], r3_['lam']) if l > 1]
    ok = len(bad) > 0 and all(abs(b[0] - uu[6]) < 1.01 * (uu[1] - uu[0]) and abs(b[1] - vv[2]) < 1.01 * (vv[1] - vv[0]) for b in bad)
    check('synthetic N=%d: planted bulk entry at (u, v) = (%.1f, %.1f) caught there only' % (N, uu[6], vv[2]), ok, '%d cells fail' % len(bad))
    if N == 1:
        A3 = synth(N, 1.0); [A3.__setitem__(k, A[k]) for k in A if k.startswith('B_')]
        A3['M_0_0'][3, 3, 0] *= 3000
        T, C, r4_ = run(A3, ao, ai, N, dmax=0)
        bad = [(C.u0[i], C.v0[i]) for i, l in zip(r4_['leaves'], r4_['lam']) if l > 1]
        ok = len(bad) > 0 and all(abs(b[0] - uu[3]) < 1.01 * (uu[1] - uu[0]) and abs(b[1] - vv[3]) < 1.01 * (vv[1] - vv[0]) for b in bad)
        check('synthetic N=1: planted coupling M_(0,+) x 3000 at one node caught there only', ok, '%d cells fail' % len(bad))
# 5. positive off-diagonal entry refused
try:
    mbar(lambda k: (-np.ones((1, 1)) if k == 'B_0_1' else np.ones((1, 1))), 0, set(), Fr(1, 10 ** 5)); refused = False
except AssertionError:
    refused = True
check('a negative off-diagonal upper bound of B is refused', refused)
# 6. (R-WPE) the rate minimum over an exact tau-range that is not binary64: [1/3, 2/3] for a = 1 - tau on [0, 1]
import types
r_ = PLRate([0, 1], [1, 0], 0)
exact_ = Fr(1, 3)
old_ = r_.rate_min(Fr(1, 3), Fr(2, 3))                       # phi.PLRate.rate_min: floats the ends first
new_ = rate_min_exact(r_, Fr(1, 3), Fr(2, 3))
check('control: PLRate.rate_min over [1/3, 2/3] exceeds the exact minimum', old_ > exact_, '%.17g > 1/3' % float(old_))
check('rate_min_exact over [1/3, 2/3] is the exact minimum 1/3', new_ == exact_)
FakeC = types.SimpleNamespace(t1=[(Fr(1, 3), Fr(2, 3))], t2=[(Fr(1, 3), Fr(2, 3))])
T_ = types.SimpleNamespace(th1=Fr(0), th2=Fr(0), ao=r_, ai=r_)
al_, be_ = RateTest.rates_on(T_, FakeC, [0])
check('RateTest.rates_on: alpha, beta <= the exact minimum', Fr(float(al_[0])) <= exact_ and Fr(float(be_[0])) <= exact_, '%.17g' % al_[0])
print('selftest: %d failure(s)' % len(FAIL)); sys.exit(1 if FAIL else 0)
