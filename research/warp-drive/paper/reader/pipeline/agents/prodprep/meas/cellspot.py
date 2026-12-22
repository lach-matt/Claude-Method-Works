#!/usr/bin/env python3
"""Read the rule's cell files (rule.cpp cell_bytes, format RULECL3) and print, per cell, the exact spot values the file
carries: max |r| of each outer step (def:appc-iteration (i); the spot value of sec:appc-spot for cell (0,0)) and
G^m_(p_xi p_v 0).  The file is checked as load_cell checks it (SHA-256 trailer, header).  Values are 2^-320 X with X the
6-limb little-endian two's-complement integer; printed as log10 and in %.3e.
usage: cellspot.py SEGDIR [SEGDIR ...]     (each SEGDIR holds cell_IIII_JJJJ.bin)"""
import sys, os, glob, struct, hashlib, math

def fx(b):
    return int.from_bytes(b, 'little', signed=True)

def lg(X):          # log10 of X 2^-320, exact enough for printing
    if X == 0: return float('-inf')
    X = abs(X); n = X.bit_length(); s = max(0, n - 64)
    return math.log10(X >> s) + s * math.log10(2) - 320 * math.log10(2)

def read_cell(fn):
    data = open(fn, 'rb').read()
    body, tail = data[:-64], data[-64:]
    if hashlib.sha256(body).hexdigest().encode() != tail: raise ValueError('checksum')
    assert body.startswith(b'RULECL3\n'); pos = 8
    dig = body[pos:pos + 64].decode(); pos += 65
    i, j, M = struct.unpack_from('<3i', body, pos); pos += 12
    nB, NX, nA, NX2 = struct.unpack_from('<4i', body, pos); pos += 16
    pos += 48 * (4 * nB * NX + 5 * nA * NX2 + nA * NX2)        # right edge, top G, top s
    pos += 128                                                 # gsha, svsha
    nl, = struct.unpack_from('<i', body, pos); pos += 4
    spot = [fx(body[pos + 48 * q: pos + 48 * (q + 1)]) for q in range(nl)]; pos += 48 * nl
    nrec, rl = struct.unpack_from('<qq', body, pos); pos += 16 + rl
    assert pos == len(body)
    return dict(i=i, j=j, M=M, digest=dig, Gm=spot[0], rmax=spot[1:], nrec=nrec, size=len(data), reclen=rl)

def main():
    rows = []
    for d in sys.argv[1:]:
        for fn in sorted(glob.glob(os.path.join(d, 'cell_*.bin'))):
            c = read_cell(fn); rows.append(c)
    for c in sorted(rows, key=lambda c: (c['i'], c['j'])):
        h = ' '.join('%.2e' % (10 ** lg(X)) if X else '0' for X in c['rmax'])
        gains = [lg(a) - lg(b) for a, b in zip(c['rmax'], c['rmax'][1:]) if a and b]
        print('cell (%d,%d) M %d: max|r| per outer step: %s | gains %s | file %.2f MB (element records %d, %.2f MB) | param %s'
              % (c['i'], c['j'], c['M'], h, ' '.join('%.1f' % g for g in gains), c['size'] / 1e6, c['nrec'], c['reclen'] / 1e6, c['digest'][:8]))

if __name__ == '__main__':
    main()
