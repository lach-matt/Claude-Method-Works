"""RIG-FAST selftest of the fast Taylor-model code in this directory (tmk.py, bjet.py, cells.py, ball.py) against exact
references, against independent float evaluations, and against the old code (../rig2).

  A  operations.  Every TMK operation (+, -, scalar and Ball products, the product, division, integer powers, recip,
     exp, log, pow, sqrt, sinh, the einsum paths: dense, term-list, constant, one operand, three operands; segsum; the
     bounds upper/lower/absup/abslo/spread/hull/to_ball) and the BJet operations (product, coefficient product, exp,
     recip, log, pow, compose_chart separable and general) on random models of several kinds (full, linear, positive,
     tiny ~1e-160 for underflow, with identically zero entries for the masks), at orders K = 1, 2, 3, 4.  A concrete
     member of each input model is fixed (f = p + r g with g = cos(w.delta + phi) or +-1, |g| <= 1), the operation is
     applied to it EXACTLY (mpmath, 220 bits; stored coefficients and sample points are binary64 numbers, so the
     references are exact to ~1e-60), and |f_out(delta) - p_out(delta)| <= rad_out is required at 4 corners and 6
     interior points of the cell, for every sampled entry.  No tolerance.  Also in A: an adversarial spread (c_0 = 0, c_1 = 1, every other coefficient 0.99 * 2^-53, lost one by one in the
     float sum), whose exact sup must lie inside upper/absup/spread/hull/to_ball and its negation's lower/hull
     (RIG-COND's hole in rig2's spread(); caught at K >= 2 by the mutants spread_raw and spread_rig2), and cells.remat
     against rig2's remat entry for entry.  And RIG-AUD1's case M1 (t_aud1mul.py: a pure radius times a polynomial whose
     float coefficient sums fall short, checked in exact rationals, in the audit's layout and two aimed at this code's
     order of summation), in-process on this code at every K, and in subprocesses on the unpatched code (rig3c, rig2:
     NEGATIVE controls, which must fail it) and on the audit's patched tmk (a positive control); caught here by the
     mutant mul_norup.
  B  pointwise, the production pipeline (cells.cell_jets_tmk_tp + rhat.rnorm, unchanged entry points).  On each test
     cell the cell's models of the 5 fields' jets (10 coefficients each) and of the 625 frame components Rf of the
     Riemann tensor (captured from inside rnorm) must agree, at 27 points of the cell (3 per axis: both ends and one
     interior point), with the values the same code encloses on zero-width point cells (no truncation there):
         |p_cell(delta) - c_pt| <= rad_cell + rad_pt + (error of evaluating p_cell in binary64, bounded rigorously),
     and the |R^| enclosures of cell and points must intersect.
  C  |R^| on random cells (two backgrounds, widths 2^-7, 2^-8, 2^-9, anywhere in the chart off the axes): [lo, up]
     contains g0's independent float |R^| at 1,000 points per cell (10 per axis including both ends), to 1e-10
     relative; intersects the old code's enclosure (rig2, run in a subprocess, old_cells.py); width <= 1.03 x the old.
  W  the new workload (rig3c: cells3.cell_jets_tmk_shared on cell lists, one list per seed, + rnew's closed-form
     |R^| bounds): the list-path jets against point cells at 27 points per cell (as B), rnew's bounds at those points
     meet the cell's, g0's float |R^| at 1,000 points per cell inside the bounds, the tensor-product path on the same
     cell intersects with width ratio < 1.03, and the old code (rig3c, old_w.py in a subprocess) intersects, width
     <= 1.03 x.  60 cells at K = 3, 10 at K = 2 and 4 (quick: 6 at K = 3).
  D  the pilot box of bnb_demo_s2.json (2,048 cells), K = 2, 3, 4: every cell's enclosure intersects rig2's (prof.py
     runs, old512_K*.npz) with width <= 1.03 x; the sup intervals intersect; float containment at 27 points per cell on
     all cells and 1,000 points per cell on 100 cells (the 50 with the largest upper bound and 50 random); B on 8 cells.
  E  mutants: copies of tmk.py / cells.py with one remainder (or rounding) term dropped, or the spread un-inflated,
     run through the quick test in a subprocess.  Each must be caught (some check fails).

usage: t_fast.py            the full test (A at K = 1..4; W; B, C on 100 cells at K = 3 and 10 at K = 2, 4; D; E)
       t_fast.py --quick    A, B + C on 6 cells (no rig2 comparison), W on 6 cells (with rig3c), no D, no E
       t_fast.py --mutant NAME   --quick on the mutated code; exit 3 if a check failed (caught), 0 if not
Writes t_fast_result.json (full and quick runs).  Exit 0 iff every check passed and every mutant was caught."""
import sys, os, time, math, types, subprocess, itertools, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'g0')); sys.path.insert(0, HERE)
import numpy as np

# ---------------- mutants: (file, [(old text, new text)], what is dropped) ----------------
MUTANTS = {
    'mul_trunc': ('tmk.py', [('            r = r + hi\n', '            r = r + 0.0 * hi\n')],
                  'truncation term sum_d A_d tail_(K+1-d)(B) of TMK.__mul__'),
    'dense_trunc': ('tmk.py', [('+ [tail[K + 1 - d] for d in range(1, K + 1)]',
                                '+ [0.0 * tail[K + 1 - d] for d in range(1, K + 1)]')],
                    'truncation term of the dense two-operand einsum'),
    'spein_trunc': ('tmk.py', [('r = r + Aa[d, I] * tl[K + 1 - d, J]', 'r = r + 0.0 * Aa[d, I] * tl[K + 1 - d, J]')],
                    'truncation term of the term-list (sparse) einsum'),
    'series_rem': ('tmk.py', [('rup(p.rad + fmax * rk, K + 3)', 'rup(p.rad + 0.0 * fmax * rk, K + 3)')],
                   'Lagrange remainder of the order-K series (recip, exp, log, pow, sqrt, sinh)'),
    'mul_round': ('tmk.py', [('r = Sa * (b.rad + 2 * (f.pmax + 1) * U * Sb) + a.rad * (Sb + b.rad)',
                              'r = Sa * b.rad + a.rad * (Sb + b.rad)')],
                  'rounding term 2(pmax + 1)U S_a S_b of TMK.__mul__'),
    'cheb_tail': ('cells.py', [('rad = hi * (1 + (cnt + 8) * U) + (cnt + 8) * U * (Z[:, 0] + tot) + ETA',
                                'rad = 0.0 * hi * (1 + (cnt + 8) * U) + (cnt + 8) * U * (Z[:, 0] + tot) + ETA')],
                  'dropped Chebyshev terms (total degree > K) and radii of the cell enclosure (cells.tmk_from_D)'),
    'mul_norup': ('tmk.py', [('        return self._like(c, rupm(r, f.DEPTH, mask))\n', '        return self._like(c, r)\n')],
                  'final rounding of TMK.__mul__\'s radius (rupm with DEPTH, which counts the depth of the unrounded '
                  'sums S, A_d: RIG-AUD1\'s M1 in this code\'s form)'),
    'spread_raw': ('tmk.py', [('        r = rup(np.abs(self.c[1:]).sum(axis=0) + self.rad, _ft(K).KC + 2)\n',
                               '        r = np.abs(self.c[1:]).sum(axis=0) + self.rad\n')],
                   'spread() as the plain float sum (the hole RIG-COND found), with this file\'s bounds'),
    'spread_rig2': ('tmk.py', [('        r = rup(np.abs(self.c[1:]).sum(axis=0) + self.rad, _ft(K).KC + 2)\n',
                                '        r = np.abs(self.c[1:]).sum(axis=0) + self.rad\n'),
                               ('np.where(np.isnan(s), np.inf, s + 2 * U * np.abs(s) + ETA)', 's + 4 * U * np.abs(s) + ETA'),
                               ('np.where(np.isnan(s), -np.inf, s - 2 * U * np.abs(s) - ETA)', 's - 4 * U * np.abs(s) - ETA'),
                               ('np.where(np.isnan(s), np.inf, s * (1 + 4 * U) + ETA)', 's * (1 + 8 * U) + ETA')],
                    'rig2/tmk.py exactly: plain spread, upper/lower +- 4U|s|, absup (1 + 8U)'),
}
ARGS = sys.argv[1:]
MUT = ARGS[ARGS.index('--mutant') + 1] if '--mutant' in ARGS else None
QUICK = ('--quick' in ARGS) or MUT is not None


