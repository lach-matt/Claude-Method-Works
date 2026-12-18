"""WP-GF test: wpd.py's own letters_cells (halving, +inf on a failing single cell) on single cells of element (1,2), with
the original blend and with gffix's, and k3 at case 1A.  Cells: an L00 cell by id, or its descendant at level LEV
(wpd.bisect, the child whose (t, sigma, x) bits are given, repeated).
usage: letters_test.py MODE SPEC [SPEC ..]    MODE orig|fix;  SPEC  ID  or  ID:LEV:BITS  or  bLO-HI (one call)  (BITS 0..7: bit a set = upper half
in coordinate a)"""
import sys, os, time, json
TREE = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf/fix'
sys.path[:0] = [TREE, TREE + '/gf']
import wpd as W
import numpy as np
import gffix as GF
RUN = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdp/runs/p1A'
cfg = W.cfg_load(RUN)
import tmk as TK
TK.set_order(cfg['K'])
D = W.domain(cfg)
assert D.digest() == cfg['background']
P = W.load_level(RUN, 0)
mode = sys.argv[1]
GF.install('all' if mode == 'fix' else 'off')
thr = cfg['threshold']['1A']
def batch(lo, hi):
    """cells lo..hi (L00 ids, one element) in ONE letters_cells call, as a chunk's batch is computed; per cell k3 against the
    stored value of p1A's chunk"""
    ids = np.arange(lo, hi + 1); el = P['elem'][ids]; assert (el == el[0]).all()
    msgs = []; c0 = time.process_time()
    lt, f = W.letters_cells(D.bg(el[0]), P['box'][ids], cfg['N'], cfg['words'], msgs.append)
    cpu = time.process_time() - c0
    L = {'L%d' % (i + 1): np.asarray(lt['L'][i], float) for i in range(3)}
    L.update({'LR%d' % i: np.asarray(lt['LR'][i], float) for i in range(4)}); L.update({'H%d' % i: np.asarray(lt['H'][i], float) for i in range(3)})
    k3 = W.k3_case('1A', L)[0]
    ch = int(P['chunk'][lo]); Z = np.load(RUN + '/store/L00/c%05d.npz' % ch); pos = {int(c): n for n, c in enumerate(Z['id'])}
    for n, c in enumerate(ids):
        ks = float(Z['k3_1A'][pos[int(c)]]); Ls = {q: float(Z[q][pos[int(c)]]) for q in W.QN}
        print('%s batch cell %d: k3_1A %.6g (%s), stored (c%05d, original blend) %.6g; every letter <= stored: %s' % (
            mode, c, k3[n], 'hot' if not k3[n] < thr else 'cold', ch, ks, all(L[q][n] <= Ls[q] for q in W.QN)), flush=True)
    print('%s batch %d..%d: failed %d, %.1f CPU-s (%.1f per cell) %s' % (mode, lo, hi, f, cpu, cpu / len(ids), msgs[:1]), flush=True)


for spec in sys.argv[2:]:
    if spec.startswith('b'):
        a_, b_ = spec[1:].split('-'); batch(int(a_), int(b_)); continue
    parts = spec.split(':')
    cid = int(parts[0]); box = P['box'][cid].copy(); el = P['elem'][cid]
    lev = int(parts[1]) if len(parts) > 1 else 0; bits = int(parts[2]) if len(parts) > 2 else 0
    for _ in range(lev):
        kids, _p = W.bisect(box[None]); box = kids[bits]
    bg = D.bg(el)
    msgs = []
    c0 = time.process_time()
    lt, f = W.letters_cells(bg, box[None], cfg['N'], cfg['words'], msgs.append)
    cpu = time.process_time() - c0
    L = {'L%d' % (i + 1): np.asarray(lt['L'][i], float) for i in range(3)}
    L.update({'LR%d' % i: np.asarray(lt['LR'][i], float) for i in range(4)}); L.update({'H%d' % i: np.asarray(lt['H'][i], float) for i in range(3)})
    k3 = W.k3_case('1A', L)[0][0]
    print('%s cell %d lev %d bits %d elem %s box %s: failed %d, k3_1A %.6g (%s threshold %.2f), L %s, %.1f CPU-s %s' % (
        mode, cid, lev, bits, el.tolist(), np.round(box, 6).tolist(), f, k3, 'hot' if not k3 < thr else 'cold', thr,
        ['%.4g' % float(L[q][0]) for q in W.QN], cpu, msgs[:1]), flush=True)
print('VmHWM %d MB' % W.vmhwm())
