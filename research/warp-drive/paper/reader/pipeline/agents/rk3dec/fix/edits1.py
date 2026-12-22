# R-K3-DEC: apply the fixed copy's edits, part 1 (sections 0-5). Each old string must occur exactly once.
import sys
sys.dont_write_bytecode = True
P = sys.argv[1]
t = open(P, encoding='utf-8').read()
E = []
def e(old, new): E.append((old, new))

e("""Prepared 13 Dec 2026, 02:0x–04:22 UTC.""",
"""**Fixed copy (R-K3-DEC, 13 Dec 2026, about 05:30 UTC).** The edits are those of the review S/reader/reviews/R-K3-DEC.md;
each changed passage is marked [R-K3-DEC]. The census figures that moved after 04:19 UTC are given beside the old ones.

Prepared 13 Dec 2026, 02:0x–04:22 UTC.""")

e("""- The 288 hot leaves are exactly the blend-strip σ rows, with k3 up to 2.60·10⁷.""",
"""- The 272 hot leaves (of the 2,384 cells read; 280 of 2,480 at 04:58 UTC) are exactly the blend-strip σ rows, with k3
  up to 2.60·10⁷ (computed) [R-K3-DEC: was "288"].
- [R-K3-DEC] At 04:58 UTC chunk 81 gave (2,2)'s t row 4, σ row 1 cell L0/2463 k3 8,246.57 = 2.175 L: the cover's largest
  non-hot value so far. With (2,2) at 320 cells the counts above 1.08 / 1.25 / 1.5 / 1.8 / 2 L are 81 / 39 / 7 / 3 / 1
  (computed).""")

e("""Intermediate tolerances cost nearly as much as A, because every tolerance below 21,332 must refine the strip.""",
"""Every tolerance below 21,332 must refine the strip. Tolerances of 0.25 and below therefore cost most of A (about 0.7–0.8
of it at c 16); looser ones cost much less: at c 16, 4.0 costs about 2–3 % of A, 2.0 about 14–18 % and 0.8 about 36–43 %
(estimated, §4.3) [R-K3-DEC: was "intermediate tolerances cost nearly as much as A"].""")

e("""**Recommendation: B.** It has zero extra cost. The θ 0.6875 front rows keep margins of 2.40–2.58 before S_F (FLOAT) and
0.65–1.72 after S_F and M2 (estimated), with (2,1) binding.""",
"""**Recommendation: B.** It has zero extra cost. The θ 0.6875 front rows keep margins of 2.40–2.58 before S_F and
0.65–1.72 after S_F and M2, with (2,1) binding so far. All of these are estimated: ϱ_t is FLOAT and the certificate size
B₃ ≈ 1.2·10⁻²⁴ is R-PREFLIGHT's estimate [R-K3-DEC].""")

e("""  - (2,2): 224 cells (chunks 72–78; side x ≤ 0, t rows 0–2 partly).""",
"""  - (2,2): 224 cells (chunks 72–78; side x ≤ 0, t rows 0–2 and t row 3's σ row 0) [R-K3-DEC].""")

e("""is 1.85–1.95 L (estimated). The cover's non-hot maximum may move to (2,2), and leaves above 1.8 L may appear.""",
"""is 1.85–1.95 L (estimated). The cover's non-hot maximum may move to (2,2), and leaves above 1.8 L may appear.
[R-K3-DEC: superseded at 04:58 UTC. The ratio rises with t (1.134 at t row 3, 1.215 at t row 4), and chunk 81 gives t row 4
σ row 1 8,246.57 at L0/2463, 2.175 L, computed. (2,2) side x ≤ 0 t row 4 σ rows 4–8 and all of side x ≥ 0 are unread.]""")

e("""(computed). 34 is the count above any threshold in (3,938.9, 4,018.4], for example 1.05 L.""",
"""(computed). 34 is the count above any threshold in [3,938.87, 4,018.38), for example 1.05 L [R-K3-DEC: brackets].""")

