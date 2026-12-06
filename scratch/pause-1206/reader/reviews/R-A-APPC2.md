# R-A-APPC2: independent reading of the amendment to proofs/P-APPC2.md (Appendix C, the approximant by rule)

**Diff read:** `git diff 23e2e729 c53a1fd6 -- proofs/P-APPC2.md`, branch ccr-af9edcf6-9a60sz. It takes md5 47a32377…, 1,422 lines,
to 65c1a2c9175dbccdefe0f599ca3ec754, 1,448 lines, in six hunks: def:appc-layouts (new 57–62), def:appc-iteration (iv)
(748–749), the parameters (817), sec:appc-outcomes (1227–1229, 1231–1234), the pending notes (1289–1315) and the
crosswalk rows (1365–1448). Nothing outside these ranges changed.

**Also read:**
- the writer's brief, NOTES.md and apply.py (scratchpad/reader/appc3/);
- def:appc-layout, the grid, def:appc-short, def:appc-iteration and eq:appc-rule-int, the constants of
  def:appc-functions (g) and the spot table, sec:appc-norm and the Placement notes, where the changes depend on them;
- rule/cell.h 175–190 and 335–380, rule/Makefile, rule/README.md 117–118;
- notes/reports/B-SOLV.md §7.1 and §12 (both parts), notes/reports/NRAY.md, notes/reports/G0w.md §G0w.2 and §G0w.6;
- chapter 87: thm:tl5-hfpsi4 (87:9372–9383, the containment statement at 9381–9383, not 9393–9395 as the brief has it)
  and the containment statements of every level-four theorem before it.

I edited no repository file and committed nothing. Scratch work is under scratchpad/reader/rappc3/.

## Verdict in brief

The four changes are right in substance. Every printed box end follows from the new definition, the h_ξ ⊙ h_v sentence
is what the implementation does, every target figure and μ matches G0w, and the 90 crosswalk rows each point at their
label's line. I found no mathematical or factual error.

Three minor findings:
- m-1: the targets marker should stay;
- m-2: the parameters note does not say that the certificates are of the reference's tables, and it names only one of
  the three layout-B overlaps still to be certified;
- m-3: a letter clash in the new definition.

There are eight nits. A tested fixed copy resolves all eleven.

**Verdict: CONFIRMED WITH THE FIXED COPY** (scratchpad/reader/rappc3/P-APPC2.fixed.md, md5
b9a9c8022726a359ae8eb4e2f1d2fc5a, 1,455 lines).

## Checks

**1. The construction of the boxes (def:appc-layouts, 57–62).** I recomputed every box in exact rational arithmetic
(boxes.py), with ξ₀, ξ_A and ξ* to 60 digits. I used the use intervals of def:appc-layout, with c₀ − d := ξ₀ and
c_(n_ξ) + d the upper end of the region.
- **All 22 printed ends are reproduced**: 18 in ξ over the four cases, and the four v-ends 1/2, 21231/10000, 18769/10000
  and 7171/2000.
- **Ties occur only in v.** The midpoints are 203/160 and 437/160; ties to even give 1.2688 and 2.7312, and with ties
  to odd the first v-box would end at 2.1230. In ξ a midpoint is either irrational (a first or a last element) or, for
  the middle element of (1, D*), exactly −343/50, so ξ never ties.
- **The one-ninth wording would move five ends**, as the writer found: v 2.1231 → 2.1230 and 1.8769 → 1.8770;
  (1, D_A) −6.842 → −6.843; (2, D*) −6.616 → −6.617 and −7.105 → −7.104.
- **"At least one ninth" holds at every remaining end.** The smallest ratio (outward distance)/(half-width) is
  0.111306, at the upper end of the first ξ-box of (1, D_A), against 1/9 = 0.111111. It also holds in general. Put
  x = m − a and y = b − m, so x + y = 2w. Then m + h − b ≥ −y + (10/9)max(x, y) ≥ (x + y)/18 = w/9, whichever of x and y
  is larger; the lower end is symmetric.
- **Every layout is admissible with the actual boxes.** For first elements m_i and h_i are the box's own, not the
  construction's.
- **ξ₀ and ξ̂₀.** ξ̂₀ = −19448…329194 · 2^(−320) differs from ξ₀ by 5.6 × 10⁻⁹⁴. Both lie 2.01 × 10⁻⁵ above −9.105, so
  both round down to −1821/200. ξ₀ is defined at line 24, before the definition, so the text creates no forward
  reference; ξ̂₀ first appears at line 202.
