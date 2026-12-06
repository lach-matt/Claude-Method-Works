import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p,encoding='utf-8').read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
rep('## Work in progress (2026-12-05, 21:15 UTC)','## Work in progress (2026-12-06, 01:45 UTC)')
i=t.index('- Round 27 (P-GRD27), the writer:'); j=t.index('**Done since 13:35.**')
t=t[:i]+'''- Round 27's reader (R-P-GRD27) on proofs/P-GRD27.md (sec:tl5-hfaleph, Section 57.43, index ℵ; drafted, not merged).
- The reference rerun s1C_r (layout B, M = 184): 10 of 30 columns done, about 5 h per column.
- Production of (1, D_A), segment 0 done (480 cells in 33.8 h; element file 1.12 GB): the hand-off check and the element
  file's checksum pass, and the hand-off agrees with the quad-double reference to 7 × 10⁻⁴² (its accuracy). The cell
  criterion fails at three cells of column 15 (rows 1, 4, 6): their defect before the ninth and last correction is
  1.2 × 10⁻⁵⁶, 1.8 × 10⁻⁵⁷ and 2.7 × 10⁻⁵⁷ against 10⁻⁵⁷. The cause is a trend, not the three cells: the median gain per
  outer step falls from 9.0 decades in column 0 to 7.6 in column 15, and the worst defect before the last correction
  rises from 10⁻⁶⁹ to 10⁻⁵⁶, about 0.9 decade per column (every cell's history in check_00/rmax_00.tsv). Deduced: after
  the ninth correction every cell of segment 0 is below 10⁻⁵⁹ even at the smallest gain seen anywhere (3.3 decades), so
  segment 0 meets the target 10⁻⁵⁵ of p = 52; extrapolated, columns 16 to 31 at (N_o, N_i) = (9, 25) would not. Segment
  0's hand-off is not pushed and segment 1 is not started: by I-RULE's plan the remedy is a decision on the counts of
  segments 1 to 5, which Appendix C leaves pending until convergence is measured in every row. A measurement is running
  (column 16, rows 0 to 7, at (11, 25) and at (11, 50)) to decide between more outer steps and more inner sweeps. The
  parameter digest covers every segment's counts, so new counts for segments 1 to 5 give a new digest; segment 0's
  integers do not depend on them (def:appc-iteration), so its hand-off and element file can be relabelled to the new
  digest after a check, without recomputation.

'''+t[j:]
rep('''**Done since 13:35.** DZ-FIX (notes/reports/DZ-FIX.md)''','''**Done since 13:35.** DZ-FIX2 (notes/reports/DZ-FIX2.md): the text takes DZ1 and ZT at each point of D^κ, so values
per point are allowed; the evaluation's set is larger than D^κ. With the proved enclosures taken per point every D* pin
holds with more room: (1, D*) ϱ/10 −27.56 against −27.87 pinned, (2, D*) −24.67 against −24.88 (a maximum over grid
points of proved point values, not a proved supremum over the set). The Gram constant alone adds +0.003 / +0.046 in D_A
and nothing in D*; the port to round 27's program reproduces DZ-FIX's movements to every printed digit. P-GRD27 drafted
(notes/reports/P-GRD27.md): the products of level four counted by kinds and the couplings of one level in the Euclidean
norm; gains on round 26 with the present inputs, level four +0.100 / +0.339 / +0.022 / +0.009 and level six +0.024 /
+0.006 / +0.039 / +0.016 (s1 D_A / s2 D_A / s1 D* / s2 D*), above SCOPE-L's model at level four D_A. DZ-FIX
(notes/reports/DZ-FIX.md)''')
rep('''production segments 1 to 5, then the
K₃ cover;''','''the counts of segments 1 to 5 from the
column-16 measurement, then segments 1 to 5 and the K₃ cover;''')
L=t.split('\n')
for pre in ('**Done since 13:35.**','**Next, in order.**'):
    i=[k for k,l in enumerate(L) if l.startswith(pre)][0]; j=i
    while L[j+1].strip()!='': j+=1
    L[i:j+1]=textwrap.wrap(' '.join(x.strip() for x in L[i:j+1]),width=120,break_long_words=False,break_on_hyphens=False)
open(p,'w',encoding='utf-8').write('\n'.join(L))
print('ok')
