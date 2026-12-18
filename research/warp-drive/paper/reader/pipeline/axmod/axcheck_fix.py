"""WP-AX checker: the sidecars NAME of axmod.py in a store, against the store and the input sidecars, in exact arithmetic.
For every complete chunk:
  binding    the sidecar is complete, its meta names NAME, MODULE_MD5, the run's background and the chunk's sha256, ids equal;
             config.json registers NAME with MODULE_MD5;
  inputs     the chunk's CPL and CPF sidecars are complete and bound to the chunk (name, background, sha256, ids) and to
             the module md5 config.json registers for them;
  outward    Mp_m^2 >= 7 M_m^2, Hp_m >= H_m, Fp_m^2 >= FD_m^2 + FY_m^2, Maleph >= M_0, and every A_j_jp_raw >= the recursion
             evaluated exactly (fractions) on the written Mp, Fp, Hp (so >= the recursion on the exact primes: monotone);
  meet       Q = min(Q_raw, Q of the parent) exactly, Q <= Q_raw;
  isotony    every Q of a child <= the parent's Q;
  finite     every Q finite where the inputs are finite.
[R-WP-AX code_fix] Each outward check is made on its own inputs: a quantity whose inputs are all finite is checked in
exact arithmetic and must be finite; one with a non-finite input must be +inf (the exact value is +inf, with 0 * inf = 0
for the exact A_00 = 0). The original skipped every check of a cell when any of its twelve inputs was non-finite, which
is every interior cell of a cpfmod2 store with WPCPF_IMAX=0. A missing key is reported, not a crash.
usage: axcheck.py RUN NAME MODULE_MD5 [CPL CPF]   (exit 1 on any problem)"""
import sys, os, json, glob, math, hashlib
from fractions import Fraction as Fr
import numpy as np

NEED_M = 2


def complete(fn):
    return (os.path.exists(fn) and os.path.exists(fn + '.sha256') and
            hashlib.sha256(open(fn, 'rb').read()).hexdigest() == open(fn + '.sha256').read().split()[0])


INF = math.inf


def X(v):
    """exact value of a float: a Fraction, or +inf (NaN counts as +inf, as axmod does)"""
    v = float(v)
    return Fr(v) if math.isfinite(v) else INF


def xmul(a, b):
    return Fr(0) if (a == 0 or b == 0) else (INF if (a == INF or b == INF) else a * b)


def xadd(a, b):
    return INF if (a == INF or b == INF) else a + b


def exact_rec(Mp, Fp, Hp, N=4):
    """the recursion in exact arithmetic over Fractions and +inf (0 * inf = 0, so the exact A_00 = 0 drops H'_m)"""
    A = {(0, 0): Fr(0)}
    for j in range(1, N):
        for jp in range(j + 1):
            s = Fr(0)
            for m in range(j):
                t = Fr(0)
                if jp == j - m:
                    t = xadd(t, Mp[m])
                if jp == j - 1 - m:
                    t = xadd(t, Fp[m])
                if jp <= j - 1 - m:
                    t = xadd(t, xmul(Hp[m], A[(j - 1 - m, jp)]))
                s = xadd(s, xmul(Fr(math.comb(j, m + 1)), t))
            A[(j, jp)] = s
    return A


def geq(w, v):
    """the written float w is >= the exact v (v a Fraction or +inf); +inf >= anything"""
    w = float(w)
    if math.isnan(w):
        return False
    if v == INF:
        return w == INF
    return w == INF or Fr(w) >= v


