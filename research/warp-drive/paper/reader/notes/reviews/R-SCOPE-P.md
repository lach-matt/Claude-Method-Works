# R-SCOPE-P: review of SCOPE-P (routes to proved inputs for E, F and G at (1, D_A))

S = the scratchpad. Written 2026-12-13 between 00:56 and 01:46 UTC (clock read with `date -u` each time).
Notes are in S/rscopep/NOTES.md. No repository file was edited and nothing was committed. Nothing under S/wpdp/ or
S/bsolv/ was written, run or signalled. Of p1A I listed files and copied complete chunks (each .npz whose sha256 equals
its .sha256, checked again after the copy) into S/rscopep/. Every job ran alone, the F runs under SCOPE-P's own `job.sh`
wrapper and h.py with the same settings (autogroup 10, oom_score_adj 800, nice 19, one thread, a free-memory check above
4,000 MB, a timeout).

**Report reviewed.** S/reader/reports/SCOPE-P.md, 872 lines, md5 dabcc99f8586623e8c686d44377eaf63. Line numbers
below are the report's. A fixed copy is at S/rscopep/SCOPE-P.fixed.md (md5 b6a2bc16c7de42c503d414cdad71fdf8), with every
change marked [R-SCOPE-P].

**Sources read, md5 first eight digits.** In the repository (HEAD f98db6ec): proofs/P-APPC2.md a0e95774,
chapters/87-ten-l5.md 102eaeba, notes/DECISIONS.md 60624acf, notes/reports/SCOPE-W.md and notes/reviews/R-SCOPE-W.md
(SCOPE-W's fixed copy S/rscopew/SCOPE-W.fixed.md 5f2db945). In S/reader/: R-WP-PROV 40d91d82 and WP-PROV, WPE-K,
W-L2, WPH, WP-GF, RIG-LIE2, PREFLIGHT, R-PREFLIGHT, SCOPE-R, WP-D, WP-CPL, WP-CPF with R-WP-CPF, WP-CPF2, WP-AX, WP-L4,
WPP. Code: S/wpdp/wpd.py 15288c29 (read only), S/rwph/code_fix/wph/h.py f9c4165b, S/wpprov/vendor/k3b.py, SCOPE-P's
copy S/scopep/w (copied to S/rscopep/w).

**Labels** are the report's: PROVED, computed, FLOAT, estimated.

## Verdict

**CONFIRMED WITH THE FIXED COPY.**

What holds, and I checked it: the census of the 46-chunk copy; the measured demand of E (§1.2, §1.3, and §1.4's table,
which I reproduced to the last printed digit from SCOPE-P's own npz); the rate-margin implication (PROVED, and within
def:tl5-hf-rates as written); the vertex bound as a provable lemma (P-F7b's argument, PROVED in WP-CPF and rebuilt by
R-WP-CPF); the arithmetic of E's cost table; W = 12.471568 (rerun here, 12.471567741961694, s_u 0.125 for both
families); the identification of F's deciding cells and of G's lead leaves as hot seam leaves; the m1 inventory; every
md5 in §10; and "no text change". The ranking of the candidates is right.

What does not hold is the plan's single budget and the calendar built on it. Three faults change the plan:

- **K₃ is already fixed well above the case's value, whatever the seam rows do (M1).** Element (2,1), which the copy did
  not reach, has non-hot level-0 leaves up to k3 = 6,788.6. p1A refines only above 21,332.03, so the finished store's
  K₃ at θ = 11/16 is at least 6,788.6, 2.47 times the case's 2,749.65. The rows "Δ𝔰 = 0" in §7.1 cannot occur on any
  route, since RIG-LIE2 already proves K₃ ≥ 3,791.25, and M1's remedy "retol to about 2,600 in the strip" is below that
  proved floor. The lever that exists is wpd.py's own `retol 0.08`, over the whole cover, which no plan schedules.
- **The single budget (§7.1) misroutes three terms (M2).** ΔS uses the outer face alone where S_F is the sum of the two
  faces; S_M's share is taken from a selftest's synthetic row; and K₃ is routed through ε_* with W, while the measured
  cost of K₃ lands on ϱ, which is what element (2,1)'s margin is. Its base, 0.964, is one row's (the present pin's leaf
  on WPE's evaluator), not the row SCOPE-W's corrected plan uses, which S5's margin picks on PREFLIGHT's front.
- **The plan omits S5 and over-books the cores (M3).** SCOPE-W's corrected plan runs S5 on s1C_r's two cores from about
  14 Dec 19:00–21:00 (30–125 CPU-h, 4–12 GB); SCOPE-P gives the same cores to M3–M5 on 14–16 Dec and starts E at the
  full machine on 17 Dec while the post-passes (125–240 CPU-h, serial addq passes) run to 16–20 Dec. E's run does not
  need s, K₃ or the store, so the fix is to start it earlier, not later.

One estimate is optimistic against the report's own measurement (m1: n_x = 8–16 where its figures support 16–32 at
s = 1.05), which moves E's central cost from about 900 to about 1,100–1,400 CPU-h.