- **The order of the steps is unambiguous:** m, then h from m, then the box, then the first ends. "Multiple" means an
  integer multiple, and "even" refers to that integer. The scope of the tie clause is n-1.

**2. (iv), 748–749.**
- rule/cell.h:182 sets hxid = rd_fx(hxi) and hvd = rd_fx(hv).
- 367 forms ((hvd * hvd) * dot) / e4d, and 376 forms ((hxid * hvd) * t) / e4d. Under -ffp-contract=off (Makefile:5),
  these are (rd h_v) ⊗ (rd h_v) and (rd h_ξ) ⊗ (rd h_v), then ⊗ the sum and ⊘_𝔻 ē₄.
- This matches the left grouping of line 170 (x ⊙ y ⊙ z := (x ⊙ y) ⊙ z), carried to 𝔻.
- rd is that of def:appc-short, ⊗ that of eq:appc-short, and h_ξ and h_v are in the list of (iv). The sentence is right.

**3. The parameters (817, 1289–1306).**
- p = 52 for (1, D_A) is B-SOLV §12.
- The interior Λ₃ = 1.16 × 10⁻²⁵ at p = 52 is in the report, and so is B₃(2,2) = 1.12 × 10⁻²³ own + 1.2 × 10⁻²⁵
  overlaps (interior strip and corner) = 1.13 × 10⁻²³.
- The target 1.5 × 10⁻²² = 10^(−21.82) is G0v's; 10^(−21.67) = 2.14 × 10⁻²².
- The v-strip floor of 1.65 × 10⁻¹⁹ for every p ≥ 46 is reported. So is the column-17 result: (1,1)'s top x-coefficients
  fall from 1.4 × 10⁻³⁹ to 9.8 × 10⁻⁴⁸ at degree 124, to the level of (1,2).
- B-SOLV expects p ≈ 55–56 and 58–59, layout B in both, sized by short pilots with the fixed solver and checked by the
  rule's certificates.
- NRAY reports seed 1 at M = 16 and 184 and seed 2 at M = 16 only, on 30 × 30 at (26, 39). The note says this
  correctly; NRAY's own "both seeds, both M" is looser than its table.
- The recheck before segment 0 is in NRAY. The remaining points are m-2, n-4, n-7 and n-8.

**4. The targets (1227–1234, 1307–1315).**
- Every figure is in G0w §G0w.2's level-four table: f/10 and ϱ/10 for all four cases, μ = 10⁻⁵, 3 × 10⁻⁶, 10⁻⁶ and
  3 × 10⁻⁵, and f smaller by 0.08, 0.29, 0.42 and 0.11.
- The containment holds. 87:9381–9383 states that each ψ-constant is at most the j-constant it replaces, and that the
  hypotheses of thm:tl5-hfj4 imply those of thm:tl5-hfpsi4.
- Every level-four theorem before it carries the same kind of statement. These are 87:7589, 7783 and 7988, 8502
  ("with υ ≡ 1"), 8817 ("with the weights 𝔲₀/2 and 𝔲₁/2") and 9081 ("for every 𝔫").
- So a residual within these targets meets the closing conditions of every theorem in the chain, and of any later one
  that keeps it. The level-six theorems do not contain the level-four ones; see n-6.
- The marker is m-1.

**5. The crosswalk (1365–1448).**
- All 90 rows point at the line of their label in the new file, and all 90 pointed at it in the old file.
- 84 rows were renumbered (+7 after def:appc-layouts, +8 after def:appc-iteration). The first six rows are unchanged.
- One row's text changed: sec:appc-outcomes, "(G0h rule targets / 10)" → "(G0w rule targets / 10, thm:tl5-hfpsi4)".
  No other row changed in content.

**Line rules.**
- Every changed appendix and note line is ≤ 121 characters (the longest is 120). Labels resolve shorter.
- No wrapped line starts with a forbidden marker.
- The crosswalk rows are over 121 characters, as they were in the confirmed file.
- The appendix text names no file or program.
- lint.py on the file gives the same hits as on the confirmed file, apart from the thm:tl5-hfv → thm:tl5-hfpsi4/hfj4
  references (undefined in a single-file run) and the targets marker the writer removed.

