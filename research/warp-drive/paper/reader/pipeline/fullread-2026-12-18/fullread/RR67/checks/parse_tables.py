"""Parse the printed tables of the residual bounds (Appendix B, 96-tables.md) into a pickle.

Reads: coefficients z^F_ijk (both kinds), constants Lambda^F_gamma, the values at the points of G,
the widths, the five f_ll intervals, and the numbers of the boxes.  Usage:
    python3 parse_tables.py /path/to/96-tables.md /path/to/out.pkl
"""
import sys, re, pickle, hashlib
import numpy as np

path, out = sys.argv[1], sys.argv[2]
raw = open(path, 'rb').read()
print('md5', hashlib.md5(raw).hexdigest())
L = raw.decode('utf-8').split('\n')          # L[n-1] is line n
line = lambda n: L[n - 1]
MINUS = '\u2212'

def ints(s):
    return [int(w.replace(MINUS, '-')) for w in s.split()]

FIELDS = ['R', 'm', 'n', 'W', 's']
res = {}

# ---- coefficients: lines 4884-12359
first = second = None
for n in range(4884, 12360):
    if line(n).strip() == '*First table.*': first = n
    if line(n).strip() == '*Second table.*': second = n
assert first and second, (first, second)
coef = {}
counts = {}
for kind, (a, b) in ((1, (first + 1, second)), (2, (second + 1, 12360))):
    cur = None; buf = []; nlines = 0
    blocks = {}
    for n in range(a, b):
        s = line(n)
        if not s.strip():
            continue
        m = re.match(r'^([RmnWs]), i = (\d+):$', s)
        if m:
            if cur: blocks[cur] = buf
            cur = (m.group(1), int(m.group(2))); buf = []
            nlines += 1
            continue
        if s.startswith('####') or s.startswith('*'):
            break
        buf += ints(s); nlines += 1
    blocks[cur] = buf
    counts[kind] = nlines
    for F in FIELDS:
        arr = np.empty((25, 31, 16), dtype=object)
        for i in range(25):
            v = blocks[(F, i)]
            assert len(v) == 496, (kind, F, i, len(v))
            arr[i] = np.array(v, dtype=object).reshape(31, 16)
        coef[(kind, F)] = arr
    assert len(blocks) == 125
res['coef'] = coef
res['coef_lines'] = counts
print('coefficient table lines (headers + data):', counts)

# ---- constants: lines 12360-12473
const = {}
kind = None; F = None; buf = None
def flush():
    if F is not None:
        const[(kind, F)] = buf
for n in range(12360, 12474):
    s = line(n).strip()
    if s == '*First kind.*': flush(); kind = 1; F = None
    elif s == '*Second kind.*': flush(); kind = 2; F = None
    elif re.match(r'^[RmnWs]:$', s):
        flush(); F = s[0]; buf = []
    elif F is not None and s and not s.startswith('#'):
        buf += [float(w.replace(MINUS, '-')) for w in s.split()]
flush()
for k, v in const.items():
    assert len(v) == 116, (k, len(v))
res['const_text'] = {}
for n in range(12360, 12474):
    pass
# keep the printed strings too (for exact 4-digit comparison)
const_s = {}
kind = None; F = None
for n in range(12360, 12474):
    s = line(n).strip()
    if s == '*First kind.*': kind = 1; F = None
    elif s == '*Second kind.*': kind = 2; F = None
    elif re.match(r'^[RmnWs]:$', s): F = s[0]; const_s[(kind, F)] = []
    elif F is not None and s and not s.startswith('#'):
        const_s[(kind, F)] += [w.replace(MINUS, '-') for w in s.split()]
res['const'] = const; res['const_s'] = const_s

# ---- points: 12474-13688
def find(a, b, text):
    for n in range(a, b):
        if line(n).strip() == text: return n
    raise KeyError(text)
