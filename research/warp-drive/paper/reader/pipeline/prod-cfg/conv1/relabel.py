#!/usr/bin/env python3
"""Relabel the rule's segment files from one parameter digest to another (the counts of later segments changed; a
segment's integers depend only on its own counts, rule.cpp run_segment/cell_setup).  Only the case digest in the header
changes; every data byte is kept, and the checksums are recomputed.
  relabel.py cell SRC DST OLD NEW        RULECL3 cell file (payload + sha256 hex of the payload)
  relabel.py handoff SRC DST OLD NEW     RULEHO2 hand-off (+ SRC.sha256 -> DST.sha256)
  relabel.py elem SRC DST OLD NEW        RULEEL2 element file (+ .sha256)
DST may equal SRC (written through a temporary file).  Prints the old and new sha256 of the file."""
import sys, hashlib, os
kind, src, dst, old, new = sys.argv[1:6]
assert len(old) == 64 and len(new) == 64
b = open(src, 'rb').read(); h = lambda x: hashlib.sha256(x).hexdigest()
if kind == 'cell':
    pay, sha = b[:-64], b[-64:].decode()
    assert h(pay) == sha, 'cell checksum'
    hd = b'RULECL3\n' + old.encode() + b'\n'
    assert pay.startswith(hd), 'cell header'
    pay2 = b'RULECL3\n' + new.encode() + b'\n' + pay[len(hd):]
    o = pay2 + h(pay2).encode()
else:
    magic = {'handoff': b'RULEHO2\n', 'elem': b'RULEEL2\n'}[kind]
    assert h(b) == open(src + '.sha256').read()[:64], 'file checksum'
    assert b.startswith(magic + b'case ' + old.encode() + b' '), 'header'
    o = magic + b'case ' + new.encode() + b[len(magic) + 5 + 64:]
    assert o[len(magic) + 5 + 64:] == b[len(magic) + 5 + 64:]
tmp = dst + '.relabel_tmp'
open(tmp, 'wb').write(o); os.replace(tmp, dst)
if kind != 'cell':
    open(dst + '.sha256', 'w').write(h(o) + '  ' + os.path.basename(dst) + '\n')
print('%s %s: %s -> %s; sha256 %s -> %s; %d bytes' % (kind, os.path.basename(dst), old[:16], new[:16], h(b)[:16], h(o)[:16], len(o)))
