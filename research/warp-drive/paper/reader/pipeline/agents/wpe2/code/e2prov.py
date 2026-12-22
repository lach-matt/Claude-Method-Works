"""WP-E2: the provider that hands e2.py's assembled enclosures to WPE's R2 (R-WPE's fixed ratetest, 82f7b04f), with WPE-K's
provider interface (r2/lib/provider.py): names(), cell(name, C, ids) -> slabg.IV of shape (n, n_x), rates().

  names        the upper ends B_k_l (k <= l), sqcO3, M_m_k (m = 0..3, k = 0..2 = p, m, par), F_m_k (k = 0..3 = p, m, par, 0),
               H_m, and the lower ends Eo_k, Ei_k (k = 0..3): adapters.wpe_map's correspondence, the units of WPE-K's
               provider (the same numbers the stub carries at its nodes, as enclosures over the cell piece).
  cell         upper names: IV(0, hi); lower names: IV(lo, +inf).  A cell is found by its binary64 box (u0, u1, v0, v1),
               exactly as slabg.Cells holds it; a cell the assembly does not hold is refused (KeyError), never guessed.
  rates        V0's rates from the cover file (phi.PLRate(ko, ao, -10), PLRate(ki, ai, 1/2)); the margin enters as R2's
               scale = 1.01 s (V0x = V0 x 1.01), alpha_l, beta_l rounded down.
run_r2 refuses an assembly that is not bound to the run (cover md5, engine digest), treats a cell with a non-finite input or a
non-finite lambda as failing (lambda = +inf: R2's certify can return nan from an infinite entry, and nan > 1 is False), and
writes Lxx/r2_s<s>.npz and .json with the bindings."""
import os, sys, json, time, hashlib
from fractions import Fraction as Fr
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TH1 = Fr(0.005612575964083292); TH2 = Fr(3, 100); MU = Fr(1, 10 ** 5); NORD = 4; USTAR = Fr(-2)
EVAL = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpe/ev/wpe_s1_4_-2.0_1e-05.npz'


def _md5(fn):
    h = hashlib.md5()
    with open(fn, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


class E2Provider:
    label = 'PROVED'

    def __init__(self, A, cover, up, lo, label='PROVED'):
        self.A = A; self.up = list(up); self.lo = list(lo); self.label = label
        self.key = {}
        for r, (u0, u1, v0, v1) in enumerate(np.asarray(A['cellbox'], float)):
            self.key[(float(u0), float(u1), float(v0), float(v1))] = r
        assert len(self.key) == len(A['cellbox']), 'two assembled cells share a box'
        from phi import PLRate
        Z = np.load(cover)
        self.R = (PLRate(np.asarray(Z['ko'], float), np.asarray(Z['ao'], float), -10),
                  PLRate(np.asarray(Z['ki'], float), np.asarray(Z['ai'], float), 0.5))

    def names(self):
        return sorted(self.up + self.lo)

    def rows(self, C, ids):
        u0, u1, v0, v1 = C.boxes(ids)
        return np.array([self.key[(float(a), float(b), float(c), float(d))] for a, b, c, d in zip(u0, u1, v0, v1)], np.int64)

    def cell(self, name, C, ids):
        from slabg import IV
        r = self.rows(C, ids)
        v = np.asarray(self.A[name], float)[r]
        if name in self.lo:
            return IV(v, np.full_like(v, np.inf))
        return IV(np.zeros_like(v), v)

    def corners(self, name, C, ids):
        return self.cell(name, C, ids).hi

    def scalar(self, name):
        raise KeyError(name)

    def rates(self):
        return self.R[0], self.R[1], self.label


def run_r2(run, cfg, level, s, blk=250):
    import e2
    slabg, ratetest, _ = e2.r2_modules()
    d = os.path.join(run, e2.lname(level)); fn = os.path.join(d, 'assembled.npz')
    if not e2.complete(fn):
        raise SystemExit('%s missing or damaged' % fn)
    A = np.load(fn); meta = json.loads(str(A['meta']))
    if meta['cover_md5'] != cfg['cover_md5'] or meta['engine_digest'] != cfg['engine_digest']:
        raise SystemExit('%s is not bound to this run' % fn)
    if e2.md5f(cfg['cover']) != cfg['cover_md5']:
        raise SystemExit('the cover file changed: %s' % cfg['cover'])
    if os.path.exists(EVAL):           # th1 of R2's call is the evaluator's chosen pair's (wk.load); check it there
        Z = np.load(EVAL); P = [tuple(p) for p in Z['pairs']]
        ks = [k for k, p in enumerate(P) if abs(p[1] - 0.03) < 1e-12 and abs(p[0] - p[1]) > 1e-12]
        assert ks and Fr(P[ks[0]][0]) == TH1 and Fr(P[ks[0]][1]) == Fr(0.03), (P[ks[0]] if ks else None)
    ratetest.set_kappa(Fr(1, 100), Fr(1, 100))
    prov = E2Provider(A, cfg['cover'], e2.R2_UP, e2.R2_LO)
    T = ratetest.RateTest(prov, NORD, MU, TH1, Fr(0.03), USTAR)
    C = slabg.Cells(T.dom); ids = []
    for (u0, u1, v0, v1), dp in zip(A['cellbox'], A['depth']):
        i = C.add(float(u0), float(u1), float(v0), float(v1), int(dp))
        assert i is not None, 'an assembled cell has an empty polygon'
        ids.append(i)
    nc = len(ids)
    bad = np.zeros(nc, bool)
    for nm in e2.R2_UP:
        bad |= ~np.all(np.isfinite(A[nm]), axis=1)
    for nm in e2.R2_LO:
        bad |= ~np.all(np.isfinite(A[nm]) & (A[nm] >= 0), axis=1) if nm not in ('Eo_1', 'Ei_0') else False
    lam = np.full(nc, np.inf); al = np.full(nc, np.nan); be = np.full(nc, np.nan)
    good = [k for k in range(nc) if not bad[k]]
    t0 = time.process_time()
    scale = float(cfg['scale']) * float(s)
    if good:
        r = T.test(C, [ids[k] for k in good], scale=scale, blk=blk)
        lam[good] = np.where(np.isfinite(r['lam']), r['lam'], np.inf); al[good] = r['alpha']; be[good] = r['beta']
    cpu = time.process_time() - t0
    out = dict(level=level, s=s, scale=scale, cells=nc, fail=int(np.sum(~(lam <= 1.0))), nonfinite_inputs=int(bad.sum()),
               max=float(np.max(lam)) if nc else None, q=[float(np.quantile(lam[np.isfinite(lam)], q)) for q in (.5, .9, .99)]
               if np.isfinite(lam).any() else None, cpu=cpu, cover_md5=cfg['cover_md5'], engine_digest=cfg['engine_digest'],
               provider_md5=_md5(os.path.abspath(__file__)), assembled_sha256=open(fn + '.sha256').read().split()[0],
               ratetest_md5=_md5(ratetest.__file__), background=meta['background'],
               time=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
    e2.atomic_savez(os.path.join(d, 'r2_s%g.npz' % s), lam=lam, alpha=al, beta=be, cells=A['cells'],
                    cellbox=A['cellbox'], meta=np.array(json.dumps(out)))
    e2.atomic_json(os.path.join(d, 'r2_s%g.json' % s), dict(out, lam_by_cell={int(c): float(x) for c, x in zip(A['cells'], lam)}))
    return out
