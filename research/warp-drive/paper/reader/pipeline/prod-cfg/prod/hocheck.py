#!/usr/bin/env python3
"""Independent check of a hand-off file of the rule (rule.cpp write_handoff, format RULEHO2; def:appc-handoff), written
for PROD-PREP from the file format alone (Python integers, no code shared with rule/):
  1. the file's SHA-256 against its .sha256 file;
  2. the header (case digest, segment, column, rows, p_v, M) against the expected values given;
  3. the compact integers parsed whole (sign/length byte, little-endian magnitude), no trailing bytes;
  4. the canonical string of def:appc-handoff rebuilt ("edge j b F" and the M + 1 integers 2^320 G, rows, then fields
     R, m, n, W, then b) and its SHA-256 against the digest in the header;
  5. (with --xtail) the Chebyshev coefficients in x of every (row, field, v-node) line, exactly from the integers with
     cosines to 2^-400: the largest |c_n| among the top eight degrees n = M-7..M, and at n = M/2 and 3M/4, per field.
usage: hocheck.py HANDOFF.bin [--case DIGEST] [--seg S] [--col C] [--nr NR] [--pv PV] [--M M] [--xtail [THRESH]]
Exit status 0 if every check passes (and, with --xtail THRESH, every top-eight coefficient is below THRESH)."""
import sys, hashlib, math

def parse_args(a):
    o = {'file': a[0]}; k = 1
    while k < len(a):
        if a[k] == '--xtail':
            o['xtail'] = True
            if k + 1 < len(a) and not a[k + 1].startswith('--'): o['thresh'] = float(a[k + 1]); k += 1
        else:
            o[a[k][2:]] = a[k + 1]; k += 1
        k += 1
    return o

def main():
    o = parse_args(sys.argv[1:]); fn = o['file']; ok = True
    data = open(fn, 'rb').read()
    want = open(fn + '.sha256').read().split()[0]
    got = hashlib.sha256(data).hexdigest()
    print('file sha256 %s: %s' % (got, 'matches .sha256' if got == want else 'MISMATCH with .sha256 %s' % want)); ok &= got == want
    assert data.startswith(b'RULEHO2\n'), 'not a hand-off file'
    nl = data.index(b'\n', 8); hdr = data[8:nl].decode().split()
    h = dict(zip(hdr[0::2], hdr[1::2]))
    print('header: case %s seg %s col %s nr %s pv %s M %s digest %s' % (h['case'], h['seg'], h['col'], h['nr'], h['pv'], h['M'], h['digest']))
    for key in ('case', 'seg', 'col', 'nr', 'pv', 'M'):
        if key in o and o[key] != h[key]:
            print('  header %s = %s, expected %s: MISMATCH' % (key, h[key], o[key])); ok = False
    nr, nB, NX = int(h['nr']), int(h['pv']) + 1, int(h['M']) + 1
    n = nr * 4 * nB * NX; vals = [0] * n; pos = nl + 1
    for q in range(n):
        b = data[pos]; ln = b & 0x7f
        assert ln <= 48 and pos + 1 + ln <= len(data), 'short or malformed at integer %d' % q
        m = int.from_bytes(data[pos + 1:pos + 1 + ln], 'little'); vals[q] = -m if (b & 0x80) else m; pos += 1 + ln
    print('integers: %d parsed, %d trailing bytes' % (n, len(data) - pos)); ok &= pos == len(data)
    hs = hashlib.sha256(); FL = 'RmnW'; idx = lambda j, f, bb: ((j * 4 + f) * nB + bb) * NX
    for j in range(nr):
        for f in range(4):
            for bb in range(nB):
                s = idx(j, f, bb)
                hs.update(('edge %d %d %s %s\n' % (j, bb, FL[f], ' '.join(str(v) for v in vals[s:s + NX]))).encode())
    cd = hs.hexdigest()
    print('canonical string sha256 %s: %s' % (cd, 'equals the header digest' if cd == h['digest'] else 'MISMATCH'))
    ok &= cd == h['digest']
    if o.get('xtail'):
        import mpmath as mp
        mp.mp.dps = 130; M = NX - 1; S = 400
        top = list(range(max(0, M - 7), M + 1)); degs = top + [n for n in (M // 2, (3 * M) // 4) if n not in top]
        # c_n = (2/M) sum''_k L_k cos(pi n k / M), the first and last terms halved; c_0 and c_M halved once more
        COS = {nn: [int(mp.nint(mp.cos(mp.pi * nn * k / M) * mp.mpf(2) ** S)) for k in range(NX)] for nn in degs}
        worst = {F: [0.0, None] for F in FL}; mid = {F: [0.0, 0.0] for F in FL}
        for j in range(nr):
            for f in range(4):
                for bb in range(nB):
                    s = idx(j, f, bb); L = vals[s:s + NX]
                    for nn in degs:
                        cs = COS[nn]; acc = 2 * sum(L[k] * cs[k] for k in range(1, M)) + L[0] * cs[0] + L[M] * cs[M]
                        c = acc / (M * 2.0 ** (S + 320))            # float of the exact rational: (2/M) * acc/2 / 2^(S+320)
                        if nn == M: c /= 2
                        c = abs(c)
                        if nn in top:
                            if c > worst[FL[f]][0]: worst[FL[f]] = [c, (j, bb, nn)]
                        elif nn == M // 2: mid[FL[f]][0] = max(mid[FL[f]][0], c)
                        else: mid[FL[f]][1] = max(mid[FL[f]][1], c)
        th = o.get('thresh')
        for F in FL:
            c, w = worst[F]
            flag = '' if th is None else ('  below %.0e' % th if c < th else '  ABOVE %.0e' % th)
            if th is not None and c >= th: ok = False
            print('x-tail %s: max |c_n| over n = %d..%d: %.2e (row, b, n = %s); max at n = %d: %.2e, n = %d: %.2e%s'
                  % (F, top[0], M, c, w, M // 2, mid[F][0], (3 * M) // 4, mid[F][1], flag))
    print('ALL CHECKS PASS' if ok else 'A CHECK FAILED')
    return 0 if ok else 1

if __name__ == '__main__':
    sys.exit(main())
