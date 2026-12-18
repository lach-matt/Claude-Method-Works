# Author's decisions (coordinator's record; not part of the paper)

## 2026-11-20: printing the certified approximant

The certified approximant of the continuation theorem (chapter 87) is printed in the paper in full, so that a reader
without any other material can check it. Placement, as the scoping report notes/reports/S-APP.md recommends (§0, item 4),
chosen by the author:

- a new Appendix C after Appendix B, about 10-15 pages: the definition of the printed approximant (element map,
  partition of unity, seed form), the format and its checks, the certification procedure as mathematics, and the
  certified outcomes;
- the coefficient tables in a separate final part after the references ("Tables of the approximant"), paginated on,
  which can be bound as a second volume.

Order, from the same recommendation: D_A first (one seed, about 400-450 pages, double-double); then D* at seed 2
(about 1,160 pages), whose table supersedes seed 2's D_A table (if seed 2's D* closing is firm before printing starts,
only the D* table is printed); seed 1's D* is not printed until its closing is GO. Every page figure is extrapolated
from measured decay rates and could be about 3.3x larger if the decay is 30 % slower.

Update the same day, by the author: print both seeds. Each seed is printed on the largest domain its closing certifies:
seed 1 on D_A (GO) and on D* once its closing is shown GO (then its D* table replaces its D_A table); seed 2 on D*
(GO; its table covers D_A). Estimated totals: about 1,600 pages (seed 1 D_A plus seed 2 D*), about 2,900 if seed 1's
D* is printed, each up to about 3.3x larger if the decay is 30 % slower than measured.

## 2026-11-20: improving the upper bound on d

The author asked for both improvements to be pursued, beside the proved bound (which does not wait for them):
- whether the offset d0 can be dropped from the index set (it would bring d_NM from about 10^56 to about 10^38 if a
  coefficient c_b vanishes at rotating b, or can be made to vanish by a free choice of the paper);
- moving the computational point h from 10^-6 to a better point (about 84x smaller at h = 9.6e-7, numerically), scoped
  first for cost and robustness.

## 2026-11-27: the level of the a priori estimate

The author: "We should also start level 4, if we haven't already. We need to keep level 6, but including the level 4
version expands on completeness of the paper." So the level-6 estimate (sec:tl5-hf, merged) stays as it is, and a
level-4 version is added beside it, not in its place, citing the level-independent results of sec:tl5-hf by label.
Level 3 is not possible for the double-null step (the C^2 distance needs |D^2 h| pointwise; level-3 face energies do
not give it), as rem:tl5-hf-level records.

## 2026-11-27: the offset d0 and the computational point

P-D0 dropped d0 in full by another route (recording relative to order 1), so h stays at 10^-6; the move to
gamma_C = 1,007,860 that S-HPT scoped is not needed. Merged with the chain re-evaluation (P-UB3: the chain's
inequality removed and its cap relaxed to eps_K < 0.998 eps_Upsilon, both by proof): d_NM < 1.42556e38,
K < 3.13622e39 at h = 10^-6 (merge a6a0974f).

## 2026-11-27: sharpen the continuation constants

The author: "yes, sharpen the constants". G0c showed that with the constants as written the closing condition of the
continuation theorem needs a residual near 10^-133 (level 6) or 10^-78 (level 4), which no printable approximant meets.
P-GRD carries the three restatements (order-graded background bounds, level-matched powers of mu, the sharper chain of
constants) at both levels, keeping the present closing conditions valid beside the sharper ones; with all three, level 4
needs about 10^-21 to 10^-29 (quad-double).

## 2026-11-27: after G0d, keep tightening by hand

G0d evaluated P-GRD's proved constants: level 4 needs a residual of about 10^-66 to 10^-84, level 6 about 10^-98 to
10^-114, still beyond any printable approximant (46-57 decades short at level 4). Asked whether to scope a
computer-assisted route, keep tightening by hand, or stop and state it, the author chose: keep tightening by hand.