The fixed copy corrects all of these and changes no route.

## Findings

### M (three)

**M1. K₃ and 𝔰₁ (Summary 6, l.88–92; §5 item 6, l.584–592; §6 M1, l.627–637; §7.1, l.693–698; §9 item 1).**

- **What is wrong.**
  1. "The interior's maximum is 2,568" (l.89, 587) holds for elements (1,1) and (1,2) only. On a later copy, chunks
     c00000–c00059 (60 chunks, 1,800 leaves, sha256 checked; S/rscopep/p1Acopy), element (2,1) has 360 leaves: 40 hot
     (its top σ-row, the (2,1)/(2,2) seam, k3 3.3·10⁵–1.85·10⁷) and 320 not. Its non-hot maximum is **6,788.56** at
     L0/1791 (t ∈ [0.539, 0.898], σ ∈ [0.474, 0.684], x ∈ [−0.125, 0]), median 2,309.9. Recomputed by k3b from the
     stored letters it is 6,788.56 at the run's constants (θ 11/16, μ 10⁻⁵, s_b 10⁻⁴) and 6,803.90 at the case row's
     s_flat 3·10⁻⁴. Of (2,1)'s non-hot leaves, 99 exceed the case's K₃ 2,749.65, 42 exceed RIG-LIE2's proved L 3,791.25,
     34 exceed 1.08 L and 7 exceed 5,000. All 1,800 leaves carry may_1A true. (Computed; the k3 upper ends are
     PROVED about p1A's background, as stored.)
  2. p1A's rule is `thr` (config.json `tol`), so it refines only above 21,332.03. These leaves will never be refined
     by it. Whatever level 1 shows for the seam rows, the finished store's K₃ at θ = 11/16 is at least 6,788.6: 2.47
     times the case's value, 0.39 decades on 𝔰₁ at the case's x_z = 0.2. Element (2,2) is unread.
  3. Even before (2,1), K₃ ≥ L = 3,791.25 is PROVED (RIG-LIE2; SCOPE-R's 3,801.29 at the case row's constants), so the
     §7.1 rows with Δ𝔰 = 0 (l.693, 695) describe no reachable state, and the lower end "0.93" of the clean case that
     R-WP-PROV M3 and R-SCOPE-W M2 quote is below the proved floor.
  4. M1's last branch, "one or two more K₃ levels in the strip (retol to about 2,600 there)" (l.636), cannot protect
     𝔰₁: 2,600 is below L, and the leaves that set K₃ once the strip clears are (2,1)'s interior, not the strip.
  5. M1's first branch (l.632–633) reads "less than about fourfold" as "genuinely hot". Fourfold per level is the
     smallest rate that clears the worst leaf (1.85·10⁷ to 21,332, a factor 867 ≈ 4^4.9) by level 5, so slower
     contraction means "does not clear by maxlev", not "hot inside". A point evaluation of k3 inside the strip (as
     RIG-LIE2 evaluates its points) settles which, directly.
- **What exists and is not scheduled.** wpd.py's `retol` (lines 736–750) is built for this step: "set a new refinement
  rule on a run (e.g. after the threshold rule finished, tol 0.08)", with LREF['1A'] = 3,791.25, so it refines every
  leaf of every level above 4,094.6 over the whole cover (WP-D §3.3). WP-D §5.4's model put such a pass at 257–394 core-h
  of letters for seed 1, which WP-D itself says overstates it (l.279). The measured counts suggest far less (34 (2,1)
  leaves above 1.08 L at level 0, plus (2,2)'s and whatever the cleared seam leaves leave above it), but the new leaves
  also need the post-passes (cpl, cpf2, L4, CF, ax: 130–190 CPU-s per cell from WP-AX, WP-CPF2 and WP-L4) unless the
  provider accepts the parent's records for them. Neither wpd_run.sh, SCOPE-P nor SCOPE-W's corrected plan calls it.
- **What it costs the margin.** SCOPE-R's k3run, COMB27's evaluator with K₃ floored and x re-chosen, measured the cost:
  K₃ × 1.382 moved ϱ by −0.0945 and f by −0.0010 at (1, D_A) (x 0.2 → 0.3, 𝔰₁ up to 1.2626·10⁻⁴); K₃ × 1.235 at
  (1, D*) moved ϱ by −0.147. So K₃ costs ϱ, after the x re-choice, at roughly 0.7–1.6 decades per decade of K₃. For
  × 2.47 that is about 0.26–0.63 decades of ϱ (estimated, by those two slopes), against element (2,1)'s ϱ-margin.
- **Fix.** In the fixed copy: replace "the interior's maximum is 2,568" by the per-element figures; strike the Δ𝔰 = 0
  rows; replace M1's "retol to about 2,600" by a decision at DONE (thr) between `wpd.py retol 0.08` (with its post-pass
  cost) and keeping K₃ ≈ 6,800 with x re-chosen (an evaluator run as SCOPE-R's, minutes); add a free read of K₃ from
  every complete chunk, all four elements, at each candidate row's θ (k3b from the stored letters, as above); and add
  the point-value check to M1. The decision belongs to WP-D and H; it must be taken before the post-passes start, or
  the post-passes extended to the new leaves.

**M2. The single budget (Summary 6, l.72–92; §3, l.414–415; §4, l.478–485; §7.1, l.677–707).**

- **What is wrong.**
  1. *ΔS is not the face sum.* S_F = μ^(−N/2)(outer + inner) (87:4619): a sum. "S_F rises 1.60 decades (outer)"
     (l.65, 481) and "G's ΔS ≈ 1.6" (l.697) take the outer face alone. From gconc's own figures (stub 14.5632 and
     14.9518; store hybrid 16.1617 and 15.8591) the sum rises **1.237** decades.
  2. *S_M's share is a selftest's.* "S_M is 62 % … (WPH's dropped-S_M test moves the chain 0.419 decades)" (l.480) is
     h_selftest's planted row (S_F 2.7·10¹³, S_M 4.39·10¹³; WPH l.401). At (1, D_A)'s row θ = 0.6875, x_z = 0.2
     (1DA_form_cr1.json, the present pin's leaf) S_F = 4.296·10¹³ and S_M = 4.393·10¹³: S_M is **50.6 %**. So the
     seam-hot ΔS in log(S_F + S_M) is log₁₀(0.494·17.25 + 0.506) = **0.96**, not "at least about 1.0" from the outer
     face, and the seam-hot row of §7.1 is about −0.1 at s = 1.05 by the report's own formula, not −0.7. h.py itself
     (R-WPH's f9c4165b on h_conv copies of 1DA_form_cr1.json, `h/hruns.sh`, FLOAT, 0.7 CPU-s) prices the face sum's rise
     of 1.237 at ϱ_t −0.96 (−20.47 → −21.43; f −20.62 → −21.58), against −1.31 for the outer face alone, and gives the
     same −0.96 with W held at the stub: while the seam rows are hot the closing branch binds and W does not matter. On
     h.py's figure the seam-hot row is about −0.2 at s = 1.05, before K₃. With S_F unchanged, W +0.543 alone costs ϱ_t
     0.29 and f 0.50 and moves the pick to θ = 0.625, so "a rise ΔW costs about ΔW in the pins" (l.414) overstates W's
     cost in ϱ at this row by about half.
  3. *K₃ is routed through the wrong path.* The formula carries Δ𝔰 only beside ΔW in ε_* (l.76, 681). The targets
     carry 𝔰₁ in three places (eq:appc-budgets: ε^♯'s second term, η₀^♯ = min(𝔰₁/2, …), ϱ^♯'s third term), and K₃ also
     moves x and the constants formed with it. SCOPE-R's measurement shows the net effect on ϱ, not on f, and element
     (2,1)'s margin is a ϱ-margin (ϱ_21 = ϱ_t/10^2.187 against B₃; R-PREFLIGHT). R-SCOPE-W M2 makes the same point
     for SCOPE-W.
  4. *The base is one row's.* 0.964 (l.74, 683) is W-L2's joint run at the present pin's leaf (θ 0.6875, 𝔵 0.2) on
     V0x. At RC7cr's rule row (θ 0.75) W-L2 has 0.41 on the evaluator's rates and 0.21 on WPE's depth-2 rates (V0x
     not run); R-PREFLIGHT has 0.51 at the rule row, 1.20 at the same-floor row and 2.09–2.23 on the front, all with
     the allowance. SCOPE-W's corrected plan picks the row on the front from S5's margin. The budget's every figure
     moves with the row.
  5. *The gap is the XSC row's.* 0.094 = 0.1051 − 0.011 is the evaluator's XSC rule row (W-L2 l.362). At V0x's
     present-pin row W is 11.334442, +0.0736 over the record, so the gap there is about 0.06.
- **What it changes.** §7.1's table cannot set s. Its corrected seam-hot figure is about −0.1 by the formula and −0.2 by
  h.py (not −0.7), so G alone no longer "takes the whole margin" by a wide gap; and every row loses the K₃ cost of M1
  (about 0.26–0.63 decades of ϱ at K₃ ≥ 6,788.6, estimated) unless `retol 0.08` brings K₃ near L. At the present pin's
  leaf with F at level 0 (ΔW 0.55–0.65, which h.py prices at about 0.3 decades of ϱ_t), s = 1.05 leaves about −0.2 to
  +0.2; with a continuous or constant s_u (ΔW 0.01–0.11, §F below) and the seams cleared, s = 1.05 leaves about 0.0–0.5
  (estimated). On SCOPE-W's front rows the base is 1.1–1.3 decades larger, which is what makes s = 1.10 plausible.
- **Fix.** Keep the formula as a first-order guide, with ΔS defined as the rise of log₁₀(S_F,outer + S_F,inner + S_M),
  S_M's share 50.6 % at the row, the K₃ term on ϱ, the gap about 0.06 for V0x, and the base read at the row S5's
  margin picks. Say plainly that s is chosen by H's code at that row with the final K₃, W and S_F (task 7 already says
  m is recomputed by H's code; the fixed copy makes the table subordinate to it). The fixed copy rewrites §7.1's table.

**M3. The plan and calendar against SCOPE-W's corrected plan (§7.2–7.4, l.709–780; Summary 7, l.94–104).**

- **What is wrong.**
  1. *S5 is missing.* SCOPE-W's corrected plan (R-SCOPE-W M1, M2; fixed copy §0, §4) runs S5 before the re-pin, on
     s1C_r's two cores from about 14 Dec 19:00–21:00, 30–125 CPU-h, needing 4–12 GB; its margin chooses the re-pin
     row on PREFLIGHT's front, and E, F and G are sized to that row. SCOPE-P's §7.4 gives "the two cores s1C_r frees"
     on 14–16 Dec to M3–M5 (l.766) and never mentions S5.
  2. *The post-passes are under-costed.* "about 100 CPU-h" by about 16 Dec (l.766) against SCOPE-W's corrected 125–240
     CPU-h, done about 16–20 Dec, with cpl and cpf2 serial addq passes (R-SCOPE-W m8, C12).
  3. *E cannot have the full machine from 17 Dec.* "E's run, central 900 CPU-h at about 90 CPU-h a day" from 17 Dec
     (l.768) overlaps the post-passes (to 16–20 Dec) and S5 (to 15–17 Dec at two cores).
  4. *E waits for nothing it needs.* §7.3 task 8 runs E after task 7 (F, G, 𝔰₁ and s). But E's route (b) encloses the
     background on E's own cells; it reads neither the store nor K₃, and λ_P(s) = λ_P(1)/s exactly (§1.4). The
     enclosures can be computed once tasks 1–2 pass review and cores are free; only R2 at V0x·s and the split pass wait
     for s.
- **Fix.** Insert S5 (SCOPE-W's row 5) and the K₃ decision of M1 into §7.3–7.4; move M3–M5 to cores not held by S5
  (M4 needs the owner's level writer in any case, m4); start E's enclosures as soon as tasks 1–2 pass and a core is
  free, with s, R2 and splits after H's code has chosen the row and s; re-cost the calendar with the post-passes at
  125–240 CPU-h. Corrected figures below.

### m (six)

**m1. n_x for the fine tier (l.38, 280–281, 302–305, 544; E's cost table l.313–318; §9 item 2).** The report's own
`aniso.py` figures: at x half-width 2⁻⁴ (16 pieces) and (t, σ) half-width 2⁻¹⁰, B_0_3's vertex bound is 1.04 % over the
largest near-point value; at (t, σ) 2⁻⁸ and x 2⁻⁴ (box K, about a median cell with 16 pieces) it is 2.06 % over
max(centre, x-face near-points), a lower bound on the box's true maximum (computed from aniso_1A.json and vert_1A.json).
The fine-tier budget at s = 1.05 is 1 % (§1.4). So 8 pieces is not supported by any figure, and 16 is marginal.
**Fix:** n_x = 16–32 at s = 1.05 (or 16 at s = 1.10 with the fine tier at 2 %). E becomes 390–4,100 CPU-h, central
about 1,400 at s = 1.05 (20,000 × 24 × 8 CPU-s fine, 357 coarse) or about 1,070 at s = 1.10 (n_x 16). M5 still settles
it, and the split pass absorbs failures either way.

**m2. S_M's share and the dropped-S_M figure (l.480).** As M2 item 2: 50.6 % at the row, not 62 %; 0.419 is a planted
selftest row. Fix in the fixed copy.

**m3. "It is linear in s because W carries e^(φ/2)" (l.216–217).** The cost per 1 % is measured (W-L2 1.0038 → 0.9638;
WPE-K 0.0365 for f and ϱ alike), but W-L2's WPE depth-2 leaf, where the closing binds, pays the same 0.04 (1.2038 →
1.1638). The e^(φ/2) enters the targets' face weights (f_ij = f e^(φ_ij/2), eq:appc-target) as well as W. Fix: "because
φ is linear in the rates and every target and W carry e^(φ/2)".

**m4. M4 (l.649–668).** It names R-WP-PROV's fixed planner, which exists (`planner.py --leaf LEV,IDX`), but a named
level also needs the owner's refine-named step, which R-WP-PROV records as not written (§3 step 4; m7, m8: inside
wpd.py it would move the md5 the provider pins for L4, so it must be a separate program importing wpd's
`write_level`). That builder task is in no list. Fix: add it as a builder task ahead of M4 (task 10 in the corrected
order), with its reader's check (wpd.py's md5 unchanged; DONE.json renamed aside, as `retol` does).

**m5. s_u(p): the citation and the cheaper measurement (l.390–397, 433–434, 739–745; Summary 4 l.60–62, 8 l.107).**
lem:tl5-hfpi-c1 (87:10882) does take 𝔲₁ as "a positive continuous function on D̄". The stronger statement is
lem:tl5-hfxi-choices (87:10307): the weights are used only through point values and continuity, and functions "fixed
before the constants are evaluated", continuous on D̄ and multilinear on each of finitely many closed cells, are
allowed; (g) of lem:tl5-hfxi-theta (87:10390) carries it to Θ and the remark at 87:11076 to Π. So s_u(p) needs no text
change, provided it is fixed before the final evaluation and is the same in F, G and H. The report calls "W returns to
about the stub's value" estimated and asks what would measure it cheaply: a constant s_u = 2 is itself a positive
continuous function, so one F run with the scan replaced by 2 (WPF's docstring: any s_u is valid) measures it in 200
CPU-s. Run here (`runF.sh B46su2 p1Acopy46 2`, 170 CPU-s, 438 MB): W = 11.928497971430534 at s_u = 2 on the 46-chunk
copy, the stub's 11.928498 to every printed digit, at the same cell as the scan's 12.471568 (box t ∈ [−0.0539, −0.0234],
σ ∈ [0.875, 0.9375], x ∈ [0.8125, 0.875]; the entry there falls 3.49-fold, W's factor). So "W returns to about the stub"
is measured at level 0 on that copy, for a constant. The price moves to the seam cells: C₁^Π's cell-over-node ratio at
the 645 evaluator nodes rises from at most 1.99 (40 nodes above 1) at 0.125 to 6.85 (160 above 1) at 2, and G's adapter
and H, which must read the same 𝔲₁, see that while the seam rows stay hot. A constant chosen by W on the full store is
therefore the cheapest route for F; s_u(p) is the fallback if the seam rows stay hot and G needs the small value there.
**Fix:** cite lem:tl5-hfxi-choices beside lem:tl5-hfpi-c1, and replace "estimated" by this measurement (Summary 4, §3,
§9 item 6 in the fixed copy).

**m6. The p1A clock and the post-pass figure (l.618–622, 766).** "about one chunk every 11.5 minutes, so level 0 ends
about 08:30 UTC on 13 Dec": the chunk times give 9.3 minutes per chunk from c00050 (23:44:55) to c00060 (01:17:56), so
level 0 ends about 06:30–07:00 (estimated); level 1 about 18:00–20:00 stands. The post-pass figure is M3 item 2.

### n (seven)

- **n1** (l.130). "The sum of the upper-end elasticities over λ runs from 1.00 to 1.33 (median 1.21)" is ebud.py's
  group sum, couplings included. ebud2's per-name sum over the ten B entries and √c Ω̂³ is 1.00000–1.00002 at every
  cell (degree-one homogeneity), so the sentence belongs to ebud, not ebud2.
- **n2** (m1 table, l.501–502). 𝔣₂^o, 𝔣₂^i and the fallback 𝔣₂ = 2Ω̂(1 + 1/z̲ + 1/c)^(1/2) carry Ω̂, which the table
  does not list among their inputs. "The worse branch" where undecided is 𝔣₂ (≥ both, 87:6398), which is valid.
- **n3** (l.415, 478, 485). 0.094 is the XSC row's gap; about 0.06 at V0x (M2 item 5).
- **n4** (l.366). W's cell is "307th by entry alone": not rechecked; the rest of §3's F figures were reproduced
  (W, s_u, Σ^Π 70.0 %, ϖ′ served at 7,607 cells, 42,625 missing-leaf refusals).
- **n5** (§3, F). WPF also reads 𝔰₁ and 𝔵^ψ = x R₂₂ from the case; both move with K₃ and the x re-choice. The effect
  on W is small (𝔵^ψ ≈ 6.6·10⁻⁴, 𝔰₁ ≈ 10⁻⁴), but F must be re-run with the final pair (one consistent set).
- **n6** (l.96–99, 7.3 item 3). "Read p1A's level 1 … free" holds for the seam rows; for K₃ the free read is every
  complete chunk now (M1), not only level 1.
- **n7** (§10). All 27 md5s in the table match the files.

## What was checked and holds

- **Census and hot set (§1.6, §5 item 6, §4).** On the 46-chunk copy (identical to SCOPE-P's, `diff` clean):
  1,400 leaves, 160 hot, k3 42,623.5–18,475,972.6, non-hot maximum 2,568.33, median 1,383.1; hot = the σ-row each side
  of the (1,1)/(1,2) seam. G's lead leaves L0/352–359, 712–719, 1008–1015, 1368–1375 are hot (9.7·10⁵–1.85·10⁷), the
  cool neighbours 1016–1023 and 1376–1383 are 1,790–2,570, and 936–943, 1296–1303 are 1.1·10⁵–8.9·10⁵, as stated.
- **E's demand (§1.2–1.4).** The tightest-tenth shares (B_0_3 0.875 / 0.901, E_o,0 0.458 / 0.552, E_i,3 0.514 /
  0.539, B_3_3 0.082, √c Ω̂³ 0.036) reproduce from ebud2's npz. "0.44 % … (median 1.06 %)" is the elasticity form
  (1 − λ)/Σe: 0.442 % and 1.056 %. §1.4's table reproduces exactly from ebud's npz in ρ form (δ_c = (s − λ − δ_f R_f)/
  R_c with the fine tier B, O, E and the coarse tier M0, M1p, F0, F1p, H0, H1p), including the 209 infeasible cells at
  s = 1.
- **The rate margin (§1.4, §8).** Admissibility (eq:tl5-hf-admissible, 87:3878–3884) is homogeneous of degree one in
  (a_o, a_i) with ℰ_o, ℰ_i ≥ 0, so s ≥ 1 times admissible continuous rates is admissible; D is linear in the rates and
  𝔐̄ rate-free (WPE-K's scaling remark), so λ_P(s) = λ_P(1)/s exactly. PROVED, no text change.
- **The vertex bound (§5 item 1).** P-F7b is PROVED in WP-CPF (l.214) and rebuilt by R-WP-CPF (l.349); for cpl's
  symmetric blocks λ_max of the affine part is convex, Weyl bounds the rest by ‖hi‖₂. Provable as stated. The 8 CPU-s
  of jets per box is WP-CPL's estimate (l.39, 297).
- **E's cost arithmetic (§2 (b)).** 144 / 533 / 1,543 and 104 / 357 / 1,000 CPU-h, totals 248 / 890 / 2,543.
- **F (§3).** W = 12.471567741961694 on the 46-chunk copy (rerun, 164 CPU-s, 435 MB), s_u 0.125 for both families,
  Σ^Π on 70.0 % of 24,928 cover cells.
- **m1 (§4).** The fifteen names are wpp.py's INPUTS (616559af) plus CP0, CP00; 𝔣₀, 𝔣₁ at 87:5825–5826 and 𝔣₂^o,
  𝔣₂^i at 87:6394–6399 are as stated.
- **Totals (§7.2).** 261 / 2,604 / 914 CPU-h add up; "2,850 with two F levels" is about 2,876.
- **§8's four reasons.** The rate margin is within def:tl5-hf-rates; the budget is planning only; the vertex bound is
  a code lemma; s_u(p) is within lem:tl5-hfpi-c1 and lem:tl5-hfxi-choices. No text change is needed.

## Corrected routes, costs and calendars

All estimated unless marked. "Core-days" assume this machine's four cores and no other agent's jobs; a nice-19 job
gets about a quarter of a core when the four are busy, so the dates are earliest dates.

**E.** Route (b): the vertex bound (task 1), the per-cell driver (task 2), the fine tier on V0x's cells with x in 16
pieces (32 where R2 fails, by the split pass), the coarse tier at (t, σ) half-width 2⁻⁶, R2 at V0x·s with s chosen
by H's code at the row S5's margin picks, failures split by Lemma 3. Cost **390–4,100 CPU-h, central about 1,100
(s = 1.10, n_x 16) to 1,400 (s = 1.05, n_x 24)**. Calendar: builders 13–17 Dec; enclosures start about 17 Dec on the
cores S5 has released, at about two cores until the post-passes end (16–20 Dec), then four; central completion of the
enclosures about 29 Dec–1 Jan, R2 and splits a day after s is known. Optimistic about 24 Dec, pessimistic February.

**F.** Route: measure W at a constant s_u (run B above, W = 11.928498 at s_u = 2, the stub's value); on the full store,
choose the constant s_u by W itself (a scan of W over s_u = 2^k, about eight F runs, under 1 CPU-h) and use s_u(p) only
if no constant decouples the seam cells; then F on the full store with the final 𝔰₁ and x; one named level under the
125–450 (2,1)/(2,2) leaves only if H's code at the chosen row needs it. Cost **0.5–35 CPU-h, central about 1**.
Calendar: the constant-s_u measurement now; F's run within a day of the post-passes (about 17–21 Dec); a named level, if
needed, one more day.

**G.** Route: unchanged: build m1 (3–4 builder-days, with Ω̂ among 𝔣₂'s inputs), G on the full store after the
post-passes, S_F reported as the face sum with S_M; named leaves under the 70–90 arg-max cells only if H's code needs
them. Cost **1–60 CPU-h, central about 3**. Calendar: m1 by about 17 Dec; G's run about 17–21 Dec.

**K₃ (new, shared).** At DONE (thr), about 14 Dec: read K₃ at each candidate row's θ; decide between `wpd.py retol 0.08`
and keeping K₃ with x re-chosen (an evaluator run as SCOPE-R's, minutes). Cost of `retol 0.08`: unmeasured; WP-D's
model gives at most 257–394 core-h of letters, the measured counts suggest tens of CPU-h, plus the post-passes on the
new leaves unless the parent's records are accepted.

**Total** (excluding p1A's own post-passes and S5, which are SCOPE-W's): about **400–4,200 CPU-h, central about
1,100–1,450**, plus the K₃ pass if chosen. **Central completion about 1–5 Jan, optimistic about 24 Dec, pessimistic
February.**

## The builders' tasks, in order

1. **Now, read only:** K₃ from every complete p1A chunk, all four elements, at each candidate row's θ (k3b from the
   stored letters); and the constant-s_u F measurement (done here for s_u = 2, W = 11.928498 at s_u = 2, the stub's
   value).
2. The vertex bound in cpl (B blocks, operator norms, Gram/M). Reader as SCOPE-P's task 1.
3. E's per-cell driver (route (b)). Reader as SCOPE-P's task 2, plus n_x 16 as the default with split on failure.
4. M1 and M2 at p1A's level 1 (read only), with the point-value check of k3 inside the strip.
5. G's m1 adapter and the 𝔣 port (Ω̂ included).
6. s_u for F: a constant chosen by W; s_u(p) only if needed. Reader as SCOPE-P's task 5.
7. **At DONE (thr), before the post-passes:** the K₃ decision (retol 0.08 or x re-chosen), by WP-D and H.
8. **S5 on s1C_r's two cores from about 14 Dec 19:00–21:00** (SCOPE-W's row 5), with the data checks.
9. **E's enclosures, as soon as tasks 2–3 pass and a core is free** (not waiting for s).
10. M3 and M5 on cores S5 does not hold; M4 only once the owner's level writer exists (m4).
11. After the post-passes: F and G on the full store; K₃ per row; S5's margin picks the front row; H's code solves for
    s at that row with the one consistent set (R-T-87 item 15).
12. R2 at V0x·s on E's enclosures, then splits.
13. F's or G's named level, if task 11 calls for it.
14. H's closing chain and the re-pin of (1, D_A) on the one consistent set.

## How SCOPE-P's plan fits SCOPE-W's corrected plan

- **Order.** SCOPE-W's corrected plan runs S5 before the re-pin and picks the row on the front from S5's margin; E, F
  and G are sized to that row. SCOPE-P sizes them to one fixed row (the present pin's leaf) through §7.1. With the
  fixed copy, SCOPE-P's §7.1 becomes a guide and s is chosen at S5's row, so the two plans agree on order: S5 and the
  K₃ read, then the row, then s, then R2.
- **Losses.** SCOPE-W's corrected plan passes the S_F and W losses through a sum that depends on K₃ and 𝔰₁ (R-SCOPE-W
  M1, M2). SCOPE-P's max(ΔW + Δ𝔰, ΔS − gap) is that sum's first-order form at a row where ε_* binds; the fixed copy
  states ΔS as log(S_F,outer + S_F,inner + S_M) and moves the K₃ term to ϱ, which is the same dependency.
- **Two things for SCOPE-W's side.** (i) WP-PROV's H run, which R-SCOPE-W M1 quotes (−0.86), moved S_F by the outer
  face's rise alone (`--dSF 1.1339`); the face sum rose 0.752 there. Rerun here: h.py on the face sum (`--dSF 0.7522`)
  gives ϱ_t −20.99 and f −21.14, a shift of −0.52, not −0.86; with `--dSF 1.1339` it reproduces WP-PROV's −21.33 and
  −21.48. (ii) The clean-case range of 𝔰₁ in R-SCOPE-W M2 (0.93–7.76 times smaller) needs its lower end raised to at
  least 2.47 (fixed x) by M1's (2,1) figure, and to 1.38 at the very least by RIG-LIE2's L.
- **Cores.** The two plans compete for the same cores from 14 Dec; the corrected order is S5 first on s1C_r's cores,
  the post-passes on p1A's, E's enclosures on whatever is free, M3–M5 after S5.

## Runs and files (S/rscopep/)

| job | CPU-s | VmHWM MB | output |
|---|---|---|---|
| F on the 46-chunk copy, default scan (`runF.sh A46`) | 164 | 435 | `w/cons/wpf/out/wpfrun_s1_A_A46.*`, `w/logs/f_A46.log` |
| F on the 46-chunk copy, s_u = 2 (`runF.sh B46su2 … 2`) | 170 | 438 | `w/cons/wpf/out/wpfrun_s1_A_B46su2.*` |
| h.py on h_conv copies of 1DA_form_cr1.json (`h/hruns.sh`) | 0.7 | small | `h/c_*.json`, `h/r_*.json` |
| k3 census and k3b recomputation on the copies | < 20 | < 300 | NOTES.md |
| §1.4 table, shares, n_x figures from SCOPE-P's npz and json | < 5 | < 200 | NOTES.md |

| file (S/rscopep/) | bytes | md5 |
|---|---|---|
| `SCOPE-P.fixed.md` | 74546 | b6a2bc16c7de42c503d414cdad71fdf8 |
| `review_draft.md` | 26862 | e56a1037dff36aa3163df34d9416f2b3 |
| `tools/copychunks.py` | 881 | eb8165a861848231dab38b6b0b79533a |
| `tools/mkfixed.py` | 32899 | 5de78f094927bdb839a015e69000702c |
| `tools/bfill.txt` | 1426 | 301c712c53b31c1cc9a0e78035f724e7 |
| `tools/fillreview.py` | 1790 | 6c7baa7e140407d4c49ff3d4959be40e |
| `tools/fileslist.py` | 1067 | ed7a244c2c81343b8500b781add46fe6 |
| `runF.sh` | 453 | 942b82432339c22405bc0e75f5080b84 |
| `h/hruns.sh` | 742 | 0f1dd46b4291bf234ef0b0cabcb15de9 |
| `h/hruns.out` | 2085 | 1733a7e436a3d957d2c262c5bcf72cff |
| `w/cons/wpf/wpfrun_r.py` | 22628 | bebfd1fb594da2f52c36bb2488ca1a05 |
| `w/logs/f_A46.log` | 4171 | bcb3aa62e498c29ad9872d017e9e3686 |
| `w/logs/f_B46su2.log` | 4250 | 5cf91e855fef91b5ed9003ff5a4b47e6 |
| `w/cons/wpf/out/wpfrun_s1_A_A46.json` | 4533 | a95476745e1ca3321d1867e6a12700fe |
| `w/cons/wpf/out/wpfrun_s1_A_B46su2.json` | 4541 | 66fb5314f16a1b4b0274572e558fc774 |

S/rscopep/ holds 11 MB in all (p1Acopy/ and p1Acopy46/ are the copied chunks, each checked by sha256).
