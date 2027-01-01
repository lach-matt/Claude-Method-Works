#!/usr/bin/env python3
"""False copies of AllPlaces1055.lean: each has one untrue statement put in and must be refused.
    python3.11 -B false_copies_1055.py FIRST LAST     (numbers 1 to 8; some 15 s each)"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
LEAN = '/root/sci/bin/lean/lean'
FALSE = [
    ('the last wave is blind to a way, too', '∀ A < 15, ∃ i, i < 4', '∀ A < 16, ∃ i, i < 4'),
    ('a wave cut along three ways pairs them all', 'sg 15 s * sg A s = sg (15 - A) s', 'sg 7 s * sg A s = sg (15 - A) s'),
    ('the turned sum is kept in single crossings', '-2 * (A % 2', '0 * (A % 2'),
    ('our place meets the wave itself', 'if B = 15 then 1 else 0', 'if B = 0 then 1 else 0'),
    ('pairs of sheets make no d either', '∀ A ∈ [7, 11, 13, 14, 15]', '∀ A ∈ [7, 11, 13, 14, 3]'),
    ('half the number in the two g\'s', '192 * (x', '96 * (x'),
    ('eight kinds with every mirror', 'par s = 0 → sg A s', 'par s ≤ 1 → sg A s'),
    ('two waves that are one', 'if A = B then 16 else 0', 'if A % 15 = B % 15 then 16 else 0'),
]


def main():
    text, n = open(os.path.join(HERE, 'AllPlaces1055.lean')).read(), 0
    a, b = int(sys.argv[1]), int(sys.argv[2])
    for what, old, new in FALSE[a - 1:b]:
        assert text.count(old) == 1, (what, text.count(old))
        with tempfile.NamedTemporaryFile('w', suffix='.lean', delete=False) as fh:
            fh.write(text.replace(old, new))
        r = subprocess.run([LEAN, fh.name], capture_output=True, text=True, timeout=55)
        os.unlink(fh.name)
        n += r.returncode != 0
        print('refused' if r.returncode else 'NOT REFUSED', '-', what)
    print('%d of %d' % (n, b - a + 1))
    return 0 if n == b - a + 1 else 1


if __name__ == '__main__':
    sys.exit(main())
