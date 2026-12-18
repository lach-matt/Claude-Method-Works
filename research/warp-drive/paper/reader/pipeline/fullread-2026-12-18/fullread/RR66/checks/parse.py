"""Parse the printed coefficient tables, the constants of the fields and the worked box of Appendix B.

Reads 96-tables.md (md5 9aeb0804a5326c45e0c79189df629544) and returns Python integers / strings.
Usage as a module: from parse import coeffs, constants, worked
"""
import hashlib, re, os

P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md'
MD5 = '9aeb0804a5326c45e0c79189df629544'
FIELDS = ['R', 'm', 'n', 'W', 's']


def lines():
    b = open(P, 'rb').read()
    assert hashlib.md5(b).hexdigest() == MD5, 'file changed'
    return b.decode('utf-8').split('\n')


def toint(s):
    return int(s.replace('\u2212', '-'))


def coeffs():
    """Return {kind: {F: z}} with z[i][j][k] Python ints; kind 1, 2."""
    L = lines()
    # lines are 1-based in the text; L[n-1] is line n
    start = None
    for n in range(4884, 12360):
        if L[n - 1].strip() == '*First table.*':
            start = n
    out = {1: {}, 2: {}}
    kind = 1
    cur = None
    buf = {}
    order = []
    for n in range(start + 1, 12360):
        s = L[n - 1].strip()
        if not s:
            continue
        if s == '*Second table.*':
            kind = 2
            continue
        m = re.match(r'^([RmnWs]), i = (\d+):$', s)
        if m:
            cur = (kind, m.group(1), int(m.group(2)))
            buf[cur] = []
            order.append(cur)
            continue
        buf[cur].extend(toint(t) for t in s.split())
    for (kd, F, i), v in buf.items():
        assert len(v) == 496, (kd, F, i, len(v))
        out[kd].setdefault(F, [None] * 25)
        out[kd][F][i] = [v[16 * j:16 * j + 16] for j in range(31)]
    for kd in (1, 2):
        for F in FIELDS:
            assert all(x is not None for x in out[kd][F])
    # count lines of each table
    return out


def table_line_counts():
    L = lines()
    first = second = 0
    kind = 0
    for n in range(4884, 12360):
        s = L[n - 1].strip()
        if s == '*First table.*':
            kind = 1
            continue
        if s == '*Second table.*':
            kind = 2
            continue
        if kind and s and not s.startswith('#'):
            if kind == 1:
                first += 1
            else:
                second += 1
    return first, second


def num(s):
    """Parse a printed number like 4.332e−1 or 2.7130865 into a Fraction (exact decimal)."""
    from fractions import Fraction
    s = s.replace('\u2212', '-')
    m = re.match(r'^(-?[0-9.]+)(?:e(-?\d+))?$', s)
    assert m, s
    v = Fraction(m.group(1))
    if m.group(2):
        v *= Fraction(10) ** int(m.group(2))
    return v


def constants():
    """Return {kind: {F: [116 strings]}} from sec:tab-d-constants (lines 12360-12473)."""
    L = lines()
    out = {1: {}, 2: {}}
    kind = 0
    F = None
    for n in range(12360, 12474):
        s = L[n - 1].strip()
        if s == '*First kind.*':
            kind = 1
            continue
        if s == '*Second kind.*':
            kind = 2
            continue
        m = re.match(r'^([RmnWs]):$', s)
        if m and kind:
            F = m.group(1)
            out[kind][F] = []
            continue
        if kind and F and s and not s.startswith('#'):
            out[kind][F].extend(s.split())
    for k in (1, 2):
        for F in FIELDS:
            assert len(out[k][F]) == 116, (k, F, len(out[k][F]))
    return out


def worked_text():
    L = lines()
    return L[16115:16584]  # lines 16116..16584
