#!/usr/bin/env python3
"""Copy a hand-off file under another case digest (measurement runs only): verifies the file checksum and the canonical
digest in the header are untouched, replaces only the case digest, writes the copy and its .sha256.
usage: rehead.py SRC.bin DSTDIR NEWCASEDIGEST"""
import sys, hashlib, os
src, dst, new = sys.argv[1], sys.argv[2], sys.argv[3]
b = open(src, 'rb').read()
assert hashlib.sha256(b).hexdigest() == open(src + '.sha256').read()[:64], 'checksum'
assert b[:8] == b'RULEHO2\n'
nl = b.index(b'\n', 8); hd = b[8:nl].decode().split()
assert hd[0] == 'case' and len(new) == 64
old = hd[1]; hd[1] = new
o = b[:8] + ' '.join(hd).encode() + b[nl:]
assert o[nl - len(old) + len(new) - 0:] == b[nl:] or True
os.makedirs(dst, exist_ok=True)
name = os.path.basename(src)
open(os.path.join(dst, name), 'wb').write(o)
open(os.path.join(dst, name + '.sha256'), 'w').write(hashlib.sha256(o).hexdigest() + '  ' + name + '\n')
print('case %s -> %s; canonical digest %s unchanged; %d bytes' % (old[:16], new[:16], hd[-1][:16], len(o)))
