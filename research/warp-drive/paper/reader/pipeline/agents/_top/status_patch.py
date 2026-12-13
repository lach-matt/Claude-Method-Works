import sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
old_head = "## Work in progress (2026-12-05, 08:05 UTC)"
new_head = "## Work in progress (2026-12-05, 13:35 UTC)"
assert t.count(old_head) == 1
t = t.replace(old_head, new_head)
i = t.index("**Running.**")
j = t.index("## Earlier record (superseded by the section above)")
new_run = """**Running.**
- P-GRD26, round 26, from SCOPE-K (notes/reports/SCOPE-K.md): at level four D_A the admissible rule in products and the
  zeroth-order remainders of 𝔛₁ split under one supremum (+0.152 / +0.234 at seeds 1 / 2, computed), and the joint
  𝔨_dir at both levels (+0.0006 to +0.0095). SCOPE-K finds the levers of the present construction running out: after
  round 26 every case is bound by the recovery entry or lies within 0.022 of it.
- SCOPE-L, the scope of round 27: S_F at level four D_A (the one part of the closing not yet priced), the coupling part
  of C₁, and whether a different construction of the recovery entry could lower it.
- DZ-FIX: the pinned targets recomputed with proved DZ1, ZT, DZ2 and Gram 𝔷 in place of the evaluator's hard-coded
  values, three of which RIG-S3-A2 found below the proved suprema; it says whether Appendix C must be re-pinned.
- RIG-LIE2 (stage S2 of S-RIG): G0x's maximising nodes, the (2, D*) value of K₃, and the conditioning that would make
  the K₃ cover affordable. RIG-S3-A2 (notes/reports/RIG-S3-A2.md) proved W's letter-free parts; W waits for the letters.
- The reference rerun s1C_r (layout B, M = 184): 8 of 30 columns done, about 5 h per column.
- Production segment 0 of (1, D_A): 310 of 480 cells at 13:03 UTC, about 13 cells an hour beside the agents; it should
  end near 2026-12-06 02:00 UTC. Then seg_finish.sh 0 with the element file pushed to the checkpoint branch in 95 MB
  parts, and segments 1 to 5.

**Next, in order.** The reading and merge of round 26; Appendix C re-pinned if DZ-FIX or round 26 moves its targets;
round 27 from SCOPE-L; stages S4 (closing, ϱ and 𝒞_f) and S5 (on ĝ's elements); the post-processing of s1C_r and the
v-strip against the target; the D* pilots; the merge of Appendix C; then the rebuild of PAPER.md and the PDF.

"""
t = t[:i] + new_run + t[j:]
open(p, 'w', encoding='utf-8').write(t)
for k, l in enumerate(t.split('\n')[:60], 1):
    if len(l) > 120 and k != 3: print('long', k, len(l))
