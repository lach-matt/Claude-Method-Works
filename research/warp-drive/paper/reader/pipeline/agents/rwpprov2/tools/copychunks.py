"""copy complete chunks (npz whose sha256 equals its .sha256) from a live run dir (read only) into a destination"""
import sys, os, hashlib, glob
src, dst = sys.argv[1], sys.argv[2]
n = bad = 0
for f in sorted(glob.glob(os.path.join(src, 'c?????.npz'))):
    try:
        rec = open(f + '.sha256').read().split()
        b = open(f, 'rb').read()
    except FileNotFoundError:
        bad += 1; continue
    h = hashlib.sha256(b).hexdigest()
    if not rec or rec[0] != h:
        bad += 1; print('incomplete', os.path.basename(f)); continue
    o = os.path.join(dst, os.path.basename(f))
    open(o, 'wb').write(b); open(o + '.sha256', 'w').write('%s  %s\n' % (h, os.path.basename(f)))
    n += 1
print('copied', n, 'skipped', bad)