def _load_mutant(name):
    fname, reps = MUTANTS[name][:2]
    path = os.path.join(HERE, fname)
    src = open(path).read()
    for old, new in reps:
        n = src.count(old)
        assert n == 1, 'mutant %s: %d matches of %r' % (name, n, old)
        src = src.replace(old, new)
    if fname == 'cells.py':
        import tmk, bjet  # noqa: F401  (the unmutated modules, before cells)
    mod = types.ModuleType(fname[:-3]); mod.__file__ = path
    sys.modules[fname[:-3]] = mod
    exec(compile(src, path, 'exec'), mod.__dict__)


if MUT:
    _load_mutant(MUT)
import mpmath as mp
import tmk as TK, ball as BL, bjet as BJ, cells as CL, rhat as RH
import sources as S0, geom as GE, jets as J0
from ball import Ball, U

REC = []


def rec(sec, name, ok, detail=''):
    REC.append(dict(sec=sec, name=name, ok=bool(ok), detail=detail))
    print('%s %s %-46s %s' % ('PASS' if ok else 'FAIL', sec, name, detail), flush=True)


# =============================== A: operations against exact references ===============================
mp.mp.prec = 220
_P = {}


def setup_points(rng):
    """4 random corners and 6 interior points (on the 2^-20 grid) of [-1, 1]^3, with their monomials (mpmath)"""
    pts = [tuple(float(v) for v in rng.choice([-1.0, 1.0], 3)) for _ in range(4)]
    pts += [tuple(float(v) for v in np.round(rng.uniform(-1, 1, 3) * 2 ** 20) / 2 ** 20) for _ in range(6)]
    mpts = [tuple(mp.mpf(v) for v in p) for p in pts]
    idx = TK._tables(TK.K)[0]
    _P['n'] = len(pts)
    _P['mon'] = [[d[0] ** a[0] * d[1] ** a[1] * d[2] ** a[2] for a in idx] for d in mpts]
    _P['mpts'] = mpts


def poly(col, j):
    m = _P['mon'][j]; s = mp.mpf(0)
    for q in np.flatnonzero(col):
        s += mp.mpf(float(col[q])) * m[q]
    return s


class MF:
    """a concrete member f = p + r g of a TMK (entries by flat index), g = cos(w.delta + phi) or +-1"""

    def __init__(self, T, rng):
        self.cf = T.c.reshape(T.c.shape[0], -1)
        self.rf = np.broadcast_to(T.rad, T.shape).reshape(-1)
        n = self.rf.size
        kind = rng.integers(0, 3, n)
        self.w = rng.uniform(-3, 3, (n, 3)) * (kind == 0)[:, None]
        self.phi = np.where(kind == 0, rng.uniform(0, 6.28, n), np.where(kind == 1, 0.0, 3.14159))
        self.sg = np.where(kind == 2, -1, 1)
        self.kind = kind
        self.cache = {}

    def val(self, e, j):
        v = self.cache.get((e, j))
        if v is None:
            v = poly(self.cf[:, e], j)
            if self.rf[e]:
                if self.kind[e] == 0:
                    d = _P['mpts'][j]
                    g = mp.cos(mp.mpf(self.w[e, 0]) * d[0] + mp.mpf(self.w[e, 1]) * d[1] + mp.mpf(self.w[e, 2]) * d[2]
                               + mp.mpf(self.phi[e]))
                else:
                    g = mp.mpf(int(self.sg[e]))
                v = v + mp.mpf(float(self.rf[e])) * g
            self.cache[(e, j)] = v
        return v


def rnd(shape, kind, rng):
    KC = TK.kc(); deg = TK._tables(TK.K)[2]
    n = int(np.prod(shape)); sc = (0.6 ** deg)[:, None]
    c = np.zeros((KC, n)); r = np.zeros(n)
    radii = lambda: np.where(rng.random(n) < 0.5, 0.0, rng.uniform(0, 1e-3, n))
    if kind in ('full', 'sparse'):
        c = rng.normal(size=(KC, n)) * sc
        c[rng.random((KC, n)) < 0.15] = 0.0                       # exact zero coefficients
        r = radii()
        if kind == 'sparse':                                      # identically zero entries
            z = rng.random(n) < 0.6; c[:, z] = 0.0; r[z] = 0.0
    elif kind == 'lin':
        c[0] = rng.normal(size=n); c[deg == 1] = rng.normal(size=(int((deg == 1).sum()), n)) * 0.4
    elif kind in ('pos', 'poslin'):
        if kind == 'pos':
            c = rng.normal(size=(KC, n)) * sc
        else:
            c[deg == 1] = rng.normal(size=(int((deg == 1).sum()), n))
        c[0] = 0.0
        s = np.abs(c).sum(axis=0); s[s == 0] = 1.0
        c *= rng.uniform(0.2, 0.7, n) / s                          # spread 0.2 .. 0.7
        c[0] = rng.uniform(1.0, 2.5, n)
        if kind == 'pos':
            r = radii()
    elif kind == 'tiny':
        c = rng.normal(size=(KC, n)) * sc * 1e-160
        r = np.where(rng.random(n) < 0.5, 0.0, rng.uniform(0, 1e-170, n))
    else:
        raise ValueError(kind)
    return TK.TMK(c.reshape((KC,) + tuple(shape)), r.reshape(shape))


def check(K, name, R, reff, rng, maxe=16):
    cf = R.c.reshape(R.c.shape[0], -1); rf = np.broadcast_to(R.rad, R.shape).reshape(-1)
    n = rf.size
    es = range(n) if n <= maxe else sorted(rng.choice(n, maxe, replace=False))
    worst = 0.0; bad = 0; cnt = 0
    for e in es:
        e = int(e)
        for j in range(_P['n']):
            d = abs(reff(e, j) - poly(cf[:, e], j)); r = mp.mpf(float(rf[e])); cnt += 1
            if d > r:
                bad += 1
            worst = max(worst, float(d / r) if r > 0 else (math.inf if d > 0 else 0.0))
    rec('A', 'K%d %s' % (K, name), bad == 0, 'max |f-p|/rad %.3g over %d (entry, point) pairs%s'
        % (worst, cnt, '' if not bad else ', %d VIOLATIONS' % bad))


def check_bound(K, name, T, Tm, rng):
    up, lo, au, al, sp = T.upper(), T.lower(), T.absup(), T.abslo(), T.spread()
    hl, hh = T._hull(); tb = T.to_ball()
    c0 = T.c[0]
    L = lambda a: np.broadcast_to(a, T.shape).reshape(-1)
    up, lo, au, al, sp, hl, hh, tm, tr, c0 = map(L, (up, lo, au, al, sp, hl, hh, tb.mid, tb.rad, c0))
    bad = 0
    for e in range(up.size):
        for j in range(_P['n']):
            v = Tm.val(e, j); M = lambda x: mp.mpf(float(x[e]))
            ok = (M(lo) <= v <= M(up) and abs(v) <= M(au) and abs(v) >= M(al) and abs(v - M(c0)) <= M(sp)
                  and M(hl) <= v <= M(hh) and abs(v - M(tm)) <= M(tr))
            bad += not ok
    rec('A', 'K%d bounds %s' % (K, name), bad == 0, '%d (entry, point) pairs' % (up.size * _P['n']))


