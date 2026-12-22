"""R-WP-PROV: damages not in WP-PROV's set, on copies under S/rwpprov/dmg/.  Prints one line per case: what the provider
did (served / refused kind) and what a sound provider should do.  usage: dmg.py [PROVDIR]"""
import os, sys, json, shutil, hashlib, subprocess
import numpy as np
from fractions import Fraction as Fr
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
PROV = sys.argv[1] if len(sys.argv) > 1 else S + '/rwpprov/w/prov'
sys.path.insert(0, PROV)
import storeprov as SP
D = S + '/rwpprov/dmg'; SNAP = S + '/rwpprov/p1Asnap'; PIL = S + '/rwpprov/w/pilot/tB2b'
EXP = SP.PILOT_EXPECT['tB2']


def sha(fn):
    return hashlib.sha256(open(fn, 'rb').read()).hexdigest()


def write_npz(fn, **arrs):
    with open(fn, 'wb') as f:
        np.savez(f, **arrs)
    open(fn + '.sha256', 'w').write(sha(fn) + '  ' + os.path.basename(fn) + '\n')


def npz(fn):
    Z = np.load(fn)
    return {k: Z[k] for k in Z.files}


def mk(name, src):
    d = os.path.join(D, name)
    if os.path.exists(d):
        shutil.rmtree(d)
    shutil.copytree(src, d, ignore=shutil.ignore_patterns('superseded'))
    return d


def run(fn):
    try:
        return 'served', fn()
    except SP.Refusal as r:
        return 'refused ' + r.kind, str(r)[:160]
    except Exception as e:
        return 'CRASH ' + type(e).__name__, str(e)[:160]


def report(name, want, res):
    print('%-12s %-28s want %-22s %s' % (name, res[0], want, str(res[1])[:200]), flush=True)


os.makedirs(D, exist_ok=True)
# A. an older valid chunk with a matching .sha256: p1A's superseded c00024 (wpd 1477e3e6, no gf_md5) in place of the
#    rewritten one (wpd 15288c29, gf 1e5294a6), no sidecars
dA = mk('old24', SNAP)
for suf in ('', '.sha256'):
    shutil.copy(SNAP + '/superseded/c00024.npz' + suf, dA + '/store/L00/c00024.npz' + suf)
StA = SP.Store(dA, '1A')
P0 = np.load(dA + '/levels/L00.npz'); ids = np.nonzero(P0['chunk'] == 24)[0]; k0 = int(ids[0])
e = tuple(P0['elem'][k0]); b = P0['box'][k0]
Q = ((StA.xi_of_t(e, b[0, 0]) + Fr(1, 10**6), StA.xi_of_t(e, b[0, 1]) - Fr(1, 10**6)),
     (StA.v_of_s(e, b[1, 0]) + Fr(1, 10**6), StA.v_of_s(e, b[1, 1]) - Fr(1, 10**6)), (Fr(float(b[2, 0])) + Fr(1, 64), Fr(float(b[2, 1])) - Fr(1, 64)))
r = run(lambda: StA.enclose(['let:L3'], Q))
old = np.load(SNAP + '/superseded/c00024.npz'); new = np.load(SNAP + '/store/L00/c00024.npz')
j = list(old['id']).index(k0)
extra = r[1][0]['let:L3'][0] if r[0] == 'served' else None
report('old-chunk', 'refuse (engine) or flag', (r[0], 'L3 served %r; old chunk %r, current %r; meta wpd %s gf %s' % (
    None if extra is None else float(extra), float(old['L3'][j]), float(new['L3'][j]),
    json.loads(str(old['meta']))['wpd_md5'][:8], json.loads(str(old['meta'])).get('gf_md5'))))

# B. a level file with an overlap: L01 of the pilot with 8 entries for cell 200, child 3 twice and child 4 absent
rec = npz(PIL + '/store/L00/c00100.npz')
kids = SP.bisect8(rec['box'][0])
dB = mk('overlap', PIL)
kb = np.array([kids[q] for q in (0, 1, 2, 3, 3, 5, 6, 7)])
P1 = dict(box=kb, elem=np.tile([2, 1], (8, 1)).astype(np.int64), parent=np.full(8, 200, np.int64), plev=np.zeros(8, np.int64),
          pq=np.zeros((8, 10)), chunk=np.zeros(8, np.int64), nchunk=np.array(1), may_1A=np.ones(8, bool), sure_1A=np.ones(8, bool))
