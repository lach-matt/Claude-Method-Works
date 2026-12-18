# R-SCOPE-W: review of SCOPE-W (the outstanding work of Appendix C, re-evaluated for changes of scope)

S = the scratchpad. Written 2026-12-13 between 00:30 and 00:50 UTC (clock read with `date -u` at 00:29:56). Notes are
in S/rscopew/NOTES.md. No repository file was edited and nothing was committed. Nothing under S/wpdp/ or S/bsolv/ was
written, run or signalled. I listed directories, measured sizes with `du` and `df`, and read logs and the scripts
wpd.py and wpd_run.sh. No job was run on the cores.

**Report reviewed.** S/reader/reports/SCOPE-W.md, 576 lines, md5 7e0dd534913bfe7fc6c2945d2fa93711. The line numbers
below are the report's. A fixed copy is at S/rscopew/SCOPE-W.fixed.md (md5 5f2db945b29d7bffde5ce26e760681dd), with every
change marked [R-SCOPE-W]; 49 changes.

**Sources and their md5s (first eight hex digits) at the time of reading.** In the repository at HEAD 932f31a2:
proofs/P-APPC2.md a0e95774, chapters/87-ten-l5.md 102eaeba, notes/DECISIONS.md 60624acf (the same three as the
report's), and STATUS.md 637f76f6 (the report read f0e86aab at c7a641d0). In S/reader/: WP-PROV 337d70e0, R-WP-PROV
40d91d82, WPH 0f1e74c1, PREFLIGHT bace7eee, R-PREFLIGHT 9f9605e1, COMB27 7c8a8ec4. Also S/wpdp/wpd.py 15288c29 and
S/wpdp/run/wpd_run.sh. I also read B-SOLV's HANDOFF.md, PROD-PREP, I-RULE, WP-L4, WP-CPL with R-WP-CPL, WP-CPF2 with
R-WP-CPF2, SCOPE-R, WP-GF, and, read only through `git show`, the checkpoint branch's handoffs/s1A/accepted_00.md and
scratch/irule/qdref/README.md.

**Labels** are the report's: PROVED, computed, FLOAT, estimated, and "(deduced)" for an argument read from the text.

## Verdict

**CONFIRMED WITH THE FIXED COPY.**

The plan's structure holds, and so do most of its changes: S5 before the re-pin (C1), the re-pin split by case (C4),
the early merge (C5), skipping s1C_r's post-processing (C6), (2, D*) covering (2, D_A) (C9), and dropping P-GRD21
(C11). s1C_r is on no proof path, and p enters the rule only at eq:appc-rule-z. The front lever (C2) is sound as a
mechanism, and it matters more than the report says: on the record's own partial figures, the adopted rule row's (2,1)
margin turns negative once the proved inputs land.

The headline is not established, though. "The gain is the size of the whole loss in the level-0 proved inputs" (M1)
rests on figures from one element of four. It assumes S_F passes one for one, which the record's own H run contradicts,
and it leaves out K₃ and 𝔰₁ (M2). So C3's saving, and with it about 9,000 of the roughly 9,250 CPU-h by which the
report's central total undercuts the present plan, is a forecast that holds only on conditions the report does not
state.

The N₀ half of the data check is not an exact evaluation (M3), and the list of missing obligations lacks the wave-gauge
conditions (X) and (T) (M4). The fixed copy corrects all four and states what would settle each one.

## Findings

### M (four)

**M1. "The gain is the size of the whole loss in the level-0 proved inputs", and "absorbs ... one for one" (l.29–30,
450–452; C3 l.465–469; also §0 l.31–34).**

- **What is wrong.** There are four faults.
  1. 1.127 (S_F) and 0.393 (W) are not the whole loss. They were measured with element (1,1)'s level-0 letters
     only: 10.4 % of G's asks and 17.6 % of F's chart cells. WP-PROV l.442 says: "The remaining three elements are
     not yet written, so the full move may be larger."
  2. They are FLOAT, not computed proved inputs. WP-PROV l.343: "Everything is FLOAT". The other letters are still
     the stub.
  3. "A rise in S_F passes one for one into ε^♯ and hence into both targets" is contradicted by the record's only H
     run on these inputs, WP-PROV l.338–343 (`h_conv --dW 0.3934 --dSF 1.1339`). Both pins fell by 0.86 decade, not
     by 1.13: ϱ_t −20.47 → −21.33 and f −20.62 → −21.48. ε^♯ fell from 1.36·10⁻¹⁶ to 1.88·10⁻¹⁷, a log ratio of
     0.86. The reason is that S_F enters through c_S ≥ S_F^ℵ + S_M^ℵ (eq:appc-split), a sum. W adds nothing while the
     closing binds.
  4. C3's "the level-0 loss leaves about 1.1–1.4 decades" subtracts 1.127 (S_F only) from the margins before
     R-PHI-C's allowance, 2.36 and 2.50. That does not match C2's own "absorbs S_F and W". On the record's numbers the
     right subtraction is 0.86 from the corrected margins 2.09 and 2.23 (R-PREFLIGHT l.599–600). This gives the same
     1.23–1.37 by coincidence, but now as a partial, FLOAT figure, not as the residue of the whole loss.
- **What it changes.** The same subtraction at the other rows gives (2,1) margins of 0.51 − 0.86 = −0.35 at the
  adopted rule row and 1.20 − 0.86 = +0.34 at the same-floor row (R-PREFLIGHT l.596–597; FLOAT, partial). So on the
  record's estimates the front is not optional. With proved inputs, (2,1) fails at the coordinator's adopted row unless
  the front is used or F and G are refined. That strengthens C2. It weakens C3: the margin left for skipping the
  refinement is 1.2–1.4 decades minus whatever the other three elements and K₃ add (M2), and neither has been measured.
- **Fix.** Replace the claim with what the record shows. The one H run on partial proved inputs (element (1,1), FLOAT)
  moved both pins by −0.86. On R-PREFLIGHT's corrected margins that leaves about 1.2–1.4 decades at (2,1) on the front
  rows and about −0.35 at the rule row. The full loss is a lower bound until the other three elements are served and
  K₃ is read. State C3's saving as conditional on S5's margin, the full proved inputs, and K₃ (M2). In the fixed copy:
  §0, C2, C3, and §6 item 2.

**M2. K₃ and 𝔰₁ are a missed dependency of C2's "absorbs" and of C3's saving (whole report; most directly l.29–34,
447–473, 403).**

- **What is wrong.** The targets depend on 𝔰₁ through three places in eq:appc-budgets:
  - ε^♯'s second term, 𝔰₁(1+√0.9)/(4k^♯c_𝔰^𝔜);
  - η₀^♯ = min(𝔰₁/2, …);
  - ϱ^♯'s third term, 𝔰₁/(4c_𝔰^ϱ).

  𝔰₁ depends on K₃, which p1A has not finished. R-WP-PROV M3 (l.65–76) gives two cases:
  - If every hot leaf clears, 𝔰₁ ends between about 0.93 and 7.76 times smaller than the case's value.
  - If p1A stops at maxlev with hot leaves, K₃ is bounded only by the level-0 value 13,856,468.9, and 𝔰₁ is about
    5,040 times smaller.

  WP-PROV's H run kept the case's K₃, so its −0.86 does not include this.

  In D_A the closing binds with 𝔰_* only 0.011 decade away (COMB27 l.38, 182). After the S_F rise, ε^♯'s first term
  sits at most about 0.87 decade below the 𝔰₁ term (less if c_𝔰^𝔜 also carries S_F, which I did not check). So a fall
  of 𝔰₁ by more than that gap, at most about 0.87 decade (7.4×), starts lowering ε^♯ further, and both targets with it.
  The 7.76× end of the clean case already reaches that point. The maxlev case (3.7 decades) would take ε^♯ down by at
  least about 2.8 decades beyond M1's loss, far past anything the front can give (the front saturates near
  ϱ_t ≈ −18.8; PREFLIGHT l.392).
