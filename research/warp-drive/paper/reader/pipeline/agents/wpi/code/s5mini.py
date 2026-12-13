"""S5 (WP-I): a small case in the format of case.txt for the selftest.  Each block of the production case truncated to
degrees (a, b, k) <= (Nt, Ns, Me), written in the canonical form of def:appc-canonical, with a digests.txt in the form
of the production's (def:appc-digest, eq:appc-sums), and the same integers as B-SOLV's pickle (for cert3.py and
overlapK.py).  The truncated polynomials are not the production's approximant; they serve to compare this program
with B-SOLV's on identical inputs and to run the negative controls.
usage: s5mini.py OUTDIR [Nt Ns Me]"""
import os, sys, hashlib, pickle
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s5case

PROD = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep/run_s1A/out'


def canonical_block(i, j, F, p, z):
    n1, n2, n3 = z.shape
    lines = ['block %d %d %s %d %d %d %d' % (i, j, F, p, n1 - 1, n2 - 1, n3 - 1)]
    for a in range(n1):
        for b in range(n2):
            row = z[a, b]
            nzk = [k for k in range(n3) if row[k] != 0]
            if not nzk:
                continue
            K = nzk[-1]
            lines.append(' '.join([str(a), str(b)] + [str(int(row[k])) for k in range(K + 1)]))
    return '\n'.join(lines) + '\n'


def sums(z):
    n1, n2, n3 = z.shape
    nz = S1 = S2 = S0 = 0
    for a in range(n1):
        for b in range(n2):
            for k in range(n3):
                v = int(z[a, b, k])
                if v:
                    nz += 1; S1 += v
                    S2 += v if (a + b + k) % 2 == 0 else -v
                    if a % 2 == 0 and b % 2 == 0 and k % 2 == 0:
                        S0 += v if ((a + b + k) // 2) % 2 == 0 else -v
    return dict(nonzero=nz, S1=S1, S2=S2, S0=S0, z000=int(z[0, 0, 0]), z100=int(z[1, 0, 0]), z010=int(z[0, 1, 0]), z001=int(z[0, 0, 1]))


def write_case(outdir, blocks):
    """blocks: {(i, j, F): (p, z)} with 1-based i, j; writes case.txt, digests.txt; returns their digests"""
    os.makedirs(outdir, exist_ok=True)
    keys = sorted(blocks, key=lambda k: (k[0], k[1], s5case.FIELDS.index(k[2])))
    texts = {k: canonical_block(k[0], k[1], k[2], blocks[k][0], blocks[k][1]) for k in keys}
    case = ''.join(texts[k] for k in keys).encode()
    open(os.path.join(outdir, 'case.txt'), 'wb').write(case)
    lines = ['case sha256 %s' % hashlib.sha256(case).hexdigest()]
    for k in keys:
        s = sums(blocks[k][1])
        lines.append('block %d %d %s sha256 %s nonzero %d S1 %d S2 %d S0 %d z000 %d z100 %d z010 %d z001 %d' % (
            k[0], k[1], k[2], hashlib.sha256(texts[k].encode()).hexdigest(), s['nonzero'], s['S1'], s['S2'], s['S0'],
            s['z000'], s['z100'], s['z010'], s['z001']))
    open(os.path.join(outdir, 'digests.txt'), 'w').write('\n'.join(lines) + '\n')
    return hashlib.sha256(case).hexdigest(), s5case.sha256_file(os.path.join(outdir, 'digests.txt'))


def build(outdir, Nt=10, Ns=10, Me=12):
    c = s5case.Case(os.path.join(PROD, 'case.txt'), os.path.join(PROD, 'digests.txt'))
    blocks = {}
    for key in c.order:
        b = c.read_block(*key, want_object=True)
        z = b['z'][:Nt + 1, :Ns + 1, :Me + 1].copy()
        blocks[key] = (b['p'], z)
        del b
    cs, ds = write_case(outdir, blocks)
    pickle.dump({'%d_%d_%s' % (k[0] - 1, k[1] - 1, k[2]): (p, z) for k, (p, z) in blocks.items()},
                open(os.path.join(outdir, 'tables_z.pkl'), 'wb'))
    return cs, ds


if __name__ == '__main__':
    out = sys.argv[1]
    dims = [int(q) for q in sys.argv[2:5]] if len(sys.argv) > 4 else [10, 10, 12]
    print(build(out, *dims))
