"""PHI-G: a read-only reader of rule's element files (RULEEL2; rule.cpp 167-189, 470-480, 513-532), memory-mapped.

File: "RULEEL2\n", "case <parameter digest> seg <s> records <n>\n", then n records sorted by (e, a, b): four int32
(e = 0-based element in config order, a, b, NXe = M_e + 1), then NF * NXe values, field-major (R, m, n, W, s),
x-node-minor; a value is one byte (bit 7 the sign, bits 0-6 the length L <= 48) and L little-endian magnitude bytes of
X, the value being X 2^-320 (Gamma^F_abk = rule's G at (xi_a, v_b, x_k)).
The file's sha256 is in <file>.sha256."""
import mmap, hashlib, struct, os
from fractions import Fraction as Fr

NF = 5
FIELDS = ('R', 'm', 'n', 'W', 's')


def sha256_file(path, chunk=1 << 24):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        mm = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
        try:
            for o in range(0, len(mm), chunk):
                h.update(mm[o:o + chunk])
        finally:
            mm.close()
    return h.hexdigest()


def scan(path, keep=None, want_all=False):
    """read the header and walk every record without copying the file.  keep(e, a, b) -> bool selects records whose
    values are decoded (as Python ints X, field-major); want_all decodes every record.  Returns dict(digest, seg,
    nrec, counts {e: n}, ab {e: set of (a, b)}, nxe {e: NXe}, recs {(e, a, b): [X ...]}, maxlen, order_ok, size)."""
    out = dict(counts={}, ab={}, nxe={}, recs={}, maxlen=0, order_ok=True)
    with open(path, 'rb') as f:
        mm = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
        try:
            n = len(mm); out['size'] = n
            assert mm[:8] == b'RULEEL2\n', 'not an element file'
            nl = mm.find(b'\n', 8)
            w = mm[8:nl].split()
            assert w[0] == b'case' and w[2] == b'seg' and w[4] == b'records', 'header'
            out['digest'] = w[1].decode(); out['seg'] = int(w[3]); out['nrec'] = int(w[5])
            pos = nl + 1
            prev = None
            maxlen = 0
            for q in range(out['nrec']):
                e, a, b, nxe = struct.unpack_from('<4i', mm, pos); pos += 16
                key = (e, a, b)
                if prev is not None and key <= prev:
                    out['order_ok'] = False
                prev = key
                out['counts'][e] = out['counts'].get(e, 0) + 1
                out['ab'].setdefault(e, set()).add((a, b))
                if out['nxe'].setdefault(e, nxe) != nxe:
                    raise ValueError('NXe differs within element %d' % e)
                dec = want_all or (keep is not None and keep(e, a, b))
                vals = [] if dec else None
                for _ in range(NF * nxe):
                    h = mm[pos]
                    L = h & 0x7f
                    if L > 48:
                        raise ValueError('length byte > 48 at %d' % pos)
                    if dec:
                        X = int.from_bytes(mm[pos + 1:pos + 1 + L], 'little')
                        vals.append(-X if (h & 0x80) else X)
                    if L > maxlen:
                        maxlen = L
                    pos += 1 + L
                if dec:
                    out['recs'][key] = vals
            out['maxlen'] = maxlen
            out['trailing'] = n - pos
        finally:
            mm.close()
    return out


def gamma(vals, f, k, nxe):
    """the value Gamma^f_k (f a field name or index) of a decoded record, as an exact Fraction"""
    fi = FIELDS.index(f) if isinstance(f, str) else f
    return Fr(vals[fi * nxe + k], 1 << 320)