write_npz(dB + '/levels/L01.npz', **P1)
report('overlap-dup', 'refused plan', run(lambda: SP.Store(dB, '1A', expect=EXP).n_leaves))
# B2. a child box that straddles two children (child 3 widened in t to its parent's full t range): overlaps child 2/3 neighbours
kb2 = np.array(kids); kb2[3] = kb2[3].copy(); kb2[3][0] = rec['box'][0][0]
P1['box'] = kb2; write_npz(dB + '/levels/L01.npz', **P1)
report('overlap-wide', 'refused plan', run(lambda: SP.Store(dB, '1A', expect=EXP).n_leaves))
# B3. a level-0 cell duplicated under another index (the plan's grid with one box repeated in place of another)
dB3 = mk('overlap0', PIL)
P0b = npz(dB3 + '/levels/L00.npz'); P0b['box'] = P0b['box'].copy(); P0b['box'][201] = P0b['box'][200]
write_npz(dB3 + '/levels/L00.npz', **P0b)
report('overlap-L0', 'refused plan', run(lambda: SP.Store(dB3, '1A', expect=EXP).n_leaves))

# C. per-element records: element (1,1)'s gphi record placed as element (2,1)'s, same background, valid .sha256
dC = mk('gphiwrong', SNAP)
shutil.copy(SNAP + '/store/gphi/el_1_1.npz', dC + '/store/gphi/el_2_1.npz')
open(dC + '/store/gphi/el_2_1.npz.sha256', 'w').write(sha(dC + '/store/gphi/el_2_1.npz') + '  el_2_1.npz\n')
StC = SP.Store(dC, '1A')
r = run(lambda: StC.element_record('gphi', (2, 1)))
report('gphi-elem', 'refused (meta.element)', (r[0], ('Grho %r, meta.element %s' % (float(r[1][0]['Grho']), r[1][1].get('element'))) if r[0] == 'served' else r[1]))
# C2. a gphi record whose meta lacks 'background' (and mu, kmax): the background check is vacuous
G = npz(SNAP + '/store/gphi/el_1_1.npz'); m = json.loads(str(G['meta']))
for k in ('background', 'mu', 'kmax', 'element', 'kind'):
    m.pop(k, None)
G['meta'] = np.array(json.dumps(m)); write_npz(dC + '/store/gphi/el_1_1.npz', **G)
r = run(lambda: SP.Store(dC, '1A').element_record('gphi', (1, 1)))
report('gphi-nometa', 'refused binding', (r[0], ('Grho %r' % float(r[1][0]['Grho'])) if r[0] == 'served' else r[1]))
# C3. a gphi record at kmax 2 (Grho = max over |J| <= 2 only), meta otherwise intact
G = npz(SNAP + '/store/gphi/el_1_1.npz'); m = json.loads(str(G['meta'])); m['kmax'] = 2
G['Grho'] = np.array(float(G['GJ_2'].max())); G['meta'] = np.array(json.dumps(m)); write_npz(dC + '/store/gphi/el_1_1.npz', **G)
r = run(lambda: SP.Store(dC, '1A').element_record('gphi', (1, 1)))
report('gphi-kmax2', 'refused quantity', (r[0], ('Grho %r (true record 10.5556)' % float(r[1][0]['Grho'])) if r[0] == 'served' else r[1]))
# C4. Grho = +inf and Grho negative
for nm, val in (('gphi-inf', np.inf), ('gphi-neg', -1.0)):
    G = npz(SNAP + '/store/gphi/el_1_1.npz'); G['Grho'] = np.array(val); write_npz(dC + '/store/gphi/el_1_1.npz', **G)
    r = run(lambda: SP.Store(dC, '1A').element_record('gphi', (1, 1)))
    report(nm, 'refused quantity', (r[0], ('Grho %r' % float(r[1][0]['Grho'])) if r[0] == 'served' else r[1]))

# D. an empty .sha256 beside a chunk: the provider, and rundigest
dD = mk('emptysha', SNAP)
open(dD + '/store/L00/c00003.npz.sha256', 'w').close()
StD = SP.Store(dD, '1A')
ids = np.nonzero(np.load(dD + '/levels/L00.npz')['chunk'] == 3)[0]
r = run(lambda: StD.value_at(0, int(ids[0]), 'let:L1'))
report('empty-sha', 'refused checksum', r)
p = subprocess.run([sys.executable, PROV + '/rundigest.py', dD, '--out', D + '/emptysha.digest.json'], capture_output=True, text=True)
report('empty-sha-dg', 'listed incomplete', ('rc %d' % p.returncode, (p.stderr.strip().splitlines() or [''])[-1] or p.stdout.strip()[:120]))
