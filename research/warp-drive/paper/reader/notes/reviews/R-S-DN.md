# R-S-DN: review of S-DN's parking document for the double-null form

Reader: R-S-DN, independent of S-DN. Written 2026-12-13, finished at 05:15 UTC (`date -u`). S is the session's
scratchpad, R is `research/warp-drive/paper/reader`. No repository file was edited and nothing was committed. Nothing was
run against `S/wpdp/runs/p1A`, and nothing was written under `S/wpdp/`, `S/bsolv/` or `S/sdn/`. My working files are in
`S/rsdn/` (notes in `S/rsdn/NOTES.md`, copies of S-DN's code and data and my rerun in `S/rsdn/work/`).

**Read at.** The document `R/notes/reports/S-DN-DOUBLE-NULL.md`, md5 49d366f9 (byte-identical to `S/sdn/DOUBLE-NULL.md`,
436 lines), and the short report `R/notes/reports/S-DN.md`, md5 b4d9085a. Chapter `chapters/87-ten-l5.md` md5 102eaeba,
`proofs/P-APPC2.md` a0e95774, `proofs/P-CONT.md` 606cabd5 (the draft S-DN read) and, at the coordinator's request, its
reader's fixed copy c59b09d2 (commit 4685ca64, which replaced it during this review), `notes/DECISIONS.md` 0a9eb373,
`notes/reports/SCOPE-W.md` e9aa2a37, `notes/reviews/R-SCOPE-W.md` 547fcd4c, chapters 00, 01, 03 and 90 at the md5s
P-CONT lists (all unchanged). `R/notes/parked/dn/` as committed at 2268b2ab: `md5sum -c MD5SUMS` passes, npz 078cdcab
(seed 1) and 793bdecf (seed 2). Branch ccr-af9edcf6-9a60sz, HEAD 2268b2ab when I began and **4685ca64 when I finished**.
Two commits came in between. 6eaba9e9 (05:02 UTC) moved the pipeline's code into `R/pipeline/`, which changes §4 of the
document (finding m6). 4685ca64 adopted R-P-CONT's fixed copy as `proofs/P-CONT.md`, which changes the document's
citations of it (finding m9). Checkpoint branch head cbc0bcb6b148f33be0ba7c3e27b1210612e2aa73 by `git ls-remote` only,
as the document says.

Fixed copy: `S/rsdn/DOUBLE-NULL.fixed.md`, written to stand at `R/notes/parked/DOUBLE-NULL.md`, with every finding below
applied and A3 and A4 at `notes/parked/dn/`.

## Verdict

**CONFIRMED WITH THE FIXED COPY.** 0 M, 9 m, 13 n.

The document's claims hold. The corollary is true under its hypothesis. The measurement reproduces byte for byte. The
main finding stands with a wide margin: as `thm:tl5-dn` and `lem:tl5-hf-conversions` (b) stand, the double-null
hypotheses need 𝔰_*^ℵ of about 10⁻¹⁷ for (1, D_A) and below 10⁻¹⁰⁰ for D*, against a budget near 10⁻⁴. Two things in the
document, as committed, would mislead a fresh instance:

- its storage table, which names the pre-fix `wpd.py` and is out of date since 6eaba9e9;
- its plan to run the double-null module with `addq` on the main line's store, which would move the digest that H's
  output is bound to.

Both are fixed in the copy.

## Findings

### M

None.

### m

**m1. §2.4, line 222–226: "the true requirement can only be stricter" is not true of three constants.**
- *What is wrong.* `dnconst.py` evaluates L₂ (line 311), Λ₀′ (line 313) and Λ₂ (line 315) as sums of absolute entries
  of bilinear maps. Each sum is an upper bound of the map's norm at the point, not a value of it. With the maximum
  norm, ‖B‖ is at least the largest column sum, so the sum overstates ‖B‖ by at most a factor of 4 for L₂ (4 × 4) and 6
  for Λ₀′.
- *Effect.* Only L₂ matters: η₁ is linear in it, and the Λ₀′ and Λ₂ terms carry ε without the factor e^(LT). So the
  bias is at most about 0.6 decade, in the favourable direction. It does not change any conclusion (12.7 decades
  short, against at most 0.6).
- *Fix.* Say that L, Λ₀, Λ₁, Ĵ, Ĵ⁻, b_min and M₁ are values inside the sets, and that L₂, Λ₀′ and Λ₂ are upper bounds
  at each point, by at most a factor of 4 (L₂) or 6 (Λ₀′). The requirement is then stricter than stated, up to about
  0.6 decade.

**m2. D6 (line 178), §2.3 (line 204), Risks (line 432), S-DN.md "Left open": the collar question is settled, and
existence is proved.**
- *Whether χ_i ψ_j are defined below v = 1/2 is answered by Appendix C.*
  - Φ is defined on all of ℝ (`def:appc-pou`, C:71–79), so every χ_i and ψ_j is defined and smooth everywhere.
  - By the formulas there, with c′₁ = 2 and d′ = 3/80 (C:47), ψ₁ = 1 and ψ₂ = 0 for v < 2 − 3/80. Likewise χ₁ = 1
    for ξ < c₁ − d.
  - So in the corner below v = 1/2 and left of u = −10, R = R_s + (v − 1/2)⁴ G^R_11. The fields are defined there
    (C:117–120).
- *Existence of ρ is proved.* P-CONT's Step 1 (`proofs/P-CONT.md` lines 106–125 at 606cabd5, 115–135 at c59b09d2) shows
  that 𝒪 = {u < −1 : R > 0 for every x} is open and contains D̄ ∪ N⁺. [−10, u_m] × [1/2, v_m] is a compact subset of it,
  so a ρ ∈ (0, 1] with the collar inside 𝒪 exists.
- *What is new.* Only a value of ρ, which must exceed η₀ and fixes the tube of `def:tl5-dn-constants`. The text's
  silence on the collar (§2.3) is a silence on its value.
- *Fix.* Mark D6 "existence met (compactness, from P-CONT's Step 1); a value new". Replace the open question with the
  answer, in D6, in §2.3 and in the Risks. E1 then needs only a bound of G^R_11 a distance ρ outside its box, with
  weight ρ⁴ below v = 1/2. Where the first ξ-box extends 2 × 10⁻⁴ beyond u = −10 (C:67), the u-collar may already lie
  in certified boxes, which E1 should check.

**m3. §1.2, lines 89–92: the corollary does not state two hypotheses of `thm:tl5-dn`.**
- *What is wrong.* "For the ρ and ε_* of the case" leaves two properties implicit:
  - that ρ ∈ (0, 1] is a ρ for which 𝒪̂ contains [−10 − ρ, u_m + ρ] × [1/2 − ρ, v_m + ρ] × S³ (87:3433–3434);
  - that ε_* has the property of `def:tl5-dn-constants` (87:3322–3325).

  Both are hypotheses of the theorem, D6 and D8 in the document's own table, and both carry markers in the plan
  (E1, E2). The statement should name them, so that every hypothesis is matched to an obligation in the text itself.
- *Fix.* State in the corollary: "for a ρ ∈ (0, 1] such that 𝒪̂ ⊃ [−10 − ρ, u_m + ρ] × [1/2 − ρ, v_m + ρ] × S³ and an
  ε_* as in `def:tl5-dn-constants`, both given for the case in Appendix C". Applied in the fixed copy.

**m4. §4 A3 and A4, lines 369–370: the location is wrong now, and the rerun command does not run from the repository.**
- *Location.* A3 and A4 are tracked at `notes/parked/dn/` since 2268b2ab, not "scratch only".
- *The command.* The committed `dnconst.py` hard-codes this session's scratchpad: line 12 sets `HERE`, line 13 sets the
  library path `HERE/sdn/lib`, and line 57 reads the tables from `HERE/g0/`. `sprof.py` does the same (lines 4 and 7).
  So `python3 -I dnconst.py ...` fails from `notes/parked/dn/` or from a fresh clone.
- *Fix.* Give the recipe I used, which reproduces `r_1A_g0.json` byte for byte:
  1. Copy `notes/parked/dn/` to a work directory W outside the repository, and put the two npz in W/g0/.
  2. Set line 12 to `HERE = 'W'` and line 13 to `sys.path.insert(0, HERE + '/lib')`. Make the same `HERE` change in
     `sprof.py`.
  3. Run `python3 -I -B dnconst.py CASE SOURCE 24 17 13` from W. `-B` is needed because `-I` ignores
     PYTHONDONTWRITEBYTECODE.

**m5. §4 A8, line 375: the jets-pass code it names is not the code the pass runs.**
- *What is wrong.* A8 names `S/rwpd/code_fix/wpd.py` (1477e3e6). That is R-WP-D's v1, from before WP-GF's fix. The pass
  on p1A has run `S/wpdp/wpd.py` (15288c29) since 2026-12-12 18:28 UTC. This is WP-GF's patch: it loads `gf/gffix.py`
  (1e5294a6) and `gf/gphi_gf.py` (f8d9d1b1) beside itself and refuses any other md5 (`notes/reports/WP-GF.md`;
  `R/pipeline/README.md`). After DONE.json, 042da6c7 is installed (WP-GF §7 step 4).
- *Why it matters.* An `addq` module for E3–E5 must be written against the version that will be in force. The
  production ĝ for E1 and E3 is `prodbg.py` with the GF fix, since without it the χψ blend inflates radii (WP-GF §0).
- *Fix.* Name 15288c29 with `gf/`, and 042da6c7 after DONE.json; keep 1477e3e6 only as the rollback; add the GF fix to
  A7. The run scripts the document names (5ddaf2fa, dfb8bd63) are the ones in force, and the engine md5s agree with
  WP-D §9.

**m6. §4, lines 361–383, and §5's last decision: the storage table is out of date since 6eaba9e9.**
This is not S-DN's error. The commit came 23 minutes after the document was finished. But a fresh instance would be
misled.
- *Now in `R/pipeline/`.* PRESERVE's commit 6eaba9e9 holds 1,727 files, and `md5sum -c MD5SUMS` passes. Among them:
  - A6: `prod-cfg/cfg/s1A.cfg` 19fcb095, digest e725aa99…;
  - A7: `wpd/code/prodbg.py` 0cb8e30e with `phic.py`, `elements.py`, `elemfile.py`, and `prodbg/rphig_code_fix/`;
  - A8: `wpd/wpd.py` 15288c29, `wpd/wpd.py.v1` 1477e3e6, `wpd/gf/`, `wpd/run/`, `wpd/code/eng/`, and `gf/`;
  - A10's frozen provider and H: `prov/` from `S/prov_p1A`, and `wph/`.
- *Still scratch only.* `S/wpprov2/` (A10) and all of A11 (`S/sdata/`, `S/rsdata/`, `S/wpdn0/`, `S/wpdn1/`). These
  appear in `R/pipeline/README.md`'s "To stage after hand-back".
- *Stale sizes in A11.* `S/wpdn0/` is now 6.8 MB, not 208 KB, and `S/wpdn1/` 53 MB, not 41 MB.
- *Fix.* Rewrite the "where now" column and the "to move" line. Note that T0 on the production ĝ needs `case.txt` from
  the checkpoint branch (cbc0bcb), which pipeline/ leaves out by design.

**m7. §3.2 E3, line 317, and §5 step 5, line 400: running the module with `addq` on the main line's store would move
the digest H is bound to.**
- *What is wrong.* `addq` writes a sidecar per chunk and registers the name in `config.json` (WP-D §3.5).
  `rundigest.py` hashes `config.json` and every sidecar into the store digest (WP-PROV §8.4: "A new chunk, level or
  record changes the digest"). `h_conv.py` refuses a store that moves under it, and `hbind.py` binds H's output to the
  digest.
- *Effect.* Followed literally on p1A, E3 would change the digest that E6 reads 𝔰_*^ℵ against. Done after H's run, it
  would leave H's binding pointing at a store that no longer exists in that state.
- *Fix.* Run the double-null module on a copy of the store: restored from the checkpoint branch after the pass's
  `finish` and `move`, or copied after H's binding is recorded. Read 𝔰_*^ℵ from H's output bound to the main line's
  digest. Applied in E3, E6 and step 5.

**m8. §2.5, lines 276–285: the estimate for the two unmeasured sharpenings is called "an upper bound on the gain", and
it is not one.**
- *First reason.* The frame form's length weights on (z, q) change L as well as Λ₀, Λ₁ and Λ₂. With q̃ = ℓq and
  ℓ = R e^(−(P+Q)), the (q, q) entry gains (ln ℓ)′, so ∂_u ln Ω̂² − 2∂_uR/R becomes about ∂_u ln Ω̂² − ∂_uR/R. That
  gain overlaps with the weight w(t) and is not counted.
- *Second reason.* The "residual of about 0.7" compares G0's measured ∫L^in = 3.27 with the seed's prediction at
  v = v_m (2.61). But ∫L(t) dt takes the maximum over the generators at each t. I computed from the closed form of
  `lem:tl5-seed` (87:515–519) that the seed's ln(Ω̂²/R²) increment along the ingoing generators is largest at
  v = 1/2: 3.11 on D_A, equal to the exact seed's measured 3.1. On D* it is largest at v ≈ 2.03, 4.92 against 5.4
  measured. So the residual on D_A may be near zero.
- *Effect.* The two corrections pull in opposite directions from the ones the text assumes, and the gains are not
  additive.
- *Fix.* Call the figures an estimate, not a bound. Say that T0 must apply the length weights, w(t) and the frame ε
  together, with w per generator. Keep "undecided" as the document has it. Applied in §2.5, in the summary paragraph
  and in §3.1 T0.

**m9. §1.2 (lines 82–84), §1.3 (line 131), §2.2 (line 168), D6 (line 178), §3.3 (lines 331–339), A12 (line 378) and
the Risks (line 430): the citations of `proofs/P-CONT.md` are to a superseded draft.**
This is not an error when written: R-P-CONT's fixed copy (md5 c59b09d2) replaced the draft (606cabd5) at 4685ca64,
during this review. I read the corollary against the fixed copy.
- *What stays.* `thm:tl5-beyond`, (a)–(c), is unchanged word for word (diffed), so the corollary's statement and proof
  stand.
- *Line numbers.* Step 1 is now at lines 115–135 and Step 4 at 168–176. The new `rem:tl5-beyond` text is at lines
  332–366, its double-null sentence at 353–354, the chapter-90 sentence at 510 (§2.12), and §5 item 6 at line 736.
  §2.8 still replaces 87:12092–12093.
- *Merging by case.* The merge condition now asks that every marker close for every case stated, and §6 gives the text
  for merging the cases one at a time. The corollary must then be stated for the merged cases only, each with its own
  marker. Part (c)'s restriction to D_A at seed 2 is a fourth candidate, as the document says.
- *New markers.* The rate markers `computational-appc-rates-1a/-2d/-1d`, and k₃^Ξ and 𝔰_θ^Ξ entered with the targets,
  join what "met by the continuation statement" waits for (P-CONT §4). They are not new obligations of the corollary.
- *87:2010–2013.* P-CONT's new site 2.15 rewrites these lines to say the passage to the double-null gauge holds "under
  explicit conditions on the two metrics". §3.3 lists 87:2010–2011 as a sentence P-CONT leaves alone. The rewrite needs
  no further change for the corollary.
- *The disclaimers.* §5 item 6 still lists the four disclaimers, and adds that each "could be proved by geometric
  uniqueness ... in the wave gauge". On its regions the corollary gives them through the double-null gauge instead.
- *Fix.* Cite c59b09d2 (commit 4685ca64) with the line numbers above. Say that the corollary follows P-CONT's per-case
  merge. Name the rate markers in §2.2's "met". Correct §3.3 on 87:2010–2013. Note in Appendix C's bullet that P-CONT's
  site 2.14 will have changed Appendix C's lines by then. All applied in the fixed copy.

### n

**n1. Line 110 and S-DN.md item 1: "less a further 3η₀^in" is not exact.** The loss is exactly
η = 0.08 + max(3η₀^in, η₀^out − 0.05) for D_A, and 0.089 + max(3η₀^in, η₀^out − 0.059) for D*. "Less 3η₀^in" holds when
η₀^out ≤ 0.05 + 3η₀^in. *Fix:* state the exact form.

**n2. Line 266: with a time-dependent rate the proof is not unchanged.** The statement holds, but the proof of
`lem:tl5-dn-gronwall` (87:3352–3356) changes. It uses ψ := ∫φ and the factor e^(−L(t−a)). With L(t) it needs ψ := ∫Lφ
and e^(−∫L), which is two lines. *Fix:* say "its proof changes in two lines".

**n3. Line 226: the grid check also changes ρ.** The coarse grid ran with ρ = 0.05 and the medium with ρ = 10⁻³. At
λ = 1 their requirements differ by a factor of about 17 (−16.85 against −15.61, through L on the tube). They agree to
1.1 only at the best λ (−11.18 against −11.15), as the text says. *Fix:* say both.

**n4. Line 369 and S-DN.md "What was measured": "about 130 CPU-s each" is wall time.** My rerun of
`dnconst.py 1A g0 24 17 13` took 125 s wall but 13.1 s user and 2.1 s system. `runs.log` records 121–131 s per run.
"About 0.35 CPU-hour in all" is likewise wall time: eight runs are about 0.03 CPU-hour. *Fix:* "about 2 minutes wall,
about 15 CPU-s".

**n5. Lines 34, 271 and 420: the "15 decades" for (1, D*) is measured against a budget the table does not quote.**
The figure uses (2, D*)'s budget (−4.41), while the table marks (1, D*)'s budget "not quoted here". *Fix:* say so.

**n6. Line references.** Each was checked by program against the files at the md5s above. All the others resolve.
- 87:12091–12093 (line 196) should be 87:12092–12093, the lines P-CONT's §2.8 replaces.
- 87:12000–12005 (lines 75, 104, 185) should be 87:12000–12007. The clause that carries `thm:tl5-hf4`'s conclusions
  over to 𝔰_*^ℵ is at 12006–12007.
- eq:tl5-dn-eta at 87:3338–3341 (lines 105, 182, 201) should be 87:3336–3338: η₀ at 3336, η₁ at 3337, η₂ with the
  label at 3338.
- 87:4750–4752 (line 199) should be 87:4749–4751, and 87:4748–4752 (line 77) should be 87:4747–4751. §3.3 already
  has 4747–4751.

**n7. Line 209: Appendix C does use the term "double-null".** The search the document reports finds it. "double-null"
occurs at C:125 and C:137, for ĝ's own double-null form in `lem:appc-approximant`, and ρ occurs 32 times in other
senses. *Fix:* "does not mention `thm:tl5-dn`, ε_𝔰 or the collar; 'double-null' occurs only at C:125 and C:137, for
ĝ's own form".

**n8. Line 218: the method should state both of its uses of ε_*.** The maxima over 𝒥_k are taken at ĝ's own jets
(ε_* → 0), and the inequality ε ≤ ε_* is not imposed (`dnconst.py`'s docstring: "eps_* taken as 1"). Both favour
closing. *Fix:* say both.

**n9. Lines 103–107: the corollary's proof sketch omits two sentences.**
- *The solution.* g of `thm:tl5-beyond` (b) is the solution that `thm:tl5-hfaleph4` gives. That is P-CONT's Step 4,
  and (b)'s uniqueness. So ε ≤ ε̄ and |g − ĝ|_k̂ < κ_m/2, hence the tilt, hold for it.
- *The region.* `thm:tl5-dn` at the true ε gives D′(ε) ⊇ D′(ε̄), and (a)–(c) restrict to D′(ε̄) with D″ replaced by
  D″ ∩ Ψ⁻¹(D′(ε̄)).

*Fix:* add both.

**n10. Line 130: "u ≤ u* − η ≤ −1.18" should read "u ≤ u* − η < −1.189".** The bound as printed is true but loose.

**n11. Lines 14–15: the decision should be named by its place.** The decision is the fourth item of the entry. Its
label "C10 (c)" is SCOPE-W's numbering. *Fix:* "the fourth item (C10 (c))".

**n12. Line 371: A5 should say what the checkpoint head holds.** cbc0bcb carries the assembled case: `case.txt`,
135.9 MB, sha256 51bac7e8…, with `digests.txt` (STATUS.md, the (1, D_A) production paragraph). That is what `prodbg.py`
and E1 read.

**n13. Line 317: E3's cell count carries WP-D's F4 caveat.** WP-D §5.4 says "F4 makes every row ±2×", so 1.5–8 CPU-h is
itself ±2×. *Fix:* say so.

## What was checked, by the brief's items

### 1. The corollary

`cor:tl5-beyond-dn` is true under its hypothesis.

**The hypotheses, matched one by one.**
- `thm:tl5-beyond` (b) gives a smooth G-invariant vacuum metric on D^κ(D) ⊃ B. It induces the data (a)–(c) of
  `def:tl5-cip-development` on N₀ ∪ N₁.
- P-CONT's Step 4 obtains it from `thm:tl5-hfaleph4`, with |g − ĝ|_k̂ < κ_m/2, hence tilted (87:2116), and 𝔰 ≤ 𝔰_*^ℵ.
- `thm:tl5-hf4`'s clause at 87:5157 then gives ε ≤ ε_𝔰 𝔰_*^ℵ = ε̄.
- g_N is first-stage data with u⁺ (`cor:tl5-cip-staged` (a)).
- The reference-metric and metric hypotheses are discharged in the theorem's own proof (87:3464–3467).
- The remaining hypotheses are the inequalities at ε̄, the collar and ε_*. The last two are left implicit (m3).

**Monotonicity is true.** For fixed constants, every term of η₀, η₁ and η₂ (87:3336–3338) is a product of nonnegative
constants with ε, η₀ or e^((L+Λ₂ε)T), all nondecreasing in ε. η and η₂^in η₀^out are monotone in the η's. The
constants depend on ε_* through 𝒥_k, not on ε. So the hypotheses at ε̄ give them at ε ≤ ε̄. The text does not say this
(I grepped `sec:tl5-dn`, 87:3252–3541, for "monoton", "nondecreasing" and "increasing": the only hit is about t), so
the document is right that the sentence must be written.

**The regions.** I recomputed them:
- u_m = −2.03 and −1.13;
- v_m = 3.42 and 3.411;
- T^out = 2.92 and 2.911;
- T^in = 7.97 and 8.87;
- floors 0.08 and 0.089 (κ′(v* − 1/2) = 0.03 is smaller);
- so about [−10, −2.08] × [0, 3.42] and [−10, −1.189] × [0, 3.411].

All correct. The extra loss is as in n1.

**(b) gives uniqueness including the seed.** `cor:tl5-cip-staged` (c) (87:1934–1942), with u* − η in place of u* and
s = 7/2 − η, says three things: the glued metric is a C³ solution, smooth on each piece; any solution with smooth
restrictions to the two pieces is the seed on the first; and by (F2) there is at most one for each s′. The hypotheses
hold: u* − η < u* < u₀ (u₀ > −0.7698, 87:523), and the data for u⁺ restrict to the data for u* − η.

**The two disclaimers it would follow from.** P-CONT's second disclaimer (agreement with the strip solution of
`thm:ten-l5` (b)) and fourth (the (1, D_A) and (1, D*) metrics at seed 1) follow on common regions. Restrict both
solutions to [−10, min] × [0, min] × S³; both are solutions of `def:tl5-problem` there with smooth pieces, so they are
equal by (F2). Through Ψ, the wave-gauge metrics are then isometric on the corresponding regions. The document's "short
argument, half a page" is fair.

**Relation to P-CONT's draft, read against the fixed copy c59b09d2.**
- The corollary uses (b) and P-CONT's u⁺.
- It follows P-CONT's (c) for the fourth possible case.
- It needs the second paragraph of P-CONT's new `rem:tl5-beyond` changed (lines 353–354, within §2.6; line 339 at
  606cabd5), and P-CONT's 90:260–266 sentence (line 510, §2.12; line 496 at 606cabd5). The document lists both in §3.3.
- P-CONT's §5 item 6 (line 736; 629 at 606cabd5) is as cited.
- The statement of `thm:tl5-beyond` is the same in both versions. The fixed copy adds per-case merging (§6), the rate
  markers and site 2.15 (m9). None of these changes the corollary's truth. They change where it is merged and what it
  follows.

### 2. D1–D13

- Every imposing line was read and agrees with the document: 87:2023, 2110, 2116, 1700, 3285–3289, 3291–3294,
  3322–3325, 3326–3338, 3358–3359, 3427–3431, 3433–3434, 3436–3439, 3440–3441, 3445, 4578–4586, 3680, and C:15–18,
  C:47, C:67, C:102, C:110–120 and C:1275–1277.
- The statuses are right except D6 (m2).
- Of the "unstated" items, monotonicity, a value of ε_* and the evaluation of ε_𝔰 are really unstated. ε_𝔰 appears only
  at 87:4582–4583 and in the two inequalities at 4749 and 5157. The collar's value is unstated, but its existence
  follows (m2).
- 87:4769–4770 and P-HF line 45 are quoted correctly.

### 3. The measurement

**The code.** I read `dnconst.py`, `solve.py`, `summ.py` and `sprof.py` in full and checked them factor by factor:
- the slice metric g_uv = −2e^(2W), γ = R² e^(−2(P+Q)), b^ϑ = −s sin 2ϑ / 2;
- the Christoffel symbols, D_Y F̂ and 𝔑;
- the weighted norm, with row factors (1/λ, 1/λ, 1, 1) and the unit rows giving λ (valid for λ ≤ 1);
- the tube corners at ±ρλ, and ∫L by the trapezoid rule over the per-t maximum;
- the norm of k, E₀ and ε_𝔰;
- Λ₀ and Λ₁ as exact row sums;
- Ĵ with the q-row divided by λ, Ĵ⁻, and b_min along the generators;
- the η's against 87:3336–3338.

The one discrepancy with the text's claim is m1.

**`solve.py` on the stored constants reproduces every figure of the §2.4 table.** log₁₀ 𝔰_req for the text as it
stands, with ∫L, and with ∫L at the best λ:

| case | as the text stands | with ∫L | with ∫L and best λ |
|---|---|---|---|
| 1A G0 | −16.75 | −15.56 | −11.47 |
| 1A seed (medium) | −15.61 | −15.37 | −11.15 |
| 2D G0 | −108.84 | −18.52 | −15.75 |
| 1D G0 | −158.69 | −20.73 | −19.23 |
| 1D seed | −76.00 | −17.92 | −13.80 |

`summ.py` reproduces:
- L^in 1.17, 12.9 and 19.2;
- ∫L^in 7.99, 10.6 and 11.2, and at the best λ 3.27, 6.74 and 8.32;
- b_min, Ĵ and Ĵ⁻ as printed, ε_𝔰 about 2.72 × 10⁴, and ν = 11.7.

The binding inequality is η₁^in(1 + 2(Ĵ^in + 1)/b_min^in) ≤ 1/2, as stated.

**The rerun.** `python3 -I -B dnconst.py 1A g0 24 17 13` ran from 04:50:52 to 04:52:57 UTC. Its output is byte-identical
to the stored `r_1A_g0.json` (md5 94a5d4e0).

**The exp cap does not bias the figures.** The reported figures come from `solve.py`, which works in log space with no
cap (its e^50 caps act only on the η₂ and η checks). The cap at 700 in `dnconst.py` affects only λ values at the e^−80
floor of the scan, far from the best λ.

**The shortfall is robust.**
- At λ = 1 the ingoing rate L ≥ 1 is structural (the unit rows, which the text itself notes at 87:3391), so
  ∫L^in ≥ T^in = 7.97 and e^(2∫L) ≥ 10^6.9 whatever ĝ is.
- ε_𝔰 ≥ ν⁴ with ν ≈ 11.7, the areal scale near N₁ in both stand-ins.
- The exact seed, with no interpolant at all, gives −15.6 on D_A and −76.0 on D*.
- The overstated L₂ moves the figures by at most 0.6 decade (m1). The grid and the trapezoid rule move them by a factor
  of about 1.1 at the best λ.

None of this comes near 13 decades. The figures are labelled FLOAT throughout, and nothing FLOAT is called PROVED.

**The physics of L^in.** It was checked by hand at the D* corner: (q, q) = ∂_u ln Ω̂² − 2∂_uR/R ≈ 5.2 + 3.5 for the
seed. The explanation δq ∝ Ω̂²/R² is right.

### 4. The sharpenings

**The two measured ones are measured as said and are valid rates.**
- The time-dependent rate uses the per-t maximum over the tube, a valid Grönwall rate once the proof is adjusted (n2).
- The weighted norm max(|r|, |z|, |p|/λ, |q|/λ) has convex fibres. The region bound reads |r − r̂| directly, and the
  slopes are bounded by λ times the norm, so the lemma's use is unaffected for λ ≤ 1. The best λ values are 0.19–0.49.

**The two unmeasured ones are plausible, but not bounded as said (m8).** T0 must compute, on G0's stand-ins for all
three cases:
- D_Y F̂ in the coordinates with z and q scaled by ℓ = R e^(−(P+Q)), and q further by 1/w with w per generator;
- the constants Λ₀, Λ₁, Λ₂ and L₂ re-formed in that norm;
- the frame quantity in place of ε_𝔰ε, so that ε_𝔰 leaves the chain;
- the requirement with all of these at once, scanning λ.

`dnconst.py` is a sound base: it already carries the weight machinery (`fac`, `wv`).

### 5. The costs

The sources agree with every figure.
- E3's 0.04–0.19 CPU-s per cell is WP-D §3.5. 9,100–13,000 cells is WP-D §5.4 (with F4's ±2×, n13). Hence 1.5–8 CPU-h
  at 0.5–2 CPU-s per cell for the module.