def adv_spread(K):
    """RIG-COND's hole, made to bite: c_0 = 0, c_1 = 1 and every other coefficient 0.99 * 2^-53, each lost when added to
    1 in the float sum |c_1| + |c_2| + ... (numpy reduces axis 0 of a (KC - 1, n) batch sequentially); every monomial
    is +1 at delta = (1, 1, 1), so the exact sup - c_0 is >= 1 + (KC - 2) 0.99 * 2^-53, more than 2^-52 for K >= 2
    (more than 2^-51 for K >= 3).  The bounds must contain it: upper, absup, spread, hull, to_ball of T, and lower and
    the hull of -T (whose minimum is minus the same number)."""
    idx = TK._tables(K)[0]; KC = len(idx); n = 4
    tiny = 0.99 * 2.0 ** -53
    c = np.zeros((KC, n)); c[1] = 1.0; c[2:] = tiny
    T = TK.TMK(c, np.zeros(n))
    v = mp.mpf(1) + (KC - 2) * mp.mpf(tiny)                     # p(1, 1, 1), exact
    M = lambda x: mp.mpf(float(np.ravel(x)[0]))
    hl, hh = T._hull(); tb = T.to_ball(); Tn = -T; nl, nh = Tn._hull()
    checks = [('upper', v <= M(T.upper())), ('absup', v <= M(T.absup())), ('spread', v <= M(T.spread())),
              ('hull', v <= M(hh)), ('to_ball', v <= M(tb.mid) + M(tb.rad)), ('lower(-T)', M(Tn.lower()) <= -v),
              ('hull(-T)', M(nl) <= -v)]
    bad = [nm for nm, ok in checks if not ok]
    rec('A', 'K%d bounds adversarial spread' % K, not bad,
        'exact sup - c0 = 1 + %d x 0.99 x 2^-53; float sum = %r%s' % (KC - 2, float(np.abs(c[1:]).sum(axis=0)[0]),
                                                                   ('; FAILED ' + ','.join(bad)) if bad else ''))


def aud1_m1(K):
    """RIG-AUD1's case M1 on this code (in-process, so a mutant is what is tested), every layout of t_aud1mul.py"""
    import t_aud1mul as AM
    for lay in AM.LAYOUTS:
        w, A, s, ex = AM.case(TK, K, lay)
        rec('A', 'K%d product radius, RIG-AUD1 M1 (%s)' % (K, lay), w <= 0,
            'S() %.17g, exact %.17g; worst radius %s by %.2f U (A = %r), a*b and b*a, 10 values of A, exact rationals'
            % (s, float(ex), 'short' if w > 0 else 'clear', abs(w), A))
    TK.set_order(K)


def ball_pow(rng):
    """Ball.pow for exponents with p - 1 exact and not (RIG-AUD1: x^(p-1) = x^p / x then), against mpmath at both ends and
    5 interior points of each ball, no tolerance"""
    worst = mp.mpf(0); n_ = 0; bad = 0
    for p in (0.5, -1.5, 2.5, 1.0 / 3.0, -1.0 / 3.0, 0.1, 2.0 ** 0.5):
        mid = rng.uniform(0.3, 3.0, 40); rad = mid * 10.0 ** rng.uniform(-12, -1, 40)
        B = Ball(mid, rad).pow(p)
        for i in range(40):
            m0, r0 = mp.mpf(float(mid[i])), mp.mpf(float(rad[i]))
            for s in (-1, -0.6, -0.2, 0, 0.3, 0.7, 1):
                v = (m0 + s * r0) ** mp.mpf(p)
                use = abs(v - mp.mpf(float(B.mid[i]))) / mp.mpf(float(B.rad[i])); n_ += 1
                bad += use > 1                                  # compared exactly
                worst = max(worst, use)
    rec('A', 'Ball.pow, p - 1 exact or not', bad == 0, 'max |x^p - mid|/rad = 1 - %.3g over %d (ball, point) pairs, 7 exponents'
        % (float(1 - worst), n_))


def aud1_controls():
    """the same case on the unpatched code (negative controls: must fail at K = 3 and 4, layout aud1, as RIG-AUD1
    measured: 0.61 U and 11.7 U short) and on the audit's patched tmk (positive control: must pass)"""
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    for code, must_fail in (('rig3c', True), ('rig2', True), (os.path.join('aud1', 'run_patched'), False)):
        d = os.path.join(HERE, '..', code)
        if not os.path.isfile(os.path.join(d, 'tmk.py')):
            rec('A', 'M1 control %s' % code, False, 'missing'); continue
        p = subprocess.run([sys.executable, os.path.join(HERE, 't_aud1mul.py'), d], capture_output=True, text=True, env=env,
                           timeout=600)
        lines = p.stdout.splitlines()
        fails = [l.split()[1] + ' ' + l.split()[2] for l in lines if 'CONTAINMENT FAILS' in l]
        short = [l.split(' by ')[1].split(' U')[0] for l in lines if 'CONTAINMENT FAILS' in l]
        if must_fail:
            ok = p.returncode == 1 and {'K=3 aud1', 'K=4 aud1'} <= set(fails)
            rec('A', 'M1 negative control: unpatched %s fails' % code, ok,
                'exit %d; fails at %s (short by %s U)' % (p.returncode, ', '.join(fails) or '-', ', '.join(short) or '-'))
        else:
            rec('A', 'M1 positive control: %s passes' % code, p.returncode == 0 and not fails and len(lines) == 9,
                'exit %d; %d of %d instances contained' % (p.returncode, len(lines) - len(fails), len(lines)))


def ref_einsum(spec, mfs, shapes):
    ins, out = spec.split('->'); ins = ins.split(',')
    sizes = {}
    for s, sh in zip(ins, shapes):
        for ch, d in zip(s, sh):
            sizes[ch] = d
    contr = sorted(set(''.join(ins)) - set(out))
    oshape = tuple(sizes[ch] for ch in out)
    def f(e, j):
        v = dict(zip(out, np.unravel_index(e, oshape)))
        tot = mp.mpf(0)
        for cv in itertools.product(*[range(sizes[ch]) for ch in contr]):
            v.update(zip(contr, cv))
            p = mp.mpf(1)
            for s, mf, sh in zip(ins, mfs, shapes):
                p *= mf.val(int(np.ravel_multi_index(tuple(int(v[ch]) for ch in s), sh)), j)
            tot += p
        return tot
    return f


