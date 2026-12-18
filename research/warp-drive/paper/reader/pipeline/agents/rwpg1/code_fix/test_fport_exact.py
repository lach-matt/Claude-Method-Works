"""R-WP-G1: an exact test of WP-G1's interval port (fport.fport, fport.fjport) against a rational transcription of the
text, with mutation controls that run the mutated port itself.

    python3 test_fport_exact.py --code DIR [--n 400] [--out FILE.json]

Text transcribed (chapters/87-ten-l5.md, md5 102eaeba):
  87:5825-5826  f0 = kap0/c + (1/2)|T| C0 (1/zb + 1/c),  f1 = kap0 + (1/2)|T| C0,  f2 = 2 Om (1 + 1/zb + 1/c)^(1/2)
  87:6394-6399  A = 1/zb + 1/c; where c/zb^2 + 1/zb <= 2: f2o = sqrt2 Om (A(1 + cA))^(1/2), f2i = sqrt2 Om (1/A + c)^(1/2);
                elsewhere f2o = f2i = f2
  87:9238-9244  k_o = max(1/c, n/zb), k_i = max(1, (1 - n)/z), f^o = sqrt2 Om k_o s, f^i = sqrt2 Om k_i s,
                s = (1/k_o + c/k_i)^(1/2); where f^o <= f2o and f^i <= f2i the j-forms are f^o, f^i, elsewhere f2o, f2i;
                n = min(zb/c, 1) (WP-G1's rule)
Every quantity is computed exactly in rationals at sample points of each argument box (a square root is compared through
its square, all quantities being nonnegative); the check is lo <= value <= hi for each of f0, f1, f2, f2o, f2i, f2oj, f2ij
and that a decided branch cell has the test on the decided side at every sample.  Each mutation is applied to fport.py's
source text, the mutated module is executed, and the same check must FAIL on it.  stdlib + numpy."""
import os, sys, json, time, argparse, types
from fractions import Fraction as Fr
import numpy as np

MUT = {  # name: (old, new) in fport.py; each must make the exact check fail
    'M1_f0_without_1_over_c': ('f0 = kap0 / c + h * A', 'f0 = kap0 + h * A'),
    'M2_h_without_half': ('h = HALF * nT * C0', 'h = nT * C0'),
    'M3_f2_without_1': ('f2 = TWO * Om * (IV(1.0) + A).sqrt()', 'f2 = TWO * Om * A.sqrt()'),
    'M4_branch_on_lower_end': ('yes = test.hi <= 2.0', 'yes = test.lo <= 2.0'),
    'M5_ki_with_zb': ('        ki = _imax(one, m1 / z)\n        ki = IV(np.where(above',
                      '        ki = _imax(one, m1 / zb)\n        ki = IV(np.where(above'),
    'M6_dom_on_wrong_ends': ('dom = (fo.hi <= f2o.lo) & (fi.hi <= f2i.lo)', 'dom = (fo.lo <= f2o.hi) & (fi.lo <= f2i.hi)'),
    'M7_add_not_outward': ('return IV(np.maximum(dn(self.lo + o.lo), 0.0), up(self.hi + o.hi))',
                           'return IV(np.maximum(self.lo + o.lo, 0.0), self.hi + o.hi)'),
}


def load(code, mut=None):
    src = open(os.path.join(code, 'fport.py')).read()
    if mut is not None:
        old, new = MUT[mut]
        assert src.count(old) >= 1, '%s: the text to mutate does not occur' % mut
        src = src.replace(old, new, 1)              # the first occurrence: fport/fjport precede the float twins
    m = types.ModuleType('fport_t'); m.__file__ = os.path.join(code, 'fport.py')
    exec(compile(src, m.__file__, 'exec'), m.__dict__)
    return m