def main(run, name, md5, cpl='cpl', cpf='cpf'):
    run = os.path.abspath(run)
    cfg = json.load(open(os.path.join(run, 'config.json')))
    probs = []
    if cfg.get('extras', {}).get(name, {}).get('md5') != md5:
        probs.append('config.json does not register %s with %s' % (name, md5))
    lev = {}
    for f in sorted(glob.glob(os.path.join(run, 'levels', 'L??.npz'))):
        Z = np.load(f); L = int(os.path.basename(f)[1:3])
        lev[L] = dict(parent=Z['parent'], plev=Z['plev'] if 'plev' in Z.files else np.full(len(Z['box']), L - 1), chunk=Z['chunk'])
    vals = {}                                           # (level, id) -> {key: Q}
    nchunks = ncells = 0
    order = []
    for f in sorted(glob.glob(os.path.join(run, 'store', 'L??', 'c?????.npz'))):
        if not complete(f):
            continue
        L = int(f.split(os.sep)[-2][1:]); sha = open(f + '.sha256').read().split()[0]
        Z = np.load(f)
        S = {}
        for nm in (name, cpl, cpf):
            sf = f[:-4] + '.' + nm + '.npz'
            if not complete(sf):
                probs.append('%s: %s missing or damaged' % (sf, nm)); S = None; break
            E = np.load(sf); m = json.loads(str(E['meta']))
            if m.get('name') != nm or m.get('background') != cfg['background'] or m.get('chunk_sha256') != sha or not np.array_equal(E['id'], Z['id']):
                probs.append('%s: not bound to its chunk' % sf)
            if nm == name and m.get('module_md5') != md5:
                probs.append('%s: module md5 %s, expected %s' % (sf, m.get('module_md5'), md5))
            if nm != name and m.get('module_md5') != cfg.get('extras', {}).get(nm, {}).get('md5'):
                probs.append('%s: module md5 %s, config.json registers %s' % (sf, m.get('module_md5'), cfg.get('extras', {}).get(nm, {}).get('md5')))
            S[nm] = E
        if S is None:
            continue
        nchunks += 1
        Xs, C, F = S[name], S[cpl], S[cpf]
        for c, i in enumerate(Z['id'].tolist()):
            ncells += 1
            q = lambda k: float(Xs[k][c])
            need = ['M_%d' % m for m in range(NEED_M + 1)] + ['H_%d' % m for m in range(NEED_M + 1)]
            needf = ['FD_%d' % m for m in range(NEED_M + 1)] + ['FY_%d' % m for m in range(NEED_M + 1)]
            outk = (['Mp_%d' % m for m in range(NEED_M + 1)] + ['Hp_%d' % m for m in range(NEED_M + 1)] +
                    ['Fp_%d' % m for m in range(NEED_M + 1)] + ['A_%d_%d' % (j, jp) for j in range(1, NEED_M + 2) for jp in range(j + 1)] +
                    ['Maleph'])
            miss = [k for k in need if k not in C.files] + [k for k in needf if k not in F.files] + \
                   [k for k in outk if k not in Xs.files or k + '_raw' not in Xs.files]
            if miss:
                probs.append('%s cell %d: keys missing: %s' % (f, i, ','.join(miss))); continue
            M = [X(C['M_%d' % m][c]) for m in range(NEED_M + 1)]; H = [X(C['H_%d' % m][c]) for m in range(NEED_M + 1)]
            FD = [X(F['FD_%d' % m][c]) for m in range(NEED_M + 1)]; FY = [X(F['FY_%d' % m][c]) for m in range(NEED_M + 1)]
            raw = {k[:-4]: float(Xs[k][c]) for k in Xs.files if k.endswith('_raw')}
            exact = {}                                   # the exact quantity each output must bound
            for m in range(NEED_M + 1):
                exact['Mp_%d' % m] = INF if M[m] == INF else 7 * M[m] ** 2            # compared squared
                exact['Hp_%d' % m] = H[m]
                exact['Fp_%d' % m] = INF if INF in (FD[m], FY[m]) else FD[m] ** 2 + FY[m] ** 2
            exact['Maleph'] = M[0]
            for m in range(NEED_M + 1):
                for k in ('Mp_%d' % m, 'Fp_%d' % m):
                    w = raw[k]
                    ok = (w == INF) if exact[k] == INF else (math.isfinite(w) and w >= 0 and Fr(w) ** 2 >= exact[k]) or w == INF
                    if not ok:
                        probs.append('%s cell %d: %s below %s' % (f, i, k, 'sqrt7 M_%d' % m if k[0] == 'M' else '(FD^2+FY^2)^1/2'))
                if not geq(raw['Hp_%d' % m], exact['Hp_%d' % m]):
                    probs.append('%s cell %d: Hp_%d below H_%d' % (f, i, m, m))
            if not geq(raw['Maleph'], exact['Maleph']):
                probs.append('%s cell %d: Maleph below M_0' % (f, i))
            ex = exact_rec([X(raw['Mp_%d' % m]) for m in range(NEED_M + 1)], [X(raw['Fp_%d' % m]) for m in range(NEED_M + 1)],
                           [X(raw['Hp_%d' % m]) for m in range(NEED_M + 1)], NEED_M + 2)
            for (j, jp), v in ex.items():
                if j >= 1:
                    exact['A_%d_%d' % (j, jp)] = v
                    if not geq(raw['A_%d_%d' % (j, jp)], v):
                        probs.append('%s cell %d: A_%d_%d_raw below the exact recursion' % (f, i, j, jp))
            # finiteness: an output whose exact value is finite must be finite (the exact recursion on the inputs' primes)
            exin = exact_rec([INF if M[m] == INF else Fr(1) for m in range(NEED_M + 1)],
                             [INF if INF in (FD[m], FY[m]) else Fr(1) for m in range(NEED_M + 1)],
                             [INF if H[m] == INF else Fr(1) for m in range(NEED_M + 1)], NEED_M + 2)
            Q = {k: q(k) for k in raw}
            for k, v in Q.items():
                if math.isnan(v) or v > raw[k]:
                    probs.append('%s cell %d: %s above its raw' % (f, i, k))
                if k.startswith('A_'):
                    shouldfin = exin[(int(k[2]), int(k[4]))] != INF
                elif k in exact:
                    shouldfin = exact[k] != INF
                else:
                    shouldfin = True
                if shouldfin and not math.isfinite(v):
                    probs.append('%s cell %d: %s not finite' % (f, i, k))
            vals[(L, i)] = Q
            order.append((L, i, f, raw))
    for (L, i, f, raw) in order:
        p = int(lev[L]['parent'][i])
        if p < 0:
            if any(vals[(L, i)][k] != raw[k] for k in raw):
                probs.append('%s cell %d: level-0 Q differs from raw' % (f, i))
            continue
        pl = int(lev[L]['plev'][i])
        if (pl, p) not in vals:
            probs.append('%s cell %d: parent (%d, %d) has no checked sidecar' % (f, i, pl, p)); continue
        P = vals[(pl, p)]
        for k in raw:
            want = min(raw[k] if math.isfinite(raw[k]) else math.inf, P[k])
            if vals[(L, i)][k] != want:
                probs.append('%s cell %d: %s is not min(raw, parent)' % (f, i, k))
            if vals[(L, i)][k] > P[k]:
                probs.append('%s cell %d: %s above the parent\'s (isotony)' % (f, i, k))
    for s in probs[:40]:
        print('  ' + s)
    print('axcheck %s %s: %d chunks, %d cells, %d problems' % (run, name, nchunks, ncells, len(probs)))
    return 1 if probs else 0


if __name__ == '__main__':
    a = sys.argv[1:]
    sys.exit(main(*a))