## 2026-11-27: no printed tables; the approximant is defined by a rule

At the level-4 targets of G0f the certified tables would run to many thousands of pages (S-APP's model about 5,100 for
seed 1 on D_A and 13,700 for seed 2 on D* with the second residual certified; the solver's pilot measured about 2.5 times
that model). Asked whether the page count could be reduced, the coordinator answered that no closed form of the
correction is known, but that the certificate bounds the residual of whatever function the paper defines, so each seed's
approximant can be defined by a short, exactly specified, deterministic procedure whose output is the coefficient set,
the paper printing the procedure, a digest of its output and spot values instead of the tables, at the cost of the
reader's recomputing time. The author: "Yes, that is excellent. Let's eliminate the printed tables and move forward with
this route please, overruling the decision on novemder 20."

So the decision of 2026-11-20 is overruled in its printing part: there is no final part "Tables of the approximant",
and Appendix C defines the approximant of each seed by its rule, gives the digest and spot values, and keeps the
certification procedure. The two seeds, the regions on which each is certified and the order of work stand. The paper
remains self-contained: it contains the complete definition of the approximant, though not its coefficients. The form
of the rule is scoped first (S-RULE).

## 2026-11-27: after G0g, keep tightening

After the fourth sharpening (G0g) level 4 needs f of about 10^-30.2, 10^-28.5, 10^-36.9 and 10^-33.4 (seed 1 D_A, seed 2
D_A, seed 1 D*, seed 2 D*), reachable in all four cases now that the approximant is defined by a rule. Asked whether to
stop, do one more round, or keep tightening (which now only shortens the solver's and the reader's computing time), the
author chose: keep tightening, round after round toward the floor, alongside the rest of the work.

## 2026-11-27: where the rule is run, and seed 1 on D*

S-RULE (notes/reports/S-RULE.md) costed the rule at about 500-900 core-hours per D_A case, 1,700-2,500 for seed 2's D*
and 2,300-7,000 for seed 1's D*, and recommended a 32-64-core machine. Asked where the production runs should happen,
the author chose this machine: "3, but use the Zeno segmentation protocols from the repo corpus to structure the work to
minimize the risk of container reclamation". The protocol is M-ZENO-SEGMENTATION of the warp tree's record
(research/warp-drive/docket68/M-RULINGS-2026-10-03.md, item 392, applied in items 393-397 and lemmas/INTERIOR-REQUIRED.md):
the range cut in halves, each remainder halved again, each segment worked on its own scale with the same fixed effort,
its end state handed to the next; the method checked first where the answer is known; each run segment with its
question, criterion and stop, its result deciding whether the next one runs.

Asked whether seed 1 on D* should be computed and certified too (under the rule it is a question of cost, not of reach),
the author: "Yes, include it". So all three cases are certified: seed 1 on D_A and on D*, seed 2 on D*.

## 2026-12-18: the title is the author's, kept as published

The commission leaves titles to the author (../INSTRUCTIONS-N1STAR-AND-HL-RESPONSE.md §9: "titles are the author's"),
and on 2026-10-24 the title was left to be reconsidered when the work was finished (docket68/n1star/N1STAR-LOG.md,
D111). Told on 2026-12-18 that no entry recorded it as confirmed, the author wrote, at about 15:50 UTC (verbatim):

> "Keep the title as it is and record it"

The title is therefore the author's decision, as the edition is published:
- title: "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes";
- subtitle: "Large data, T² symmetry, and settling to Schwarzschild–Tangherlini";
- byline: Matthew Lach, Independent Researcher, December 2026.

It stands so in STYLE.md, in PAPER.md's title block (md5 96a1e9c6), in the PDF and on the site. No text changes, so
nothing is rebuilt.

## 2026-12-13: published on the author's site after a full audit; the three runs stopped

The author wrote, on 2026-12-13 at about 07:52 UTC (verbatim):

