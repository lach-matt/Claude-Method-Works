### M1: the τ-slab faces are not the text's, and in D_A they move f the wrong way

**Where:** PREFLIGHT 52 (§0, the (d) row), 230 (§5 switch table, "as the text's faces"), 253–256, 263–273, 421 (§7,
"(d) almost exactly"), and every D_A figure of §0 and §7.

**What is wrong.** `pf_sf` (pf7 353–368) departs from the text's faces in two ways:
- It samples the inner face Σ₂ only on the grid's u-rows. Its cut τ₁ ≤ u* is u ≤ u* − κ(v − ½), which lies between
  the last grid row and u*. So the face's corner is never reached, and for v > 2.78 the last row is dropped altogether.
- It weights with the evaluator's φ(u, v), not the text's φ = Φ_o(τ₁) + Φ_i(τ₂) (SCOPE-R §4(d); SLAB-G (iii)).

The measurements (computed, on SLAB-G's dumps):
- The report's own `pf_sf` body reproduces its ΔS_F to four decimals.
- With both repaired, ΔS_F at 4 slabs is +0.080 / +0.088 in D_A, not −0.073 / −0.010.
- In D\* it is −0.024 / +0.004, not −0.793 / −0.385.
- These lie 0.013–0.05 above a direct quadrature of the text's faces, as an upper sum should.

So in (1, D_A) the text's S_F is above the record, as SLAB-G found, and (d)'s +0.005 is an artefact.

C7 re-run with both repairs moves (1, D_A) to the following (RC7cr, computed; lists restricted to the rows that
matter, with the four list maxima set, since a full-rule run did not finish in 90 minutes):
- **−21.19323 / −20.94121 [−21.20 / −20.95] (θ 0.75, split 0.99, x 0.17)** at the rule row;
- **−21.19661 / −20.25430 [−21.20 / −20.26] (θ 0.625, split 0.99, x 0.35)** at the same-floor row.

That is −0.071 on f against C7, the face integrals' prediction to 5·10⁻⁴. The printed f pin −21.13 becomes −21.20.
ϱ_t at those rows rises by 0.11–0.14, as the rule re-chooses x. (2, D_A) is estimated at about −0.05 from its face
integrals.

In D\* no target moves, since the closing is slack. But "widen the closing's slack to 1.06 and 1.23" (270–271) and
"+0.353 / +0.237 if the closing bound" (255–256) are the artefact.

**Fix:**
- Carry RC7cr's figures for (1, D_A) and mark (2, D_A)'s as estimated.
- Re-word the switch table's status.
- Withdraw 270–271.
- Before any pin, re-run (1, D_A) on the full rule and (2, D_A) with `corner,tauw` (levelM_pf7c.py, md5 265be42a; diff
  S/rpflt/d_pf7_pf7c.diff).

Done in the fixed copy, except those two runs.

### M2: R-PHI-C's measurement of how far P-RES2's 𝒢^Φ floats sit from the text is not carried

**Where:** 30–45 and 41–43 (§0), 194–219 (§4), 369–392 (the slack), 453–454 and 466–472 (§8's factors), 524–558 (§9).

**What is wrong.** Every 𝒢^Φ the report uses is a P-RES2 value at a lattice node, in float. R-PHI-C (committed 13:07,
before PREFLIGHT's 15:51) measured how far these sit from the text:
- on 𝒞_f, the text is ×0.953 at k ≤ 3 at P-RES2's (1, D\*) maximum node, with k = 4 not measured, and with the present
  enclosures log₁₀ 𝒞_f rises by up to 0.16, so every f falls by up to 0.16 more;
- on the factor of ϱ_t, (1, D\*) 3.966 → ≥ 4.008 (+0.042), (2, D\*) ≤ +0.015, D_A not measured, and with the present
  enclosures an element's allowance can fall by up to 0.27;
- 𝒢^ϱ_ij needs the production's ĝ (F1).

The report cites neither R-PHI-C nor SLAB-G (13:57). Its slack (×1.02–1.08 on the face integrals, 𝔯, ε, R_ϱ, R₀,
sup W) leaves 𝒞_f untouched. So "at the slack's far end" (390) is not an envelope of the text's forms.

What a uniform drop of f does, re-reading C7p's front (computed): a shift up to −0.16 leaves the rule row and the
same-floor row the same rows, so only the printed f moves.

**Fix:**
- State the three figures in §4, §8 and §9.
- Say that the slack does not cover 𝒞_f.
- Carry "up to −0.16 on f" beside every f target until the enclosures are in.

Done in the fixed copy.

### M3: the chart factor ×3.8 is already inside 2𝒢^ϱ_ij, so "0.06" double-counts

**Where:** 63–65 (§0), 455–465 (§8, the "(× 3.8)" columns), 470–471, 551–552 (§9 item 9).

**What is wrong.**
- B-SOLV's ×3.8 (1.56³, from ∂_u = ∂_t/(|u + 1| h_i)) belonged to holding B^ϱ against ϱ_t directly.
- P-APPC2 1214–1219 forms 𝒢^ϱ_ij "with the element's chart t, σ".
- In lem:tl5-hfphi-residual, n_α = Σ_b μ^((α₁−b)/2) |t_(α₁b)| |h′|^(−α₂) (87:10513) carries the chart's derivatives
  inside 𝒢^Φ_J, and (c) bounds B^Ξ, the (t, σ, x)-derivatives, by ϱ̄/(2 max 𝒢^Φ_J).
- So 10^2.187 already contains the chart factor. P-RES2 adds that the maximising words are K13³, with no u- or
  v-derivative.

The headline "0.06 if the chart factor applies in full" is withdrawn.

**Fix:** drop the "(× 3.8)" columns, the 0.06 and §9 item 9. Done in the fixed copy.

### m1: the layout-A factors stand in for layout B's, but not for the reason given

**Where:** 520–522, 546–548.

**What is wrong.**
- The factor is a supremum over the element's use set U_ij (P-APPC2 1216–1219), and P-RES2 took its maximum over the
  nodes of the use set (`ana.py`), not over the box.
- Layout B moves only box ends. "The partition, the use intervals and all other box ends [are] unchanged" (B-SOLV §12
  item 3).
- So "B's boxes are inside A's, so A's factors bound B's" argues from the wrong set.
- What is open is node against supremum and the background: P-RES2 used appC_R528, and the production's ĝ is needed.

**Fix:** as in item 4 below. Done in the fixed copy.

### m2: C7r is set in bold as the (2, ·) target

**Where:** 37, 39 (§0) and §7's C7r table (361–368).

**What is wrong.**
- C7r replaces K₃ by L, a proved lower bound of the supremum.
- A proof uses the cover's U ≥ L, so C7r is the best case of a tight cover. §9 item 1 says this itself.
- The bold presents it as the target.

**Fix:** set C7 in bold and C7r as "if a cover proves K₃ = L". Done in the fixed copy.

### n1–n9

- **n1** (296–299): "No finer x grid saves the (1, D\*) f pin" is true of x alone. The present pin was formed on the
  default grid at the evaluator's K₃; it is out of reach because K₃ ≥ L. The text's per-row constants (+0.0145) would
  reach it (estimated). No printed figure rests on it, since 𝒢^Φ moves it to −28.31. Fix: add that. Done.
- **n2** (229): the `step` switch is never read by the code; the slabs are on whenever PF_TAU is non-empty. Fix: say so.
  Done.
- **n3** (§1–§2): with K₃ floored, 𝔵^ψ = R22 · 𝔵^z keeps the grid's ratio k₃^ψ/k₃, which is conservative. Fix: say so.
  Not needed for any figure.
- **n4** (437): "by less than one decade". The worst cell, (15,1), is 1.22·10⁻⁵⁶ against 10⁻⁵⁷, which is 1.09 decades.
  Done.
- **n5** (487, 506–509): Λ₃/q ≈ 10²⁷–2·10²⁸ is B-SOLV §12 item 5, not §12.L. The −26.01 and −29.10 are G0v's; item 5
  sized against G0t's −26.10 and −29.17, which gives 2.05 and 2.33 decades. Done.
- **n6** (338–340): "as COMB27 pinned (2, D\*)". COMB27 took the pins' θ, whose pair was looser as printed (P-APPC2
  1360–1365): the same criterion, not the same search. Done.
- **n7** (8): "under ulimit 2.5 GB" holds for the K₃ scans. The evaluator runs were held by an RSS watcher. Done.
- **n8** (419–422): "𝒢^Φ alone is … 0.473" is Δ log₁₀ 𝒞_f; f moved by 0.457 in (2, D\*). Done.
- **n9** (515): "4.5 decades or more" is 4.48 at the slack row. Done.
