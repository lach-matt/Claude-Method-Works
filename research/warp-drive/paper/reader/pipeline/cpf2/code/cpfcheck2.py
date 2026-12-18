"""check the sidecars NAME of a store written by cpfmod2.py: every complete chunk carries one, bound (meta: NAME, module
md5, background, chunk sha256, same ids); the settings as given; per cell:
  leaf (cpf_interior 0):     cpf_mhere = MMAX, every quantity finite and positive, the split counts those of the rule
  interior (cpf_interior 1): the cell is a parent of a cell of the level plans (so no reader of leaves reads it),
                             cpf_mhere = IMAX, the quantities of m <= IMAX finite and positive, those above with Q_raw = +inf
and everywhere Q <= Q_raw, a child's Q = min(Q_raw, parent's Q) exactly, FY_m = F_m_0; +inf only at interior cells.
R-WP-CPF2: cpfmod2.py beside this file must have MODULE_MD5; each sidecar's cpf_wpd must be the store's wpd.py or one of
cpfmod2's WPD_OK, and its meta gf_md5 GF_JETS when that wpd.py is one of WPD_GF on a production store; one gf_md5 per run.
usage: cpfcheck2.py RUN NAME MODULE_MD5 MMAX IMAX SPLIT     (SPLIT: none or aS,aT,MS,MAXSUB[,VMAX[,aX]]; prints JSON; exit 1
on a problem)"""
import sys, os, json, glob, hashlib, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
run, name, md5, mmax, imax, split = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
sp = None if split == 'none' else tuple(float(v) for v in split.split(','))
# the split rule is cpfsplit.counts: hold the copy imported here to cpfmod2's PIN
srcb = open(os.path.join(HERE, 'cpfmod2.py'), 'rb').read(); src = srcb.decode('utf-8')
if hashlib.md5(srcb).hexdigest() != md5:
    print(json.dumps(dict(problems=['cpfmod2.py here has md5 %s, not the MODULE_MD5 given (%s)'
                                    % (hashlib.md5(srcb).hexdigest(), md5)]))); sys.exit(1)
pin = eval(re.search(r"PIN = (\{[^\n]*\})", src).group(1))
# R-WP-CPF2: the wpd.py that wrote each sidecar (cpf_wpd: the first 12 hex digits of its md5; -1 when cpfmod2 could not
# identify it) must be the store's recorded wpd.py or one of WPD_OK, and under a WP-GF wpd.py on a production store the
# sidecar's meta gf_md5 must be GF_JETS (the cell_jets the hooks install)
WPD_OK = eval(re.search(r"WPD_OK = (\{[^\n]*\})", src).group(1))
WPD_GF = eval(re.search(r"WPD_GF = (\{[^\n]*\})", src).group(1))
GF_JETS = re.search(r"GF_JETS = '([0-9a-f]{32})'", src).group(1)
got = hashlib.md5(open(os.path.join(HERE, 'cpfsplit.py'), 'rb').read()).hexdigest()
if pin.get('cpfsplit.py') != got:
    print(json.dumps(dict(problems=['cpfsplit.py md5 %s, cpfmod2 pins %s' % (got, pin.get('cpfsplit.py'))]))); sys.exit(1)
import cpfsplit
cfg = json.load(open(os.path.join(run, 'config.json')))
_eng = cfg.get('engine') if isinstance(cfg.get('engine'), dict) else {}
OKW = {float(int(h[:12], 16)): h for h in list(WPD_OK) + [_eng.get('wpd.py') or ''] if h}
GFSTORE = cfg.get('mode') == 'prod' and not cfg.get('mock')
KAPPA = ('p', 'm', 'par', '0')
names = [q for m in range(mmax + 1) for q in ['F_%d_%s' % (m, k) for k in KAPPA] + ['FD_%d' % m, 'FY_%d' % m]]
if sp is not None and len(sp) == 4:
    sp = sp + (float('inf'),)
if sp is not None and len(sp) == 5:
    sp = sp + (-1.0,)
s4 = sp or (0.0, 0.0, -1.0, 1.0, 0.0, -1.0)
SET = dict(cpf_mmax=mmax, cpf_imax=imax, cpf_split_aS=s4[0], cpf_split_aT=s4[1], cpf_split_m=s4[2], cpf_split_max=s4[3],
           cpf_split_vmax=s4[4], cpf_split_aX=s4[5])


def complete(f):
    return os.path.exists(f) and os.path.exists(f + '.sha256') and \
        hashlib.sha256(open(f, 'rb').read()).hexdigest() == open(f + '.sha256').read().split()[0]


probs = []; nval = 0; niso = 0; nch = 0; cpu = []; ninf = 0
WSEEN, GSEEN = set(), set()
S = {}; lev = {}
parents = set()
for f in sorted(glob.glob(os.path.join(run, 'levels', 'L??.npz'))):
    L = int(os.path.basename(f)[1:3]); P = np.load(f); lev[L] = P
    pl = P['plev'] if 'plev' in P.files else np.full(len(P['box']), L - 1)
    for p, q in zip(P['parent'].tolist(), pl.tolist()):
        if p >= 0:
            parents.add((int(q), int(p)))