## m-1 — the targets marker should stay (1231–1232, 1307–1315)

**What is wrong.** The note ends with two sentences: "Nothing on the targets is open; as for every earlier set, the
evaluation takes each constant as its supremum over the grid points of the evaluation (G0w §6)." The second sentence
contradicts the first. A supremum over grid points is not a bound over the domain, so the targets are computed figures,
not certified ones. A certified B ≤ target then implies the closing conditions only as far as that evaluation goes.

The qualification lives only in the Placement notes, which are "not appendix text" and do not ship. Without the marker,
the merged appendix would state the targets as "one tenth of the bounds its closing needs", with nothing anywhere
recording their standing. Chapter 87 has no pending marker of its own for it.

The theorem and the figures are settled. What is not settled is whether a certificate may rest on grid-supremum
constants. That is a decision for the coordinator or the author, and the marker is what makes it.

**Decision: keep the marker,** re-scoped to the evaluation's standing, and keep everything else the writer wrote.

**Fix (in the fixed copy).**
- At 1232, "three cases; for" → "three cases [[pending:computational-appc-targets]]; for". The paragraph is re-flowed
  in its four lines, so no label moves; n-3 is applied in the same lines.
- The note's head becomes "- [[pending:computational-appc-targets]]: the targets of [[sec:appc-outcomes]] are …".
- Its last sentence is replaced by: "Which theorem and which figures are settled; what stays open is the standing of
  the evaluation. As for every earlier set, it takes each constant as its supremum over the grid points of the
  evaluation (G0w §6), which is not a bound over the whole domain, and the appendix text does not say so; the
  coordinator decides whether the targets of a certificate may rest on it or the constants are bounded first."
- Placement item 1 ("lint: only the pending markers listed in item 2") stays true.

## m-2 — what is certified, on what, and in which layout (1289–1299)

**What is wrong.**

(a) Λ₃ and B₃ are certificates of the reference solution's tables, at (p_ξ, p_v) = (28, 30) and M = 124, not of the
rule's output. B-SOLV §12 says so: "p_ξ/p_v and M as the reference (28/30, 124)". It also says that the own part of
(2,2) "is the reference's own residual … the x-truncation of the reference at M = 124", and that with the rule's M = 184
it falls by about 19 decades. The note says "the certified overlap" and "has the certified order-3 bound" without
saying of what.

(b) The note names only "the certificate of the (2,1)/(2,2) strip in layout B" as pending. But both strips of (2,2)
and its corner border first elements: (1,2) is first in ξ, (2,1) is first in v, and (1,1) is both. Layout B changes the
boxes of all three. So every overlap in B₃ is layout A's, and all of them are to be certified again in layout B; only
the own part of (2,2) carries over. The note's "These overlaps were certified in the draft's layout A" points that way
but leaves the reader to infer it.

(c) The note says the continuation's growth "floored the overlap". This is B-SOLV's attribution: §7.1 measures the
continuation, and §12 calls the strip "what layout B is for". It has not yet been measured, since the layout-B
certificate of that strip is pending.

**Fix (in the fixed copy).**
- After "(B-SOLV §12)" insert ", sized on the reference solution's tables ((p_ξ, p_v) = (28, 30), M = 124), not on the
  rule's output: on those tables".
- Replace "whose growth floored the overlap on the v-strip next to (2,1) at 1.65 × 10⁻¹⁹ for every p ≥ 46 (B-SOLV
  §7.1, §12)" by "to whose growth B-SOLV (§7.1, §12) attributes the floor of the overlap on the v-strip next to (2,1),
  1.65 × 10⁻¹⁹ for every p ≥ 46".
- Replace "The certificate of the (2,1)/(2,2) strip in layout B is pending on the reference run now finishing (B-SOLV
  §12)" by "Both strips and the corner of (2,2) border a first element, whose box layout B changes, so all its overlaps
  are to be certified again in layout B; that of the (2,1)/(2,2) strip is pending on the reference run now finishing
  (B-SOLV §12)".
- The bullet is re-flowed (notes only; no label follows it).

## m-3 — the letter a is already taken (57–59)

**What is wrong.** "[a, b] := [c_(i−1) − d, c_i + d]" reuses a, which in this same section is the chart constant:
ξ := arsinh((u + 1)/a) with a = 1/500 (line 22), and â of def:appc-functions (g).

