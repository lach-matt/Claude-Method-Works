# Full numbers at chosen points (from the scan rows).
import sys
from fractions import Fraction as F
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/shpt')
from analyze import rows, evaluate
DHAT = F("1.46214e-10")
R = {}
for fn in ('coarse.tsv', 'fine.tsv'):
    for r in rows('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/shpt/' + fn):
        R[r['g']] = r
base = evaluate(R[1000000])
for g in [int(a) for a in sys.argv[1:]]:
    r = R[g]; e = evaluate(r)
    lb = 3*(1 - F("1.98e-8"))/(r['mu']*DHAT)     # cor:is-lower at mu_Z
    print(f"gC={g} h={float(F(1,g)):.7e} N3={r['N3']} Nc={r['Nc']} S1={float(r['S1']):.4f} S2={float(r['S2']):.4f}")
    print(f"  mu_Z={float(r['mu']):.5e} at l={r['lmu']} (p,q)=({r['p']},{r['q']}) next={float(r['nxt']):.5e} (l={r['lnx']}) "
          f"ratio={float(r['nxt']/r['mu']):.3f} gap={float(r['nxt']-r['mu']):.3e} above3={float(r['ab']):.3e}(l={r['lab']})")
    print(f"  NbarL={e['NL']:,} epsK={float(e['epsK']):.5e} epsP={float(e['epsP']):.6e}")
    print(f"  D_NM<{float(e['D']):.5e} 21D+6<{float(21*e['D']+6):.5e} K<{float(e['K']):.5e} K*<{float(e['Ks']):.5e} "
          f"gain_d={float(base['D']/e['D']):.1f} gain_K*={float(base['Ks']/e['Ks']):.0f} 3R_lower>{float(lb):.4e}")
    print(f"  d0-dropped: mu1={float(r['mu1']):.4e} (l={r['l1']}) next={float(r['nx1']):.4e} N1={e['N1']:,} "
          f"D1~{float(e['D1']):.4e} ratio_vs_1e-6={float(e['D1']/base['D1']):.4f}")
