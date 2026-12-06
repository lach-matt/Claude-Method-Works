import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p,encoding='utf-8').read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
rep('## Work in progress (2026-12-06, 01:45 UTC)','## Work in progress (2026-12-06, 03:10 UTC)')
rep('(chapter 87: 11,713 lines, 5,496 labels, 646 crosswalk rows;','(chapter 87: 12,022 lines, 5,511 labels, 661 crosswalk rows;')
rep("""  four D_A, lies within 0.022 of it; the remaining room there is S_F's.
""","""  four D_A, lies within 0.022 of it; the remaining room there is S_F's.
- sec:tl5-hfaleph (Section 57.43, round 27, P-GRD27, reader R-P-GRD27: 0 M, 2 m, 1 n, fixed copy adopted): the products
  of level four counted by the kinds of their factors (𝔰_P without its second-order term wherever Φ₁ is not a second
  derivative; the count split in five by the kind of Φ₂), and at both levels the part of a word's couplings at its own
  level taken on the Euclidean family of jets, with no Schur factor; thm:tl5-hfaleph4 and thm:tl5-hfaleph. Gains with the
  inputs of round 26 (s1 D_A / s2 D_A / s1 D* / s2 D*): level four +0.100 / +0.339 / +0.022 / +0.009, level six +0.024 /
  +0.006 / +0.039 / +0.016.
""")
i=t.index("- Round 27's reader (R-P-GRD27)"); j=t.index('**Done since 13:35.**')
t=t[:i]+'''- COMB27: the targets of both levels with rounds 26 and 27 and the proved inputs of DZ-FIX and DZ-FIX2 together, the
  evaluation for the one re-pin of Appendix C.
- The reference rerun s1C_r (layout B, M = 184): 11 of 30 columns done, about 5 h per column.
- Production of (1, D_A). Segment 0 is done (480 cells in 33.8 h; element file 1.12 GB): the hand-off check and the
  element file's checksum pass, and the hand-off agrees with the quad-double reference to 7 × 10⁻⁴² (its accuracy). The
  cell criterion (every cell's defect before its last correction at most 10⁻⁵⁷) fails at three cells of column 15, at
  1.2 × 10⁻⁵⁶, 1.8 × 10⁻⁵⁷ and 2.7 × 10⁻⁵⁷, through a trend: the median gain per outer step falls from 9.0 decades in
  column 0 to 7.6 in column 15. Measured on column 16, rows 0 to 7, from segment 0's hand-off: about 7 decades per outer
  step at N_i = 25 and about 9.5 at N_i = 50, so the outer step is limited by the inner solve. Decided by the
  coordinator (2026-12-06; the author may overrule it; the record, check_00/ACCEPTED.md, goes to the checkpoint branch
  with the hand-off): segment 0 is accepted by deduction, since after its ninth correction every cell is below 10⁻⁵⁹
  even at the smallest gain seen anywhere, against the target 10⁻⁵⁵ of p = 52; segments 1 to 5 run at (N_o, N_i) =
  (9, 50), about 28 % more per node, with a defect near 10⁻⁷² after eight steps at column 16. The new counts give the
  parameter digest e725aa99… in place of a26fc2a7…. Segment 0's integers depend only on its own counts and M, so its
  hand-off, its element file and the two cells the assembly reads are relabelled (the header digest only, every data
  byte kept) once a check now running confirms that cells (0,0) and (0,1), recomputed under the new configuration, are
  byte-identical to the production's relabelled. Then segment 0 goes to the checkpoint branch and segment 1 (columns 16
  to 23) starts.

'''+t[j:]
L=t.split('\n')
def para(pre,edits):
    i=[k for k,l in enumerate(L) if l.startswith(pre)][0]; j=i
    while L[j+1].strip()!='': j+=1
    s=' '.join(x.strip() for x in L[i:j+1])
    for a,b in edits:
        assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
    L[i:j+1]=textwrap.wrap(s,width=120,break_long_words=False,break_on_hyphens=False)
para('**Done since 13:35.**',[('P-GRD27 drafted (notes/reports/P-GRD27.md):','P-GRD27 drafted, read and merged (notes/reports/P-GRD27.md, notes/reviews/R-P-GRD27.md):'),
  ('**Done since 13:35.**','**Done since 13:35.** The column-16 measurement and the decision on the counts (above).')])
para('**Next, in order.**',[("Round 27's reader and merge; the level-four targets evaluated with rounds 26 and 27 and the proved inputs together, then one re-pin of Appendix C (the present pins hold meanwhile); the counts of segments 1 to 5 from the column-16 measurement, then segments 1 to 5 and the K₃ cover;",
  "COMB27, then one re-pin of Appendix C, with the counts of segments 1 to 5 (the present pins hold meanwhile); production segments 1 to 5, then the K₃ cover;")])
open(p,'w',encoding='utf-8').write('\n'.join(L))
print('ok')