nsplit = {}
for L in sorted(lev):
    for f in sorted(glob.glob(os.path.join(run, 'store', 'L%02d' % L, 'c?????.npz'))):
        if not complete(f):
            continue
        sc = f[:-4] + '.' + name + '.npz'
        if not complete(sc):
            probs.append('%s: sidecar missing' % f); continue
        Z = np.load(f); E = np.load(sc); m = json.loads(str(E['meta']))
        nch += 1
        want = dict(name=name, module_md5=md5, background=cfg['background'], chunk_sha256=open(f + '.sha256').read().split()[0])
        for k, v in want.items():
            if m.get(k) != v:
                probs.append('%s: meta %s' % (sc, k))
        if not np.array_equal(E['id'], Z['id']):
            probs.append('%s: ids' % sc)
        wv = sorted(set(E['cpf_wpd'].tolist())) if 'cpf_wpd' in E.files else [None]
        for x in wv:
            if x not in OKW:
                probs.append('%s: cpf_wpd %r is neither the store\'s wpd.py nor one of WPD_OK' % (sc, x))
            WSEEN.add(OKW.get(x, repr(x)))
        GSEEN.add(m.get('gf_md5'))
        if GFSTORE and any(OKW.get(x) in WPD_GF for x in wv) and m.get('gf_md5') != GF_JETS:
            probs.append('%s: written under a WP-GF wpd.py but meta gf_md5 is %r, not %s' % (sc, m.get('gf_md5'), GF_JETS))
        for k, v in SET.items():
            if k not in E.files or not np.all(E[k] == v):
                probs.append('%s: setting %s' % (sc, k))
        miss = [q for q in names if q not in E.files or q + '_raw' not in E.files]
        if miss:
            probs.append('%s: missing %s' % (sc, miss[:3])); continue
        cpu += list(E['cpf_cpu'])
        cx = np.ones(len(Z['id']), int)
        if sp is not None:
            win = cpfsplit.vlow(Z['box'], Z['elem'], cfg['mode']) < sp[4]
            if sp[5] < 0:
                cs, ct = cpfsplit.counts(Z['box'], sp[0], sp[1], int(sp[3]), win=win)
            else:
                cs, ct, cx = cpfsplit.counts(Z['box'], sp[0], sp[1], int(sp[3]), win=win, aX=sp[5])
        else:
            cs = ct = np.ones(len(Z['id']), int)
        for i, cid in enumerate(Z['id']):
            inter = int(E['cpf_interior'][i])
            S[(L, int(cid))] = {q: float(E[q][i]) for q in names} | {q + '_raw': float(E[q + '_raw'][i]) for q in names} | \
                dict(parent=int(Z['parent'][i]), plev=int(Z['plev'][i]) if 'plev' in Z.files else L - 1,
                     mhere=int(E['cpf_mhere'][i]), inter=inter)
            if inter not in (0, 1):
                probs.append('L%d c%d: cpf_interior %r' % (L, cid, inter))
            if inter == 1 and (L, int(cid)) not in parents:
                probs.append('L%d c%d: flagged interior but no cell of the plans has it as parent' % (L, cid))
            if int(E['cpf_mhere'][i]) != (imax if inter else mmax):
                probs.append('L%d c%d: cpf_mhere %d' % (L, cid, int(E['cpf_mhere'][i])))
            nsx, ntx, nxx = (1, 1, 1) if inter else (int(cs[i]), int(ct[i]), int(cx[i]))
            if int(E['cpf_ns'][i]) != nsx or int(E['cpf_nt'][i]) != ntx or int(E['cpf_nx'][i]) != nxx:
                probs.append('L%d c%d: split counts (%d, %d, %d), the rule gives (%d, %d, %d)'
                             % (L, cid, E['cpf_ns'][i], E['cpf_nt'][i], E['cpf_nx'][i], nsx, ntx, nxx))
            nsplit[nsx * ntx * nxx] = nsplit.get(nsx * ntx * nxx, 0) + 1
if len(GSEEN) > 1:
    probs.append('the sidecars were written with different cell_jets (meta gf_md5 %s)' % sorted(map(str, GSEEN)))
for (L, cid), d in S.items():
    for q in names:
        nval += 1
        mq = int(q.split('_')[1])
        computed = mq <= d['mhere']
        v, r = d[q], d[q + '_raw']
        if computed or not d['inter']:
            if not np.isfinite(v) or not v > 0:
                probs.append('L%d c%d %s not finite/positive (%r)' % (L, cid, q, v))
        else:
            if r != np.inf:
                probs.append('L%d c%d %s: not computed but Q_raw %r' % (L, cid, q, r))
            ninf += not np.isfinite(v)
        if not np.isnan(v) and v > r:
            probs.append('L%d c%d %s > raw' % (L, cid, q))
    for m in range(mmax + 1):
        if d['FY_%d' % m] != d['F_%d_0' % m] or d['FY_%d_raw' % m] != d['F_%d_0_raw' % m]:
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
print(json.dumps(dict(run=run, name=name, chunks=nch, cells=len(S), leaves=sum(1 for d in S.values() if not d['inter']),
                      interior=sum(1 for d in S.values() if d['inter']), inf_values_interior=ninf, values=nval, isotony=niso,
                      split_sub_boxes=nsplit, wpd=sorted(WSEEN), gf_md5=sorted(map(str, GSEEN)), problems=probs[:20], nprob=len(probs),
                      cpu_per_cell=[min(cpu), max(cpu), float(np.mean(cpu))] if cpu else None)))
sys.exit(1 if probs else 0)
