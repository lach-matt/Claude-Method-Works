# write the element accumulators of a qd checkpoint (BSOLQ1) as a .elem file (BSOLE2) for coef_qd, for chosen elements
#   ckpt2elem.py run.ckpt out.elem NT NS NX e1,e2,...   (1-based element indices; prints how many nodes are filled)
import sys, struct
ck, out, NT, NS, NX = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
want = [int(q) for q in sys.argv[6].split(',')]
NW = 4
f = open(ck, 'rb'); assert f.read(6) == b'BSOLQ1'
qi, col = struct.unpack('<ii', f.read(8)); f.read(24)
nl = struct.unpack('<i', f.read(4))[0]
def skip(sz):
    n = struct.unpack('<q', f.read(8))[0]; f.seek(n * sz, 1)
for _ in range(nl): skip(8 * NW); skip(8 * NW)
ne = struct.unpack('<i', f.read(4))[0]
els = []
for e in range(ne):
    n = struct.unpack('<q', f.read(8))[0]
    if e + 1 in want:
        data = f.read(n * 8 * NW)
        m = struct.unpack('<q', f.read(8))[0]; done = f.read(m)
        els.append((data, n, sum(done), m))
    else:
        f.seek(n * 8 * NW, 1); m = struct.unpack('<q', f.read(8))[0]; f.seek(m, 1)
print('checkpoint: quadrant index %d, column %d; elements %s filled %s' % (qi, col, want, [(d, m) for _, _, d, m in els]))
with open(out, 'wb') as g:
    g.write(b'BSOLE2'); g.write(struct.pack('<iii', len(els), NX, NW))
    for data, n, nd, m in els:
        g.write(struct.pack('<ii', NT, NS)); g.write(struct.pack('<q', nd)); g.write(struct.pack('<q', n)); g.write(data)