e("""- Only the strip leaves are hot: 320 at level 0, at 2 to 1,220 times the threshold.""",
"""- Only the strip leaves are hot: 272 of the 2,384 level-0 cells read, 320 once level 0 is complete (predicted), at 2 to
  1,220 times the threshold [R-K3-DEC].""")

e("""| (θ, s_b) | L0/1791 | 256 hot leaves: median [min, max] |""",
"""| (θ, s_b) | L0/1791 | 256 hot leaves (the 2,256-cell census): median [min, max] |""")

e("""| 5/8, 3e-4 | 1.6598 | 2.6678 [2.519, 2.848] | 35,410 to 55,200–56,000 | 5,566.33 | 6.4–10.1 |""",
"""| 5/8, 3e-4 | 1.6598 | 2.6678 [2.519, 2.848] | 35,410 to 60,750 (the largest hot ratio, 2.848) [R-K3-DEC] | 5,566.33 | 6.4–10.9 |""")

e("""| 11/16, 3e-4 | 1.0023 | 1.0010 | 21,350–21,380 | 3,801.29 | 5.62 |""",
"""| 11/16, 3e-4 | 1.0023 | 1.0010 | 21,350–21,420 [R-K3-DEC] | 3,801.29 | 5.62–5.64 |""")

e("""The θ 11/16 figure is firm to 0.13 %.""",
"""The θ 11/16 figure is firm to about 0.3 %: the stored letters give 1.0010 on every hot leaf and 1.0023–1.0041 on the
non-hot ones (2,416 cells, computed), and the descendants' ratio is not measured [R-K3-DEC: was "0.13 %"].""")

e("""Almost all of a retol's cost is the strip descendants 'thr' leaves between (1 + tol) L and 21,332.""",
"""[R-K3-DEC] "Passes A needs" is read off this table, not computed by the model. wpd counts refine iterations, not depth:
a retol's children of a refined leaf of any level land in level last + 1 (cmd_refine). The model caps a retol at depth 8,
wpd at --maxlev iterations; the two agree while every chain ends before depth 8, as here for c ≥ 8. The model's level-0
fill takes (2,2) from (2,1)'s side x ≤ 0, which (2,2)'s 29 cells above 1.08 L in 320 read already exceed (26 in (2,1)'s
360); the interior part of every cost is small beside the strip's, so the table stands.

Almost all of a retol's cost is the strip descendants 'thr' leaves between (1 + tol) L and 21,332.""")

e("""| 0.8 | 6,789–6,824 (or (2,2)'s, about 7,000+) |""",
"""| 0.8 | ≤ 6,824 (a completed pass also refines (2,2)'s cells above 1.8 L, three so far, at small cost) [R-K3-DEC] |""")

e("""A ends 36–55 days after DONE at c 16
    (late January), 110–155 days at c 8, or 14–20 days at c 64.""",
"""A ends 36–46 days after DONE at c 16
    (late January), 110–155 days at c 8, or 12–14 days at c 64 [R-K3-DEC: was 36–55 and 14–20; recomputed from
    striptree2.json as retol letters on two workers, then serial post-passes over 2,880 + 'thr' + retol cells].""")

e("""| row | before S_F (FLOAT) | after S_F 0.52 / 0.86 (FLOAT, partial) | after M2 as well (estimated) |""",
"""| row | before S_F (estimated: FLOAT ϱ_t, estimated B₃) | after S_F 0.52 / 0.86 (estimated, partial) | after M2 as well (estimated) |""")

e("""The θ 0.625 rows
  lose 0.80–1.00 decade of f under B.""",
"""The θ 0.625 rows
  lose 0.80–1.04 decade of f under B (K₃ 35,410–60,750 against the table's 5,566.33) [R-K3-DEC].""")

for old, new in E:
    n = t.count(old)
    if n != 1:
        print('EDIT FAILED (%d occurrences):' % n, old[:80]); sys.exit(1)
    t = t.replace(old, new)
open(P, 'w', encoding='utf-8').write(t)
print('applied', len(E), 'edits')