def sec_A(K, seed):
    rng = np.random.default_rng(seed)
    TK.set_order(K); setup_points(rng)
    n = 8
    def mk(kind, shape=(n,)):
        T = rnd(shape, kind, rng); return T, MF(T, rng)
    Af, Am = mk('full'); Bf, Bm = mk('full'); Al, Alm = mk('lin'); Bl, Blm = mk('lin')
    At, Atm = mk('tiny'); Bt, Btm = mk('tiny'); As, Asm = mk('sparse'); Bs, Bsm = mk('sparse')
    P, Pm = mk('pos'); Q, Qm = mk('pos'); Pl, Plm = mk('poslin')
    A2, A2m = mk('full', (4, 1)); B2, B2m = mk('full', (1, 3))
    x = rng.normal(size=n); x13 = rng.normal(size=(1, 3))
    bm = rng.uniform(1.0, 2.0, n); br = rng.uniform(0, 1e-3, n); bs = rng.choice([-1.0, 1.0], n)
    Bb = Ball(bm, br)
    M = lambda v: mp.mpf(float(v))
    bal = lambda e: M(bm[e]) + M(bs[e]) * M(br[e])                 # a member of the Ball
    C = TK.TMK.const(x, br)
    Cm_ = lambda e: M(x[e]) + M(bs[e]) * M(br[e])
    ex = lambda m: (lambda e, j: mp.exp(m.val(e, j)))
    T = [
        ('a + b', lambda: Af + Bf, lambda e, j: Am.val(e, j) + Bm.val(e, j)),
        ('a - b', lambda: Af - Bf, lambda e, j: Am.val(e, j) - Bm.val(e, j)),
        ('-a', lambda: -Af, lambda e, j: -Am.val(e, j)),
        ('a + x', lambda: Af + x, lambda e, j: Am.val(e, j) + M(x[e])),
        ('x - a', lambda: x - Af, lambda e, j: M(x[e]) - Am.val(e, j)),
        ('a + Ball', lambda: Af + Bb, lambda e, j: Am.val(e, j) + bal(e)),
        ('a * x', lambda: Af * x, lambda e, j: Am.val(e, j) * M(x[e])),
        ('a * Ball', lambda: Af * Bb, lambda e, j: Am.val(e, j) * bal(e)),
        ('a * const', lambda: Af * C, lambda e, j: Am.val(e, j) * Cm_(e)),
        ('a * b full', lambda: Af * Bf, lambda e, j: Am.val(e, j) * Bm.val(e, j)),
        ('a * b lin', lambda: Al * Bl, lambda e, j: Alm.val(e, j) * Blm.val(e, j)),
        ('a * b tiny', lambda: At * Bt, lambda e, j: Atm.val(e, j) * Btm.val(e, j)),
        ('a * b sparse', lambda: As * Bs, lambda e, j: Asm.val(e, j) * Bsm.val(e, j)),
        ('a * b full*sparse', lambda: Af * Bs, lambda e, j: Am.val(e, j) * Bsm.val(e, j)),
        ('a(4,1) * b(1,3)', lambda: A2 * B2, lambda e, j: A2m.val(e // 3, j) * B2m.val(e % 3, j)),
        ('a(4,1) + b(1,3)', lambda: A2 + B2, lambda e, j: A2m.val(e // 3, j) + B2m.val(e % 3, j)),
        ('a(4,1) * x(1,3)', lambda: A2 * x13, lambda e, j: A2m.val(e // 3, j) * M(x13[0, e % 3])),
        ('a / x', lambda: Af / x, lambda e, j: Am.val(e, j) / M(x[e])),
        ('a / Ball', lambda: Af / Bb, lambda e, j: Am.val(e, j) / bal(e)),
        ('a / p', lambda: Af / P, lambda e, j: Am.val(e, j) / Pm.val(e, j)),
        ('2 / p', lambda: 2.0 / P, lambda e, j: 2 / Pm.val(e, j)),
        ('a ** 3', lambda: Af ** 3, lambda e, j: Am.val(e, j) ** 3),
        ('recip p', lambda: P.recip(), lambda e, j: 1 / Pm.val(e, j)),
        ('recip -q', lambda: (-Q).recip(), lambda e, j: -1 / Qm.val(e, j)),
        ('recip lin', lambda: Pl.recip(), lambda e, j: 1 / Plm.val(e, j)),
        ('exp full', lambda: Af.exp(), ex(Am)),
        ('exp lin', lambda: Al.exp(), ex(Alm)),
        ('exp tiny', lambda: At.exp(), ex(Atm)),
        ('log p', lambda: P.log(), lambda e, j: mp.log(Pm.val(e, j))),
        ('log lin', lambda: Pl.log(), lambda e, j: mp.log(Plm.val(e, j))),
        ('sqrt p', lambda: P.sqrt(), lambda e, j: mp.sqrt(Pm.val(e, j))),
        ('sinh full', lambda: Af.sinh(), lambda e, j: mp.sinh(Am.val(e, j))),
        ('sinh lin', lambda: Al.sinh(), lambda e, j: mp.sinh(Alm.val(e, j))),
        ('composite', lambda: (P * Q + Al * 0.1).log() * Bf + (Al * 0.5).sinh() / Q,
         lambda e, j: mp.log(Pm.val(e, j) * Qm.val(e, j) + Alm.val(e, j) * mp.mpf(0.1)) * Bm.val(e, j)
         + mp.sinh(Alm.val(e, j) * mp.mpf(0.5)) / Qm.val(e, j)),
    ]
    for p in (-1.5, 0.5, 2.5, 1.0 / 3.0, -3.0):
        T.append(('pow p %.4g' % p, (lambda p=p: P.pow(p)), (lambda e, j, p=p: Pm.val(e, j) ** mp.mpf(p))))
    T.append(('pow lin -1.5', lambda: Pl.pow(-1.5), lambda e, j: Plm.val(e, j) ** mp.mpf(-1.5)))
    for name, op, reff in T:
        check(K, name, op(), reff, rng)
    for name, (Tm_, Tmm) in (('full', (Af, Am)), ('lin', (Al, Alm)), ('tiny', (At, Atm)), ('sparse', (As, Asm)),
                             ('pos', (P, Pm))):
        check_bound(K, name, Tm_, Tmm, rng)
    adv_spread(K)
    aud1_m1(K)
    # einsum
    E1, E1m = mk('full', (3, 3, 3)); E2, E2m = mk('full', (3, 3, 3))
    S1, S1m = mk('sparse', (3, 3, 3)); S2, S2m = mk('sparse', (3, 3, 3))
    G1, G1m = mk('full', (2, 3, 3)); G2, G2m = mk('sparse', (2, 3, 3, 3))
    H1, H1m = mk('sparse', (2, 3, 3, 3, 3)); H2, H2m = mk('full', (2, 3, 3))
    V1, V1m = mk('full', (3, 3))
    Cc = TK.TMK.const(rng.normal(size=(3, 3, 3)), np.where(rng.random((3, 3, 3)) < 0.5, 0, 1e-3))
    Ccm = MF(Cc, rng)
    sf0 = TK.SPARSE_FRACTION
    ES = [
        ('pab,pbc->pac', (E1, E2), (E1m, E2m), 0.0, 'full, dense path'),
        ('pab,pbc->pac', (E1, E2), (E1m, E2m), 1.0, 'full, term-list path'),
        ('pab,pbc->pac', (S1, S2), (S1m, S2m), sf0, 'sparse, default'),
        ('pab,pbc->pac', (S1, S2), (S1m, S2m), 0.0, 'sparse, dense path'),
        ('prs,psmn->prmn', (G1, G2), (G1m, G2m), sf0, 'rhat shape, default'),
        ('prs,psmn->prmn', (G1, G2), (G1m, G2m), 1.0, 'rhat shape, term-list'),
        ('pabcd,pAa->pAbcd', (H1, H2), (H1m, H2m), 1.0, 'frame rotation, term-list'),
        ('pabcd,pAa->pAbcd', (H1, H2), (H1m, H2m), 0.0, 'frame rotation, dense'),
        ('pab,pbc->pac', (E1, Cc), (E1m, Ccm), sf0, 'constant operand'),
        ('pab->pba', (E1,), (E1m,), sf0, 'transpose'),
        ('pab->pa', (E1,), (E1m,), sf0, 'one-operand sum'),
        ('pmsn->psmn', (G2,), (G2m,), sf0, 'rhat transpose'),
        ('pa,pab,pb->p', (V1, E1, V1), (V1m, E1m, V1m), sf0, 'three operands'),
        ('ra,ab->rb', (V1, V1), (V1m, V1m), 1.0, 'no batch letter'),
    ]
    for spec, ops, mfs, sf, label in ES:
        TK.SPARSE_FRACTION = sf; TK._PLAN.clear()
        R = TK.einsum(spec, *ops)
        used = any(v is not False for v in TK._PLAN.values())
        TK.SPARSE_FRACTION = sf0; TK._PLAN.clear()
        check(K, 'einsum %s (%s%s)' % (spec, label, ', term list used' if used else ''), R,
              ref_einsum(spec, mfs, [o.shape for o in ops]), rng)
    Sg, Sgm = mk('full', (9, 2))
    starts = np.array([0, 2, 5]); cnt = np.array([2, 3, 4])
    check(K, 'segsum', Sg.segsum(starts, cnt),
          lambda e, j: mp.fsum(Sgm.val(i * 2 + e % 2, j) for i in range(starts[e // 2], starts[e // 2] + cnt[e // 2])), rng)
    # BJet
    N = 2; idx, pos = BJ.basis(N)[:2]; NB = len(idx); m = 4
    pairs = [[(a, b) for a in range(NB) for b in range(NB) if tuple(np.add(idx[a], idx[b])) == idx[o]] for o in range(NB)]
    def jmul(a, b):
        return [mp.fsum(a[p] * b[q] for p, q in pairs[o]) for o in range(NB)]
    def mkjet(kind0, kind, zero=()):
        Tj = rnd((NB, m), kind, rng)
        T0 = rnd((m,), kind0, rng); Tj[0] = T0
        for s in zero:
            Tj.c[:, s] = 0.0; Tj.rad[s] = 0.0
        return BJ.BJet(Tj, N), MF(Tj, rng)
    def jv(mf, i, j):
        return [mf.val(o * m + i, j) for o in range(NB)]
    JA, JAm = mkjet('full', 'full', (2, 5)); JB, JBm = mkjet('full', 'full', (1,))
    JP, JPm = mkjet('pos', 'full')
    JP.c.c[:, 1:] *= 0.3; JP.c.rad[1:] *= 0.3; JPm = MF(JP.c, rng)
    Cj, Cjm = mk('full', (m,))
    def jref(fn):
        cache = {}
        def f(e, j):
            o, i = divmod(e, m)
            if (i, j) not in cache:
                cache[(i, j)] = fn(i, j)
            return cache[(i, j)][o]
        return f
    def jser(mf, co):                       # sum_k co[k](a0) D^k, D = jet minus its constant term
        def fn(i, j):
            a = jv(mf, i, j); a0 = a[0]; D = [mp.mpf(0)] + a[1:]
            out = [mp.mpf(0)] * NB; Dk = [mp.mpf(1)] + [mp.mpf(0)] * (NB - 1)
            for k in range(N + 1):
                ck = co(k, a0)
                out = [u + ck * v for u, v in zip(out, Dk)]
                Dk = jmul(Dk, D)
            return out
        return fn
    check(K, 'jet a * b', (JA * JB).c, jref(lambda i, j: jmul(jv(JAm, i, j), jv(JBm, i, j))), rng)
    check(K, 'jet a * coef', (JA * Cj).c, jref(lambda i, j: [v * Cjm.val(i, j) for v in jv(JAm, i, j)]), rng)
    check(K, 'jet exp', JA.exp().c, jref(jser(JAm, lambda k, a0: mp.exp(a0) / math.factorial(k))), rng)
    check(K, 'jet recip', JP.recip().c, jref(jser(JPm, lambda k, a0: (-1) ** k / a0 ** (k + 1))), rng)
    check(K, 'jet log', JP.log().c, jref(jser(JPm, lambda k, a0: mp.log(a0) if k == 0 else (-1) ** (k + 1) / (k * a0 ** k))), rng)
    check(K, 'jet pow -0.5', JP.pow(-0.5).c, jref(jser(JPm, lambda k, a0: mp.binomial(-0.5, k) * a0 ** (mp.mpf(-0.5) - k))), rng)
    p3 = 1.0 / 3.0                                        # p - k not exact in binary64: the x^p (1/x)^k path
    check(K, 'jet pow 1/3', JP.pow(p3).c, jref(jser(JPm, lambda k, a0: mp.binomial(mp.mpf(p3), k) * a0 ** (mp.mpf(p3) - k))), rng)
    # compose_chart: separable (t on u, s on v, x on x) and general
    Fd = {a: mk('full', (m,)) for a in idx}
    def chart_jet(var, extra=False):
        Tj = TK.zeros((NB, m))
        Tj[0] = rnd((m,), 'full', rng)
        for k in range(1, N + 1):
            e = [0, 0, 0]; e[var] = k
            Tj[pos[tuple(e)]] = rnd((m,), 'full', rng)
        if extra:
            Tj[pos[(0, 1, 0)]] = rnd((m,), 'full', rng)
        return BJ.BJet(Tj, N), MF(Tj, rng)
    Xl = rnd((m,), 'lin', rng)
    xj = BJ.BJet.var(2, Xl, N); xjm = MF(xj.c, rng)
    sj, sjm = chart_jet(1)
    calls = []
    _sep = BJ._compose_separable
    BJ._compose_separable = lambda *a: (calls.append(1), _sep(*a))[1]
    for label, extra in (('separable', False), ('general', True)):
        tj, tjm = chart_jet(0, extra)
        n0 = len(calls)
        out = BJ.compose_chart({a: Fd[a][0] for a in idx}, tj, sj, xj, N)
        def fn(i, j, tjm=tjm):
            taus = []
            for mf in (tjm, sjm, xjm):
                v = jv(mf, i, j); v[0] = mp.mpf(0); taus.append(v)
            res = [mp.mpf(0)] * NB
            one = [mp.mpf(1)] + [mp.mpf(0)] * (NB - 1)
            for a in idx:
                pr = one
                for k in range(3):
                    for _ in range(a[k]):
                        pr = jmul(pr, taus[k])
                fa = mp.mpf(math.factorial(a[0]) * math.factorial(a[1]) * math.factorial(a[2]))
                f = Fd[a][1].val(i, j) / fa
                res = [u + f * v for u, v in zip(res, pr)]
            return res
        check(K, 'compose_chart %s (separable path %s)' % (label, len(calls) > n0), out.c, jref(fn), rng)
    BJ._compose_separable = _sep


# =============================== B, C: the production pipeline on cells ===============================
CAP = {}
_absup = TK.TMK.absup


def _cap_absup(self):
    if self.c.ndim == 6:                       # rnorm's Rf (KC, n, 5, 5, 5, 5)
        CAP['Rf'] = self
    return _absup(self)


TK.TMK.absup = _cap_absup
H30 = 2.0 ** -30


def float_rnorm(Cd, tg, sg, xg):
    """g0's float |R^| on the tensor grid (tg, sg, xg) (independent code: sources/geom/jets, binary64)"""
    Ff, Uu, Vv, X3 = S0.approx_from_cheb(Cd, CL.CHART, tg, sg, xg, 2)
    gj, b, E2W = GE.metric_jets(Ff, J0.Jet.var(2, X3, 2), 2); D = GE.deriv_arrays(gj, 2, 2)
    Gi, Gam, Rdn, dGam = GE.riemann(D[0], D[1], D[2]); cc = 0.5 * (1 - 1 / Uu.ravel() ** 2)
    E, nX = GE.frame(D[0], cc, b.val.ravel(), E2W.val.ravel())
    nf = np.sqrt((GE.to_frame4(Rdn, E) ** 2).reshape(len(cc), -1).sum(axis=1))
    return nf.reshape(len(tg), len(sg), len(xg))


def interior(lo, hi, k, rng):
    """k points strictly inside [lo, hi] on the 2^-30 grid (so delta = (p - c)/h is exact)"""
    n = int(round((hi - lo) / H30))
    return lo + rng.integers(1, n, k) * H30


def pw(cc, rc, pc, rp, dl, K):
    """cell model (cc (KC, nE), rc (nE,)) against point enclosures (pc (KC, npt, nE), rp (npt, nE)) at exact points dl
    (3, npt); returns (violations, max of |p_cell - c_pt| / bound).  The bound adds the rigorous error of evaluating
    p_cell in binary64 (monomials <= K roundings, sum of KC products: gamma_(K + KC + 1) sum|c|), and the comparison
    flags only certain violations (both sides rounded against the flag)."""
    idx = TK._tables(K)[0]; KC = len(idx)
    mon = np.ones((KC, dl.shape[1]))
    for q, a in enumerate(idx):
        for i in range(3):
            for _ in range(a[i]):
                mon[q] = mon[q] * dl[i]
    pv = mon.T @ cc
    ev = 2 * (K + KC + 2) * U * np.abs(cc).sum(axis=0) + 1e-300
    rpe = rp + np.abs(pc[1:]).sum(axis=0)
    lhs = np.abs(pv - pc[0]) * (1 - 2 * U)
    rhs = (rc + ev + rpe) * (1 + 8 * U)
    return int((lhs > rhs).sum()), float((lhs / rhs).max())


def cell_models(bg, I):
    F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bg, [I[0]], [I[1]], [I[2]], 2)
    up, lo = RH.rnorm(F, Xt, Ut, chunk=128)
    return F, CAP.pop('Rf'), float(up.ravel()[0]), float(lo.ravel()[0])


def point_models(bg, P3):
    F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bg, [(p, p) for p in P3[0]], [(p, p) for p in P3[1]], [(p, p) for p in P3[2]], 2)
    up, lo = RH.rnorm(F, Xt, Ut, chunk=128)
    return F, CAP.pop('Rf'), up.ravel(), lo.ravel()


def sec_B(bg, I, K, rng, stats):
    """B on one cell; returns the cell's (up, lo)"""
    F, Rf, up, lo = cell_models(bg, I)
    P3 = [np.array([a, interior(a, b, 1, rng)[0], b]) for a, b in I]
    Fp, Rfp, upp, lop = point_models(bg, P3)
    dax = [(P3[i] - 0.5 * (I[i][0] + I[i][1])) / (0.5 * (I[i][1] - I[i][0])) for i in range(3)]
    dl = np.stack([g.ravel() for g in np.meshgrid(*dax, indexing='ij')])
    assert np.abs(dl).max() <= 1.0
    KC = TK.kc(); npt = dl.shape[1]
    for k in CL.FIELDS:
        Tc, Tp = F[k].c, Fp[k].c
        NB = Tc.shape[0]
        v, u = pw(Tc.c.reshape(KC, NB), Tc.rad.reshape(NB), Tp.c.reshape(KC, NB, npt).transpose(0, 2, 1),
                  Tp.rad.reshape(NB, npt).T, dl, K)
        stats['jets'][0] += v; stats['jets'][1] = max(stats['jets'][1], u)
    v, u = pw(Rf.c.reshape(KC, -1), Rf.rad.reshape(-1), Rfp.c.reshape(KC, npt, -1), Rfp.rad.reshape(npt, -1), dl, K)
    stats['Rf'][0] += v; stats['Rf'][1] = max(stats['Rf'][1], u)
    stats['rnorm'][0] += int(np.sum((lo > upp) | (lop > up)))
    stats['cells'] += 1
    return up, lo


def rand_cells(n, rng):
    out = []
    for i in range(n):
        h = 2.0 ** -int(rng.integers(7, 10)); g = 2.0 ** -12
        lo = [math.floor(rng.uniform(a, b - h) / g) * g for a, b in ((-1.0, 1.0), (-1.0, 1.0), (-0.95, 0.95))]
        out.append((1 + i % 2, [(l, l + h) for l in lo]))
    return out


def sec_BC(K, cells, rng, old=True, label=''):
    TK.set_order(K)
    bgs, Cds = {}, {}
    stats = {'jets': [0, 0.0], 'Rf': [0, 0.0], 'rnorm': [0], 'cells': 0}
    ups, los = np.zeros(len(cells)), np.zeros(len(cells))
    nbad = 0; marg_lo = marg_up = np.inf; npts = 0
    c0 = time.process_time()
    for i, (sd, I) in enumerate(cells):
        if sd not in bgs:
            bgs[sd] = CL.Background(sd); Z = np.load(CL.APP[sd]); Cds[sd] = {k: Z[k] for k in Z.files}
        up, lo = sec_B(bgs[sd], I, K, rng, stats)
        ups[i], los[i] = up, lo
        g = [np.unique(np.concatenate([[a, b], interior(a, b, 8, rng)])) for a, b in I]
        nf = float_rnorm(Cds[sd], *g).ravel(); npts += nf.size
        nbad += int(np.sum((nf < lo * (1 - 1e-10)) | (nf > up * (1 + 1e-10))))
        marg_lo = min(marg_lo, float((nf.min() - lo) / up)); marg_up = min(marg_up, float((up - nf.max()) / up))
    cpu = time.process_time() - c0
    tag = 'K%d %s%d cells' % (K, label, len(cells))
    rec('B', '%s jets at 27 points' % tag, stats['jets'][0] == 0, 'violations %d, max use of bound %.7f' % tuple(stats['jets']))
    rec('B', '%s Rf at 27 points' % tag, stats['Rf'][0] == 0, 'violations %d, max use of bound %.3g' % tuple(stats['Rf']))
    rec('B', '%s |R^| cell vs points' % tag, stats['rnorm'][0] == 0, 'non-intersecting %d' % stats['rnorm'][0])
    rec('C', '%s float |R^| contained' % tag, nbad == 0, '%d points, outside %d, min margin (nf-lo)/up %.3g, (up-nf)/up %.3g; %.1fs CPU'
        % (npts, nbad, marg_lo, marg_up, cpu))
    if old:
        tin, tout = os.path.join(HERE, '_tf_in.npz'), os.path.join(HERE, '_tf_out.npz')
        np.savez(tin, seeds=np.array([c[0] for c in cells]), I=np.array([c[1] for c in cells]))
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
        subprocess.run([sys.executable, os.path.join(HERE, 'old_cells.py'), tin, tout, str(K)], env=env, check=True)
        O = np.load(tout)
        inter = np.maximum(los, O['lo']) <= np.minimum(ups, O['up'])
        wr = (ups - los) / (O['up'] - O['lo'])
        rec('C', '%s intersects old (rig2)' % tag, inter.all(), 'non-intersecting %d' % int((~inter).sum()))
        rec('C', '%s width <= 1.03 x old' % tag, wr.max() <= 1.03, 'width new/old: max %.6f, median %.6f, min %.6f'
            % (wr.max(), np.median(wr), wr.min()))
        os.remove(tin); os.remove(tout)
    return ups, los


# =============================== D: the pilot box ===============================
def pilot_grid():
    w = BL.asball(1.0) / CL.CHART.a
    xi = -((w + (w * w + 1.0).sqrt()).log())
    t_end = math.ceil(float(((xi - CL.CHART.xa) / CL.CHART.h - 1.0).upper()) / CL.SNAP) * CL.SNAP
    H0 = 2.0 ** -7
    s0 = float(CL.snap(-0.043619990348815918)); x0 = float(CL.snap(0.8660249710083008))
    def grid(lo, hi, h): n = int(round((hi - lo) / h)); return [(lo + i * h, lo + (i + 1) * h) for i in range(n)]
    return grid(t_end - 2 ** -4, t_end, H0), grid(s0 - 2 ** -4, s0 + 2 ** -4, H0), grid(x0 - 2 ** -4, x0 + 2 ** -4, H0)


def sec_W(K, cells, rng, old=True, label=''):
    """W: the new workload (RIG-COND's closed form): the list path with shared contractions (cells3.cell_jets_tmk_shared,
    one list per seed, as bnbfull.py's refinement) and rnew's |R^| bounds.  Jets against point cells at 27 points per
    cell (pw, rigorous); rnew's bounds at those 27 point cells must meet the cell's; g0's float |R^| at 1,000 points per
    cell inside the bounds; the tensor-product path on the same cell must agree; the old code (rig3c) must intersect."""
    import cells3 as C3, rnew as RN
    TK.set_order(K)
    by = {}
    for i, (sd, I) in enumerate(cells):
        by.setdefault(sd, []).append(i)
    ups, los = np.zeros(len(cells)), np.zeros(len(cells))
    jv, ju, nonint, nbad, npts = 0, 0.0, 0, 0, 0
    marg_lo = marg_up = np.inf; tp_ok = True; tp_w = []
    c0 = time.process_time()
    for sd, ii in by.items():
        bg = CL.Background(sd); Z = np.load(CL.APP[sd]); Cd = {k: Z[k] for k in Z.files}
        arr = np.array([cells[i][1] for i in ii], float)
        F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, arr, 2)
        up, lo = RN.rnorm_bounds(F, Xt, Ut)
        ups[ii], los[ii] = up, lo
        for j, i in enumerate(ii):
            I = cells[i][1]
            P3 = [np.array([a, interior(a, b, 1, rng)[0], b]) for a, b in I]
            Fp, (Up, Vp, Xp) = CL.cell_jets_tmk_tp(bg, [(p, p) for p in P3[0]], [(p, p) for p in P3[1]], [(p, p) for p in P3[2]], 2)
            upp, lop = RN.rnorm_bounds(Fp, Xp, Up)
            dax = [(P3[q] - 0.5 * (I[q][0] + I[q][1])) / (0.5 * (I[q][1] - I[q][0])) for q in range(3)]
            dl = np.stack([g.ravel() for g in np.meshgrid(*dax, indexing='ij')])
            KC = TK.kc(); npt = dl.shape[1]
            for k in CL.FIELDS:
                Tc, Tp = F[k].c, Fp[k].c
                NB = Tc.shape[0]
                v, u = pw(Tc.c[:, :, j], Tc.rad[:, j], Tp.c.reshape(KC, NB, npt).transpose(0, 2, 1), Tp.rad.reshape(NB, npt).T, dl, K)
                jv += v; ju = max(ju, u)
            nonint += int(np.sum((lop.ravel() > up[j]) | (lo[j] > upp.ravel())))
            g = [np.unique(np.concatenate([[a, b], interior(a, b, 8, rng)])) for a, b in I]
            nf = float_rnorm(Cd, *g).ravel(); npts += nf.size
            nbad += int(np.sum((nf < lo[j] * (1 - 1e-10)) | (nf > up[j] * (1 + 1e-10))))
            marg_lo = min(marg_lo, float((nf.min() - lo[j]) / up[j])); marg_up = min(marg_up, float((up[j] - nf.max()) / up[j]))
            Ft, (Ut2, Vt2, Xt2) = CL.cell_jets_tmk_tp(bg, [I[0]], [I[1]], [I[2]], 2)
            ut, lt = RN.rnorm_bounds(Ft, Xt2, Ut2); ut, lt = float(ut.ravel()[0]), float(lt.ravel()[0])
            tp_ok = tp_ok and max(lt, lo[j]) <= min(ut, up[j]); tp_w.append((up[j] - lo[j]) / (ut - lt))
    cpu = time.process_time() - c0
    tag = 'K%d %s%d cells' % (K, label, len(cells))
    rec('W', '%s list-path jets at 27 points' % tag, jv == 0, 'violations %d, max use of bound %.7f' % (jv, ju))
    rec('W', '%s rnew |R^| cell vs points' % tag, nonint == 0, 'non-intersecting %d' % nonint)
    rec('W', '%s float |R^| inside rnew bounds' % tag, nbad == 0, '%d points, outside %d, min margin (nf-lo)/up %.3g, (up-nf)/up %.3g; %.1fs CPU'
        % (npts, nbad, marg_lo, marg_up, cpu))
    rec('W', '%s list path vs tensor-product path' % tag, tp_ok and max(tp_w) < 1.03,
        'all intersect %s, width ratio list/tp in [%.6f, %.6f]' % (tp_ok, min(tp_w), max(tp_w)))
    if old:
        tin, tout = os.path.join(HERE, '_tw_in.npz'), os.path.join(HERE, '_tw_out.npz')
        np.savez(tin, seeds=np.array([c[0] for c in cells]), I=np.array([c[1] for c in cells], float))
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
        p = subprocess.run([sys.executable, os.path.join(HERE, 'old_w.py'), tin, tout, str(K)], capture_output=True, text=True, env=env, timeout=3000)
        if p.returncode != 0:
            rec('W', '%s old (rig3c) run' % tag, False, p.stderr[-400:]); return ups, los
        Zo = np.load(tout); uo, lo_ = Zo['up'], Zo['lo']
        os.remove(tin); os.remove(tout)
        inter = np.maximum(los, lo_) <= np.minimum(ups, uo)
        wr = (ups - los) / (uo - lo_)
        rec('W', '%s new vs old (rig3c) intersect' % tag, bool(inter.all()), '%d of %d cells' % (int(inter.sum()), len(cells)))
        rec('W', '%s width new/old' % tag, bool(wr.max() < 1.03), 'ratio in [%.8f, %.8f]' % (wr.min(), wr.max()))
    return ups, los


def remat_identity(rng):
    """cells.remat (RIG-FAST: exact zeros skipped) against rig2's, entry for entry, and lower degrees as leading rows"""
    ok = True; n_ = 0
    for trial in range(6):
        w = 2.0 ** -int(rng.integers(2, 10)); lo = -1 + w * int(rng.integers(0, int(2 / w))); hi = lo + w
        for n in (2, 7, 15, 40, 48):
            for M in (7, 8):
                A = CL.remat(lo, hi, n, M); B = CL._remat_rig2(lo, hi, n, M); n_ += 1
                ok = ok and np.array_equal(A.mid, B.mid) and np.array_equal(A.rad, B.rad)
                if n == 48:
                    for n2 in (47, 46, 8):
                        C = CL._remat_rig2(lo, hi, n2, M)
                        ok = ok and np.array_equal(A.mid[:n2 + 1], C.mid) and np.array_equal(A.rad[:n2 + 1], C.rad)
    rec('A', 'remat identical to rig2', ok, '%d (interval, degree, M) cases, and slices of degree 48' % n_)


def sec_D(rng):
    tI, sI, xI = pilot_grid()
    bg = CL.Background(2); Z = np.load(CL.APP[2]); Cd = {k: Z[k] for k in Z.files}
    # float |R^| at 27 points per cell (3 per axis), as slabs
    c0 = time.process_time()
    P = [[np.array([a, interior(a, b, 1, rng)[0], b]) for a, b in I] for I in (tI, sI, xI)]
    sg = np.concatenate(P[1]); xg = np.concatenate(P[2])
    mn = np.zeros((len(tI), len(sI), len(xI))); mx = np.zeros_like(mn)
    for i in range(len(tI)):
        nf = float_rnorm(Cd, P[0][i], sg, xg).reshape(3, len(sI), 3, len(xI), 3)
        mn[i] = nf.min(axis=(0, 2, 4)); mx[i] = nf.max(axis=(0, 2, 4))
    print('  pilot float 27 points/cell: %.1fs CPU' % (time.process_time() - c0), flush=True)
    res = {}
    for K in (2, 3, 4):
        TK.set_order(K)
        c0 = time.process_time()
        F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bg, tI, sI, xI, 2)
        up, lo = RH.rnorm(F, Xt, Ut, chunk=128)
        cpu = time.process_time() - c0; CAP.clear()
        O = np.load(os.path.join(HERE, 'old512_K%d.npz' % K))
        assert np.array_equal(O['tI'], np.array(tI)) and np.array_equal(O['sI'], np.array(sI)) and np.array_equal(O['xI'], np.array(xI))
        inter = np.maximum(lo, O['lo']) <= np.minimum(up, O['up'])
        wr = (up - lo) / (O['up'] - O['lo'])
        sup_new = (lo.max(), up.max()); sup_old = (O['lo'].max(), O['up'].max())
        tag = 'pilot K%d' % K
        rec('D', '%s intersects old (2,048 cells)' % tag, inter.all(), 'non-intersecting %d; %.2f ms/cell CPU' % (int((~inter).sum()), 1e3 * cpu / up.size))
        rec('D', '%s width <= 1.03 x old' % tag, wr.max() <= 1.03, 'width new/old: max %.8f, median %.8f, min %.8f' % (wr.max(), np.median(wr), wr.min()))
        rec('D', '%s sup intervals intersect' % tag, max(sup_new[0], sup_old[0]) <= min(sup_new[1], sup_old[1]),
            'new [%.12f, %.12f], old [%.12f, %.12f]' % (sup_new + sup_old))
        bad = (mn < lo * (1 - 1e-10)) | (mx > up * (1 + 1e-10))
        rec('D', '%s float |R^| at 27 points/cell' % tag, not bad.any(), '%d points, cells failing %d, min margins %.3g / %.3g'
            % (27 * mn.size, int(bad.sum()), ((mn - lo) / up).min(), ((up - mx) / up).min()))
        res[K] = (up, lo)
    # 1,000 points per cell on 100 cells (K = 3 enclosures): the 50 with the largest upper bound and 50 random
    up, lo = res[3]
    order = np.argsort(up.ravel())[::-1]
    pick = list(order[:50]) + list(rng.choice(order[50:], 50, replace=False))
    nbad = 0; npts = 0; ml = mu = np.inf
    c0 = time.process_time()
    for f in pick:
        i, j, k = np.unravel_index(f, up.shape)
        g = [np.unique(np.concatenate([[a, b], interior(a, b, 8, rng)])) for a, b in (tI[i], sI[j], xI[k])]
        nf = float_rnorm(Cd, *g).ravel(); npts += nf.size
        for K in (2, 3, 4):
            u, l = res[K][0][i, j, k], res[K][1][i, j, k]
            nbad += int(np.sum((nf < l * (1 - 1e-10)) | (nf > u * (1 + 1e-10))))
        ml = min(ml, float((nf.min() - lo[i, j, k]) / up[i, j, k])); mu = min(mu, float((up[i, j, k] - nf.max()) / up[i, j, k]))
    rec('D', 'pilot K2,3,4 float |R^| at 1,000 points/cell', nbad == 0,
        '100 cells, %d points, outside %d, K3 min margins %.3g / %.3g; %.1fs CPU' % (npts, nbad, ml, mu, time.process_time() - c0))
    # B on the 8 cells with the largest upper bound, K = 3
    TK.set_order(3)
    stats = {'jets': [0, 0.0], 'Rf': [0, 0.0], 'rnorm': [0], 'cells': 0}
    for f in order[:8]:
        i, j, k = np.unravel_index(f, up.shape)
        sec_B(bg, [tI[i], sI[j], xI[k]], 3, rng, stats)
    rec('B', 'pilot K3 8 top cells: jets/Rf at 27 points', stats['jets'][0] == 0 and stats['Rf'][0] == 0 and stats['rnorm'][0] == 0,
        'violations %d / %d / %d, max use %.3g / %.3g' % (stats['jets'][0], stats['Rf'][0], stats['rnorm'][0], stats['jets'][1], stats['Rf'][1]))


# =============================== E: mutants ===============================
def sec_E():
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    out = {}
    for name, (fname, reps, what) in MUTANTS.items():
        t0 = time.time()
        p = subprocess.run([sys.executable, os.path.abspath(__file__), '--mutant', name], capture_output=True, text=True,
                           env=env, timeout=3000)
        fails = [l for l in p.stdout.splitlines() if l.startswith('FAIL')]
        caught = p.returncode == 3 and len(fails) > 0
        secs = sorted(set(l.split()[1] for l in fails))
        det = 'drops the %s (%s): exit %d, %d checks failed (sections %s)%s; %.0fs' % (
            what, fname, p.returncode, len(fails), ','.join(secs) or '-', '' if p.returncode in (0, 3) else ' CRASH: ' + p.stderr[-300:].replace('\n', ' | '),
            time.time() - t0)
        rec('E', 'mutant %s caught' % name, caught, det)
        out[name] = dict(what=what, file=fname, exit=p.returncode, failed=fails)
    return out


if __name__ == '__main__':
    T0 = time.time(); C0 = time.process_time()
    print('t_fast: %s%s' % ('mutant ' + MUT if MUT else 'full' if not QUICK else 'quick', ''), flush=True)
    for K in (1, 2, 3, 4):
        c0 = time.process_time()
        sec_A(K, 100 + K)
        print('  A K=%d: %.1fs CPU' % (K, time.process_time() - c0), flush=True)
    rng = np.random.default_rng(7)
    remat_identity(rng)
    ball_pow(np.random.default_rng(11))
    if not MUT:
        aud1_controls()
    if QUICK:
        sec_BC(3, rand_cells(6, rng), rng, old=False)
        sec_W(3, rand_cells(6, rng), rng, old=True)
    else:
        sec_W(3, rand_cells(60, rng), rng, old=True)
        sec_W(2, rand_cells(10, rng), rng, old=True)
        sec_W(4, rand_cells(10, rng), rng, old=True)
        sec_BC(3, rand_cells(100, rng), rng, old=True)
        sec_BC(2, rand_cells(10, rng), rng, old=True)
        sec_BC(4, rand_cells(10, rng), rng, old=True)
        sec_D(rng)
    mut = sec_E() if not QUICK else None
    nfail = sum(not r['ok'] for r in REC)
    print('t_fast %s: %d checks, %d failed; %.0fs CPU, %.0fs wall' % ('mutant ' + MUT if MUT else 'full' if not QUICK else 'quick',
                                                                      len(REC), nfail, time.process_time() - C0, time.time() - T0), flush=True)
    if MUT:
        sys.exit(3 if nfail else 0)
    json.dump(dict(mode='quick' if QUICK else 'full', checks=REC, mutants=mut, cpu_s=time.process_time() - C0, wall_s=time.time() - T0),
              open(os.path.join(HERE, 't_fast_result.json' if not QUICK else 't_fast_result_quick.json'), 'w'), indent=1)
    sys.exit(0 if nfail == 0 else 1)
