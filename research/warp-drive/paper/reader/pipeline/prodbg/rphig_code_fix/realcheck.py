"""PHI-G: a FLOAT check of a case.txt against rule's own node values in its element files (a sanity check of the
integers and of the conventions of NOTES.md task 1; the enclosures' rigour does not depend on it).

    python3 realcheck.py OUTDIR CFG LAYOUT [NODES_PER_ELEMENT]

For every elem_*.bin in OUTDIR (read through mmap, never copied): the header digest against the configuration's, and at
NODES_PER_ELEMENT random nodes (a, b) per element held in that file (default 6), the polynomial G^F_ij of case.txt
evaluated in binary64 (numpy chebval, element chart) at (t_a, sigma_b, x_k) for every x-node k, against Gamma^F_abk:
max_k |G - Gamma| / max_k |Gamma| per field.  rule's interpolation error is ~10^-p and the float evaluation's ~10^-15
relative, so a correct case shows 1e-16 to ~1e-11 here (the larger values where Gamma cancels to well below its scale),
and a wrong convention (field order, node order, chart) O(1)."""
import sys, os, glob, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from numpy.polynomial import chebyshev as Ch
from fractions import Fraction as Fr
import prodbg as PB
import elemfile as EF


def main(out, cfgfn, lay, nper=6, seed=1):
    cfg = PB.parse_cfg(cfgfn)
    case = PB.Case(os.path.join(out, 'case.txt'), cfg, lay, digests=os.path.join(out, 'digests.txt'))
    print('case %s parsed, digests agree; configuration digest %s' % (case.case_sha, cfg['digest']), flush=True)
    rng = random.Random(seed)
    worst = 0.0
    files = sorted(glob.glob(os.path.join(out, 'elem_*.bin')))
    for fn in files:
        hdr = EF.scan(fn, keep=lambda e, a, b: False)
        assert hdr['digest'] == cfg['digest'], '%s: header digest differs from the configuration' % fn
        picks = set()
        for e, ab in hdr['ab'].items():
            picks |= {(e,) + x for x in rng.sample(sorted(ab), min(nper, len(ab)))}
        r = EF.scan(fn, keep=lambda e, a, b: (e, a, b) in picks)
        print('%s: header digest = configuration digest, seg %d, %d records; checking %d nodes' % (
            os.path.basename(fn), r['seg'], r['nrec'], len(picks)), flush=True)
        for (e, a, b) in sorted(picks):
            E = cfg['el'][e]; i, j = E['i'], E['j']
            El = case.el[(i, j)]
            nxe = r['nxe'][e]; Me = nxe - 1
            assert Me == El['Me'], (Me, El['Me'])
            t = -math.cos(math.pi * a / El['Nt']); s = -math.cos(math.pi * b / El['Ns'])
            xs = np.cos(np.pi * np.arange(nxe) / Me)
            rec = r['recs'][(e, a, b)]
            line = []
            for fi, f in enumerate(EF.FIELDS):
                C = case.mid(i, j, f)
                Cts = np.tensordot(Ch.chebvander(np.array([t]), C.shape[0] - 1)[0], C, axes=(0, 0))
                Cs = np.tensordot(Ch.chebvander(np.array([s]), C.shape[1] - 1)[0], Cts, axes=(0, 0))
                G = Ch.chebvander(xs, C.shape[2] - 1) @ Cs
                Gam = np.array([float(Fr(rec[fi * nxe + k], 1 << 320)) for k in range(nxe)])
                sc = float(np.max(np.abs(Gam))) or 1.0
                rel = float(np.max(np.abs(G - Gam))) / sc
                worst = max(worst, rel)
                line.append('%s %.1e' % (f, rel))
            print('   element %d (%d,%d) node (%d, %d): max_k |G - Gamma| / max|Gamma|: %s' % (e, i, j, a, b, ', '.join(line)), flush=True)
    print('worst %.2e over %d files (float; a correct case gives 1e-16 to ~1e-11, a wrong convention O(1))' % (worst, len(files)))
    return worst


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 6)
