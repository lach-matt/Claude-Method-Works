"""R-WP-GF: state of a run after supersede: store counts, ledger rows, each superseded copy against its row, bare npz."""
import sys, os, glob, hashlib
run = sys.argv[1]; st = os.path.join(run, 'store', 'L00'); sg = os.path.join(run, 'superseded_gf')
sh = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest()
npz = sorted(glob.glob(st + '/c?????.npz')); s2 = sorted(glob.glob(st + '/c?????.npz.sha256'))
bare = [os.path.basename(f) for f in npz if not os.path.exists(f + '.sha256')]
print('store: npz %d, sha256 %d, bare npz %s' % (len(npz), len(s2), bare))
led = os.path.join(sg, 'superseded.tsv')
if os.path.exists(led):
    rows = [l.rstrip('\n').split('\t') for l in open(led)][1:]
    bad = 0
    for r in rows:
        f = os.path.join(sg, 'L00', 'c%05d.npz' % int(r[1]))
        ok = os.path.exists(f) and sh(f) == r[2] and open(f + '.sha256').read().split()[0] == r[2]
        bad += not ok
    print('ledger rows %d (chunks %s), copies matching their row %d, bad %d; superseded npz %d, sha256 %d' % (
        len(rows), [int(r[1]) for r in rows], len(rows) - bad, bad, len(glob.glob(sg + '/L00/*.npz')), len(glob.glob(sg + '/L00/*.sha256'))))
else:
    print('no ledger')
if len(sys.argv) > 2:
    ref = sys.argv[2]; diff = [os.path.basename(f) for f in npz if not os.path.exists(os.path.join(ref, os.path.basename(f)))
                                or sh(f) != sh(os.path.join(ref, os.path.basename(f)))]
    print('store npz differing from %s: %s' % (ref, diff))