> "And when the paper finishes and audits are complete and repairs are made, it will need to be placed on my website
> amongst the rest of the papers with any subsequent updates that including sitemap that may need to be submitted"

Asked four questions at about 07:57 UTC, the author chose:

- **Audit depth: "Add a full re-read".** Besides the targeted audits already started (the references, PUB-REF; the
  abstract, introduction, theorem chapter and scope against the merged text, PUB-FRONT; the site's own guard, measured
  clean), every chapter is read again, referee-style, by new independent readers, and every finding is triaged and
  repaired through the writer and reader steps before the paper is rebuilt and published.
- **Sitemap: "Paper pages + sitemap".** Every paper on the site, all sixteen, gets a static page of its own (title,
  abstract, PDF, a link into the interactive reading, the citation tags scholarly indexes read), and a sitemap lists
  those pages, the home page and the PDFs. The site's in-page addresses are not indexed by search engines, so without
  the pages a sitemap could list only the home page and the PDFs. Submitting the sitemap (Search Console and the like)
  is done by the author from their own accounts.
- **Release: "From the repository".** The site reads the paper and its PDF from the repository, recording their md5
  and last commit, as for the hierarchy-law paper; no copy is released to the Drive folder first.
- **The three runs: "Stop and preserve".** The vertex-bound agent WP-E2, the jets pass p1A and the reference rerun s1C_r
  stop at their checkpoints, and their directories and run states move into the repository (large files to the
  checkpoint branch in parts, as on 2026-12-11), indexed in OPEN-WORK.md. This answers the confirmation the entry
  below waited for.

## 2026-12-13: the edition concludes at its merged text; the open work is indexed

The author wrote, on 2026-12-13 before 07:30 UTC, after the warp session's answer (notes/reports/WARP-553.md) and a
question on what the timeline assumed (verbatim, its spelling kept):

> "I'm not concerned the work needs to be done. I am though considering what is left to actually do for the warp work.
> It would seem nothing. So, if we have completed product/paper that meets the commission set forth byvthe warp
> project, and the commissioned paper is proved, then I think we can determine a coherent and logical place to
> conclude the paper, redefine the scope if necessary, and then formalize it. And all work including unfinished and
> other proposed tasks gets indexe and placed in the repo incase we need to revisit or expand on it in an way."

Determined by the coordinator on that instruction (the author may overrule it):

- The commission (../INSTRUCTIONS-N1STAR-AND-HL-RESPONSE.md, item 522) is the counterpart theorem on D_T with N1*. The
  merged edition proves it (thm:main, Chapter 3) and more. Every chapter is confirmed, no chapter carries a pending
  marker, and on 2026-12-13 at 07:33 UTC assemble.py --check found 0 problems among 5,511 labels and lint.py --chapters
  0 hits. The warp work depends on no variant of the beyond-the-seed theorem (WARP-553). So the condition the author set
  holds.
- The conclusion point is the merged text. Chapter 57 (chapters/87-ten-l5.md) ends with existence on the seed and a
  strip, the continuation lemma, the a priori estimates with explicit constants and rem:tl5-beyond, which says why no
  existence is claimed beyond the strip; the abstract, the introduction and the scope chapter already say exactly this.
  No change of scope is needed in the mathematics.
- Appendix C (proofs/P-APPC2.md), the beyond-the-seed theorem (proofs/P-CONT.md), both confirmed and unmerged, and the
  proved evaluation at (1, D_A) behind them leave the edition and become open work, indexed with how to resume it in
  OPEN-WORK.md. The decisions of 2026-12-13 below, and those they rest on, are suspended with that work, not withdrawn.
