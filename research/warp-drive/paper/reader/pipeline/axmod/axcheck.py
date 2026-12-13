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
usage: axcheck.py RUN NAME MODULE_MD5 [CPL CPF]   (exit 1 on any problem)"""
import sys, os, json, glob, math, hashlib
from fractions import Fraction as Fr
import numpy as np

NEED_M = 2


def complete(fn):
    return (os.path.exists(fn) and os.path.exists(fn + '.sha256') and
            hashlib.sha256(open(fn, 'rb').read()).hexdigest() == open(fn + '.sha256').read().split()[0])


def exact_rec(Mp, Fp, Hp, N=4):
    A = {(0, 0): Fr(0)}
    for j in range(1, N):
        for jp in range(j + 1):
            s = Fr(0)
            for m in range(j):
                t = Fr(0)
                if jp == j - m:
                    t += Mp[m]
                if jp == j - 1 - m:
                    t += Fp[m]
                if jp <= j - 1 - m:
                    t += Hp[m] * A[(j - 1 - m, jp)]
                s += math.comb(j, m + 1) * t
            A[(j, jp)] = s
    return A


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
        X, C, F = S[name], S[cpl], S[cpf]
        for c, i in enumerate(Z['id'].tolist()):
            ncells += 1
            q = lambda k: float(X[k][c])
            fin = True
            M = [float(C['M_%d' % m][c]) for m in range(NEED_M + 1)]; H = [float(C['H_%d' % m][c]) for m in range(NEED_M + 1)]
            FD = [float(F['FD_%d' % m][c]) for m in range(NEED_M + 1)]; FY = [float(F['FY_%d' % m][c]) for m in range(NEED_M + 1)]
            fin = all(math.isfinite(v) for v in M + H + FD + FY)
            raw = {k[:-4]: float(X[k][c]) for k in X.files if k.endswith('_raw')}
            for m in range(NEED_M + 1):
                Mp, Hp, Fp = raw['Mp_%d' % m], raw['Hp_%d' % m], raw['Fp_%d' % m]
                if fin:
                    if not (Fr(Mp) ** 2 >= 7 * Fr(M[m]) ** 2 and Mp >= 0):
                        probs.append('%s cell %d: Mp_%d below sqrt7 M_%d' % (f, i, m, m))
                    if not Fr(Hp) >= Fr(H[m]):
                        probs.append('%s cell %d: Hp_%d below H_%d' % (f, i, m, m))
                    if not (Fr(Fp) ** 2 >= Fr(FD[m]) ** 2 + Fr(FY[m]) ** 2 and Fp >= 0):
                        probs.append('%s cell %d: Fp_%d below (FD^2+FY^2)^1/2' % (f, i, m))
            if fin and not Fr(raw['Maleph']) >= Fr(M[0]):
                probs.append('%s cell %d: Maleph below M_0' % (f, i))
            if fin:
                ex = exact_rec([Fr(raw['Mp_%d' % m]) for m in range(NEED_M + 1)], [Fr(raw['Fp_%d' % m]) for m in range(NEED_M + 1)],
                               [Fr(raw['Hp_%d' % m]) for m in range(NEED_M + 1)], NEED_M + 2)
                for (j, jp), v in ex.items():
                    if j >= 1 and not Fr(raw['A_%d_%d' % (j, jp)]) >= v:
                        probs.append('%s cell %d: A_%d_%d_raw below the exact recursion' % (f, i, j, jp))
            Q = {k: q(k) for k in raw}
            for k, v in Q.items():
                if v > raw[k]:
                    probs.append('%s cell %d: %s above its raw' % (f, i, k))
                if fin and not math.isfinite(v):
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
