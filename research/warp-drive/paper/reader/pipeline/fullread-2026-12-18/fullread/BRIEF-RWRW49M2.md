# Brief R-W-RW49M2: read W-RW49M2's repair (Chapter 53, sec:loc-t5) and confirm R-W-RR49's changes

You are an independent reader in the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency
Limits of Vacuum Spacetimes". The paper is at /home/user/Claude-Method-Works/research/warp-drive/paper/reader/
(chapters in chapters/; 83-localised-data.md is printed Chapter 53, 81-class-system.md Chapter 51). Scratch root:
S=/tmp/claude-0/s/973586964190/scratchpad. Your directory: $S/fullread/R-W-RW49M2/. Write nothing in the repository.

## History of sec:loc-t5's repairs

1. Referee RR49 ($S/fullread/RR49/) and second reader R2-Z ($S/fullread/R2-Z/REVIEW.md) found RR49-M1 (the corner
   term of the density's Borel sum in lem:loc-cone-borel) and several m/n items; RR49/patches.final.json carries the
   second reader's final set, including RR49-m2 (the choice of r_A) and RR49-r2-2 (the extended supports of
   lem:loc-t5-jets (a) lie in the interior of 𝒦_A′).
2. Writer W-RR49 ($S/fullread/W-RR49/REPAIR.md) repaired RR49-M1 by the η_A route. Reader R-W-RR49
   ($S/fullread/R-W-RR49/REVIEW.md, md5 39f8af2b) confirmed it with changes: RW49-n1 ("and v ≥ 0" / "and u ≥ 0",
   folded into W-RR49-2) and a new patch RW49-m1 (RR49-m2's condition on r_A moved to the points of supp ξ_A with
   u ≤ 0). Its final set is R-W-RR49/patches.final.json (md5 03b8f129, 4 patches). These changes have had one
   reading only; part of your task is to confirm them.
3. R-W-RR49 also found RW49-m2: RR49-r2-2's interior clause makes ℓ_A, and through β_A the constant C, depend on how
   deep 𝒦_A lies in 𝒦_A′, while thm:loc-t5 lets its constants depend only on 𝒦_A′.
4. Writer W-RW49M2 ($S/fullread/W-RW49M2/REPAIR.md, md5 48c4210e; patches.json, md5 23d69903, 10 patches, all in
   83-localised-data.md) found the gap real and chose route 2, which CHANGES thm:loc-t5's statement: a new
   hypothesis (fix δ_𝒦 > 0 such that, for every A, 𝒦_A′ contains the points of N within δ_𝒦 of 𝒦_A) and a wider
   dependence clause ("the ů_A, the 𝒦_A′ and δ_𝒦"), with ℓ_A := min(δ_1, δ_𝒦/2). It says route 1 (choose ℓ_A from
   𝒦_A′ alone, keeping the statement) cannot keep the statement true, because of a further finding:
   - F2 (m): the proof of part (c), uniqueness, needs 𝒦_A″ and 𝒦_A^+ inside the interior of 𝒦_A′ and "curves from
     𝒦_A, which lie in 𝒯_A for ε and ε_2 small", so ε_2 must be small compared with the depth, whatever is done
     about ℓ_A;
   and two more, independent of the route:
   - F3 (m): 𝒦_A^♯ is too small: lem:loc-t5-constraints needs 𝒦_A″ ⊃ 𝒦_A′ inside 𝒦_A^♯ with a neighbourhood, and a
     weight κ̄_A equal to 1 on 𝒦_A″ and supported in the interior of 𝒦_A^♯, which cannot exist as written; fixed by
     letting 𝒦_A^♯ include the points of N within η_2 of 𝒦_A′ (patches -2 and -6);
   - n: "∪" should be "∩" in "{u ≤ u_1+ℓ_A} ∪ {v ≤ v_1+ℓ_A}" (patch -5).
   Its confidence: about 90 % on the gap and route 2; high on F3 and the n; about 80 % that F2 cannot be avoided
   within the present proof of (c), and about 80 % on the wording and placement of -9 and -10.

## What to do

Read the text as the merge will print it. Build it with `sh $S/merge/run_trial16.sh $S/fullread/R-W-RW49M2/base`
(it copies chapters/ to that directory and applies every confirmed patch list, then the pending repairs, ending with
W-RW49M2's patches; it writes nothing else). Then, independently and before relying on the writers' scripts:

(a) RW49-m2: is the gap real? Check the counterexample's logic, not only its arithmetic.
(b) F2: is it real? Is route 1 really unable to keep thm:loc-t5's statement, or is there a proof of (c) whose
    constants depend on 𝒦_A′ alone (for instance by fixing the second solution's phase on a set chosen from 𝒦_A′)?
    If you find one, give it; the author would prefer the statement unchanged. If not, confirm route 2.
(c) Check route 2 step by step: the new hypothesis, ℓ_A and the δ_𝒦/2 margin, the jets proof, the proof of (c),
    and prop:loc-t5-cut (one δ_𝒦 for every cut-off χ_c). Check F3 and its fix, and the ∪ → ∩ patch.
(d) Check every use of thm:loc-t5, lem:loc-t5-jets, lem:loc-t5-constraints, ℓ_A, β_A, 𝒦_A^♯ and δ_𝒦 across all
    chapters, including the two mentions in 81-class-system (about lines 1121 and 2536). Check that the summaries in
    03-theorems (about lines 380–390) and 90-scope (about lines 212–230) stay accurate with the new hypothesis; if
    one needs a word, write the patch.
(e) Confirm R-W-RR49's changes as printed: W-RR49-2 with RW49-n1, and RW49-m1 (r_A's condition on supp ξ_A with
    u ≤ 0, justified by (F-a) for 𝒦_A^♯ — check that this still holds with F3's larger 𝒦_A^♯).
(f) Grade anything you find M / m / n ("REPAIR NEEDED" if it needs a new argument of more than a few sentences).

## What to deliver

- $S/fullread/R-W-RW49M2/REVIEW.md: verdicts on (a)–(e) with reasons, every use with a verdict, grades, confidence.
- $S/fullread/R-W-RW49M2/patches.final.json only if you change W-RW49M2's set or add to it: then the whole set, in
  its format ({"id","file","old","new"}), each "old" occurring exactly once at its turn in the merge order of
  run_trial16.sh; it will replace W-RW49M2/patches.json. If you change R-W-RR49's set, write
  $S/fullread/R-W-RW49M2/rw49.final.json as the whole replacement for R-W-RR49/patches.final.json. Write no patch
  file for a set you leave unchanged.
- $S/fullread/R-W-RW49M2/checks/: exact checks with negative controls where a check can fail, and a script that
  applies your final sets in the merge order and runs `sh $S/merge/check.sh <dir>` (both must report 0). check.sh
  rebuilds the shared directory $S/merge/tree; another reader may use it at the same time, so copy the result you
  need out of it at once, or run assemble.py and lint.py in a tree of your own.

## House rules for chapter text

- New lines at most 120 characters. No wrapped line may begin with "|", "=", "-", "+", "*", ">" or "N." (a number
  and a full stop).
- No file names, program names or code in chapter text.
- Keep labels and the paper's notation; do not renumber.
- Do not read or cite method/, drive/, extracted/ or recovered/.

Hand back with the files' md5s and a short report: verdicts, any changes, checks run, confidence.
