import sys
S, R = sys.argv[1], sys.argv[2]
rd = lambda p: open(S + '/' + p).read().rstrip('\n')
rowold = [l for l in open(R + '/crosswalk/33-s14-constraint-damping.tsv').read().split('\n') if l.startswith('prop:iv6-1-1\t')][0]
rownew = rowold + ("; P-RI: index 0 by the relative index formula lem:iii-f1-3-1 (localisation at ztf and the Smith-form "
  "count rank = order of the zero of the determinant) and lem:iii-f1-2-4, through the invariant G of the proof of "
  "prop:iii-f1-3-3 (iii), with gamma_C deformed to 0 in the spectral family of box^C_b; counts at gamma_C = 1/h from "
  "lem:iv4-1-3 (a) and prop:np-10-54 (i) with multiplicity, at 0 from the componentwise free operator; replaces the "
  "sector argument and the use of [Mel93, Theorem 6.5] outside its hypotheses; theta_in -> vartheta_in and r_mid -> "
  "sans-serif r_mid in the rewritten sentence")
t = open(S + '/template.md').read()
for k, v in [('@@N0@@', rd('new_index0.txt')), ('@@O0@@', rd('old_index0.txt')), ('@@OI@@', rd('old_intro.txt')),
             ('@@NI@@', rd('new_intro.txt')), ('@@ROWOLD@@', rowold), ('@@ROWNEW@@', rownew)]:
    t = t.replace(k, v)
assert '@@' not in t
open(R + '/proofs/P-RI.md', 'w').write(t)
open(S + '/rownew.tsv', 'w').write(rownew + '\n')
print(len(t.split('\n')), len(rownew.split('\t')))
