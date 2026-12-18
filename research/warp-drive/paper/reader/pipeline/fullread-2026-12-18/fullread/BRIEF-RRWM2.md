# Brief R-RWM2: read route 1′, the repair of thm:loc-t5 that keeps its statement (Chapter 53)

You are an independent reader in the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency
Limits of Vacuum Spacetimes". The paper is at /home/user/Claude-Method-Works/research/warp-drive/paper/reader/
(chapters in chapters/; 83-localised-data.md is printed Chapter 53). Scratch root:
S=/tmp/claude-0/s/973586964190/scratchpad. Your directory: $S/fullread/R-RWM2/. Write nothing in the repository.

## Why you are reading

In sec:loc-t5, an earlier patch (RR49-r2-2: the extended supports of lem:loc-t5-jets (a) lie in the interior of
𝒦_A′) makes the constants of thm:loc-t5 depend on how deep 𝒦_A lies in 𝒦_A′, while the theorem lets them depend
only on 𝒦_A′ (finding RW49-m2). Two repairs exist:

- **Route 2** (writer W-RW49M2, $S/fullread/W-RW49M2/REPAIR.md and patches.json; confirmed by a second reader):
  adds a hypothesis to thm:loc-t5 (a margin δ_𝒦) and widens its dependence clause. Correct, but the statement changes.
- **Route 1′** (reader R-W-RW49M2, $S/fullread/R-W-RW49M2/REVIEW.md md5 0bc1ce33, section "(b) F2, and route 1′";
  patches.final.json md5 e46f3445, 10 patches): keeps thm:loc-t5's statement. The writer had argued that the proof of
  part (c), uniqueness, needs the depth (finding F2); route 1′ moves that requirement inside lem:loc-t5-uniqueness:
  the lemma assumes only that U_2's density vanishes on the past faces off a compact 𝒦_A^0 inside 𝒦_A″, with U_2's
  phase defined near its support; in its continuity argument the backward curve of P_2^A from a point of 𝒦_(s_*)
  stays in 𝒦_(s_*) (τ^N a time function there, g_2 = g_1), reaches 𝒦_A^0, and agrees with the P_1^A curve because
  P_2^A = P_1^A on supp κ_A ∩ 𝒦_(s_*); the lemma gains the conclusion that U_2's density vanishes on R′ ∖ 𝒯_A; in
  (c), η and a cap width δ_3 may depend on the depth but enter only the lemma, which assumes no smallness, while the
  smallness of ε and ε_2 depends only on 𝒦_A′, through η_2; in existence ℓ_A := min(δ_1, η_2/2). Consequences are
  patched in lem:loc-t5-constraints (𝒦_A″ built from 𝒦_A′ ∪ 𝒦_A) and in the proof of (a) (q_A = 0 off 𝒯_A^g). It
  also carries W-RW49M2's F3 fix (𝒦_A^♯ enlarged) and the ∪ → ∩ correction verbatim.
  Route 1′ is a new argument of about eight sentences that has had one reading. Its author put it at about 80 % and
  named the points to read hardest: the claim in the bootstrap that the backward curve "stays in 𝒦_(s_*)"; the
  closedness and openness of the neighbourhood of 𝒯_A^0 used in the continuity argument; and (c)'s list of what ε and
  ε_2 must be small against.

Your reading decides which route the merge takes: route 1′ if you confirm it (with any changes you make), route 2
if you find a gap in route 1′ that a few sentences cannot close.

## What to do

Build the text as the merge will print it under route 1′: `sh $S/merge/run_trial20.sh $S/fullread/R-RWM2/base`
(it copies chapters/ there and applies every confirmed and pending list, ending with route 1′'s set; it writes
nothing else). The route-2 text is $S/fullread/R-W-RW49M2/base/83-localised-data.md for comparison.

1. Read lem:loc-t5-uniqueness as patched, its statement and whole proof, independently, before reading the
   reviewer's reasoning. Check the three hard points above, and that every application of the lemma (in (c), in (d)
   with 𝒦_A″ = ∅, and anywhere else) meets its new hypothesis.
2. Read the existence part with ℓ_A := min(δ_1, η_2/2), lem:loc-t5-jets, lem:loc-t5-constraints (𝒦_A″ from
   𝒦_A′ ∪ 𝒦_A) and the proof of (a) (q_A = 0 off 𝒯_A^g because u_in and u_out do not decrease along P_A).
3. Check that thm:loc-t5's constants really depend only on k, u_1, v_1, δ_1, the background, the ů_A and the 𝒦_A′:
   list every constant the proofs of (a)–(d) choose, with what it depends on.
4. Check every use of the changed labels in all chapters, and prop:loc-t5-cut.
5. Grade anything you find M / m / n ("REPAIR NEEDED" if it needs a new argument of more than a few sentences).

## What to deliver

- $S/fullread/R-RWM2/REVIEW.md: your verdict on route 1′ (CONFIRMED, CONFIRMED WITH CHANGES or NOT CONFIRMED), the
  three hard points one by one, the constants table, every use with a verdict, grades and confidence. If NOT
  CONFIRMED, say plainly that the merge should take route 2.
- $S/fullread/R-RWM2/patches.final.json only if you change route 1′'s set: the whole set, in its format, each "old"
  occurring exactly once at its turn in the order of run_trial20.sh; it will replace R-W-RW49M2's set.
- $S/fullread/R-RWM2/checks/: any checks, and, if you change the set, a script applying it in merge order and running
  assemble.py --check and lint.py --chapters in a tree under $S/fullread/R-RWM2/ (copy assemble.py, lint.py, STYLE.md
  and OUTLINE.md from the paper's directory beside a chapters/ directory); both must report 0. Do not use
  $S/merge/check.sh: it rewrites a shared directory another agent may be using.

## House rules for chapter text

- New lines at most 120 characters. No wrapped line may begin with "|", "=", "-", "+", "*", ">" or "N." (a number
  and a full stop).
- No file names, program names or code in chapter text.
- Keep labels and the paper's notation; do not renumber.
- Do not read or cite method/, drive/, extracted/ or recovered/.

Hand back with the files' md5s and a short report.
