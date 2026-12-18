# Brief C-RWM2: confirm the final repair of thm:loc-t5 (Chapter 53, route 1′, statement kept)

You are the confirming reader, the last step of a writer → reader → fix → confirm chain, in the reader's edition of
"Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes". The paper is at
/home/user/Claude-Method-Works/research/warp-drive/paper/reader/ (chapters in chapters/; 83-localised-data.md is
printed Chapter 53). Scratch root: S=/tmp/claude-0/s/973586964190/scratchpad. Your directory: $S/fullread/C-RWM2/.
Write nothing in the repository.

## The chain so far

- RW49-m2: an earlier patch made thm:loc-t5's constants depend on how deep 𝒦_A lies in 𝒦_A′, while the theorem
  lets them depend only on 𝒦_A′. Writer W-RW49M2 repaired it by changing the statement (route 2, $S/fullread/W-RW49M2/).
- Reader R-W-RW49M2 ($S/fullread/R-W-RW49M2/REVIEW.md) found route 1′, which keeps the statement by moving the
  depth-dependence of the proof of (c) inside lem:loc-t5-uniqueness (a bootstrap in its continuity argument).
- Reader R-RWM2 ($S/fullread/R-RWM2/REVIEW.md, md5 78317234) confirmed route 1′ with changes. Its final set is
  $S/fullread/R-RWM2/patches.final.json (md5 9651b0da, 11 patches), replacing R-W-RW49M2's. The changes:
  - RWM2-c (m): proof (c) applied the lemma with U_2 := U, but the lemma assumes Θ_A = div_g P_A wherever U_2's
    phase is defined, which lem:loc-t5-constraints gives for U only where κ_A = 1; the fix takes U_2 to be "the state
    U with each Θ_A replaced by div_g P_A on 𝒯_A^♯", the U′ of the proof of lem:loc-t5-constraints, and reads the
    conclusion back to U;
  - RWM2-lem-boot (n): wording naming the compactness of 𝒦_A^0 and the crossing of P_1^A;
  - RRWM2-d (m, pre-existing in both routes): proof (d) derived the vanishing of further densities from curves
    "keeping" v ≥ v_K, but u and v are null coordinates for the background, not for g; route 1′'s lemma now
    concludes the vanishing, and (d) states only what the lemma needs.
  It also wrote $S/fullread/R-RWM2/optional-nonneg.json (md5 048e6dc3, 2 patches; m, pre-existing in both routes):
  lem:loc-t5-constraints states "q_A ≥ 0 on Q1" and proves it with "u and v not decreasing", the same unjustified
  step; the theorem only needs the claim in Ψ's coordinates, where it is exact, so the patches restate it as "where
  u_in ≤ v_1 and u_out ≤ u_1". The coordinator intends to merge it, subject to your confirmation.
  R-RWM2 left one pre-existing n-note not fully assessed: lem:loc-t5-tubes speaks of "future causal" vectors for the
  background but is applied to g's P_A.

## What to do

Build the text as the merge will print it: `sh $S/merge/run_trial24.sh $S/fullread/C-RWM2/base` (every confirmed list,
then R-RWM2's set, then optional-nonneg.json, then the remaining confirmed lists; it writes nothing else).

1. Confirm RWM2-c: that U′ is defined where it is used, has the properties the lemma needs (its metric, phases and
   densities; Θ_A = div_g P_A where its phase is defined; agreement with U to all orders on N near 𝒦_A^♯), and that
   reading the conclusion back to U is valid.
2. Confirm RRWM2-d and (d)'s application of the lemma, with U_2 as in (c) and 𝒦_A″ = ∅.
3. Confirm optional-nonneg.json: the claim in Ψ's coordinates is exact, and every use of "q_A ≥ 0" needs no more.
4. Assess the lem:loc-t5-tubes note: is a statement about the background's future causal vectors applied to g's P_A
   in a way that needs ε small against something the theorem does not allow? Grade it; patch it if a few sentences
   close it.
5. Read sec:loc-t5 once more as printed, from the setting to prop:loc-t5-cut, for anything a reader of the final
   text would trip on: a symbol used before it is defined, a clash, a sentence that no longer parses, a constant
   whose dependence is not stated. Confirm R-RWM2's constants table: ε_0, C and ε_2 depend only on k, u_1, v_1, δ_1,
   the background, the ů_A and the 𝒦_A′.

Grade anything you find M / m / n ("REPAIR NEEDED" if it needs a new argument of more than a few sentences).

## What to deliver

- $S/fullread/C-RWM2/CONFIRM.md: a verdict for each of 1–5 and for the set (CONFIRMED, CONFIRMED WITH CHANGES or NOT
  CONFIRMED), with reasons, grades and confidence.
- $S/fullread/C-RWM2/patches.final.json only if you change R-RWM2's set or optional-nonneg.json or add a patch: then
  one file holding the whole combined set (R-RWM2's 11, the 2 optional, and yours), in their format, each "old"
  occurring exactly once at its turn in run_trial24.sh's order; it will replace both files. Write nothing if you
  change nothing.
- $S/fullread/C-RWM2/checks/: any checks, and, if you change the set, a script applying it in merge order and running
  assemble.py --check and lint.py --chapters in a tree under $S/fullread/C-RWM2/ (copy assemble.py, lint.py, STYLE.md
  and OUTLINE.md beside a chapters/ directory); both must report 0. Do not use $S/merge/check.sh.

## House rules for chapter text

- New lines at most 120 characters. No wrapped line may begin with "|", "=", "-", "+", "*", ">" or "N." (a number
  and a full stop).
- No file names, program names or code in chapter text.
- Keep labels and the paper's notation; do not renumber.
- Do not read or cite method/, drive/, extracted/ or recovered/.

Hand back with the files' md5s and a short report.