def boxes(n, rng):
    """n argument boxes (lo, hi) per argument, floats; widths from point to 5 % relative"""
    rel = rng.choice([0.0, 1e-9, 1e-6, 1e-3, 0.05], n)
    def bx(c):
        return c * (1 - rel), c * (1 + rel)
    kap = np.exp(rng.uniform(np.log(0.5), np.log(50.0), n))
    nT = np.exp(rng.uniform(np.log(0.01), np.log(2.0), n))
    C0 = np.where(rng.random(n) < 0.1, 0.0, np.exp(rng.uniform(np.log(1e-3), np.log(5.0), n)))
    zb = np.exp(rng.uniform(np.log(0.003), np.log(3.0), n))                    # both sides of the branch test
    c = rng.uniform(0.30, 0.499, n)
    z = zb * np.exp(rng.uniform(0.0, np.log(20.0), n))                         # z >= zb
    Om = np.exp(rng.uniform(np.log(0.05), np.log(5.0), n))
    B = {k: bx(v) for k, v in dict(kap=kap, nT=nT, C0=C0, zb=zb, c=c, z=z, Om=Om).items()}
    # keep z >= zb on the boxes and c < 1/2
    B['z'] = (np.maximum(B['z'][0], B['zb'][1]), np.maximum(B['z'][1], B['zb'][1]))
    B['c'] = (B['c'][0], np.minimum(B['c'][1], 0.4999))
    return B


def exact(p):
    """the text's values at one point p (dict of Fractions); squares for the root forms"""
    kap, nT, C0, zb, c, z, Om = (p[k] for k in ('kap', 'nT', 'C0', 'zb', 'c', 'z', 'Om'))
    A = 1 / zb + 1 / c
    h = Fr(1, 2) * nT * C0
    f0 = kap / c + h * A
    f1 = kap + h
    f2s = 4 * Om * Om * (1 + A)
    test = c / zb ** 2 + 1 / zb
    if test <= 2:
        f2os = 2 * Om * Om * A * (1 + c * A); f2is = 2 * Om * Om * (1 / A + c)
    else:
        f2os = f2is = f2s
    n = min(zb / c, Fr(1))
    ko = max(1 / c, n / zb); ki = max(Fr(1), (1 - n) / z)
    ss = 1 / ko + c / ki
    fos = 2 * Om * Om * ko * ko * ss; fis = 2 * Om * Om * ki * ki * ss
    if fos <= f2os and fis <= f2is:
        jos, jis = fos, fis
    else:
        jos, jis = f2os, f2is
    return dict(f0=f0, f1=f1, f2=f2s, f2o=f2os, f2i=f2is, f2oj=jos, f2ij=jis), test


SQ = ('f2', 'f2o', 'f2i', 'f2oj', 'f2ij')


def check(FP, B, rng, k_pts=8):
    n = len(B['kap'][0])
    iv = {k: FP.IV(B[k][0], B[k][1]) for k in B}
    try:
        P = FP.fport(iv['kap'], iv['nT'], iv['C0'], iv['zb'], iv['c'], iv['Om'])
        J = FP.fjport(iv['Om'], iv['c'], iv['zb'], iv['z'], 'zb/c', P['f2o'], P['f2i'])
    except (AssertionError, ValueError, ZeroDivisionError) as e:
        return dict(ok=False, error='%s: %s' % (type(e).__name__, e))
    got = dict(f0=P['f0'], f1=P['f1'], f2=P['f2'], f2o=P['f2o'], f2i=P['f2i'], f2oj=J['f2oj'], f2ij=J['f2ij'])
    bad = {k: 0 for k in got}; badbr = 0; npts = 0
    first = None
    for i in range(n):
        for q in range(k_pts):
            p = {}
            for k in B:
                lo, hi = B[k][0][i], B[k][1][i]
                if q == 0:
                    x = lo
                elif q == 1:
                    x = hi
                else:
                    x = lo + (hi - lo) * rng.random()
                p[k] = Fr(float(x))
            if p['z'] < p['zb']:
                p['z'] = p['zb']
            v, test = exact(p)
            npts += 1
            br = int(P['branch'][i])
            if (br == 1 and not test <= 2) or (br == 0 and not test > 2):
                badbr += 1
            for k, g in got.items():
                lo, hi = Fr(float(g.lo[i])), Fr(float(g.hi[i]))
                ok = (lo * lo <= v[k] <= hi * hi) if k in SQ else (lo <= v[k] <= hi)
                if not ok:
                    bad[k] += 1
                    if first is None:
                        first = dict(box=i, name=k, lo=float(g.lo[i]), hi=float(g.hi[i]),
                                     value=float(v[k]) if k not in SQ else float(v[k]) ** 0.5)
    ok = not any(bad.values()) and badbr == 0
    return dict(ok=ok, points=npts, misses=bad, branch_misses=badbr, first_miss=first,
                branch_counts={str(b): int(np.sum(P['branch'] == b)) for b in (-1, 0, 1)},
                dominated=int(np.sum(J['dominated'])))


