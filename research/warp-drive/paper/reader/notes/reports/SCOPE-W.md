# SCOPE-W: the outstanding work of Appendix C re-evaluated for changes of scope

[R-SCOPE-W] Fixed copy by R-SCOPE-W, 2026-12-13. Every change is marked [R-SCOPE-W]; struck text is shown as ~~text~~.
The review is S/reader/reviews/R-SCOPE-W.md. Unmarked text is the report's own.

S = the scratchpad. Written 2026-12-12 between 23:50 and 23:55 UTC (clock read with `date -u` at 23:50:39). Work and
notes are in S/scopew/ (NOTES.md). No repository file was edited and nothing was committed. Nothing under S/wpdp/ or
S/bsolv/ was written: I listed directories, measured sizes with `du`, and read the tails of p1A's chunks.log and
s1C_r's s1C.log. No process was signalled. One network read was made, `git ls-remote origin
refs/heads/ccr-af9edcf6-checkpoint`. Nothing was computed on the cores.

Sources and their md5s at the time of reading: STATUS.md f0e86aab (HEAD c7a641d0), notes/DECISIONS.md 60624acf,
proofs/P-APPC2.md a0e95774 (1,605 lines), chapters/87-ten-l5.md 102eaeba (12,093 lines). I also read R-WP-PROV, SCOPE-R,
WP-PROV, WPH, COMB27, DZ-FIX2, A-APPC4, PREFLIGHT, R-PREFLIGHT, PROD-PREP, I-RULE, S-RULE, NRAY, RIG-LIE2, WP-D,
WP-L4, WP-CPF2, PHI-G, P-GRD21, APPC-PEND, and B-SOLV's HANDOFF.md.

**Labels.** **PROVED**: follows from the paper's text, with the definition or lemma cited. **computed**: read from a
run record, or measured here (sizes, counts, md5s). **FLOAT**: a figure from a float evaluator. **estimated**: my
estimate, or another report's estimate that I quote. "(deduced)" marks an argument read from the text, not a figure.

SCOPE-P owns the route to proved inputs for E, F and G. WP-PROV2 owns the gaps in R-WP-PROV's run plan. I did not
redo either. Where an answer depends on SCOPE-P, it is given for both branches.

## 0. Result

**The single largest change of scope comes from completed work, not outside art.** In D_A the re-pin row can be chosen
on PREFLIGHT's (f, ϱ_t) front. Moving f down by 0.05–0.10 decade raises ϱ_t by 0.9–1.2 decades (FLOAT) [R-SCOPE-W: from
the same-floor row; 0.89–1.03 in RC7cr, and 1.58–1.72 from the adopted rule row]. The cost lands on f, which has about 7
decades of room (~~FLOAT~~ [R-SCOPE-W: estimated, from read figures on the M = 124 reference's v-strip, PREFLIGHT §8]).

- **Admissible.** lem:appc-closing holds for every split s_ℵ ∈ (0, 1) and every r_ℵ [R-SCOPE-W: ∈ (0, 1 − max(ϑ₁, ϑ₂))]
  (PROVED). The text changes only in the numbers it enters. [R-SCOPE-W: Whether a given row is admissible, with its θ
  and x, is H's per-row check of thm:tl5-hfaleph4 (b) and (c), not this lemma.]
- **What it absorbs.** ~~The gain is the size of the whole loss in the level-0 proved inputs: S_F is 1.127 decades above
  the float and W 0.393 decades above it (computed, WP-PROV).~~ [R-SCOPE-W: The record's one H run on partial proved
  inputs (element (1,1)'s level-0 letters only: 10.4 % of G's asks and 17.6 % of F's cells; FLOAT; WP-PROV l.338–343)
  moved both pins by −0.86 decade, with S_F 1.127 and W 0.393 above the float. S_F enters through the sum c_S, and W not
  at all while the closing binds. On R-PREFLIGHT's corrected (2,1) margins that leaves about 1.2–1.4 decades on the
  front rows and about −0.35 at the adopted rule row (FLOAT, partial). So the front is needed, not merely useful. The
  full loss is a lower bound until the other three elements are served and K₃ is read. If p1A stops at maxlev with hot
  leaves, 𝔰₁ falls about 5,040× and the front cannot absorb it (R-WP-PROV M3).]
- **What it saves.** If S5's measured margin at element (2,1) confirms the FLOAT forecast [R-SCOPE-W: and the full
  proved inputs and K₃, read with DONE.json `complete`, leave it standing], G's refinement loop (central 3,000 CPU-h,
  range 30 to 100,000, estimated) and most of F's (central 350, estimated) need not run for (1, D_A). It does not touch
  E, because the rates are a pass/fail hypothesis (b), not a term of the targets.

**S5 does not depend on the targets.** The certificates of eq:appc-certificate are bounds on derivatives of f̃(ĝ) over
the element sets, formed with the case's μ (PROVED, from the definition). [R-SCOPE-W: S5's sizing is not
target-independent. Its orders N, its ρ and its tail tolerance are chosen against a target (B-SOLV HANDOFF l.16). So set
the tail below the lowest target M2 allows, or accept a rerun.]

- So S5 can run on case.txt as soon as cores are free, before the re-pin, instead of after it as in STATUS's order.
- It measures the margin that decides both the front row and how far F and G must be refined.
- The re-pinned targets are then checked against B's already computed, which is arithmetic only.

**s1C_r provides nothing on the proof path.** Q2(a) has the details.

- Its one contribution to the plan is a forecast of the M = 184 layout-B floor next to (2,1). That forecast arrives
  about a day before S5 can give the production's own answer.
- Stopping it would free about 1.6 cores for about 45 h, roughly 72–80 CPU-h (estimated). It would not shorten the
  (1, D_A) critical path, which is bound by p1A's serial post-passes.
- The run is left as it is.

**Three obligations are missing from STATUS's list.** [R-SCOPE-W: Four. (a) is named in STATUS's R-T-87 paragraph,
l.488–496, but scheduled nowhere.]

- The data checks η₀ ≤ η₀^♯ and δ_w ≤ ε^♯. WPH §8 [R-SCOPE-W: §2.6 l.355–357 and §6 items 4–5] assigns them to WP-I
  [R-SCOPE-W: δ_w to the data, η₀ to WP-I], but there is no tool and no cost. [R-SCOPE-W: On N₀ they need the
  development's v-derivatives of orders 4 to N + 1, fixed by the transport hierarchy, so a validated enclosure is needed
  there, as on N₁.]
- The statement of the continuation result itself: a new theorem or corollary, rem:tl5-beyond, the last sentence of
  rem:tl5-hfaleph-what, and chapter 01.
- If the double-null form is claimed, the hypotheses of thm:tl5-dn for each ĝ.
- [R-SCOPE-W: added] The first-stage conditions (X) and (T) for each ĝ (thm:tl5-xt (c): ε₀, ε₁ and K̄₁ on N₁). Without
  them G^♯ is not wave-gauge data (cor:tl5-wg-data-first-stage), and thm:tl5-hf does not apply.

**Disk is a near-term risk that is not in the record.** [R-SCOPE-W: Superseded. The clone and a fetch pack were removed,
and df showed 8,930 MB free at 00:2x UTC 12-13, enough through (1, D_A). For D*, add the assembly, which needs every
element file at once (7.5 GB for (1, D*) at G0k's parameters, I-RULE), and split the execution by resume, not the
segments.]

- At DONE, s1C_r writes about 4 GB of .elem/.coef (estimated, PROD-PREP) against 4.5 GB free (computed).
- The checkpoint clone holds 3.87 GiB of loose objects that are already on GitHub: the remote branch is at cbc0bcb,
  the clone's HEAD (computed, ls-remote). That space can be reclaimed under the decision of 2026-12-11.
- (1, D*)'s first segment, as the rule cuts it, needs about 8–11 GB at peak (estimated).

**Plan and totals.** Remaining CPU-h with changes C1–C10 (all estimated, excluding E, which is SCOPE-P's branch):

| part | with the changes | as now planned |
|---|---|---|
| (1, D_A) | 180–2,100 (central about 650) | 230 to 100,000 (central about 3,650) |
| both D* cases, excluding F and G | 1,450–4,000 | the same, plus about 150–180 for references and pilots |
| F and G in D* | central about 700 | not costed in the record |

[R-SCOPE-W] About 9,000 of the roughly 9,250 CPU-h central difference is C3: G's and F's refinement avoided in all three
cases. It holds only if C3 does (review M1, M2, m10).

- **Calendar for (1, D_A).** Certified about 12-21 to 12-31 (estimated) if SCOPE-P's E fits in a few hundred CPU-h.
  As now planned, G's central figure alone adds about 31 days at 96 CPU-h a day.
- **Calendar for D*.** About 3–7 weeks more at 96 CPU-h a day (2,150–4,700 CPU-h with F and G cut as in C3), plus E;
  longer if F and G cannot be cut, and the disk and the jets pass near u* are the least certain parts.
- **Branch where E is not affordable.** (1, D_A) cannot be certified on this route. The computation stops after S5,
  which still yields the certificate margins. Appendix C is merged with its markers open, and the continuation
  statement stays as chapter 87 already states it ("established … for no background").

## 1. Inventory and dependency order (Q1)

The list was checked against STATUS ("Running", "The runs", "Done since 13:35", "Next, in order", "Edited, not
merged", "Earlier record"). Items 9–12 are additions. "CP" marks the critical path to certifying (1, D_A).

| # | item | produces | consumed by | depends on | CPU-h | calendar | CP |
|---|---|---|---|---|---|---|---|
| 1a | p1A letters and 𝒢^Φ elements, levels 0–5 | per-cell letters Λ_k, Λ^R_k, H′_k; 𝒢^ρ_ij; K₃ cover | 1b, 2 | production case.txt (done) | level 0: 6–14 left; elements (2,1), (2,2): 10–18; levels 1–5: 10–130 (estimated) | DONE.json about 12-14 to 12-16 on two workers (estimated) | yes |
| 1b | p1A post-passes: couplings (cpl), L4 install and Λ₄/Λ^R_4/𝒞_f, ℱ by cpf2, ax, FLOAT budget check (m5) | sidecars cpl, L4, cpf2, ax | 2 | 1a DONE | 125–240 (estimated) | 39–61 h wall for L4 alone on two workers (WP-L4); about 2.6–5 days on two workers, 1.3–2.5 on four | yes |
| 2 | R-WP-PROV run plan: selftests, store check, K₃ per row, 𝔰₁^Ξ, 2c (not built), E, F with W-L2, G, H, binding and check | ℵ constants, 𝔰₁^Ξ, targets ϱ_t, f per case | 6, 5 | 1b; the missing builders (R-WP-PROV §3) | E: SCOPE-P; F 15–3,000 (central 350); G 30–100,000 (central 3,000); the rest under 10 (estimated) | building now; running after 1b | yes |
| 3 | s1C_r, its post-processing, the v-strip against ϱ_t | quad-double reference of (1, D_A), layout B, M = 184; B-SOLV's tables and overlaps | nothing on the proof path | none | about 72–80 left in the run, plus 8–15 post (estimated) | ends about 19:00–21:00 UTC 12-14 (estimated) | no |
| 4 | (2, D*), (1, D*): references (N₁ fix), pilots, productions, jets passes and post-passes | the D* approximants and their stores | 5, 6 for D* | the (1, D_A) gate (author) | references about 56 each; pilots 13–24 and 23–42; productions 251 and 411 (I-RULE, provisional); jets about 26–520 each; post-passes about 250–480 each (estimated) | weeks | no |
| 5 | S5 (WP-I) on each case's elements; the 𝒮₀ step; row constants; B₃ and φ_ij wiring; G's 15 per-cell inputs; CP0 and CP00 (counted, not routed) | B^ϱ_ij, B^Ξ_ij; 𝒮₀[𝒢]; r_Mϱ, r_M0, C_ϱε, c_εM, s_ϱ, s_η0 | 6, App C 1a/2d/1d/spot | the production (S5 only); 1b (the rest) | S5 (1, D_A): 30–125 (estimated; SCOPE-R quotes "about 31 h on four cores"); the rest small | S5 about 1–2 days | yes |
| 6 | the one re-pin from proved figures (bound/10, rounded down; SCOPE-R D1–D3; COMB27; PREFLIGHT) | the printed ϱ_t, f per case | 7, 5 (held against) | 2 | minutes | 1 day of text and reading | yes |
| 7 | App C merge (P-APPC2, 1,605 lines; markers; APPC-PEND), rebuild of PAPER.md and PDF | the appendix in the paper | the paper | text: none; numbers: 5, 6 | none | 1–2 days | for the paper |
| 8a | P-GRD21 held (gain at most +0.025) | +0.025 at level four (1, D_A) | 6 | code and a reader | not costed | — | no |
| 8b | N_Ray recheck with 40 and 41 sweeps per production grid | spot value "G_R after the N_Ray sweeps" | App C spot | each production | about two minutes per grid (NRAY) | — | done for (1, D_A) |
| 8c | W-L2's leftovers | final W through the provider; (2, D_A) rows; V0/V0x rule row | F | 1b | small | — | final W only |
| 9 | **added:** data checks η₀ ≤ η₀^♯ and δ_w ≤ ε^♯ per case | the two hypotheses lem:appc-closing takes as given | (a), (c) of thm:tl5-hfaleph4 | ĝ on N₀ and N₁; G^♯ on N | estimated 5–30 per case, plus a tool [R-SCOPE-W: not estimated on N₀ or N₁, since both need a validated transport enclosure (review M3); add (X) and (T) (M4)] | 1–3 days to build | yes |
| 10 | **added:** the statement of the continuation result | new theorem or corollary in sec:tl5-beyond; rem:tl5-beyond; last sentence of rem:tl5-hfaleph-what; chapter 01 (App C Placement item 3) | the paper | 6 | none | 1–3 days of text and reading | for the paper |
| 11 | **added:** thm:tl5-dn's hypotheses for each ĝ, if the double-null form is claimed | the double-null part of the conclusion | 10 | the case's ĝ | not costed | — | if claimed |
| 12 | **added:** disk | room for s1C_r's end, p1A, S5, and the D* productions | 3, 4, 5 | the 12-11 decision | none | before about 12-14 18:00 UTC | yes (risk) |

**Dependency order** (deduced). An arrow means "is needed by". Brackets mark what can run now without cores.

    production (1,D_A) [done] ──> 1a p1A letters+𝒢^Φ ──> DONE.json ──> 1b cpl ─> L4 ─> cpf2 ─> ax ─> m5
                         │                                                                       │
                         ├──> 5 S5 on case.txt (cores from s1C_r's end) ──┐                      v
                         └──> 9 data checks on N (tool [now], run beside S5)┤   2 K₃ rows, 𝔰₁^Ξ ─> E ─> F, G ─> H ─>
                         hbind
                                                                            │                                │
                                                                            └──> front row chosen (C2) <─────┘
                                                                                            │
                                         [7 App C text merged now, markers open; spot values of (1,D_A)]
                                                                                            v
                                                     6 re-pin (1,D_A) ─> B's held against targets ─> App C row 1a
                                                                                            v
                                  10 continuation statement [draft now] ─> rebuild PAPER.md, PDF
    (1,D_A) certified ──> 4 D*: N_Ray ─> production ─> jets pass, post-passes ─> S5, data checks ─> E,F,G ─> H ─> 6 per
    case

The critical path is the left spine: 1a, 1b, 2, H, the re-pin. S5 and the data checks run beside 1b and finish
before H (estimated), so they are off the path in time, but their margins decide how much of 2 must run.

## 2. Answers

### Q2(a) What s1C_r still provides, and what stopping it would free

**What it is** (deduced). s1C_r is a quad-double reference of (1, D_A) in layout B at M = 184 (B-SOLV HANDOFF). Its
purpose was to re-check the v-strip next to (2,1), where the M = 124 reference gave 2.02e-22 against the then-target
2.14e-22 (computed, B-SOLV). The paper's ĝ is the rule's output and is certified by its own S5 certificates. STATUS's
earlier record says so: "segment 0 of (1, D_A) on the checkpoint branch, whose own certificates decide the strip". The
reference is on no proof path.

**What it still provides:**

1. **An independent cross-check of the production.** It solves the same case in another arithmetic. The segment-0
   hand-off already agrees with the M = 124 reference to 7.18e-42 in R and 4.3e-41 in m (computed, vs_ref_00.out).
   This is information only.
2. **A forecast of whether layout B at M = 184 removes the x-truncation floor** on the (2,1)/(2,2) strip. S5 on the
   production answers the same question for the actual ĝ. s1C_r's answer arrives first, at about 12-14 20:00 UTC
   (estimated), because S5 cannot start before cores free. Once S5 has run, s1C_r's answer is superseded.
3. **B-SOLV's sizing record:** tables at p = 52 and overlaps. They are needed by nothing that remains, because p is
   applied after the solve (Q2(b), C7) and S5 decides it.
4. **Nothing for D*.** The D* cases would need their own references.

**What stopping it would free** (do not stop it: the run keeps its share by the decision of 2026-12-05):

- **Cores.** About 1.6 cores (161 % CPU measured at 23:27 UTC) for the remaining 8 of 30 columns, at about 20,400 s
  per column. That is about 45 h wall, or 72–80 CPU-h (estimated from the log, column 22 at 21:45 UTC).
- **Disk.** Its end-of-run write of about 4 GB of .elem/.coef (PROD-PREP, scaled from s1B), against 4.5 GB free
  (computed). [R-SCOPE-W: .coef is coef_qd's post-processing product. Free disk is now 8,930 MB.]
- **Post-processing.** coef_qd, tables at p = 52, four overlapK runs and cert3split. These are 8–15 CPU-h (estimated)
  at memory peaks of 4–11.6 GB (computed, B-SOLV).

**What stopping it would gain in calendar: little** (estimated). The freed cores could start S5 about 1.9 days
earlier and give p1A's post-passes four workers sooner. But S5 is needed only when H runs, after the post-passes, at
about 12-17 to 12-20, and it finishes before that even if it starts at s1C_r's end. The gain is at most about 0.5–1
day on the post-passes, if wpd.py's claims take more than two workers (not checked) [R-SCOPE-W: they do, after a stop
and resume; see C12].

**What to do short of stopping it** (C6, C8). Skip its post-processing; S5 decides the strip. Reclaim disk before its
end.

### Q2(b) What carries over to D*, what is re-run, and what the Π fallback would let D* skip

**Carries over unchanged.** The case-independent parts (deduced from the reports' build records):

- All the text.
- lem:appc-closing.
- The engine and wpd.py, with cpl, cpf2, ax, the L4 code and the 𝒢^Φ code.
- The provider and H (h.py, hbind).
- WPF's code and W-L2's code.
- SLAB-G, WPP, WPE-K, PORT-B.
- The data-check tool, once built.

**Re-run per case** (deduced; no number carries over, since the constants are those of each case's ĝ, WP-D):

- The production.
- The N_Ray recheck on the grid.
- The jets pass and its post-passes on the production's ĝ.
- The provider run.
- E, F, G and H.
- S5 and the data checks.

**References and pilots** are optional (C7).

- p enters the rule only at the last step, z^F_abk = ⌊10^p C^F_abk + 1/2⌋ (eq:appc-rule-z, P-APPC2 line 801 [R-SCOPE-W:
  802]; deduced from sec:appc-rule).
- So one production can be cut at several p, and S5 chooses p, as long as the counts (N_o, N_i) give the accuracy p
  needs.
- The pilots see only the region near u = −10 (PROD-PREP §5 caveat). The binding growth in D* is near u*, where
  (1, D*) goes to M = 328.

**The Π fallback** (SCOPE-R D3). Each ℵ constant is at most its Λ counterpart (the last claims of thm:tl5-hfaleph4),
and Λ ≤ Π for a choice admissible in products (lem:tl5-hflambda-mixed). So the Π figures are valid coefficients in
eq:appc-split, and the fallback needs no text change (deduced). Whether the option ∘ is admissible in products is
still to be checked.

- **CPU saved: almost none.** ax costs a few CPU-s and the ports are built (computed, WP-AX). cpf2 and L4 are not
  skipped as far as I can tell, since 𝒞_f, ℱ and Λ₄ enter at level four for any index; not verified.
- **What it buys is a hedge.** If an ℵ- or Λ-specific input fails to be proved, the case still has a route, at a cost
  of about 0.148 decade at (1, D*) and 0.051 at (2, D*) (FLOAT, SCOPE-R: the sums of rounds 25–27's gains).
- **Against the D* margins:**
  - DZ-FIX2's per-point inputs gave +0.30 at (1, D*) and +0.20 at (2, D*) (computed). They are already inside
    A-APPC4's pins, so they do not pay for the fallback a second time.
  - The margins that do pay for it are those of the certificates. PREFLIGHT gives (1, D*)'s interior floor about
    1.0 decade below the worst ϱ_ij at the rule row, and about 3.5 at the front (FLOAT). COMB27 puts the closing
    0.716 and 1.000 decades from binding in D*, where 𝔰_* binds through 𝔨_rec (FLOAT).
  - So the fallback is affordable in D* (1.0 → 0.85 at the rule row, 3.5 → 3.35 at the front; FLOAT). In D_A it is
    not a fallback: SCOPE-R gives 0.6–0.9 decade lost there.
- **Least certain D* figures.** The jets pass near u* (WP-D: two or three levels deeper than RIG-LIE2's model), and
  the disk (item 12).

### Q2(c) Does a D* result cover a D_A result?

**(2, D*) covers (2, D_A).** The appendix already says so: "the approximant of (2, D*) serves on D_A as well"
(P-APPC2 line 18). It changes nothing in the order. (2, D_A) carries no computational marker, and its W-L2 leftovers
are not needed (C9).

**(1, D*) would cover (1, D_A), by restriction** (deduced).

- With the tilts κ = κ′ = 1/100 in both regions and v* = 7/2, τ₁ ≤ −2 implies τ₁ ≤ −11/10, and D_A ⊂ D*. So
  D^κ(D_A) ⊂ D^κ(D*) by def:tl5-wg-domains (PROVED, elementary).
- The conclusion obtained on D^κ(D*) therefore restricts to D^κ(D_A).
- This holds if the continuation statement (item 10) concludes about the background and the vacuum family. If it names
  ĝ, the restriction gives the D_A statement with (1, D*)'s ĝ as the approximant, which is also a valid approximant
  there.
- The per-element allocation with D_A's weight φ is not needed for that route, because the theorem is applied once,
  on D*.

**What it changes in the order: nothing.**

- (1, D_A) is the author's gate ("if we cannot certify (1, D_A), we cannot move forward").
- It is nearly produced, and it is the cheapest case. (1, D*) is the most expensive and has the stricter targets:
  −27.53 and −27.70 against −20.47 and −20.62 (A-APPC4).
- A failure at (1, D_A) predicts a failure at (1, D*), not the reverse.

**What it can change later.**

- Once (1, D*) is certified, (1, D_A)'s row is implied. DECISIONS of 2026-11-20 already said "seed 1's D* table
  replaces its D_A table once GO"; the decision of 11-27 to certify all three cases supersedes that.
- So no further tightening of (1, D_A) beyond what certifies it is worth spending on (for example P-GRD21).

### Q2(d) Can the re-pin be split by case?

**Yes** (deduced).

- Each case's targets are formed from its own constants and its own store, by one run of H with one fixed 𝔰₁^Ξ.
- lem:appc-closing is applied per case, and no case's targets use another's.
- R-T-87's condition (STATUS line 493) is "from the same run of H … mixing runs is unsound". It is a condition within
  a case, and a split by case meets it.
- Only (2, D_A) shares a ĝ with (2, D*), and it needs no row of its own.

**What a split saves.** (1, D_A)'s targets, its held certificates and its row 1a can be entered weeks before D*
exists. That is the author's gate, decided without waiting for D*. CPU saved: none.

**Text mechanics.** The pending markers `parameters` and `targets` cover all cases. Splitting them per case, or leaving
them open until the last case lands, is a coordinator's choice.

### Q2(e) Can Appendix C's text be merged before the re-pin?

**Yes**, with its computational markers open (deduced). The text is reader-confirmed: R-A-APPC4 0M 2m 7n, with the
fixes applied (STATUS line 53). The non-computational markers closed with APPC-PEND's merges of lem:tl5-cip-fields
(87:1268) and lem:tl5-hf-residual (87:4030).

**Markers today** (computed, by grep on P-APPC2 a0e95774): 17 occurrences in six kinds.

| kind | occurrences | of which in the merged text |
|---|---|---|
| parameters | 3 | 2 |
| targets | 6 | 5 |
| 1a | 2 | 1 |
| 2d | 2 | 1 |
| 1d | 2 | 1 |
| spot | 2 | 1 |

The merged text above the Placement heading (line 1354) carries 11. The Placement notes are not merged.

**Which markers the named work closed: none of the six kinds.** Each work changed what stands behind them:

- **S-RIG** proved the caps on 𝔰₁ (RIG-S2) and the fast engine.
- **RIG-COND** proved Λ^R_0 over D^κ.
- **DZ-FIX2** made the D* inputs valid per point, and all four pins hold with more room.
- **COMB27** formed the round-27 targets.
- **A-APPC4** entered them as the present pins.
- **PREFLIGHT** gave provisional rule rows and the front.

Every one of these is a float record or a proved piece of a float chain. The markers close only on proved figures and
certificates.

**What can close early for (1, D_A):**

- **spot.** digests.txt on the checkpoint branch holds every value sec:appc-spot asks except each element's
  certificate parameters (computed). Those come with S5, so the marker closes with S5.
- **parameters.** For (1, D_A) these are measured: the counts, M, and N_Ray (a 2-cycle at M = 184, PROD-PREP).
  rem:appc-rule-defined is checked by the execution, provided the implementation refuses on a zero divisor, a bad log
  or sqrt argument, or 𝔻 overflow (to verify in the code). p = 52 closes with S5. The marker stays open for D*.
- **targets and 1a.** These close with H and the re-pin.

**What remains after (1, D_A):** 2d, 1d, and the D* parameters and spot values.

**Before the merge** (deduced):

- **Placement item 3a** is the open choice between a certified mismatch and a reference part on N₀. The present text
  already takes the first branch: lem:appc-closing assumes η₀ ≤ η₀^♯ and δ_w ≤ ε^♯ as data conditions (lines 1252,
  1292). So 3a reduces to item 9, a producer of those two bounds. It needs no new definition in sec:appc-rule. The
  reference part would add one. [R-SCOPE-W: But the certified mismatch has to be certified. The development's
  v-derivatives of orders 4 to N + 1 on N₀ (Placement 3a's own words, P-APPC2 l.1478–1481) differ from the seed's
  (lem:tl5-xt-seed-jets (b)). That needs a validated enclosure of the transport hierarchy along N₀ and a lemma for it.
  The appendix carries no marker for the η₀ and δ_w certificates, and one is needed at the merge.]
- **Item 3's chapter 01 sentence** goes in with the merge. The citation from rem:tl5-beyond goes in with item 10.
- **The paragraphs of sec:appc-outcomes, the D* parameter rows and the (2, D_A) sentence** are not numbers only. They
  were read and confirmed as text, so merging them now is a text decision, not a computation.

### Q2(f) Does level 6 carry any computational obligation still outstanding?

**No** (deduced).

- Appendix C states and pins level four only: thm:tl5-hfaleph4, with the constants with index ℵ at level four
  (A-APPC4 §1.1).
- Level-six figures appear only as records (COMB27 §4, "for the record"), and nowhere in the appendix text or its
  markers.
- Keeping level 6 and adding level 4 (decision of 11-27) is a text decision whose level-six theorems are proved
  symbolically.
- P-GRD21's lever (b), worth +0.107 to +0.378 at level six (computed, P-GRD21), is not drafted and is not needed.

### Q2(g) Redundant, duplicated, or ordered later than needed

1. **S5 is ordered after the re-pin in STATUS ("Next, in order").** It is target-independent (PROVED, from
   eq:appc-certificate) and decides the re-pin row. Move it to the moment cores free (C1).
2. **s1C_r's post-processing and the reference v-strip check against ϱ_t duplicate S5** on the production (STATUS's
   own earlier record). Skip them (C6).
3. **The D* references and pilots duplicate what each production and its S5 decide.** p is chosen after the solve,
   and the production checks its own defects cell by cell, as (1, D_A) did. The pilots cannot see u* (C7).
4. **(2, D_A)'s rule parameters (M = 168, p = 55) and its W-L2 leftovers** are for a case the text covers through
   (2, D*) (C9).
5. **P-GRD21** (+0.025) is 40–50 times smaller than the front lever. Its "held" status can become "dropped" (C11).
6. **Refining F and G to the evaluator's float**, when the certificate margin S5 measures is the real budget (C2, C3).

## 3. Outside art (Q3)

Two constraints apply: the paper is self-contained, so a cited theorem costs its proof in the text; and nothing may
be proved by a program the paper does not specify. Each method was tested against the actual objects.

| item | method | test against the objects | verdict | proof cost in the text |
|---|---|---|---|---|
| 1a letters, 𝒢^Φ | Taylor models in ball arithmetic (Berz–Makino; Arb) | already the engine (RIG-LIE2's, md5-pinned in config.json) | in use; no change | already in the text |
| 1a | symmetries | the T² action and the reflections φ₁ ↦ −φ₁, φ₂ ↦ −φ₂ are used (lem:appc-approximant (a); cpf2 uses z ↔ z̄). x ↦ −x is not a symmetry: the m and n blocks differ and W sits at the x = 1 edge (deduced) | no further saving | — |
| 1a, 4 | reuse across seeds and domains | ĝ differs per case, so no store carries over. D_A ⊂ D*, but the grids differ (u = −2 is not a grid line of the 64 × 30 grid) | no numeric reuse; all code reused | — |
| 1b, 2 E (rates) | interval positive-definiteness (Rump 2010), perturbation bounds (Kato; Bauer–Fike) for node value plus remainder | SCOPE-P's question (node values plus remainder, monotonicity) | not redone here | a cited eigenvalue perturbation theorem is about half a page with proof (estimated) |
| 2 F, G | Chebyshev or Bernstein models | SCOPE-P's question | not redone | — |
| 5 S5 | analytic certificate by a Cauchy bound on a polyellipse | already lem:appc-analytic (|a_ijk| ≤ 8Mρ₁^−i…, P-APPC2 line 1119); a standard Chebyshev coefficient bound (Trefethen, ATAP, Thm 8.1) | in use | already written |
| 9 data checks on N₀ | ~~exact evaluation~~ [R-SCOPE-W: a validated enclosure of the transport hierarchy along N₀ (Lohner; Berz–Makino; or Gronwall on a defect)] | ĝ − seed = (v − 1/2)⁴ × polynomial on N₀ (lem:appc-approximant (b)), so transverse derivatives of order 4 at v = 1/2 are exact multiples of the rule's integers; a 2D interval evaluation over (u, x) [R-SCOPE-W: that is ĝ's side only. η₀ and δ_w are of g − ĝ, and g's orders 4 to N + 1 on N₀ are the development's (lem:tl5-xt-seed-jets (b))] | ~~applicable and cheap (estimated)~~ [R-SCOPE-W: needed; cost not estimated] | ~~a few lines~~ [R-SCOPE-W: a lemma, 0.5–1 page by the N₁ row's estimate] |
| 9 data checks on N₁ | a posteriori defect bound for the N₁ transport system (Newton–Kantorovich type; Gronwall), or a validated ODE enclosure (Lohner; Berz–Makino) | needed only if G^♯ on N₁ is the exact solution of the N₁ system rather than given in closed form; the rule's N₁ data are fixed-point sweeps (sec:appc-rule-data) whose defect is computable exactly | the one place where Newton–Kantorovich fits; to decide with item 9 | a Gronwall lemma with proof is 0.5–1 page (estimated); no citation needed |
| whole approximant | radii polynomials / Newton–Kantorovich around ĝ (Day–Lessard–Mischaikow) | would replace chapter 87's a priori continuation chain (about 12,000 lines) by a fixed-point argument for a characteristic problem of the Einstein equations in five dimensions; not an established method for hyperbolic systems of this kind | no | far larger than what it replaces |
| 6 re-pin | the closing lemma's free split (s_ℵ, r_ℵ) | lem:appc-closing for all s_ℵ ∈ (0, 1) | the main lever (C2) | none: the lemma is written |
| 10 D* covers D_A | domain of dependence / restriction | D^κ(D_A) ⊂ D^κ(D*) (PROVED) | applicable | one sentence, if the statement is on D^κ |
| 2 H | exact rational interval arithmetic (Moore–Kearfott–Cloud) | already h.py | in use | — |

**Literature** (authors, title, year, identifier; "checked" means the title, first author, year and identifier were
confirmed against a publisher or index page through a web search, because OpenAlex and Crossref are refused by the
proxy here):

- Berz, M., Makino, K. *Verified integration of ODEs and flows using differential algebraic methods on high-order
  Taylor models.* Reliable Computing 4(4), 361–369 (1998). doi:10.1023/A:1024467732637. **Checked** [R-SCOPE-W: pages
  checked].
- Johansson, F. *Arb: efficient arbitrary-precision midpoint-radius interval arithmetic.* IEEE Transactions on
  Computers 66(8), 1281–1292 (2017). doi:10.1109/TC.2017.2690633. **Checked.**
- Day, S., Lessard, J.-P., Mischaikow, K. *Validated continuation for equilibria of PDEs.* SIAM Journal on Numerical
  Analysis 45(4), 1398–1424 (2007). doi:10.1137/050645968. **Checked.**
- Rump, S. M. *Verification methods: rigorous results using floating-point arithmetic.* Acta Numerica 19, 287–449
  (2010). doi:10.1017/S096249291000005X. **Checked.**
- Lohner, R. J. *Enclosing the solutions of ordinary initial and boundary value problems.* In: Kaucher, Kulisch,
  Ullrich (eds.), Computer Arithmetic, Teubner (1987). ~~**Unchecked.**~~ [R-SCOPE-W: *Computerarithmetic: Scientific
  Computation and Programming Languages*, B. G. Teubner, Stuttgart 1987, pp. 255–286. **Checked.**]
- Moore, R. E., Kearfott, R. B., Cloud, M. J. *Introduction to Interval Analysis.* SIAM (2009).
  doi:10.1137/1.9780898717716. ~~**Unchecked.**~~ [R-SCOPE-W: **Checked.**]
- Trefethen, L. N. *Approximation Theory and Approximation Practice.* SIAM (2013). ~~**Unchecked.**~~ [R-SCOPE-W:
  Theorem 8.1 as cited; extended edition SIAM 2019, doi:10.1137/1.9781611975949. **Checked.**]
- Kato, T. *Perturbation Theory for Linear Operators.* Springer (1966; 2nd ed. 1976). ~~**Unchecked.**~~ [R-SCOPE-W:
  doi:10.1007/978-3-662-12678-3 and doi:10.1007/978-3-642-66282-9. **Checked.**]
- Gómez-Serrano, J. *Computer-assisted proofs in PDE: a survey.* SeMA Journal 76, 459–484 (2019).
  doi:10.1007/s40324-019-00186-x. ~~**Unchecked.**~~ [R-SCOPE-W: SeMA J. 76(3); arXiv:1810.00745. **Checked.**]

None of these needs to be cited if the changes below are adopted. The only new mathematics proposed is the N₁ bound
of item 9, and only if it is needed [R-SCOPE-W: and the N₀ bound, which is needed in any case (review M3)]. It is short
enough to prove in the text.

## 4. The re-evaluated plan (Q4)

**Can run now beside p1A without cores** (agent work, nice 19 where anything runs):

1. **Reclaim disk** (C8). The clone's loose objects are pushed: the remote is at cbc0bcb (computed). Free disk goes
   from 4.5 GB to about 8.4 GB. [R-SCOPE-W: Done. 8,930 MB free at 00:2x UTC 12-13.]
2. **Build S5's adapter for case.txt** (PHI-G's adapter already reads the element file), so that S5 starts the moment
   cores free.
3. **Build the data-check producer** (item 9): N₀ ~~exactly~~ [R-SCOPE-W: by a validated enclosure of the transport
   hierarchy along N₀]; N₁ after deciding what G^♯ is there. [R-SCOPE-W: Compute (X) and (T) for each ĝ from the same N₁
   producer.]
4. **WP-PROV2's builders** for R-WP-PROV's missing items: step 2c, the row constants, the 𝒮₀ step, G's per-cell
   inputs, the rates, W-L2's final W through the provider. These are theirs; listed for the order.
5. **Merge Appendix C's text** with markers open (C5). Enter (1, D_A)'s spot values from digests.txt.
6. **Draft the continuation statement** (item 10) for the author.
7. **The narrowing measurement**, free from p1A's level 1 plus about 3.5 CPU-h of planner work (R-WP-PROV §5), at
   nice 19.

**Needs cores, and when they free:**

- **About 12-14, 19:00–21:00 UTC (estimated): s1C_r ends.**
  - Its two cores go first to S5 on (1, D_A), with the data checks. That is 30–125 CPU-h, about 1–2 days, needing
    about 4–12 GB of memory.
  - Then they go to p1A's post-passes as extra workers, if the claim scheme allows it. [R-SCOPE-W: Claims are atomic and
    take any number of workers, but adding workers means a stop and resume, and cpl and cpf2 are serial addq passes
    (C12).]
  - s1C_r's post-processing is skipped (C6).
- **About 12-14 to 12-16 (estimated): p1A writes DONE.json.** The post-passes cpl, L4, cpf2 and ax follow in
  sequence: 125–240 CPU-h, done about 12-16 to 12-20 (estimated).
- **After the post-passes:** K₃ per row, 𝔰₁^Ξ, E, F and G sized to S5's margin (C3), H, then hbind bind and check.
  [R-SCOPE-W: Read K₃ only with DONE.json `complete` and no hot leaf. Its value decides whether C3 stands.]
- **The re-pin of (1, D_A) alone** (C4), on the front row chosen by S5's margin (C2). B's are held against the
  targets, row 1a is entered, and (1, D_A) is certified.
- **Then D*,** if the author keeps the gate:
  - (2, D*) first, the cheaper of the two (251 against 411 core-h, I-RULE, provisional).
  - Each case runs N_Ray, then the production in segments small enough for the disk, pushed and deleted per segment
    as on 12-11.
  - Then the jets pass and post-passes, S5 with the data checks, E, F and G, H, and the re-pin of that case.

**The critical path** is p1A to DONE, the post-passes, E, F and G, H, the re-pin. S5 and the data checks run beside
the post-passes. Calendar for (1, D_A) by branch (estimated):

| SCOPE-P's answer | (1, D_A) certified | remaining CPU-h for (1, D_A) |
|---|---|---|
| E affordable (a few hundred CPU-h), with C2–C3 | about 12-21 to 12-31 | 180–2,100 + E, central about 650 + E |
| E affordable, without C2–C3 (G and F refined to the float) | central about late January; up to months | central about 3,650 + E; up to 100,000 |
| E not affordable | not on this route | the computation stops after S5 (30–125) and the post-passes already running |

**Total remaining for the three cases** (estimated, excluding E):

- With C1–C10: about 1,600–9,200 CPU-h, central about 3,750. At 96 CPU-h a day that is about 17–96 days, central
  about 39. [R-SCOPE-W: Conditional on C3 holding in all three cases.]
- As now planned: central about 13,000 CPU-h, about 135 days. That figure scales WP-PROV's (1, D_A) estimate for F
  and G to D*, which is an assumption.

These rest on WP-D's FLOAT cost model (within a factor of two), I-RULE's provisional production costs, RIG-LIE2's
cover costs, WP-L4's and WP-CPF2's costs, and WP-PROV's refinement estimates. The widest single uncertainty is G's
refinement, which C2 and C3 aim to remove.

## 5. Proposed changes (Q5)

Each change gives what changes, what it saves, the evidence, the risk, and who decides. "Coordinator" means it can be
made under the existing decisions. "Author" means it needs the author.

**C1. Run S5 on (1, D_A), with the data checks, as soon as cores free (s1C_r's end), before the re-pin.**
- **Saving.** No CPU. It moves the certificate margins about 1–2 weeks earlier, from after H to beside the post-passes
  (estimated), and makes C2 and C3 decidable.
- **Evidence.** The certificates depend on ĝ and μ only (PROVED, eq:appc-certificate). If μ moves at the re-pin,
  B^Ξ = max μ^(|α|/2) B is re-formed from the same B's by arithmetic.
- **Risk.** S5's memory (B-SOLV's cert3 reached 11.6 GB) beside p1A's two 1.2–1.5 GB workers. Run it alone on its
  two cores. [R-SCOPE-W: Also a rerun, if the targets fall below its tail tolerance (review M1, M2, m6).]
- **Decides.** Coordinator. It reorders "Next, in order".

**C2. Choose the re-pinned row on the (f, ϱ_t) front by S5's measured margins, not by max-min.**
- **Saving.** In D_A, ϱ_t gains 0.93 decade at f −0.05 and 1.16 at f −0.10 (PREFLIGHT front table, FLOAT) [R-SCOPE-W:
  from the same-floor row in C7p; 0.89 and 1.03 in RC7cr; from the adopted rule row, 1.58 and 1.72]. R-PREFLIGHT gives
  the (2,1) margin as 0.78 [0.51] at the rule row against 2.36 [2.09] and 2.50 [2.23] at f −0.05 and −0.10 (FLOAT). f
  keeps about 7 decades (~~FLOAT~~ [R-SCOPE-W: estimated]).
- **What the gain absorbs.** In D_A the closing binds (COMB27, 0.011 away; FLOAT), so a rise in S_F passes one for one
  into ε^♯ and hence into both targets (deduced from eq:appc-budgets). ~~The gain absorbs the level-0 rise of 1.127
  decades in S_F and 0.393 in W (computed, WP-PROV).~~ [R-SCOPE-W: "One for one" is contradicted by WP-PROV's H run:
  both pins fell 0.86, not 1.13, because S_F enters through the sum c_S. The figures are FLOAT and come from element
  (1,1) only. On them the (2,1) margin is about −0.35 at the rule row and 1.2–1.4 at the front, so the front is needed.
  Absorption of the full loss is not established until the other elements are served and K₃ is read (review M1, M2).]
- **In D*.** The front gives +0.71 to +1.0 at (1, D*) and +0.52 to +0.82 at (2, D*) for −0.05 to −0.10 of f (FLOAT).
  PREFLIGHT gives the p back to 55–56 and 58–59. The f side in D* is unmeasured, because no Λ₄ exists there.
- **Evidence.** Admissibility is PROVED: lem:appc-closing holds for any s_ℵ ∈ (0, 1) and any r_ℵ [R-SCOPE-W: ∈ (0, 1 −
  max ϑ); each row's θ and x are H's check]. The text changes only in its data.
- **Risk.** The printed targets move further from A-APPC4's pins: f down by up to 0.1 decade plus the proved losses.
  [R-SCOPE-W: The margins use P-RES2's layout-A 2𝒢^ρ. p1A's values at (1,1) and (1,2) are 0.80 and 0.72 decade larger,
  and (2,1)'s is still running. So S5's margin must use p1A's values, and the binding element may change.]
- **Decides.** Coordinator. The rule-row choice was the coordinator's 12-12 decision under D1. Tell the author, since
  the printed targets change.

**C3. Size F's and G's refinement to the margin S5 measures, not to the evaluator's float.** This follows from C1 and
C2.
- **The stopping rule.** Refine until H's bound passes every certificate with a stated margin, for example 0.3
  decade.
- **Saving in (1, D_A).** If S5 confirms a (2,1) margin of about 2.2–2.5 decades at f −0.10, the level-0 loss leaves
  about 1.1–1.4 decades (FLOAT) [R-SCOPE-W: On the record's figures, 2.09–2.23 − 0.86 ≈ 1.2–1.4. That is partial (one
  element of four) and before K₃: a lower bound of the loss, not the whole]. Then:
  - G's loop goes from central 3,000 CPU-h (30–100,000) to 0–1,200: none, or one level of the cells that matter.
  - F's goes from central 350 (15–3,000) to 0–350 (estimated).
  - Saving: about 2,000–3,000 CPU-h central, or 20–30 days at 96 CPU-h a day (estimated).
- **Saving in D*.** G has 0.7–1.0 decade of slack (COMB27, FLOAT). F binds through 𝔨_rec one for one, so F's
  precision still matters there.
- **Evidence.** Estimated. It depends on S5's number and on SCOPE-P's route [R-SCOPE-W: and on the full proved inputs
  and on K₃ (review M1, M2)]. If SCOPE-P makes G cheap anyway, the saving shrinks to what that route costs.
- **Risk.** A refinement sized to one margin must be redone if the targets later move. That is R-T-87's rule: one run
  of H per case.
- **Decides.** Coordinator, with SCOPE-P.

**C4. Split the re-pin by case.** Enter (1, D_A)'s numbers when its H run and its S5 pass; enter D* later, each from
its own run.
- **Saving.** No CPU. The author's gate is decided weeks earlier.
- **Evidence.** Deduced: lem:appc-closing per case; R-T-87's one-run rule holds within a case.
- **Risk.** The text shows one certified row and two pending ones for a while.
- **Decides.** Coordinator. SCOPE-R's D1 "once" is per set of figures. Tell the author.

**C5. Merge Appendix C's text now with its computational markers open.** Resolve Placement 3a as the
certified-mismatch branch the text already takes. Enter (1, D_A)'s spot values from digests.txt now.
- **Saving.** It takes the merge, its reader pass and the crosswalk off the critical path. About 1–2 days at the end
  (estimated).
- **Evidence.** The text is reader-confirmed (R-A-APPC4 0M). No new mathematics is added. [R-SCOPE-W: Add pending
  markers for the η₀ and δ_w certificates and for (X) and (T), which the appendix does not carry (review M3, M4).]
- **Risk.** PAPER.md carries pending markers until the numbers land. Lint flags 11 lines in the merged text
  (computed). Decision 12-04 keeps the targets marker open until then.
- **Decides.** Coordinator (the usual merge after a reading). Tell the author.

**C6. Skip s1C_r's post-processing and the reference v-strip check against ϱ_t.** Keep only its checkpoint and logs.
The run itself is untouched.
- **Saving.** 8–15 CPU-h and about a day of two cores at memory peaks to 11.6 GB, plus the disk of the tables
  (estimated).
- **Evidence.** The production's own certificates decide the strip (STATUS, earlier record).
- **Risk.** Losing an independent reference check that the proof does not use.
- **Decides.** Coordinator. The decision of 12-05 keeps the run's share, not its post-processing. Tell the author.

**C7. Do not start the D* reference reruns or the D* pilots. Choose p after each production from its own
certificates.**
- **Saving.** The references are about 28 h on two cores each, about 110 core-h together. The pilots are 36–66 core-h
  plus 2–4 h of post-processing. That is about 150–180 core-h and 2–3 days of four cores in all (estimated).
- **Evidence.** p enters only in eq:appc-rule-z (deduced from sec:appc-rule). The pilots cannot see u* (PROD-PREP).
- **Risk.** There is no early warning on M or the counts near u = −10. A failed production costs 251 or 411 core-h
  (I-RULE, provisional). S5 on (1, D_A) at M = 184, layout B, gives the near-u = −10 evidence for seed 1. The
  production checks its own defects per cell. [R-SCOPE-W: It also drops I-RULE's segment criterion of agreement with the
  quad-double reference where it covers. That is not a proof-path criterion. Choosing p after the production costs one
  S5 per candidate p.]
- **Decides.** Author. It removes a planned cross-check and concerns D*, beyond the gate.

**C8. Reclaim the checkpoint clone's 3.87 GiB of loose objects before s1C_r's end. Plan D*'s disk.** [R-SCOPE-W: The
reclaim is done: 8,930 MB free at 00:2x UTC 12-13.]
- **Saving.** It avoids an out-of-space failure at s1C_r's final write (about 4 GB against 4.5 GB free). That failure
  could also stop p1A's writes.
- **Evidence.** Computed: `git count-objects` gives 3.87 GiB loose. The remote branch is at cbc0bcb, which is the
  clone's HEAD.
- **D*.** (1, D*)'s first segment as the rule cuts it (columns 0–31 × 30 rows, 960 cells at about 1.43× the nodes per
  cell) needs about 8–11 GB at peak (estimated from (1, D_A)'s 3.9 GB for 480 cells). Run it in smaller pieces
  (I-RULE: segmenting does not change the output) and push and delete per piece. [R-SCOPE-W: Split the execution by
  resume. Moving segment boundaries changes the parameters, and the equal-M resampling may change the integers. Plan
  room for assembly too: every element file at once, 7.5 GB for (1, D*) at G0k's parameters (I-RULE), more at today's
  M.]
- **Risk.** None for the proof. Pushes need the clone, or a fresh shallow one.
- **Decides.** Coordinator, under the decision of 12-11. It is urgent: before about 12-14 18:00 UTC.

**C9. Treat (2, D_A) as covered by (2, D*), and close W-L2's (2, D_A) leftovers.** Optionally drop App C's (2, D_A)
parameter sentence (M = 168, p = 55; line 823) and its target sentence (line 1281).
- **Saving.** The W-L2 leftovers (small) and the reader's burden. No (2, D_A) run was planned.
- **Evidence.** The text already says (2, D*)'s approximant serves on D_A (line 18). The restriction is deduced (Q2(c)).
- **Risk.** None, if item 10 states the result on D^κ.
- **Decides.** Coordinator for the leftovers. Author for deleting the sentences, which is a text change that removes
  no hypothesis.

**C10. Add three items to the outstanding list.** [R-SCOPE-W: Four; (d) is added.]
- (a) **The data checks** η₀ ≤ η₀^♯ and δ_w ≤ ε^♯ per case. η₀ and δ_w are formed from the derivatives of G^♯ − ĝ on
  N of order at most 4, and 5 in the 𝔟 terms (def:tl5-hf4-constants). WPH §8 [R-SCOPE-W: §2.6 l.355–357 and §6] items
  4–5 leave them to WP-I [R-SCOPE-W: δ_w to the data]. Estimated 5–30 CPU-h per case plus a tool. ~~On N₀ the
  computation is exact (ĝ − seed = (v − 1/2)⁴ × polynomial).~~ [R-SCOPE-W: On N₀ it is not exact. η₀ and δ_w are of g −
  ĝ, and g's v-derivatives of orders 4 to N + 1 on N₀ are the development's, fixed by the transport hierarchy
  (lem:tl5-xt-seed-jets (b); Placement 3a). A validated enclosure is needed there, as on N₁; cost not estimated.] On N₁
  it depends on what G^♯ is.
- (b) **The continuation statement:** a new theorem or corollary in sec:tl5-beyond; rem:tl5-beyond ("no existence is
  claimed beyond the strip"); the last sentence of rem:tl5-hfaleph-what; chapter 01's sentence (App C Placement
  item 3). Possibly the abstract and thm:ten-l5. Text, 1–3 pages and a reader (estimated).
- (c) **If the double-null form is claimed, thm:tl5-dn's hypotheses for each ĝ.** Not costed.
- (d) [R-SCOPE-W: added] **The first-stage conditions (X) and (T) for each ĝ** (thm:tl5-xt (c): 2ε₀ + 4.996 (v* − 1/2)
  e^(K̄₁(v* − 1/2)) ε₁ < κ_m, with ε₀ and ε₁ on N₁ from lem:tl5-xt-gauge (c)). Without them G^♯ is not wave-gauge data
  (cor:tl5-wg-data-first-stage), and thm:tl5-hf does not apply. ε₁ needs the development's first transverse derivatives
  on N₁, from the same producer as (a). Not costed; likely small.
- **Saving.** Negative: this is scope added. Without these items, the certified numbers prove nothing in the paper.
- **Decides.** Coordinator for (a) [R-SCOPE-W: and (d)]. Author for the scope of (b) and (c).

**C11. Drop P-GRD21 from the outstanding list.** It stays in the record as held.
- **Saving.** Its code and its reading.
- **Evidence.** Its gain is at most +0.025 (computed, P-GRD21), against the front lever of 0.9–1.2 decades (FLOAT).
- **Decides.** Coordinator. It is already held by decision.

**C12. Check whether cpl, L4 and cpf2 can run as concurrent passes on p1A's store, on the cores s1C_r frees,** rather
than in sequence.
- **Saving.** Up to 1–2 days of the post-passes' 2.6–5 days of wall time (estimated).
- **Evidence.** None yet. It depends on wpd.py's claim scheme and the sidecars' independence, which I did not read.
  [R-SCOPE-W: Read:
  - claim() is an atomic os.mkdir (wpd.py l.595–599), so any number of workers is safe;
  - `wpd_run.sh start RUN [NW]` refuses while workers are alive, so adding workers means a stop and resume;
  - cpl and cpf2 run as addq, one serial process with an unlocked read-modify-write of config.json (R-WP-CPL M3), and
    the confirmed recipes require each to run alone after DONE;
  - L4 is claimable after the coupling addq (WP-L4).
  Concurrency needs staggered registrations and the readers' confirmation.]
- **Risk.** Store write conflicts.
- **Decides.** Coordinator, after a check by the authors of the sidecars.

**No change to the mathematics of the text is proposed.**

- C2 and C4 change only the data the text enters. Their admissibility is PROVED by lem:appc-closing.
- C5 merges reader-confirmed text.
- C9's deletion removes a defined but uncertified case and no hypothesis.
- C10(b) is new text to be written and read. It is not proved here.

## 6. What is left open

1. **SCOPE-P's answer on E.** Whether E is affordable decides whether (1, D_A) can be certified on this route. Their
   answer on F and G decides how much C3 saves.
2. **S5's measured margins on (1, D_A).** The (2,1) margin at the front row decides C2 and C3. Until it is measured,
   the 2.2–2.5 decades are FLOAT. [R-SCOPE-W: They are also partial: 1.2–1.4 after the one-element proved loss, before
   K₃.]
3. **What G^♯ is on N₁, and so whether the data check there needs a validated ODE bound** (item 9). [R-SCOPE-W: On N₀ it
   does in any case (review M3).]
4. **Whether the continuation statement concludes on the background or on ĝ, and whether it claims the double-null
   form** (items 10, 11). The coverage of D_A by D* depends on the first. thm:tl5-dn's hypotheses depend on the
   second.
5. **Whether the option ∘ is admissible in products** (the Π fallback for D*).
6. **Whether wpd.py takes more than two workers** for the post-passes (C12, Q2(a)). [R-SCOPE-W: Answered: yes, after a
   stop and resume; see C12.]
7. **Whether the rule's implementation refuses on every condition rem:appc-rule-defined names** (parameters marker).
8. **Every cost figure on D*.** All are estimated. The jets pass near u* and the disk are the least certain.
9. **The five unchecked literature entries, and the page range of Berz–Makino,** in §3. [R-SCOPE-W: Closed: all
   confirmed.]
10. [R-SCOPE-W: added] **K₃ from p1A**, read only with DONE.json `complete` and refine.log's last `hot` empty. It
    decides 𝔰₁, and so whether C2's front absorbs the proved loss and whether C3 saves anything (R-WP-PROV M3).
