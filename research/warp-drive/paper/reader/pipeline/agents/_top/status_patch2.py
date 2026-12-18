import sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
old_head = "## Work in progress (2026-12-05, 13:35 UTC)"
new_head = "## Work in progress (2026-12-05, 17:55 UTC)"
assert t.count(old_head) == 1
t = t.replace(old_head, new_head)
old_cnt = "(chapter 87: 11,410 lines, 5,482 labels, 632 crosswalk rows; lint 0 hits;"
new_cnt = "(chapter 87: 11,713 lines, 5,496 labels, 646 crosswalk rows; lint 0 hits;"
assert t.count(old_cnt) == 1
t = t.replace(old_cnt, new_cnt)
anchor = "  free choice, +0.248 / +0.170 / +0.117 / +0.036 for the admissible one.\n"
assert t.count(anchor) == 1
add = """- sec:tl5-hflambda (Section 57.42, round 26, P-GRD26, reader R-P-GRD26: 0 M, 0 m, 2 n, fixed copy adopted): the column
  of ∂_γ through its Gram matrix (both levels), the level-four remainders of 𝔛₁ under one supremum and a choice of
  options admissible in products, and υ in [9 − √79, 7] at level six; thm:tl5-hflambda4 and thm:tl5-hflambda. Gains
  (s1 D_A / s2 D_A / s1 D* / s2 D*): level four +0.152 / +0.234 / +0.009 / +0.006, level six +0.002 / +0.005 / +0.009
  / +0.006. After it every case is bound by the recovery entry (𝔨_rec at level four, 𝔐^(2) at level six) or, at level
  four D_A, lies within 0.022 of it; the remaining room there is S_F's.
"""
t = t.replace(anchor, anchor + add)
i = t.index("**Running.**")
j = t.index("## Earlier record (superseded by the section above)")
new_run = """**Running.**
- SCOPE-L, the scope of round 27: S_F at level four D_A (the one part of the closing not yet priced), the coupling part
  of C₁, and whether a different construction of the recovery entry could lower it.
- DZ-FIX: the pinned targets recomputed with proved DZ1, ZT, DZ2 and Gram 𝔷 in place of the evaluator's hard-coded
  values, three of which RIG-S3-A2 found below the proved suprema; it says whether Appendix C must be re-pinned. All
  four pinned cases reproduce exactly before the patch; at (1, D*) the correction alone tightens the targets by 0.07,
  the correction with the proved tightenings loosens them by 0.14.
- The reference rerun s1C_r (layout B, M = 184): 8 of 30 columns done, about 5 h per column.
- Production segment 0 of (1, D_A): 372 of 480 cells at 17:54 UTC; it should end near 2026-12-06 02:00 UTC. Then
  seg_finish.sh 0 with the element file pushed to the checkpoint branch in 95 MB parts, and segments 1 to 5.

**Done since 13:35.** RIG-LIE2 (notes/reports/RIG-LIE2.md): proved lower bounds of K₃ in every case (3,791; 8,614;
6,945; 12,753); G0x's floats are wrong in all four, and (1, D*) is the tight case, at ×1.33 below its threshold. The K₃
cover costs 26–130 core-hours per seed. By the author's decision of 2026-12-05 (notes/DECISIONS.md) the cores go, after
segment 0, to production segments 1 to 5 and then to the cover, s1C_r keeping its share.

**Next, in order.** Appendix C re-pinned once DZ-FIX reports (round 26 moves the level-four targets of (1, D_A) by
0.01–0.02, of the D* cases by under 0.01); round 27 from SCOPE-L; production segments 1 to 5, then the K₃ cover; stages
S3 (W with the letters), S4 (closing, ϱ and 𝒞_f) and S5 (on ĝ's elements); the post-processing of s1C_r and the
v-strip against the target; the D* pilots; the merge of Appendix C; then the rebuild of PAPER.md and the PDF.

"""
t = t[:i] + new_run + t[j:]
open(p, 'w', encoding='utf-8').write(t)
for k, l in enumerate(t.split('\n')[:70], 1):
    if len(l) > 120 and k != 3: print('long', k, len(l))