- PROD-PREP §4 gives 112 core-hours and 31 h on four cores.
- WP-D §5.4 gives 47–105 core-hours for the pass.
- STATUS.md's "Running (2026-12-13, 03:49 UTC)" paragraph gives E at 1,100–1,400 CPU-h.
- S-H123 line 379 (L9) gives 8–10 pages.
- T0's one CPU-hour is generous: a run is about 15 CPU-s (n4).
- T1 and T2 are estimates, and are labelled so.

### 6. Storage

- **Paths.** Every path in A1–A13 exists. `prodbg.py` is 0cb8e30e, 48,933 bytes, in `S/wpdp/code/`, `S/wpd/code/` and
  `S/rphig/code_fix/`.
- **Sizes.** The A10 sizes are right: 25 MB, 19 MB and 2.7 MB. The A11 sizes are stale (m6).
- **"Scratch only" as written.** `git ls-files` found none of prodbg, elemfile, phic, wpd.py, the run scripts, gffix,
  gphi_gf, the engines, h.py, s1A.cfg, storeprov or hbind tracked at 2268b2ab. The tracked
  `research/warp-drive/elements.py` is a different file (13e61e6c against 3540b16c).
- **What changed since.** As of 6eaba9e9, A6, A7, A8 and A10's frozen provider and H are tracked under `R/pipeline/`
  (m6).