- **Where the report goes wrong.** The report puts "K₃ per row, 𝔰₁^Ξ" after the post-passes (l.403) but never connects
  it to C2 or C3. It quotes "𝔰₁ caps" only as S-RIG's (l.278).
- **Fix.** Make C2's absorption and C3's saving conditional on K₃ read with DONE.json `complete` true and refine.log's
  last `hot` empty (R-WP-PROV's step 1a). Add K₃ to §6's open items. State that in the maxlev case the front cannot
  absorb the loss and F/G refinement or a further p1A pass is needed. The dependency is WP-PROV2's and p1A's to
  settle. SCOPE-W only has to state it.

**M3. "On N₀ the computation is exact (ĝ − seed = (v − 1/2)⁴ × polynomial)" (C10(a) l.533–535; Q3 table l.347;
plan l.385 "N₀ exactly"; Q2(e) l.301–304, C5 l.484–485).**

- **What is wrong.** η₀ and δ_w are formed from h = g − ĝ, with g the solution, not from ĝ − seed.
  - η₀ is defined in lem:tl5-hf-linfty (87:4482ff) as "a bound for derivatives of h of order at most N on N₀". In
    thm:tl5-hf (a) it is "computed from the derivatives of G^♯ − ĝ of order at most N on N₀".
  - δ_w is bounded by lem:tl5-hfxi-data (b) (87:10291–10293) through integrals over N₀ and N₁ of |Ψ_I|² and
    |D̂Ψ_I|² for |I| ≤ N, which is order N + 1 on N₀.
- **Why ĝ − seed does not give them.** By lem:tl5-xt-seed-jets (a) and lem:appc-approximant (b), h vanishes to order 3
  on N₀, so what remains are the v-derivatives of orders 4 to N + 1. Those of g on N₀ are the development's.
  lem:tl5-xt-seed-jets (b) (87:2861–2863) proves that "the fourth derivatives in v of the leaf metrics of g′ and of the
  seed differ". They are fixed by the transport hierarchy along N₀, which the rule does not compute and whose solution
  is known in closed form nowhere. Appendix C's own Placement 3a (P-APPC2 l.1478–1481) names "the solution's
  v-derivatives of orders 4 to N + 1 on N₀" and "the transport hierarchy along N₀".
- **What the report's argument shows instead.** That ĝ's own fourth-order part is an exact multiple of the integers.
  This is true, but it is the wrong difference. Certifying the mismatch needs a validated enclosure of that hierarchy's
  solution along the generators of N₀ (u ∈ [−10, u⁺], x as a parameter). That is the same kind of work as the N₁ item.
- **Accuracy needed.** The demand is set by η₀^♯ (2.126·10⁻¹⁸ in WP-PROV's run, FLOAT, and falling with 𝔰₁ under M2)
  and by ε^♯ with the weights μ^|I| of lem:tl5-hfxi-data (b). Whether η₀'s jets carry μ weights at level four
  (def:tl5-hf4-constants) decides how hard the enclosure is. I did not settle that.
- **Consequences.**
  - The tool, the cost "5–30 CPU-h per case", and the proof cost "a few lines" are unsupported on N₀. The proof needs a
    lemma of the kind the report prices for N₁: Gronwall or a validated ODE enclosure, 0.5–1 page by its own estimate.
  - C5's "no new definition in sec:appc-rule" is right for the certified-mismatch branch. But the appendix has no
    marker and no text saying how the mismatch is certified (P-APPC2 mentions η₀ and δ_w only as hypotheses of
    lem:appc-closing). Merging "with markers open" would merge it with this item unmarked.
- **Fix.** Replace "exact evaluation" on N₀ by "a validated enclosure of the transport hierarchy along N₀ (orders 4 to
  N + 1), compared with ĝ's exact fourth- and fifth-order parts". Mark the cost as not estimated. Add a pending marker
  for the η₀ and δ_w certificates to the merge (C5). Move the Gronwall or enclosure lemma's cost to both N₀ and N₁. In
  the fixed copy: inventory item 9, the Q2(e) paragraph, the Q3 table row, plan item 3, C5, C10(a), and §6 item 3.

**M4. A missing obligation: (X) and (T) for each ĝ, so that G^♯ exists (C10 l.531–541; §0 l.50–55; inventory
items 9–12).**

- **What is wrong.** thm:tl5-hf (87:4734–4736), and its level-four counterpart at 87:5143, presuppose "G^♯ data in the
  wave gauge for g_N". For the first stage, cor:tl5-wg-data-first-stage (87:2807–2812) gives G^♯ only "for every
  background ĝ with N⁺ ⊂ 𝒪̂ for which (X) and (T) of thm:tl5-wg-data hold".
- **Which case of thm:tl5-xt applies.** thm:tl5-xt (87:3105ff) supplies them:
  - (a) on N₀⁺, which holds for Appendix C's ĝ because it carries the seed's values and first derivatives there;
  - (b) if ĝ = g_N on N₁;
  - (c) in general, if 2ε₀ + 4.996 (v* − 1/2) e^(K̄₁(v* − 1/2)) ε₁ < κ_m, with ε₀ = max_N₁ |g_N − ĝ|,
    ε₁ = max_N₁ |D̂(g′ − ĝ)| and K̄₁ ≥ K₁ (lem:tl5-xt-gauge).

  The rule's N₁ data are rounded fixed-point sweeps (sec:appc-rule-data; z·10^−p), so ĝ ≠ g_N on N₁ in general, and
  (c) is the case that applies. ε₁ needs the development's first transverse derivatives on N₁, the same enclosure as
  the N₁ data check.
- **Where it is missing.** The condition is in no list: grep finds no (X), (T), tl5-xt or wg-data in P-APPC2 (its only
  "(X)" is an unrelated set at l.1058), in STATUS, or in SCOPE-W.
- **What is already covered.** The other assumption of lem:appc-approximant, R > 0, is covered by S5:
  lem:appc-analytic (iii) gives Re R ≥ r_s − q_R > 0 on each element.
- **Fix.** Add C10(d): "the first-stage conditions (X) and (T) for each ĝ by thm:tl5-xt (c) (ε₀, ε₁, K̄₁ on N₁),
  computed beside the data checks by the same N₁ producer". Add a marker in Appendix C for it. Cost: not estimated,
  likely small beside item 9's N₁ part. Coordinator decides. The list becomes four obligations, not three.

### m (ten)

**m1. "lem:appc-closing holds for every split s_ℵ ∈ (0, 1) and every r_ℵ (PROVED)" (l.27, 455).**
- **What is wrong.** r_ℵ is restricted to (0, 1 − max(ϑ₁, ϑ₂)) (eq:appc-budgets). The proof uses it: "As
  r_ℵ < 1 − max(ϑ₁, ϑ₂), η^♯ > 0", P-APPC2 l.1296.
- **The rows themselves.** The front rows also change θ and x (PREFLIGHT l.341, R-PREFLIGHT l.123–124). Whether a given
  row is admissible is H's per-row check of thm:tl5-hfaleph4 (b) and (c), not lem:appc-closing. WP-PROV's run made
  θ = 0.875 and 1.0 inadmissible (l.342).
- **Fix.** Write "every r_ℵ ∈ (0, 1 − max ϑ)". Add that each row's admissibility is H's check. No decision changes.

**m2. Baselines are mixed in C2's saving (l.23–24, 447–449).**
- **What is wrong.** 0.93 and 1.16 are C7p gains from the same-floor row (PREFLIGHT l.392: −20.37 → −19.44 →
  −19.21), but the margins in the next sentence are from the adopted rule row.
- **The gains from each baseline.**
  - From the adopted rule row (ϱ_t −21.09 in C7p, −20.95 in RC7cr): ϱ_t gains 1.65 and 1.88 (C7p) or 1.58 and 1.72
    (RC7cr, the text's faces).
  - From the same-floor row in RC7cr: 0.89 and 1.03 (margins 1.20 → 2.09 → 2.23, R-PREFLIGHT l.597–600).
- **Fix.** Name the baseline and use RC7cr. No decision changes, because the margins are quoted directly.

**m3. "f ... has about 7 decades of room (FLOAT)" (l.25, 449).**
- **What is wrong.** The figure is not from a float evaluator. It comes from read figures on the M = 124 reference's
  v-strip: B^Ξ ≤ μ²Λ₄ ≈ 1.7·10⁻²⁹ at μ = 10⁻⁵ (PREFLIGHT l.469), 7.6 decades below 10^−21.13. It is not the
  production's.
- **Fix.** Label it estimated. The quantity compared is the right one. f keeps several decades even under M2's maxlev
  case.

**m4. The (2,1) margins are formed with P-RES2's layout-A factor (l.447–449, 465).**
- **What is wrong.** p1A's own element values differ, and (2,1)'s is not yet known:
  - (1,1): 𝒢^ρ ≤ 10.5557, so 2𝒢^ρ = 10^1.32 against layout A's 10^0.527 (WP-PROV);
  - (1,2): 𝒢^ρ ≤ 5.59207, 10^1.05 against 10^0.324 (STATUS, complete 23:23 UTC 12-12);
  - (2,1): ≥ 62.33 and still running (WP-GF), 10^2.096 so far against 10^2.187.

  The layouts differ, so the comparison is indicative only. R-PREFLIGHT M3 already notes that the chart factor sits
  inside 2𝒢^ρ.
- **Fix.** Say that S5's margin must be formed with p1A's 2𝒢^ρ_ij, and that the binding element may change. No change
  to the plan, which already waits for S5.

**m5. "Three obligations are missing from STATUS's list" (l.50, 52, 531–533).**
- **What is wrong.** This is half true for (a). STATUS l.488–496 (R-T-87) names both data bounds: "the bounds the data
  are checked against (η₀ ≤ η₀^♯, δ_w ≤ ε^♯) must come from the same run of H". SCOPE-R's adopted WP-I row includes
  η₀ < 𝔰₁. What is missing is a work item, a tool and a cost. δ_w is in no plan, and the appendix has no marker.
- **Wrong citation.** "WPH §8" does not exist (see n1).
- **Fix.** "Named in STATUS's R-T-87 paragraph but scheduled nowhere".

**m6. C1: "S5 does not depend on the targets" (l.36–38, 435–437).**
- **What is right.** The certificates themselves are target-independent (eq:appc-certificate).
- **What is wrong.** S5's parameters are sized against a target: the Chebyshev orders N, the polyellipse ρ, and the
  tail tolerance. B-SOLV HANDOFF l.16 sized N "for tail₃ ≲ 1e-16". If M1 and M2 lower the targets after S5 has run,
  the tails may exceed them and S5 must re-run at larger N.
- **Fix.** Run S5 with a tail tolerance set a margin below the lowest target the maxlev case allows, or accept a rerun
  in the risk line.

**m7. C7, skipping the D* references and pilots (l.502–510; Q2(b) l.184–186).**
- **What is right.** p enters only at eq:appc-rule-z (P-APPC2 l.802).
- **What is dropped.** I-RULE's per-segment acceptance criteria include "agreement with the quad-double reference to
  ~1e-40 where it covers". Skipping the references removes that criterion, though not a proof-path one: accepted_00.md
  says certification decides.
- **What it costs.** Choosing p after the production means one S5 per candidate p, since ĝ's integers change with p.
- **Fix.** Add both to the risk line. Still the author's call.

**m8. C12: "It depends on wpd.py's claim scheme ..., which I did not read" (l.552–557; §6 item 6; Q2(a) l.157).**
- **What the code shows.**
  - Claims are atomic: claim() is os.mkdir (wpd.py l.595–599), so any number of workers is safe.
  - `wpd_run.sh start RUN [NW]` takes NW (default 2) but refuses while any worker is alive (wpd_run.sh l.6, 35, 38).
    So adding workers means a stop and resume, which loses in-flight chunks.
  - The post-passes are not all claimable. cpl and cpf2 run as `addq`, one serial process with no claims, which does an
    unlocked read-modify-write of config.json. R-WP-CPL M3: "an addq during a retol can lose one of the two writes".
  - The reader-confirmed recipes (WP-CPL §5, WP-CPF2 §7.3, R-WP-CPF2) require each addq to run alone after DONE, with
    no retol, enable or other addq.
  - L4 is a claimable job kind installed after the coupling addq (WP-L4 l.17, 61–62).
- **What follows.** Concurrency is possible only with registrations staggered and re-confirmed by the sidecars'
  readers. The 1–2 days are an estimate.
- **Fix.** Answer §6 item 6 with these facts and keep C12 conditional.

**m9. C8 and the disk paragraph (l.57–62, 148, 382–383, 512–522; item 12).**
- **What has changed.** The figures are superseded. The coordinator removed the checkpoint clone and a fetch pack, and
  `df` shows 8,930 MB available at 00:2x UTC 12-13.
- **s1C_r's end-of-run write.** The ".coef" in "4 GB of .elem/.coef" is coef_qd's post-processing product (PROD-PREP).
  If C6 is adopted, s1C_r's own DONE write is smaller, about 2–4 GB (estimated).
- **What 8.9 GB covers.** It suffices through (1, D_A)'s certification: s1C_r's end, p1A's tens of MB, and S5, which is
  small on disk.
- **What C8 omits for D*.**
  - Splitting (1, D*)'s first segment by moving segment boundaries changes the parameters, and the equal-M resampling
    may change the integers. Splitting the execution by resume is the safe reading of I-RULE.
  - Assembling a case needs every element file at once: 7.5 GB for (1, D*) at G0k's parameters (I-RULE), more at
    today's M.
- **Fix.** Mark the reclaim done. Add the assembly figure, and say "split the execution (resume), not the segments".

**m10. The totals (l.64–72, 418–426).**
- **What is right.** The arithmetic is consistent: 650 + about 2,400 + 700 ≈ 3,750 against 3,650 + about 2,400 + 150 +
  about 6,700 ≈ 13,000, and 13,000/96 = 135 days, 3,750/96 = 39 days.
- **What is unstated.** About 9,000 of the roughly 9,250 CPU-h difference is C3: G's and F's refinement avoided, in
  (1, D_A) and by extrapolation in both D* cases. C3's own D* bullet says F's precision "still matters there".
- **Fix.** State that the central total with the changes assumes C3 holds in all three cases. Under M1 and M2 it is a
  conditional forecast, not a saving. C6 and C7 add about 160–200.

### n (five)

- **n1.** "WPH §8" (l.52, 533) does not exist; WPH has sections 1–7. The assignment is WPH §2.6 l.355–357: δ_w ≤ δ^Ξ
  "the data"; η₀ ≤ eta0_budget "WP-I's certificates". It is repeated in §6 items 4–5, l.805–807. δ_w is assigned to the
  data, not to WP-I.
- **n2.** "P-APPC2 line 801" (l.184) should read line 802.
- **n3.** STATUS has moved from f0e86aab to 637f76f6 since the report read it. The facts used above were re-read at
  637f76f6.
- **n4.** Literature (l.360–376). All four "checked" entries are confirmed by web search: Berz–Makino, Johansson,
  Day–Lessard–Mischaikow and Rump. Add Berz–Makino's pages: Reliable Computing 4(4), 361–369 (1998). All five
  "unchecked" entries are now confirmed:
  - **Lohner.** Pages 255–286, in Kaucher, Kulisch and Ullrich (eds.), *Computerarithmetic: Scientific Computation and
    Programming Languages*, B. G. Teubner, Stuttgart 1987. The report's "Computer Arithmetic, Teubner" is a short form.
  - **Moore–Kearfott–Cloud.** SIAM 2009, doi:10.1137/1.9780898717716.
  - **Trefethen.** SIAM 2013. Theorem 8.1 is the bound |a_k| ≤ 2Mρ^−k for f analytic in the open Bernstein ellipse,
    as cited. The extended edition is SIAM 2019, doi:10.1137/1.9781611975949.
  - **Kato.** Springer 1966, doi:10.1007/978-3-662-12678-3; 2nd ed. 1976, doi:10.1007/978-3-642-66282-9.
  - **Gómez-Serrano.** SeMA J. 76(3), 459–484 (2019), doi:10.1007/s40324-019-00186-x, arXiv:1810.00745.

  OpenAlex and arXiv were refused by the proxy, as for the report.
- **n5.** §6 item 9 is now closed (n4), and §6 item 6 is answered (m8).

## What was checked and holds

- **The marker table** (Q2(e)): 17 occurrences, 6 kinds, 11 above Placement (computed).
- **"Nothing for E".** Hypothesis (b) of thm:tl5-hfaleph4 is the rates. It is pass/fail and not a term of the targets
  (deduced from 87:12000ff).
- **The certificates depend on ĝ and μ only** (eq:appc-certificate, P-APPC2 l.1204).
- **The front mechanism.** Raising the split s_ℵ trades f for ϱ_t through eq:appc-budgets.
- **The D* front figures.** (1, D*) −28.04 → −27.33 → −27.04 is +0.71 and +1.00 (PREFLIGHT l.394), and (2, D*) gives
  +0.52 and +0.82.
- **s1C_r.**
  - It is on no proof path: accepted_00.md, "The rule's accuracy plays no part in the text". Its qd agreement of 7.2e-42
    is information.
  - At 21:45 UTC 12-12 it was at column 22 of 30, at about 20,400 s per column on about 161 % CPU (PID 14955,
    2.3 GB RSS), so it ends about 19:00 UTC 12-14. The report's 19:00–21:00 holds.
  - Stopping it would not shorten (1, D_A)'s path.
- **p enters only at eq:appc-rule-z.**
- **(2, D*) serves on D_A** (P-APPC2 l.18). The report's restriction argument for (1, D*) covering (1, D_A) was read and
  raises no objection, but I did not re-derive the domain inclusion.
- **The 1.43× node ratio** for (1, D*)'s first segment: 31·46·201 against 27·40·185.
- **R-PREFLIGHT's margins** 0.78 [0.51], 1.47 [1.20], 2.36 [2.09] and 2.50 [2.23] are quoted correctly.
- **C4, C5 (apart from M3's marker), C6, C9 and C11** hold as stated.
- **The report's dependence on the other packages** is stated correctly for SCOPE-P (E, F, G) and WP-PROV2 (the run
  plan's gaps), except for K₃ (M2).

## The changes for the author, after corrections

| change | saving | proved? |
|---|---|---|
| C1 S5 on (1, D_A) before the re-pin, alone on s1C_r's cores | no CPU; margins 1–2 weeks earlier (estimated) | certificates target-independent: PROVED (eq:appc-certificate); S5's sizing is not, so a rerun is possible (m6) |
| C2 re-pin row on the (f, ϱ_t) front, chosen by S5's margin | ϱ_t +0.89 to +1.03 from the same-floor row, +1.58 to +1.72 from the rule row (RC7cr, FLOAT). On the record's partial figures it is needed, since the rule row's (2,1) margin goes to about −0.35 (M1) | the split s_ℵ, with r_ℵ ∈ (0, 1 − max ϑ): PROVED (lem:appc-closing). Row admissibility: H's check. "Absorbs the whole loss": not established (M1, M2) |
| C3 size F and G to S5's margin | up to about 2,000–3,000 CPU-h in (1, D_A) and most of the totals' difference, conditional on S5's margin, the full proved inputs and K₃ (M1, M2, m10) | the stopping rule is sound (deduced); the saving is a forecast |
| C4 split the re-pin by case | no CPU; the gate weeks earlier | deduced; R-T-87 holds per case |
| C5 merge Appendix C now, markers open | about 1–2 days off the end (estimated) | text reader-confirmed; add markers for the η₀/δ_w certificates and for (X)/(T) (M3, M4) |
| C6 skip s1C_r's post-processing | 8–15 CPU-h, memory peaks to 11.6 GB, 2–4 GB of disk (estimated) | not on the proof path (deduced) |
| C7 no D* references or pilots; p after production | about 150–180 core-h (estimated) | p only at eq:appc-rule-z (deduced); drops I-RULE's reference criterion; one S5 per candidate p (m7). Author |
| C8 disk | the reclaim is done (8.9 GB free) | — ; D* needs execution split by resume, and room for assembly (7.5 GB or more for (1, D*)) (m9) |
| C9 (2, D*) covers (2, D_A) | W-L2 leftovers, the reader's burden | deduced (P-APPC2 l.18) |
| C10 the missing obligations: (a) η₀, δ_w checks; (b) the continuation statement; (c) thm:tl5-dn if claimed; **(d) (X) and (T) for each ĝ** | negative: scope added | (a) needs validated enclosures on N₀ and N₁, not exact on N₀ (M3); (d) thm:tl5-xt (c) (M4); costs not estimated |
| C11 drop P-GRD21 | its code and reading | computed gain at most +0.025 |
| C12 concurrent post-passes | up to 1–2 days (estimated) | no; claims are atomic but addq is serial and unlocked; registrations must be staggered and the readers must confirm (m8) |

## What the report missed

1. **K₃ and 𝔰₁** as a condition of the front's absorption and of C3 (M2). This includes the maxlev branch, where the
   front cannot compensate.
2. **The development's transverse jets on N₀** behind η₀ and δ_w, and the appendix's missing marker for their
   certificates (M3).
3. **The first-stage conditions (X) and (T)** for each ĝ, without which G^♯, and so thm:tl5-hf, does not apply (M4).
4. **The sign of the rule row's (2,1) margin under proved inputs**, which makes the front necessary on the record's
   estimates (M1).
5. **For D*:** the assembly's disk, and that only the execution, not the segments, may be split freely (m9). Also that
   choosing p after the production costs one S5 per candidate (m7).
