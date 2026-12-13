"""check the sidecars NAME of a store: every complete chunk carries one, bound (meta: NAME, module md5, background,
chunk sha256, same ids); every quantity finite and Q <= Q_raw; a child's Q = min(Q_raw, parent's Q) exactly; FY_m = F_m_0;
cpf_mmax/cpf_fine as given.  usage: cpfcheck.py RUN NAME MODULE_MD5 MMAX FINE   (prints JSON; exit 1 on a problem)"""
import sys, os, json, glob, hashlib
import numpy as np
run, name, md5, mmax, fine = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
cfg = json.load(open(os.path.join(run, 'config.json')))
KAPPA = ('p', 'm', 'par', '0')
names = [q for m in range(mmax + 1) for q in ['F_%d_%s' % (m, k) for k in KAPPA] + ['FD_%d' % m, 'FY_%d' % m]]
def complete(f):
    return os.path.exists(f) and os.path.exists(f + '.sha256') and \
        hashlib.sha256(open(f, 'rb').read()).hexdigest() == open(f + '.sha256').read().split()[0]
probs = []; nval = 0; niso = 0; nch = 0; ncell = 0; cpu = []; lev = {}
S = {}
for L in sorted(int(os.path.basename(f)[1:3]) for f in glob.glob(os.path.join(run, 'levels', 'L??.npz'))):
    P = np.load(os.path.join(run, 'levels', 'L%02d.npz' % L))
    lev[L] = P
    for f in sorted(glob.glob(os.path.join(run, 'store', 'L%02d' % L, 'c?????.npz'))):
        if not complete(f):
            continue
        sc = f[:-4] + '.' + name + '.npz'
        if not complete(sc):
            probs.append('%s: sidecar missing' % f); continue
        Z = np.load(f); E = np.load(sc); m = json.loads(str(E['meta']))
        nch += 1; ncell += len(Z['id'])
        want = dict(name=name, module_md5=md5, background=cfg['background'], chunk_sha256=open(f + '.sha256').read().split()[0])
        for k, v in want.items():
            if m.get(k) != v:
                probs.append('%s: meta %s' % (sc, k))
        if not np.array_equal(E['id'], Z['id']):
            probs.append('%s: ids' % sc)
        if int(E['cpf_mmax'][0]) != mmax or int(E['cpf_fine'][0]) != fine:
            probs.append('%s: settings' % sc)
        miss = [q for q in names if q not in E.files or q + '_raw' not in E.files]
        if miss:
            probs.append('%s: missing %s' % (sc, miss[:3])); continue
        cpu += list(E['cpf_cpu'])
        for i, cid in enumerate(Z['id']):
            S[(L, int(cid))] = {q: float(E[q][i]) for q in names} | {q + '_raw': float(E[q + '_raw'][i]) for q in names} | \
                dict(parent=int(Z['parent'][i]), plev=int(Z['plev'][i]) if 'plev' in Z.files else L - 1, mhere=int(E['cpf_mhere'][i]))
for (L, cid), d in S.items():
    for q in names:
        nval += 1
        if not np.isfinite(d[q]) or not d[q] > 0:
            probs.append('L%d c%d %s not finite/positive (%r)' % (L, cid, q, d[q]))
        if d[q] > d[q + '_raw']:
            probs.append('L%d c%d %s > raw' % (L, cid, q))
    for m in range(mmax + 1):
        if d['FY_%d' % m] != d['F_%d_0' % m]:
            probs.append('L%d c%d FY_%d != F_%d_0' % (L, cid, m, m))
    if d['parent'] >= 0:
        pk = (d['plev'], d['parent'])
        if pk not in S:
            probs.append('L%d c%d: parent %s has no sidecar value' % (L, cid, pk)); continue
        for q in names:
            niso += 1
            want = min(d[q + '_raw'], S[pk][q])
            if d[q] != want or d[q] > S[pk][q]:
                probs.append('L%d c%d %s: %r, want min(raw %r, parent %r)' % (L, cid, q, d[q], d[q + '_raw'], S[pk][q]))
print(json.dumps(dict(run=run, name=name, chunks=nch, cells=ncell, values=nval, isotony=niso, problems=probs[:20], nprob=len(probs),
                      cpu_per_cell=[min(cpu), max(cpu), float(np.mean(cpu))] if cpu else None)))
sys.exit(1 if probs else 0)