- **Checkpoint commits.** A5's commits match STATUS.md lines 728–744. Only 111d536 and 5de4ed47 are local objects here;
  the rest were not fetched, by rule.
- **A8** is corrected in m5.

### 7. The order of resumption

§5 is in a sound order: the decision, then T0, then the decision between T1 and T2, then the text, then the
enclosures, then the corollary, the D* cases and the merge. Steps 1–4 need only text and the float stand-ins.

Missing preconditions:
- for step 2, the run recipe (m4);
- for step 5, a copy of the store, not the main line's (m7);
- for step 5, `case.txt` from cbc0bcb (n12);
- the code version in force (m5).

The author's decisions are listed. The last, moving the scratch-only artefacts into the repository, is now mostly done,
by S-DN's commit and PRESERVE's (m6).

### 8. Line references and md5s

Every 87:N and C:N reference in the document, and the cited lines of P-CONT, DECISIONS, SCOPE-W, P-HF, S-H123, WPH,
WP-D, PROD-PREP and chapters 00, 01, 03 and 90, was printed by program and compared. The exceptions are in n6 and n7.
Every md5 the document gives was recomputed and agrees: 102eaeba, a0e95774, 606cabd5 (that draft, from git at 2268b2ab;
the file is now c59b09d2, m9), 0a9eb373, e9aa2a37, 547fcd4c,
078cdcab, 793bdecf, bd4c1e8a, 44b8cb1b, 0cb8e30e, 1477e3e6, 5ddaf2fa and dfb8bd63. STATUS.md is cited by paragraph,
not by line, so its change of md5 does not matter.

## What must be moved into the repository for a resumption without this scratchpad

- **Already in.** `notes/parked/dn/` holds A3 and A4. `pipeline/` holds A6, A7, A8, and A10's frozen provider and H.
- **Still scratch only, and needed.**
  - `S/wpprov2/` (A10, the patched provider that supersedes `pipeline/prov/`);
  - `S/sdata/`, `S/rsdata/`, `S/wpdn0/` (6.8 MB) and `S/wpdn1/` (53 MB), the data checks and (X), (T) of A11, code and
    small records.

  All are already scheduled in `R/pipeline/README.md` ("To stage after hand-back").
- **To the checkpoint branch.** A9, the store `S/wpdp/runs/p1A`, through the pass's `finish` and the fixed `move`.
- **When p1A finishes.** The installed `wpd.py` 042da6c7, `worker.sh` and `l4/`, with p1A's `config.json`, as
  pipeline/README.md lists.
- **The checkpoint branch itself.** It must be kept while this work is parked: it holds `case.txt` and the element
  files.
- **This review.** Optionally, this review and the fixed copy (`S/rsdn/`, also listed there).
