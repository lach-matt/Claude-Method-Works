# the C++ resampling matrix (rule resample) against exact Lagrange values computed by the reference's functions
import sys, os, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import rule_ref as R
B, cfg = sys.argv[1], sys.argv[2]
for M1, M2 in ((4, 6), (6, 4), (8, 12)):
    out = subprocess.run([B + '/rule', 'resample', cfg], env=dict(os.environ, M1=str(M1), M2=str(M2)), capture_output=True, text=True).stdout.split('\n')
    got = {(int(l.split()[0]), int(l.split()[1])): int(l.split()[2]) for l in out if l.strip()}
    x1, x2 = R.xnodes(M1), R.xnodes(M2)
    bad = sum(got[(k, l)] != R.lagr_values(x1, x2[k])[l] for k in range(M2 + 1) for l in range(M1 + 1))
    print('resample %d -> %d: %d entries, %d disagree' % (M1, M2, len(got), bad))