- At 07:34 UTC six of the seven running agents were asked to stop and hand back their state with notes for resuming; the
  message to the seventh, WP-E2 (E's enclosures, which the author approved earlier on 2026-12-13), was refused by the
  session's permission check, and stopping it and the two runs (the jets pass p1A and the reference rerun s1C_r) waits
  for the author's confirmation.

## 2026-12-13: the beyond-the-seed theorem at (1, D_A) alone; D* stopped; the second point chosen later

The warp session answered the scope question put to it the same day (its item 553, pushed there in b3e51fea; kept
verbatim in notes/reports/WARP-553.md). The warp work depends on no variant of thm:tl5-beyond. Its one open step at the
physical wavelength is the passage through the seed's interior, inside the horizon at u = −1, which neither region
reaches. The region −10 ≤ u ≤ −2 at the first seed is enough for it, it could use at most part (a) and nothing rests on
that, the double-null form is not needed, and it sets no date.

The author then asked what a second seed adds, whether a heavier seed nearer the high-frequency limit would show the
range and the bound of the limit, and why the threshold λ0 of thm:main is not computed. The answers given: a further
point shows range only, on the region of the theorem. The bound cannot be shown, because λ0 is not evaluated:
prop:lambda0 bounds it above by 0.0024433 at the numerical point, rem:layer-threshold-size bounds λ_L below 2.71·10⁻¹²,
and the seeds keep λ = 10 l5 while thm:main fixes l5. Evaluating λ0 would not shorten the certification at the physical
wavelength, where the waves are not high-frequency on the domain (λ > l5/10).

The author chose:

- **thm:tl5-beyond is certified for (1, D_A) alone now**, in P-CONT's variant A (parts (a) and (b)), and every agent and
  core goes to (1, D_A);
- **the D* preparation stops**;
- **a second point is chosen after (1, D_A) is certified**, from (2, D_A) (the existing second seed on the region D_A)
  or a heavier third seed on D_A once a float pilot has measured its cost.

Chapter 57's two seeds and everything proved at them are unchanged. Until the second point is chosen this supersedes the
three cases of 2026-11-27 and the D* clauses of the entries of 2026-11-20 and of the first 2026-12-13 entry below (C7, p
chosen after each D* production). Evaluating λ0 is a possible later strengthening of thm:main, not part of this work.

## 2026-12-13: E's enclosures here, no D* references or pilots, the statement on the background, double-null parked

Asked for the decisions the outstanding work needs (SCOPE-W's C7 and C10, notes/reports/SCOPE-W.md; SCOPE-P's budget,
notes/reports/SCOPE-P.md, both the readers' fixed copies), the author chose the coordinator's recommendation on each:

- **E's enclosures run on this machine.** The rate test's inputs for (1, D_A) are proved by enclosures on the rate
  test's own cells (SCOPE-P's route (b)), about 1,100 to 1,400 CPU-hours at the central estimate (390 to 4,100 in
  all), starting once their driver (WP-E2) has been read and the reference rerun frees its cores, about 17 December;
  E, F and G together finish about 1 to 5 January at the central figure (estimated).
- **The D* reference reruns and the D* pilots are not run** (C7). Each D* production chooses p from its own
  certificates afterwards, at one further S5 run per candidate p. This saves about 150 to 180 core-hours and gives up
  an early warning near u = −10 and a cross-check against the quad-double reference that no proof uses.
- **The continuation statement concludes about the background and the vacuum family** (C10 (b)), with the
  approximant ĝ an instrument of the proof, not the subject of the conclusion. A result on D* then restricts to D_A
  (D^κ(D_A) ⊂ D^κ(D*)). The statement is written as a new theorem or corollary in sec:tl5-beyond, with the remarks
  that now say no existence is claimed beyond the strip, and chapter 01's sentence, brought into line; it is merged only
  when the certificates it rests on are complete.
- **The double-null form is not claimed now** (C10 (c)), so thm:tl5-dn's hypotheses for each ĝ are not an obligation
  of this paper. The author is not sure whether the warp work will need it, so the work is parked, not dropped: it is
  to be made identifiable and resumable from the repository, by the warp session or by this one, with everything a
  fresh instance needs to take it up (notes/parked/DOUBLE-NULL.md).

## 2026-12-12: the weights of the energy identity are functions of (u, v)

The text takes the weights z and z̲ of the energy identity to be functions of (u, v) (def:tl5-hf-current), and the
remark's formula for div 𝒵 is exact for those. The evaluation's weights were built from the approximant's R, which
depends on x (R-WP-CPL, M4). Asked whether to keep the text and make the weights functions of (u, v), or to widen the
definition, the author chose to **keep the text: the weights are functions of (u, v)**. The text is unchanged; the
evaluation's weights, the bulk matrix 𝔅 and the rates are rebuilt to match (WP-Z).

## 2026-12-11: element files are moved to the checkpoint branch, not deleted

Free disk had fallen to 3.6 GB, and each later production segment needs about 1.6 GB at its end beside the reference
rerun's 2 GB checkpoint. Asked whether the local copies of the element files of segments 0 and 1 (1.64 GB, both on the
checkpoint branch) could be deleted, the author answered: **instead of deleting files, move them from the local disk into
the repository**, so that they can be used for verification if need be. Each element file is already pushed to the
never-merged checkpoint branch in 95 MB parts with their checksums, so a move is: check that the branch on GitHub holds
the file (its head is the pushing clone's, the parts check against their checksums, and the concatenated parts give the
file's recorded checksum), then remove the local copies (the file itself, and the clone's working copy of the parts,
which later commits keep in the branch). Segments 0 and 1 were moved so on 2026-12-11, and the production's finishing
step now moves each later segment's element file the same way, never removing anything unless every check passes. The
final assembly reads the element files, so they are restored from the branch before it runs.