def point_twin(FP, rng, n=2000):
    """fpoint/fjpoint (the float twins S7 tests) against the exact values at points: relative error"""
    B = boxes(n, rng)
    x = {k: B[k][0] for k in B}
    P = FP.fpoint(x['kap'], 0 * x['kap'] + x['nT'], x['C0'], x['zb'], x['c'], x['Om'])
    nn = np.minimum(x['zb'] / x['c'], 1.0)
    jo, ji = FP.fjpoint(x['Om'], x['c'], x['zb'], x['z'], nn, P['f2o'], P['f2i'])
    worst = 0.0
    for i in range(n):
        p = {k: Fr(float(x[k][i])) for k in x}
        v, _ = exact(p)
        for k, g in (('f0', P['f0']), ('f1', P['f1']), ('f2', P['f2']), ('f2oj', jo), ('f2ij', ji)):
            t = float(v[k]) ** 0.5 if k in SQ else float(v[k])
            if t > 0:
                worst = max(worst, abs(float(g[i]) - t) / t)
    return worst


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--code', required=True); ap.add_argument('--n', type=int, default=400)
    ap.add_argument('--out')
    a = ap.parse_args()
    t0 = time.process_time()
    res = {}
    FP = load(a.code)
    res['exact_port'] = check(FP, boxes(a.n, np.random.default_rng(11)), np.random.default_rng(12))
    res['point_twin_maxrel'] = point_twin(FP, np.random.default_rng(13))
    res['point_twin_ok'] = res['point_twin_maxrel'] < 1e-13
    print('%-4s exact_port %s' % ('PASS' if res['exact_port']['ok'] else 'FAIL', json.dumps(res['exact_port'])[:400]))
    print('%-4s point_twin maxrel %.2e' % ('PASS' if res['point_twin_ok'] else 'FAIL', res['point_twin_maxrel']))
    mut = {}
    for name in MUT:
        r = check(load(a.code, name), boxes(a.n, np.random.default_rng(11)), np.random.default_rng(12))
        mut[name] = dict(caught=not r['ok'], misses=r.get('misses'), branch_misses=r.get('branch_misses'), error=r.get('error'),
                         first_miss=r.get('first_miss'))
        print('%-4s %s caught=%s %s' % ('PASS' if not r['ok'] else 'FAIL', name, not r['ok'],
                                        json.dumps(r.get('misses') or r.get('error'))[:200]))
    res['mutations'] = mut
    allp = res['exact_port']['ok'] and res['point_twin_ok'] and all(m['caught'] for m in mut.values())
    res['all_pass'] = allp; res['cpu'] = time.process_time() - t0; res['code'] = os.path.abspath(a.code)
    import hashlib
    res['fport_md5'] = hashlib.md5(open(os.path.join(a.code, 'fport.py'), 'rb').read()).hexdigest()
    print('ALL PASS' if allp else 'SOME FAIL', 'cpu %.1f' % res['cpu'])
    if a.out:
        json.dump(res, open(a.out, 'w'), indent=1, default=float)
    return 0 if allp else 1


if __name__ == '__main__':
    sys.exit(main())