**Fix.** Write [y₁, y₂] := …, (y₁ + y₂)/2 and max(y₂ − m, m − y₁). In the fixed copy this is applied together with n-1
and n-2, and the six lines stay six.

## Nits

- **n-1 (58–60).** "a tie going to the even multiple" hangs on the v-clause, so it reads as if it applies to v only.
  Fix: place it after the definition of m in ξ ("…rounded to the nearest multiple of 1/1000, a tie going to the even
  multiple, and h …"); "formed in the same way" then carries it to v. No number changes, since ξ never ties.
- **n-2 (61).** "So every other end" reads as "every second end". Fix: "So each remaining end".
- **n-3 (1232).** "they are 10^(−20.46) and 10^(−20.57)" does not say which is which. Fix: "they are
  ϱ_t = 10^(−20.46) and f = 10^(−20.57)".
- **n-4 (1293).** "its weighted bounds lie about eight decades below f".
  - B-SOLV's figure is 8.7 decades, formed at μ = 3 × 10⁻⁶ against G0v's f. G0w's optimum for (1, D_A) is μ = 10⁻⁵,
    and the weights rise with μ.
  - From B-SOLV's B_k, μ²B₄ = 10⁻¹⁰ × 2.7 × 10⁻²⁰ against 10^(−21.75) gives 7.8 decades (deduced).
  - "About eight" is true at G0w's μ but is not a figure of the reports. Fix: "its weighted bounds, formed at
    μ = 3 × 10⁻⁶, lie 8.7 decades below G0v's f, and by deduction about eight below the present f at G0w's μ = 10⁻⁵".
- **n-5 (1293, 1309–1310).** In one note "f is the stricter in all four cases", and in the note before it "f, which does
  not bind". Both are true, because f bounds the far smaller weighted derivatives, but side by side they read as a
  contradiction. Fix: "f is the smaller in all four cases", and "so f, though the smaller target, does not bind".
- **n-6 (1311).** "each later theorem of the chapter contains the earlier ones" is true only along the level-four chain;
  thm:tl5-hfpsi (N ≥ 6) does not contain thm:tl5-hfj4. Fix: "each later level-four theorem of the chapter".
- **n-7 (1296).** "def:appc-layouts" is plain text, but this file defines the label, so it should be a reference. Fix:
  "[[def:appc-layouts]]".
- **n-8 (1299).** "The cases (2, D*) and (1, D*) stay provisional" leaves the (2, D_A) row (p = 55, line 823) unmentioned,
  although it now carries a larger p than (1, D_A) for a looser target. B-SOLV's p ≈ 55–56 and 58–59 were also sized
  against G0v's targets. Fix: "The cases (2, D*), (1, D*) and (2, D_A) stay provisional: B-SOLV expects, against G0v's
  targets, p ≈ 55–56 for (2, D*) and 58–59 for (1, D*), layout B in both, …".

Left as they are, by the brief's own wording: "now finishing" (it will go stale) and the plain "sec:tl5-hfpsi".

## The fixed copy

**File:** scratchpad/reader/rappc3/P-APPC2.fixed.md, md5 **b9a9c8022726a359ae8eb4e2f1d2fc5a**, 1,455 lines. It is built
from c53a1fd6 by fix.py plus two string edits. The diff against c53a1fd6 is rappc3/fix.diff.

**What it changes:**
- 57–62, the box paragraph: m-3, n-1 and n-2, in the same six lines;
- 1231–1234, the outcomes paragraph: m-1's marker and n-3, in the same four lines;
- the parameters bullet: m-2, n-4, n-5, n-7 and n-8;
- the targets bullet: m-1, n-5 and n-6.

**Tested:**
- Lines 1–1240 differ from c53a1fd6 only at 57–62 and 1232–1234.
- The 90 crosswalk rows are byte-identical, and each still points at its label's line.
- Every changed line is ≤ 121 characters, the longest being 121. No wrapped line starts with a forbidden marker, and no
  continuation line starts with "- ".
- lint.py adds exactly two hits against c53a1fd6, both the restored marker. The no-code and status-tag hits of an
  earlier draft of the fix were removed.
- The box construction re-checked under the new wording gives the same 22 ends.

**Verdict: CONFIRMED WITH THE FIXED COPY.**