## 2026-12-04: the reference rerun and the production share the cores; element files pushed

Asked, after PROD-PREP costed the production of (1, D_A) at about 31 hours on four cores (the same as the reference
rerun s1C_r), whether production, the reference, or both should have the cores, the author chose **both, sharing the
cores** (two threads each, equal priority). Asked whether the production's element files (1.14 GB for segment 0, 2.16 GB
for the case) should be pushed to the never-merged checkpoint branch beside the hand-offs, the author chose **push them**
(in 95 MB parts).

## 2026-12-04: the certificate targets are to be proved, not sampled

Appendix C's targets come from the continuation theorem's constants, which the evaluations (G0…) compute as suprema
over grids of sample points. Asked how the targets should be established (proved rigorously by interval evaluation of
the constants over the whole domain, grid values with a stated margin, or later), the author chose: **prove them
rigorously.** The targets marker of Appendix C ([[pending:computational-appc-targets]]) stays open until a rigorous
evaluation bounds every constant the targets use.

## 2026-12-05: the cores after production segment 0: production, then the K₃ cover

RIG-LIE2 (notes/reports/RIG-LIE2.md) costed the cover that proves K₃ below its threshold in every case at 26-130
core-hours per seed: 25-55 hours for both seeds on four free cores, but hundreds of hours at the share a nice-19 job
gets beside the two long runs. Asked how the four cores should be shared once production segment 0 ends, the author
chose **production, then the cover**: the reference rerun s1C_r keeps its share; on the other cores production
segments 1-5 run after segment 0, and then the cover. The alternatives offered were the cover first on all four cores
(s1C_r frozen and production held) and the cover before production beside s1C_r.

## 2026-11-28: where the runs' hand-off files are kept

Each Zeno segment of the production runs ends with a hand-off file (the exact solution on its last line, from which
the run restarts): 32-65 MB each, about 750 MB over the three cases (I-RULE). Asked where they should be kept (a separate
checkpoint branch never merged, this branch, or local disk only), the author chose a separate branch: the hand-offs are
pushed to a dedicated checkpoint branch that is never merged, so main and the paper's PR stay small, and which can be
deleted once the runs are certified. The author's choice of that option is the permission to push to that branch.

## Earlier decisions in this segment

- Admissible points (P-ADM): the cap h <= 10^-6 is removed from the definition; the lower bounds on d state it as an
  added hypothesis (the minimal form).
- The data supplement is replaced by printing everything in the paper (the paper must stand alone).