p1 = find(12474, 13690, '*First kind (u = 10⁻⁵).*')
p2 = find(12474, 13690, '*Second kind (u = 10⁻⁷).*')
pts = {}
for kind, (a, b) in ((1, (p1 + 1, p2)), (2, (p2 + 1, 13649))):
    arr = -np.ones((24, 24, 28), dtype=int); seen = 0
    for n in range(a, b):
        s = line(n)
        m = re.match(r'^\s*(\d+)\s+(\d+):(.*)$', s)
        if not m: continue
        p, q = int(m.group(1)), int(m.group(2)); v = ints(m.group(3))
        assert len(v) == 28
        assert arr[p, q, 0] == -1
        arr[p, q] = v; seen += 1
    assert seen == 576 and (arr >= 0).all()
    pts[kind] = arr
res['points'] = pts
wid = -np.ones((24, 24), dtype=int)
for n in range(13649, 13679):
    m = re.match(r'^\s*(\d+):(.*)$', line(n))
    if m:
        p = int(m.group(1)); v = ints(m.group(2)); assert len(v) == 24; wid[p] = v
assert (wid >= 0).all()
res['widths'] = wid
fll = []
for n in range(13679, 13689):
    s = line(n)
    m = re.match(r'^\s*(first|second) kind\s+\((\d+), (\d+), (\d+)\)\s+\[(\S+), (\S+)\]\s+(\S+)\s*$', s)
    if m:
        f = lambda w: float(w.replace(MINUS, '-').replace('e', 'e'))
        fll.append(dict(kind=1 if m.group(1) == 'first' else 2, pqr=(int(m.group(2)), int(m.group(3)), int(m.group(4))),
                        lo=m.group(5).replace(MINUS, '-'), hi=m.group(6).replace(MINUS, '-'), other=m.group(7).replace(MINUS, '-')))
assert len(fll) == 5, fll
res['fll'] = fll

# ---- boxes: 13689-16115
bstar = -np.ones((32, 32, 32), dtype=int)
a = find(13689, 16116, '(i) The box Π*.')
b = find(13689, 16116, '(ii) The boxes Π₁, …, Π₄.')
half = {}
for n in range(a + 1, b):
    m = re.match(r'^\s*(\d+)\s+(\d+):(.*)$', line(n))
    if not m: continue
    i, j = int(m.group(1)), int(m.group(2)); v = ints(m.group(3)); assert len(v) == 16
    h = half.get((i, j), 0)
    bstar[i, j, 16 * h:16 * h + 16] = v; half[(i, j)] = h + 1
assert all(h == 2 for h in half.values()) and len(half) == 1024 and (bstar >= 0).all()
res['bstar'] = bstar
heads = {}
for n in range(b, 16116):
    m = re.match(r'^Π(.), (\d+)³ sub-boxes:$', line(n).strip())
    if m: heads['₁₂₃₄'.index(m.group(1)) + 1] = (n, int(m.group(2)))
bsec = {}
order = sorted(heads.items(), key=lambda kv: kv[1][0])
for idx, (k, (n0, nn)) in enumerate(order):
    n1 = order[idx + 1][1][0] if idx + 1 < len(order) else 16116
    arr = -np.ones((nn, nn, nn), dtype=int); seen = 0
    for n in range(n0 + 1, n1):
        m = re.match(r'^\s*(\d+)\s+(\d+):(.*)$', line(n))
        if not m: continue
        i, j = int(m.group(1)), int(m.group(2)); v = ints(m.group(3)); assert len(v) == nn
        assert arr[i, j, 0] == -1
        arr[i, j] = v; seen += 1
    assert seen == nn * nn and (arr >= 0).all()
    bsec[k] = arr
res['bsec'] = bsec
pickle.dump(res, open(out, 'wb'))
print('points max', {k: int(v.max()) for k, v in pts.items()}, 'widths max', int(wid.max()))
print('Pi* max', int(bstar.max()), 'at', np.unravel_index(bstar.argmax(), bstar.shape))
print('Pi_i max', {k: int(v.max()) for k, v in bsec.items()})
