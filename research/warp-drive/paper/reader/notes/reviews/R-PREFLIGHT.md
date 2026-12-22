# R-PREFLIGHT: independent reading of PREFLIGHT (WP-A of SCOPE-R)

**Reader:** R-PREFLIGHT, 2026-12-06.

**Report read:** notes/reports/PREFLIGHT.md as committed at 04c33b08 (md5 34f3da35, rewrapped). It is unchanged at
4913123c, the HEAD when this was finished. The original S/reader/reports/PREFLIGHT.md is md5 bace7eee.

**Its work:** S/pflt/ (read only). Every md5 of its §10 checks.

**Sources:**
- S/comb27/levelM_dz.py (38c26247) and COMB27's XSC records;
- SCOPE-R (3b66c0ee), COMB27 (54092958), RIG-LIE2 (74090767), P-RES2 (c25011a2) with meas_tables.md (82b3acb8),
  B-SOLV (842bca75), PHI-C (86566a5b), R-PHI-C (967635c4) and SLAB-G (f65b9294);
- chapters/87-ten-l5.md (6a21e38a) and proofs/P-APPC2.md (443c510e);
- S/prodprep/cfg/s1A.cfg (19fcb095) and run_s1A/check_00/ACCEPTED.md (b1a02907), read only.

**Rules kept.**
- No repository file was edited and nothing was committed. Nothing was written in the repository root.
- method/, drive/, extracted/ and recovered/ were not read. S/bsolv/ was not touched, and S/prodprep/ was read only in
  the two files named.
- No process I did not start was touched. No Workflow tool and no subagents were used.
- Every run went through S/rpflt/run/pf.sh and runR.sh, copies of PREFLIGHT's with the paths changed:
  - one at a time, at nice 19, autogroup 10, oom_score_adj 800;
  - BLAS threads 1, PYTHONDONTWRITEBYTECODE=1;
  - an RSS watcher at 2.5 GB, and a start only with more than 4,000 MB available;
  - every background command under a timeout below 100 minutes.
  - One lapse, recorded in runs.done: the full-rule RC7c outlived its chain's outer timeout. The outer timeout ended
    runR.sh, and with it the RSS watcher, at 18:10. The evaluator then ran 1.7 more minutes at about 0.9 GB under its own
    90-minute limit, which ended it with no record.
- Work and notes are in S/rpflt/.

**Chapter 87.** I read 6a21e38a, and its line numbers are cited throughout (`git show
3c31e3f5:research/warp-drive/paper/reader/chapters/87-ten-l5.md`). At 19:00 it became 134adfed (P-SLABTXT merged).
Only text was added, so the cited lines shift:
- 5620 → 5623;
- 9774–9782 → 9817–9825;
- 10121–10175 → 10165–10219;
- 10509–10596 → 10564–10651 (n_α 10513 → 10568);
- 11929 → 11984.

What the merge says about the faces and the per-slab choice is in item 1. It changes no finding.

**Labels used here:**
- **computed**: run or re-computed by me here;
- **read**: taken from a report or record;
- **deduced**: from the text or the code;
- **estimated**: not measured.

## Verdict

**CONFIRMED WITH THE FIXED COPY** (S/rpflt/PREFLIGHT.fixed.md).

**What reproduces.** Every figure PREFLIGHT measured reproduces:
- My re-run of C7p in (1, D_A) gives the rule row and all 65 front points bit for bit.
- My re-run of R5 equals COMB27's XSC record field for field.
- My restricted re-run in (1, D\*), with the four list maxima set, gives C7p's rule row field for field and its
  same-floor row bit for bit.
- Every other "computed" figure re-reads from its record. That includes §1's L/K₃ table, §2–§7's rows and fronts, §0's
  Δ table and §8's arithmetic.
- The offset is the four list maxima and nothing else, and the text forms each per row (87:9774–9782, 87:5620).
- The rule and the rounding are P-APPC2's.
- The changes of §1, §2, §4 and §6 are the text's or the plan's.

**Three findings change what the report tells the coordinator.**
- **M1: the τ-slab faces are not the text's.**
  - They miss the inner face's corner and keep the evaluator's φ(u, v).
  - In (1, D_A) the text's faces lower f by a further 0.071. This is measured: RC7cr, restricted lists, equal to the face
    integrals' prediction.
  - The printed f target is −21.20, not −21.13. ϱ_t at the rule row is −20.95, not −21.09.
  - §5's "(d) +0.005" and the D\* "slack widens to 1.06 / 1.23" are artefacts.
- **M2: R-PHI-C's measurement is not carried.**
  - Every 𝒢^Φ is a P-RES2 node float. With the present enclosures f can fall by up to 0.16 more, and an element's
    allowance by up to 0.27.
  - The slack does not cover 𝒞_f, so it is not an envelope.
- **M3: the ×3.8 chart factor is already inside 2𝒢^ϱ_ij.** The headline "0.06 if the chart factor applies in full" is
  withdrawn.

**With the fixed copy the report's conclusions stand, and are sharper.**
- Every f pin must move down. In (1, D_A) it moves by 0.58: −20.62 → −21.20 with the text's faces, and up to 0.16 more
  until 𝒢^Φ is enclosed.
- p = 52 suffices.
- (2,1)'s own part at M = 184 decides the rule row. Its margin there is 0.78 (0.51 after R-PHI-C's worst allowance)
  against an estimated B₃ ≈ 1.2·10⁻²⁴. It decides no other option. Each of the others keeps 1.2 decades or more; chart
  g's figure is C7g's, before its own B^Ξ question.

**What the fixed copy cannot settle, and what would:**
- a full-rule run of (1, D_A) with the text's faces (the restricted run bounds its f target below by −21.20);
- a (2, D_A) run with them (estimated −0.05);
- the 𝒢^Φ enclosures (R-PHI-C's open items);
- PHI-G's layout-B factors on the production's ĝ.

None of these blocks the conclusions above. Each moves a printed figure.

## Findings

Grades:
- **M**: could mislead the re-pin or the production; not the text's; or a label claiming more than was done.
- **m**: a gap or mislabel that changes no conclusion.
- **n**: wording.

Line numbers are the committed report's. "Fixed copy" is S/rpflt/PREFLIGHT.fixed.md, where each fix is marked ⟦R⟧.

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
- P-APPC2 1219–1221 forms 𝒢^ϱ_ij "with the element's chart t, σ".
- In lem:tl5-hfphi-residual, n_α = Σ_b μ^((α₁−b)/2) |t_(α₁b)| |h′|^(−α₂) (87:10513) carries the chart's derivatives
  inside 𝒢^Φ_J, and (c) bounds B^Ξ, the (t, σ, x)-derivatives, by ϱ̄/(2 max 𝒢^Φ_J).
- So 10^2.187 already contains the chart factor. P-RES2 adds that the maximising words are K13³, with no u- or
  v-derivative.

The headline "0.06 if the chart factor applies in full" is withdrawn.

**Fix:** drop the "(× 3.8)" columns, the 0.06 and §9 item 9. Done in the fixed copy.

### m1: the layout-A factors stand in for layout B's, but not for the reason given

**Where:** 520–522, 546–548.

**What is wrong.**
- The factor is a supremum over the element's use set U_ij (P-APPC2 1219–1221), and P-RES2 took its maximum over the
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
  1361–1364): the same criterion, not the same search. Done.
- **n7** (8): "under ulimit 2.5 GB" holds for the K₃ scans. The evaluator runs were held by an RSS watcher. Done.
- **n8** (419–422): "𝒢^Φ alone is … 0.473" is Δ log₁₀ 𝒞_f; f moved by 0.457 in (2, D\*). Done.
- **n9** (515): "4.5 decades or more" is 4.48 at the slack row. Done.

# The checks

## 1. Is each change the text's? (item 1)

Read from the diffs of PREFLIGHT's copies against `comb27/levelM_dz.py` (38c26247): `run/levelM_dz.py` = patch1
(51d68408), `levelM_pf5.py` (e2ee917e), `levelM_pf7.py` (04ddb396), `levelM_pf8.py` (7e07d359); the diffs are saved as
`S/rpflt/d_p1_pf5.diff`, `d_pf5_pf7.diff` and `d_pf7_pf8.diff`. Line numbers below are pf7's.

**K₃ floored at L, and replaced by L. The text's, and complete (deduced from the code).**
- pf7 2413–2419: `k3m_ = max(k3n.max(), PF_K3FAC · L[θ|s_b])`; pf8 takes `PF_K3FAC · L` alone under `PF_K3SET = 1`.
- K₃ enters the row only through `P['k3']` and `s0`: 𝔰₁ = x/(0.625 K₃ + x) (2660), the cap 1/(4 S_K3S K₃) (2665), xa
  (2667–2669) and s0 = min(s_b, 1/(2 S_K3S K₃)) (2418). Every use of K₃ moves with the floor; nothing reads the
  unfloored `k3n` afterwards except the record (2416).
- §1's L/K₃ table (PREFLIGHT 100–107) and §1's five rows (92–98) re-read from the KF1 records' `pflt.k3floor`: every
  entry agrees (computed). (2, D*)'s 12,753.06 is RIG-LIE2's final point; the KF1 record holds 12,752.71, as §1 says.
- Not settled by PREFLIGHT and not needed for (1, D_A): 𝔵^ψ = R22 · 𝔵^z keeps the grid ratio k₃^ψ/k₃ (924–979) when
  K₃ alone is floored. Raising K₃ and not k₃^ψ lowers that ratio, so keeping it is conservative (deduced; n3).

**𝒢^Φ in place of the program's conversion. The text's numbers as P-RES2 computed them, at the case μ; but they are
P-RES2's node floats, and the report does not carry R-PHI-C's measurement of how far those sit from the text (M2).**
- Which numbers: `_res2_load` (patch1) is P-RES2's `levelS.py` 99–112 and the conversion block is `levelS.py` 1540–1547,
  verbatim (computed by diff): 𝒞_f = Snorm(√(Σ_j μ^j (Σ_j′ qq[j][j′] μ^(−j′/2) 2𝒢^Φ_(j′))²)), with 𝒢^Φ_(j′) read as a
  ratio to the program's G_j′ and interpolated in log over P-RES2's (t, σ) lattice, repeated over x. That is
  lem:tl5-hfphi-residual (b)'s 𝒢^Φ_(j′) (87:10551–10556) in the "v4w" form (words added at the point).
- From where, and at which μ (computed from the chunk files): `pres2/cv/{1A,2A,1D,2D}_v4we` (element charts e) and
  `pres2/cv/{1A,1D}_v4wg` (seed 1's global chart g), lattices `sub2xA.npz` (D_A) and `sub2x.npz` (D*). Every chunk
  carries μ ∈ {case μ, 1}: 10⁻⁵, 3·10⁻⁵, 10⁻⁶, 3·10⁻⁶, which are COMB27's. RGE/RGG's log₁₀ 𝒞_f (4.25551, 4.16790,
  4.89350, 4.71230; g 4.00151, 4.53468) round to P-RES2's 4.256, 4.168, 4.893, 4.712, 4.002, 4.535 (read). The μ = 1
  numbers (ϱ_t's factor) are recorded only, as P-APPC2 1216–1221 puts them in ϱ_ij.
- **How R-PHI-C's measurement carries (read; M2).** These are values at P-RES2's nodes, so a lower estimate of each
  supremum, and they are floats.
  - On f: at P-RES2's (1, D*) maximum node the text is ×0.953 of P-RES2's v4w at k = 3 (about −0.02 on log 𝒞_f, f
    up), k = 4 not measured; with the present enclosures in place of the floats log 𝒞_f rises by up to 0.16, so f
    falls by up to 0.16 more (R-PHI-C 293). Nothing in PREFLIGHT carries either figure. The slack runs put their
    factor on the face integrals, 𝔯, ε, R_ϱ, R₀ and sup W, not on 𝒞_f (patch6; computed from the diff), so "the
    slack's far end" (PREFLIGHT 390) leaves out the one input known to move by up to 0.16.
  - On ϱ_t's factor (§8 only): (1, D*) 3.966 → ≥ 4.008 (+0.042), (2, D*) ≤ +0.015, D_A not measured (R-PHI-C 289–291);
    with the present enclosures an element's allowance can fall by up to 0.27 decades (R-PHI-C 292). And 𝒢^ϱ_ij needs
    the production's ĝ, not the provisional background P-RES2 used (R-PHI-C F1, m2).
  - Where it lands: P-RES2's +0.042 runs below the text, so the (1, D*) worst ϱ_ij is −32.06 rather than −32.02 at C7's
    rule row: p = 61–62 unchanged; the interior floor's margin 1.0 → 0.96 (deduced from §8's arithmetic). In (1, D_A)
    an equal shift would take the (2,1) margin 0.64 → 0.60 at C7's rule row (estimated).

**The faces on τ-slabs, with the strip. Not the text's faces (M1).** `pf_sf` (pf7 353–368) and its helpers
(`pf_taumax`, `pf_ext`, 228–278):
- The outer face Σ₁ is right as far as it goes: the column v_j at τ₁ = u + κ′(v_j − ½), cut at τ₂ = v_j + κ(u + 10) ≤ v*
  (`xmo_`), κ = κ′ = KAP = 0.01 as SCOPE-R §4(d) and 87:4604ff. The v-spacing near v* (≈ 0.083) is about κ(u + 10), so
  the cut loses nothing there.
- **The inner face Σ₂ is sampled only on the grid's u-rows and the strip row u = u*.** Its cut τ₁ ≤ u* is
  u ≤ u* − κ(v − ½), which lies between the last grid row (−2.0228 in D_A) and u*; for v > 2.78 it removes that row
  altogether, and the face's corner, where 𝔞_i e^(φ/2) is largest (a_o ≈ 7.5 near u* in (1, D_A)), is never reached.
  The slab maximum falls back to the row below.
- **The weight is the evaluator's φ(u, v) = Φ_o(u) + Φ_i(v) at the nodes**, not the text's φ = Φ_o(τ₁) + Φ_i(τ₂) on the
  faces (SCOPE-R §4(d): S_F = μ^(−N/2)(∫ sup_(Σ₁(t,v*)) 𝔞_o C_∞ e^(φ/2) dt + ∫ sup_(Σ₂(u*,t)) 𝔞_i C_∞ e^(φ/2) dt);
  SLAB-G (iii), +0.07 to +0.09 decades in D_A). The switch table's "as the text's faces" (PREFLIGHT 230) claims both.
- Measured on SLAB-G's dumps of XSC's rows (`S/slabg/ev/sgdump_*_s1.npz`), against the record's trapezoid, in decades
  (computed: `sf/sfcheck.py` runs PREFLIGHT's `pf_sf` body; `sf/sfcheck2.py` adds two switches, `corner` = inner-face
  rows refined to 5·10⁻⁴ through the corner, `tauw` = the text's φ at each node; `sf/sfdirect*.py` integrate the text's
  faces directly on a fine t grid):

| case | PREFLIGHT (d), 4 slabs: Σ₁ / Σ₂ / S_F | + corner | + corner + τ weight | direct, φ(u,v) | direct, φ(τ) (SLAB-G Ttau) |
|---|---|---|---|---|---|
| (1, D_A) | +0.0166 / −0.1178 / **−0.0731** | −0.0015 | **+0.0795** | −0.0175 | +0.0664 |
| (2, D_A) | +0.0207 / −0.0302 / −0.0101 | +0.0127 | +0.0878 | −0.0092 | +0.0670 |
| (1, D*) | −0.5970 / −0.8386 / −0.7933 | −0.7224 | −0.0244 | −0.7585 | −0.0765 |
| (2, D*) | −0.3006 / −0.4191 / −0.3846 | −0.3468 | +0.0036 | −0.3747 | −0.0267 |

  The first column reproduces PREFLIGHT's ΔS_F of §5 (253–256) to four decimals in all four cases. With both repairs
  the 4-slab sum lies 0.013–0.05 above the direct quadrature, as an upper sum should (SLAB-G's B(50) − Ttau is
  0.011–0.045). So in (1, D_A) the text's S_F is **above** the record, as SLAB-G found for S_F and S_M there (SLAB-G
  §0 item 4), and PREFLIGHT's (d) has the wrong sign: its +0.005 on f is an artefact of the missed corner. The effect on
  the targets is item 3 below (RC7cr): f −0.071 in (1, D_A).
- **D\*.** No printed target moves (the closing is slack there, PREFLIGHT 268–270, which I confirm). But "the slabs lower
  S_F by 0.79 and 0.39 decades and widen the closing's slack to 1.06 and 1.23" (270–271) and §5's "+0.353 / −0.005 if the
  closing bound" (255–256) are the same artefact: with the text's faces S_F moves by −0.02 and +0.004 at 4 slabs.
- The strip is an extrapolation, as §9 item 3 says; it is inside every repaired figure too.
- `step` is never read by the code: slabs are on whenever PF_TAU is non-empty (n2).

**One option per slab. The plan's (SCOPE-R §4(b)), as built (deduced from `pf_uon`, pf7 369ff).** On each slab the
option of least windowed S_M integrand is taken, the old option on ties, and 𝔯 follows S_M's choice, as the table at 232
says. Two remarks, neither measured: the window pairs the weight e^(φ/2) with the bracket at the same u, rather than
bounding the product by the product of the suprema; and S_M's weight w_t = e^(φ(t,v*)/2) is the same in both readings of
φ (SLAB-G), so M1 does not touch S_M. PREFLIGHT's (b) cost, 2–3·10⁻⁵ decades, is read from T5step_tau_opt_strip against
T5step_tau_strip and agrees (computed).
- **The text as merged at 19:00 (134adfed, P-SLABTXT) bears this out (read).**
  - Its new paragraph after lem:tl5-hft-face makes every integral over t or over a face an upper integral.
  - It fixes α, β, ρ and the forms of lem:tl5-hfj-face (b) "face by face, with no condition on how they vary with the
    face".
  - It allows 𝔲_M to be a function of τ₁ alone, constant on finitely many intervals.
  - So a choice per τ₁-slab is within the text, and coarser than a choice per face.
  - The same paragraph bounds A_o on Σ₁(t, b′) by its supremum a_o(t) over Σ₁(t, v\*), and A_i by a_i(t) over
    Σ₂(u\*, t), at τ₁ = t and τ₂ = t. These are the faces M1 takes, and nothing there changes M1.

**The finer x grid, and the cap level 0.753451 in (1, D\*). The grid is the plan's (SCOPE-R row A (v)); the remark on
the present pin is true only for x (n1).**
- `mk6.py` (d21aef7b) adds xcap = cap · 0.625 K₃/(1 − cap), cap = min(s_b, c_*κ/2, capv), rounded **up** to 10⁻⁹,
  and steps of 0.01 between the chosen level's neighbours. Re-derived: 0.7597 at K₃ = 7,002.10 (s_b = 10⁻³) and 0.75345
  at 6,944.90 (s_b = 3·10⁻⁴), with 𝔰₁'s cap 1.73554·10⁻⁴ (computed).
- XF1's (1, D*) rule row is −27.70056, which rounds down to −27.71, 0.00056 below the present pin −27.70. **The present
  pin was not formed on another grid**: COMB27 formed it on the default 31 levels at the evaluator's K₃ = 5,669.59. It is
  out of reach because K₃ ≥ L = 7,002.10 (×1.235) lowers 𝔰₁ at every x, and at the cap level no x does better. It is
  reachable by the text's per-row constants: §3's offset at that row is +0.0145, which would put XF1's row near −27.686
  (estimated: the offset was measured at XSC's row, not XF1's). **No printed figure rests on it**: 𝒢^Φ moves the (1, D*)
  f pin by 0.6 decades anyway (C7: −28.31).

## 2. The offset (item 2)

**Where the four quantities are formed (read from `comb27/levelM_dz.py`, 38c26247; confirmed).**
- HMAX at 849: `min(c_*κ/2, max over PAIRS of min(ϑ₁ c1coef, ϑ₂ c2coef))`, one number for the run, before the choice
  loop. It enters 𝔨_♯, (1 − 𝔥)⁻¹ and the recovery constants.
- R22 and R22Q at 924–979: maxima over the s_b list × θ list of the k3b/k3c ratios, entering 𝔵^ψ (kA, lD, lJ) and the
  factor 1/(1 − x R22Q) (1737).
- G1X at 1378: `(1 + 2 max(SBLIST)) if CON2 else 2.0` = 1.02 with s_b ∈ {10⁻⁴, 3·10⁻⁴, 10⁻³, 10⁻²}, entering CP0v, Csu,
  Cs0u and the G0r brackets (1452–1528).
- PREFLIGHT's copies override each one: `PF_HMAX` (pf7 972), `PF_R22`/`PF_R22Q` (1104–1107), `PF_G1X` (1509), and
  `PF_HCAP` (2656) to lift the cap for R2 (read from the diffs).

**The text forms each with the row's own numbers (read).**
- def:tl5-hftheta-constants (87:9774–9782): 𝔰₁ is chosen per row under eq:tl5-hftheta-s1,
  0 < 𝔰₁ ≤ min(𝔰_♭, c_*κ_m/2, 𝔰_(θ,Θ)), and "the constants with index Θ are the constants with index ψ formed with 𝔰₁ in
  place of 𝔰₁^v … in 𝔨_♯ and the numbers formed from 𝔥 = 𝔰₁^v …, in the factors (1 − 𝔰₁^v)⁻¹, in 𝔵^z, 𝔵^ψ and 𝔵^ψ_q".
  So HMAX's place is the row's 𝔰₁, and R22, R22Q go with the row's θ, s_b and 𝔰₁.
- def:tl5-hfs-bounds (87:5620): 𝔤₁ := 1 + 2𝔰_♭, with 𝔰_♭ the row's (def:tl5-hfg-graded). The program's 1.02 is the
  largest s_b of the list.
- PREFLIGHT's table (162–167) gives these lines. Agrees.

**Re-run (computed).** RR5, (1, D_A), seed 1, u = −2.0, μ = 10⁻⁵, restricted to XSC's row (θ 0.6875, ϑ₂ 0.03,
s_b 3·10⁻⁴, split 0.99) with the four list values PREFLIGHT's `pflt` field records
(HMAX 7.499894532733134·10⁻⁴, R22 3.3022092460338335·10⁻³, R22Q 5.782046592022565·10⁻², G1X 1.02), on PREFLIGHT's
evaluator copy pf5 (md5 e2ee917e): **−20.61750 / −20.46780 at θ 0.6875, x 0.2, the XSC record's rule row field for
field** (the first 28 fields of the
  row identical, and identical to PREFLIGHT's R5; 15.6 minutes, peak RSS 1,056 MB).
- The same device in (1, D\*) (computed): RC7s, seed 1, u = −1.1, μ = 10⁻⁶, restricted to θ 0.8125, ϑ₂ 0.1,
  s_b 10⁻³ and 3·10⁻⁴, split 0.95, with the list values of the KF1 1S record (HMAX 1.735535883185363·10⁻⁴,
  R22 1.119341754762738·10⁻³, R22Q 3.402994242583593·10⁻², G1X 1.02), on pf7: C7p's (1, D\*) rule row, all 30 fields,
  and its same-floor row (item 3). So the restricted lists move nothing but the four list maxima in D\* too.
- These are the values levelM_dz.py forms from the full lists, as the KF1 record's `pflt` field holds them
  (`HMAX_list`, `R22_list`, `R22Q_list`, `G1X_list`; read).

**The other three cases (read and checked against the records).**
- R0, R1, R3, R4, R5 and R2 of PREFLIGHT's table (172–176) re-read from `pflt/run/levelV_*_R?.json`: every figure
  agrees to five decimals (computed).
- R5 equals the XSC record to all five decimals in all four cases.
- The split (180–182) re-computes from the records:
  - (1, D_A): HMAX 0.0014 / 0.0016, R22 and R22Q 0.0020 / 0.0020, G1X 0.0040 / 0.0040;
  - (1, D*): R22Q 0.0078 and R22 0.0067, with R4 = −27.69042 / −27.52179.

**"Conservative by 0.008–0.016 at their own rows" (computed from the records, R2 against XSC).**
- The figures: 0.00761 / 0.00789 (1, D_A); 0.01168 / 0.01199 (2, D_A); 0.01452 / 0.01453 (1, D*); 0.01642 / 0.01648
  (2, D*).
- The text's 0.0076–0.0164 for f and 0.0079–0.0165 for ϱ agree.
- The direction is right. Each constant is nondecreasing in the quantity it is formed from: HMAX in 𝔨_♯ and
  (1 − 𝔥)⁻¹; R22, R22Q in 𝔵^ψ and 1/(1 − x R22Q); 𝔤₁ in the brackets. So the list maximum gives an upper bound of each
  row's own constant (deduced).

**Two cautions (deduced).**
1. **R2 is the text's constants at that row (deduced from the code).**
   - R22 and R22Q depend only on (s_b, θ), and G1X only on s_b (924–979, 1378). So with the lists restricted to the row
     they are the row's own.
   - R2 then sets HMAX to the row's 𝔰₁ with the cap lifted.
   - So the offsets are the text's, but measured only at XSC's rows. As §3 says (190–193), the full rule would have to
     form them inside the choice loop, and none of §7's figures carries them.
2. **The offset helps the pins less than the corrections in item 1 hurt them.** In (1, D_A) the text's per-row constants
   give back about 0.008. M1's faces take about 0.07 (§3 below).

## 3. The provisional targets (item 3)

**Re-runs (computed).** Each is on a copy of PREFLIGHT's evaluator in S/rpflt/run/, with the same environment as its
C7p, read from `pflt/run/runs.done`:
- K₃ table L_1A/L_1S;
- PF_K3FAC 1, PF_CELLF 1;
- PF_GRES from P-RES2's element-chart chunks;
- PF_TAU step,tau,opt,strip;
- mk6's G0L_XL.

| run | rule row f/10 / ϱ/10 | same-floor row | against C7p |
|---|---|---|---|
| RC7p (1, D_A), full rule, pf7 | −21.12201 / −21.08148 (θ 0.75, x 0.25) | −21.12633 / −20.36570 (θ 0.625, x 0.45) | the rule row and all 65 front points bit for bit (25 min) |
| RC7s (1, D\*), pf7, restricted (θ 0.8125, ϑ₂ 0.1, s_b 10⁻³ and 3·10⁻⁴, split 0.95), list maxima set as in item 2 | −28.30874 / −28.04449 (θ 0.8125, s_b 10⁻³, x 0.5) | −28.30874 / −28.03585 (s_b 3·10⁻⁴, x 0.485348) | the rule row field for field (all 30 fields) and the same-floor row bit for bit (24 min, peak RSS 1,847 MB) |

RC7s covers only its restricted set, so its rows below the same floor are that set's and are not compared. C7p's rows
there come from other θ and splits, and `myfront.py` re-reads them from C7p's own record.

**Independent reading of every record (computed).** `rpflt/myfront.py` re-reads each record's rule row and its front
(`pfront`, or `rule_th` where no front was recorded). It applies the rule and the floor itself, with
fl2(v) = ⌊100v + 10⁻⁹⌋/100, and reproduces every row of §7's tables to five decimals:
- C7, C7p, C7g, C7r;
- C7s1.02, C7s1.08;
- the chart-g slack rows, from the C7s fronts shifted by Δ log₁₀ 𝒞_f with the rule recomputed by `shiftrule.py`;
- the front table at 394–399.

Every bracketed figure is the unrounded one rounded down. A few spot checks:
- −21.12201 → −21.13;
- −20.36570 → −20.37;
- −19.98048 → −19.99;
- −24.99998 → −25.00;
- −27.65684 → −27.66;
- −20.51581 → −20.52.

**The rule and the rounding against P-APPC2 (read).**
- P-APPC2 1349–1350: the targets are the level-four rule targets "at the choice that sec:appc-outcomes states, each the
  bound divided by ten and rounded down to two decimals". The choice is "chosen again by the evaluation's rule" (1355).
- PREFLIGHT's figures are log₁₀(bound/10) rounded down, and the rule row is the first row of largest min(f, ϱ), as
  COMB27's evaluator takes it. Both agree with the text.

**What the same-floor row is, and whether the text's rule picks it.**
- *Definition.* It is the row of largest ϱ among the rows whose f/10 rounds down to the rule row's two decimals.
- *The text's rule picks the rule row.* It is the rule's optimum.
- *But the text itself records departing from the optimum, and on the same criterion.* For (2, D\*) the table took
  the record's θ = 0.8125 row, not the optimum (θ 0.875), because "f rounds down to 10^(−24.70) in both rows, and this
  row's ϱ_t is 0.034 decades looser … so its pair is the looser one as printed, and both of its targets come from that
  one row" (P-APPC2 1361–1364). It also says "In three cases these are the rule's optimum" (1359).
- *So the same-floor row is admissible under the text's own practice.* Two conditions:
  - the table states the choice, as thm:tl5-hfaleph4 holds at any choice of the data;
  - both targets come from the one row.
- *Two small differences from the precedent* (n6):
  - The precedent took the pins' own θ. It did not search the front for the largest ϱ.
  - PREFLIGHT's "as COMB27 pinned (2, D\*)" (339–340) describes the same criterion, not the same search.

**What each costs, in (1, D_A) at C7 (computed from C7p's front).**

| row | data | f/10 unrounded [printed] | margin of f above its floor | ϱ_t [printed] | (2,1) margin (§4 below) |
|---|---|---|---|---|---|
| rule | θ 0.75, ϑ₂ 0.03, s_b 3·10⁻⁴, split 0.99, x 0.25 | −21.12201 [−21.13] | 0.0080 | −21.08148 [−21.09] | 0.64 |
| same-floor | θ 0.625, ϑ₂ 0.03, s_b 3·10⁻⁴, split 0.99, x 0.45 | −21.12633 [−21.13] | 0.0037 | −20.36570 [−20.37] | 1.36 |

- The two rows print the same f.
- The same-floor row gives up 0.0043 of unrounded f, so a later downward move of 0.004 drops its printed f to
  −21.14, where the rule row's would survive 0.008. In exchange it gains 0.72 decades of ϱ_t.
- **Neither margin survives M1 or M2.** M1 lowers f by 0.071 (RC7cr, below); M2's enclosures lower it by up to 0.16 more.
  So whichever row is chosen, both printed f targets move again. The choice between the rows is a choice about ϱ_t.
- **Neither row's ϱ_t is robust; the front is.** Once f binds, the rule takes the first row of largest min(f, ϱ), so
  its ϱ is whatever that row carries. The same-floor row's ϱ is the front's value at the printed floor, and the front is
  steep there: a few thousandths of f move it by tenths. §7's own tables show both rows jumping:
  - chart g at ×1.08: rule −20.58, same-floor −20.37;
  - (1, D_A) at ×1.02 against ×1.08: same-floor −20.35 and −20.56, for a 0.025 shift of f.
  What does not jump is ϱ_t a few hundredths of f below the floor: −19.44 at 0.05, −19.21 at 0.10 (C7p).

**The slack rows (computed).**
- Every slack figure of §7 (369–392) and §0 re-reads from the C7s records. The chart-g rows re-compute by shifting.
- Δf at the rule row is log₁₀ 1.02 = 0.00860 and log₁₀ 1.08 = 0.03342 in D_A, as stated.
- **What the slack does not cover (M2, M1).** The slack multiplies the face integrals, 𝔯, ε, R_ϱ, R₀ and sup W per
  cell (patch6, from the diff). It leaves 𝒞_f, the one input R-PHI-C shows can move by up to +0.16 decades.
- In (1, D_A) the text's S_F stands about 0.08 decades above the record (item 1). That is more than the slack's far end
  of 0.033, and it falls on the face integrals alone.
- So "at the slack's far end the f pins fall by a further 0.03–0.07 decades" (390–391) is not an envelope of what the
  text's forms will do. It is a fixed allowance smaller than two known effects.

**M1's effect on the targets (computed: RC7cr, (1, D_A)).**

- **What was run.** RC7cr is C7p on levelM_pf7c.py, with the switches `corner` and `tauw` on and every other setting
  C7p's.
- **Restricted lists.** A full-rule RC7c ran 90 minutes at about a fifth of a core and was stopped by its own time limit,
  with no record (runs.done). So RC7cr is restricted:
  - θ 0.625, 0.6875, 0.75; ϑ₂ 0.03; s_b 3·10⁻⁴; split 0.99, 0.9, 0.8. These hold C7p's rule, same-floor and front rows.
  - The four list maxima are set to C7p's values, by the device of item 2, which reproduces a full-rule row exactly.
  - The full rule's max-min is at least the restricted one's, so its printed f target is −21.20 or higher.

| row | C7p, full rule (the report) | RC7cr, the text's faces (restricted) | (2,1) margin, C7p → RC7cr |
|---|---|---|---|
| rule | −21.12201 / −21.08148 [−21.13 / −21.09] (θ 0.75, split 0.99, x 0.25) | −21.19323 / −20.94121 [−21.20 / −20.95] (θ 0.75, split 0.99, x 0.17) | 0.64 → 0.78 |
| same-floor | −21.12633 / −20.36570 [−21.13 / −20.37] (θ 0.625, split 0.99, x 0.45) | −21.19661 / −20.25430 [−21.20 / −20.26] (θ 0.625, split 0.99, x 0.35) | 1.36 → 1.47 |
| next-floor | −21.12633 / −20.36570 [−21.13 / −20.37] (θ 0.625, split 0.99, x 0.45) | −21.20539 / −20.24386 [−21.21 / −20.25] (θ 0.625, split 0.99, x 0.34) | 1.36 → 1.48 |
| floor − 0.05 | −21.16929 / −19.43547 [−21.17 / −19.44] (θ 0.625, split 0.9, x 0.45) | −21.24746 / −19.36821 [−21.25 / −19.37] (θ 0.625, split 0.9, x 0.34) | 2.29 → 2.36 |
| floor − 0.10 | −21.22578 / −19.20356 [−21.23 / −19.21] (θ 0.6875, split 0.8, x 0.27) | −21.28886 / −19.22148 [−21.29 / −19.23] (θ 0.6875, split 0.8, x 0.25) | 2.52 → 2.50 |

- **f falls by 0.071 at the rule row and 0.070 at the same-floor row** (computed). That is the face integrals'
  prediction at XSC's row: −log₁₀(0.42 · 10^0.1526 + 0.58) = −0.0707, with S_M's share 0.58 from PREFLIGHT's §5.
- **The printed f pin moves from −21.13 to −21.20.**
- **ϱ_t rises by 0.11 to 0.14** at the rule and same-floor rows. This is incidental: the rule re-chooses x, 0.25 → 0.17
  and 0.45 → 0.35.
- **The (2,1) margin at the rule row rises from 0.64 to 0.78.** The front a few hundredths below barely moves.
- **One caution.** The one front row common to both runs (θ 0.6875, split 0.8, x 0.25) moved by only −0.032 in both f and
  ϱ. So the shift is not uniform over rows, and a full-rule run should confirm the rule row.
- **(2, D_A) was not re-run.** From its face integrals, f falls by about 0.049 at XSC's row (estimated).

## 4. The production's margin (item 4)

**What is running (read; agrees).** s1A.cfg (md5 19fcb095): seed 1, layout B, p = 52, M = 184, p_ξ/p_v = 26/39, N_Ray 40,
(N_o, N_i) = (9, 25) in segment 0 and (9, 50) in segments 1–5, elements (2,1) with ξ ∈ [−8.13, −6.842] and
v ∈ [½, 2.1231]. ACCEPTED.md (b1a02907): segment 0's criterion 10⁻⁵⁷ failed at 3 of 480 cells, hand-off against the qd
reference 7.2·10⁻⁴². "By less than one decade" (PREFLIGHT 437) is not right for (15,1): 1.22·10⁻⁵⁶ is 1.09 decades over
(n4). The acceptance time is not in either file.

**The parts of B^ϱ (read from B-SOLV; every figure agrees).** §12.L's table: Λ₃ 9.86·10⁻²⁶ / 2.41·10⁻²⁶ (ξ-strips of
(2,2) / (2,1)), corners 7.87·10⁻²⁸ / 9.16·10⁻²⁸, v-strip 2.02·10⁻²² / 1.76·10⁻²² with max dF 3.13·10⁻⁴¹ (eleven decades
above q); §12: (2,2)'s own B₃ 1.12·10⁻²³, 98 % the reference's x-truncation; the tail₃ ≤ 10⁻²⁴ sizing at
N ≈ (126, 256, 326); §12.L: (2,1)'s majorant 6.1·10¹⁶ against (2,2)'s 2.7·10¹² (×2.3·10⁴); §12.M: ρ_x ≈ 2.1, 2.1⁻¹²⁴ ≈
10⁻⁴⁰, about 2·10⁻⁶⁰ at M = 184. The expected B₃ ≈ 1.2·10⁻²⁴ (own 10⁻²⁴ + ξ-strip 10⁻²⁵ + strip at the quantum level) and
the p-floor ≈ 10⁻²⁵ are estimates built from these, as labelled.

**The (1, D_A) table (PREFLIGHT 458–465).** The factors 10^0.527, 0.324, 2.187, 1.830 are P-RES2's (1, D_A) layout-A
2𝒢^ϱ_ij (meas_tables.md 32; `ana_s1r.txt`: A (0,0), (0,1), (1,0), (1,1)), for (1,1), (1,2), (2,1), (2,2). Every entry of
the table re-computes from ϱ_ij = ϱ_t − log₁₀ 2𝒢^ϱ_ij against log₁₀ 1.2·10⁻²⁴ = −23.92 and −25 (computed), e.g. C7's rule
row: −21.09 − 2.187 = −23.28, margin 0.64, p-floor 1.72; same-floor −22.56, 1.36; chart g −22.71, 1.21; f = −21.23:
−21.40, 2.52. "(1,1) and (1,2) have 2.3 and 2.5 decades" also re-computes. "f does not bind": μ²Λ₄ = 10⁻¹⁰ × 1.66·10⁻¹⁹
= 1.7·10⁻²⁹, μ^(3/2)Λ₃ = 6.4·10⁻³⁰, 7.6 and 7.5 decades below 10^(−21.13) and 10^(−21.23) (computed).

**The chart factor ×3.8 does not apply: it is already inside 2𝒢^ϱ_ij (M3).**
- Where ×3.8 comes from (read): B-SOLV §12 item 1–2 allowed "a factor 10 for the passage from the (t, σ, x)-derivatives
  of the certificate to the Lie derivatives of ϱ (the chart factors alone are ≤ 1.56 per order at u = −2:
  ∂_u = ∂_t/(|u + 1| h_i), h_i = 0.64; ≤ 3.8 at order 3)", when B^ϱ was held against ϱ_t itself (§12.L does the same
  against 2.14·10⁻²²). 1.56³ = 3.80.
- The present text holds B^ϱ_ij against ϱ_ij = ϱ_t/(2𝒢^ϱ_ij), with 𝒢^ϱ_ij formed "with the element's chart t, σ"
  (P-APPC2 1214–1221, eq:appc-target). In lem:tl5-hfphi-residual the passage from the chart's derivatives is n_α =
  Σ_b μ^((α₁−b)/2) |t_(α₁b)| |h′|^(−α₂) (87:10513), inside 𝒢^Φ_J; (a) gives μ^(k/2)|ℒ^J R̂ic| ≤ 𝒢^Φ_J(V) B^Ξ with B^Ξ
  bounding the (t, σ, x)-derivatives, and (c) needs B^Ξ_ℓ ≤ ϱ̄/(2 max 𝒢^Φ_J). So the chart factor is counted once, in
  the 10^2.187; subtracting log₁₀ 3.8 again counts it twice. P-RES2 adds that the maximising words of ϱ_t's factor are
  K13³, which carry no u- or v-derivative, so at the maximum the chart factor is 1 (meas_tables 29–30).
- So "0.06 if B-SOLV's chart factor ×3.8 applies in full" (PREFLIGHT 64–65), the "(× 3.8)" columns (458–465) and §9 item
  9 (551–552) should go. What can still lower ϱ_21 is the factor itself: node against supremum, the production's ĝ and,
  once enclosed, up to 0.27 decades (R-PHI-C; M2), and M1's shift of the rule row (§3 below).

**Can layout A's factors stand in for layout B's? Nearly, but not for the reason §9 item 7 gives (m1).**
- 𝒢^ϱ_ij is taken over the interior of U_ij, the element's use set (P-APPC2 1219–1221), and P-RES2 took it as the
  maximum over the lattice nodes of the use set (`pres2/ana.py` 2–3, 17–20). Layout B moves only box ends; "the
  partition, the use intervals and all other box ends [are] unchanged" (B-SOLV §12 item 3). So U_21 is the same set in
  both layouts, and PREFLIGHT's "Layout B's boxes are inside A's ... so A's factors bound B's if the factor is a supremum
  over the box" (546–548) argues from the wrong set.
- What does differ: the element chart (the box sets t, σ), which does not move the maximum since the maximising words
  carry no u- or v-derivative; the nodes (B's chart puts them elsewhere in U_21, so A's node maximum is not a bound on
  B's either way); and the background: P-RES2 used the provisional ĝ (appC_R528), and 𝒢^ϱ_ij needs the production's
  (R-PHI-C F1). (2,1)'s maximum lies on the row u = −2 (`ana_s1r.txt`: 1.810 on the row −2.4995, 2.187 on −2.0), inside
  U_21 in both layouts.
- So A's 10^2.187 stands in for B's to within node-against-supremum (not measured in D_A; +0.042 at (1, D*)'s maximum
  node) and the change of background (not measured). PHI-G's layout-B numbers on the production's ĝ settle both.
- The same holds in D\*, where §8's "whichever element holds the maximising node attains it in any layout" (520–522)
  is right for the use sets but again only to within those two.

**The D\* table and p (PREFLIGHT 486–522).** Every ϱ_ij and p re-computes (computed): p ≥ log₁₀(Λ₃/q) + 1 − log₁₀ ϱ_ij
with Λ₃/q ∈ [10²⁷, 2·10²⁸] gives 57–58 for every (2, D\*) row but the two front rows (56–57, 55–56), and 60–61, 61–62,
61–62, 60–61, 60–61, 58–59 in (1, D\*). The ratio's source is B-SOLV §12 item 5 ("5. Parameters (interim)"), not §12.L
(n5). The 2.1 and 2.4 decades are against G0v's −26.01 and −29.10, which B-SOLV's "state at 02:00" lists; §12 item 5
sized against G0t's −26.10 and −29.17 (2.05 and 2.33; n5). The floor's 1.0 decade is a direct comparison with ≈ 10⁻³³,
while the quantum rule asks Λ₃ ≤ ϱ_ij/10; under that convention the floor leaves nothing (deduced; say so). With
R-PHI-C's +0.042 the (1, D\*) worst ϱ_ij is ≥ 0.042 lower: p unchanged, the floor's 1.0 → 0.96 (deduced).

**What is measured, deduced and estimated, and whether the conclusion follows.**
- Measured: B-SOLV's Λ's at M = 124 on layout B; (2,2)'s own part at M = 124; the targets (float).
- Deduced: Λ₃'s quantum part fixed by p; the strips' fall by ≈ 19 decades with M (from ρ_x); the arithmetic of the
  margins.
- Estimated: the own parts at M = 184 (≈ 10⁻²⁴, (2,1)'s with a larger N), the v-strip at ≈ 10⁻²⁵, hence B₃ ≈ 1.2·10⁻²⁴.
- **"p = 52 suffices" follows.**
  - The quantum part is ≈ 10⁻²⁵.
  - The strictest ϱ_ij of any row is −23.28, at C7's rule row.
  - With the text's faces it is −23.14 (RC7cr's rule row, ϱ_t −20.95), and −23.41 after R-PHI-C's worst allowance on
    the factor.
  - So the p-floor is 1.45 decades or more below every row here, C7's rule row after the −0.27 included (estimated).
- **"The own part of (2,1) is what is at stake" follows as an estimate**: (2,1)'s majorant is ×2.3·10⁴ (2,2)'s, and no
  (2,1) own part is certified in any layout. It is at stake at the rule row (0.64 decades at C7's rule row; 0.78 with
  the text's faces, since the rule re-chooses x; 0.51 after R-PHI-C's worst allowance; all against the estimated B₃) and
  not at the same-floor row or below.

## 5. What follows for the coordinator: the options for the one re-pin in (1, D_A) (item 5)

No choice is made here.

**How to read the table.**
- **Targets** are log₁₀ f/10 / log₁₀ ϱ_t, rounded down:
  - first as C7 measured them (PREFLIGHT, reproduced here);
  - then with the text's faces (M1, RC7cr, computed; restricted lists, item 3).
- **The (2,1) margin** is log₁₀ of ϱ_21 = ϱ_t/10^2.187 against the expected B₃ ≈ 1.2·10⁻²⁴ (−23.92; estimated). There
  is no ×3.8 (M3).
- **The bracket** is that margin after the worst of R-PHI-C's allowances on the factor (−0.27; M2).
- **How M2 moves f.** 𝒢^Φ's enclosures in place of P-RES2's floats lower every row's f by the same amount, up to 0.16
  (R-PHI-C; M2). Re-reading C7p's front under a uniform shift of f, the rule row and the same-floor row stay the same
  rows at every shift up to −0.16; only their printed f falls (computed, `shiftrule.py`). So M2 moves each option's f
  target by up to −0.16 and leaves its ϱ_t unchanged.

| option | targets, C7 (report) | (2,1) margin | targets with the text's faces (RC7cr) | (2,1) margin [after −0.27] | f after M2's worst (−0.16) | what must be measured (besides M1, M2) |
|---|---|---|---|---|---|---|
| **rule row** | −21.13 / −21.09 | 0.64 | −21.20 / −20.95 (θ 0.75, x 0.17) | 0.78 [0.51] | −21.36 | (2,1)'s own part at M = 184; layout-B factor on the production's ĝ (PHI-G) |
| **same-floor row** | −21.13 / −20.37 | 1.36 | −21.20 / −20.26 (θ 0.625, x 0.35) | 1.47 [1.20] | −21.36 | the same two, with 1.2 decades of room; a stated choice (P-APPC2's (2, D\*) precedent) |
| **chart g** | −20.87 / −20.52 | 1.21 | ≈ −20.94 / not run (f estimated) | not run | ≈ −21.10 | B^Ξ_ij under g (§9 item 6); the chart-g factor 2𝒢^ϱ_ij |
| **front, floor − 0.05** | −21.18 / −19.44 | 2.29 | −21.25 / −19.37 | 2.36 [2.09] | −21.41 | nothing that decides it; the row must be stated |
| **front, floor − 0.10** | −21.23 / −19.21 | 2.52 | −21.29 / −19.23 | 2.50 [2.23] | −21.45 | the same |

Notes on the table:
- f in the "after M2" column is the RC7cr floor lowered by 0.16, R-PHI-C's bound. It is not a measurement.
- The front rows' f is the floor each is read at; the unrounded rows are in item 3.
- Chart g's f with the text's faces is C7g's −20.86867 lowered by RC7cr's 0.071 (estimated). C7g with `corner,tauw` was
  not run.

**What each option needs measured, besides M1 and M2, which every option needs.**
- **Rule row.**
  - (2,1)'s own part at M = 184. It is uncertified in any layout, with a majorant ×2.3·10⁴ (2,2)'s. At 0.78 decades, and
    0.51 after R-PHI-C's worst allowance, it decides the option.
  - PHI-G's layout-B factor on the production's ĝ (m1). Every 0.1 there is 0.1 of margin.
- **Same-floor row.**
  - The same two, with 1.2–1.5 decades of room.
  - It is admissible by P-APPC2's own (2, D\*) precedent, provided the table states the choice (item 3).
- **Chart g.**
  - B^Ξ_ij under the global chart (§9 item 6). P-RES2's chart g is the element chart rescaled, so it is usable only with
    the certificates multiplied by (h_g/h_i)^(β₁) ((3/2)/h′_j)^(β₂). It gains its 0.25 decades on f less the rise of
    B^Ξ under that multiplication ("The certificates decide; they are not yet entered", meas_tables 42–47).
  - The same multiplication bears on the (2,1) margin, since the 1.21 holds chart e's certificates against chart g's
    ϱ_t. The factor itself is chart-free (K13³, meas_tables 29–30).
- **A row lower on the front.**
  - Nothing new for ϱ: 2.3–2.5 decades absorb the own part's uncertainty.
  - The f side: the production has about 7.5 decades on f (μ²Λ₄ ≈ 1.7·10⁻²⁹ against 10^(−21.23)). So 0.05–0.10 of f
    costs nothing the production can feel.
  - Two costs:
    - It gives up f that Appendix C's pins print, and the printed f is the stricter target in every case.
    - The front is steep, so the pinned row must be stated.

**Which of PREFLIGHT's §9 items block the re-pin (deduced).**

| §9 item | blocks the (1, D_A) re-pin? |
|---|---|
| 1. K₃ over D^κ | **No, with an allowance.** In D_A the closing sets f at a fixed row, and K₃ moves f only through the rule's re-choice: −0.006 at 1.32 L (§2). A pin with 0.01 of f to spare covers a cover up to RIG-LIE2's ×1.33. |
| 2. W, the C_S constants and K₃ over D^κ stay node maxima | **Not by itself.** In D_A W enters only the 𝔰₁ route, which stood 0.011 decades above the binding closing at XSC's row (§5). M1 raises S_F and so lowers the closing further, which widens that gap. It must still be enclosed before the pin is a bound. |
| 3. The strip is an extrapolation | **Yes.** It is inside every slab figure, and at (1, D_A) it carries about +0.014 of S_F (SLAB-G). It must become a bound before the f target is one. |
| 4. Which row is pinned | **Yes.** It is the choice this table sets out. |
| 5. No certificates | **Yes for the rule row; no for a row lower on the front.** The same-floor row and chart g sit in between. |
| 6. B^Ξ under chart g | **Only for chart g.** |
| 7. Factors on layout A | **Bears on the margin, not the targets.** See m1: the use sets are the same, so what remains is node against supremum and the background ĝ, which PHI-G measures. |
| 8. Per-row constants not in the rule | **No.** They are conservative and would give back about 0.008 of f. |
| 9. The chart factor ×3.8 | **No.** It does not apply (M3). |
| 10. D\* has no solve | **No.** It does not bear on (1, D_A). |

**And two that §9 does not list, which do block:**
- **M1.** The faces with the text's weight and corner. f moves by −0.071 in (1, D_A) (RC7cr; restricted lists), about
  −0.05 in (2, D_A) (estimated).
- **M2.** 𝒢^Φ as enclosures in place of P-RES2's node floats. f moves by up to −0.16, and the factor by up to −0.27.

## 6. Consistency (item 6)

**§0 against the sections (computed from the records and the report's own tables).** Every §0 figure agrees with its
source section and with the records.

*The summary table (40–45) against §7's tables:*
- every rule, same-floor, slack and chart-g figure.

*The f falls:*
- in the element charts, 0.51, 0.45, 0.61 and 0.43, giving "0.43–0.61";
- with C7r, (2, D\*) 0.28;
- in chart g, 0.25 and 0.26.

*The Δ table (52–60) against §2, §4, §5, §6 and §7:*
- §2: −0.0020 / −0.0954 and −0.0053 / −0.1457;
- C7r − C7: +0.0044 / −0.5684 and +0.1477 / +0.0148;
- §4: −0.508, −0.428, −0.617 and −0.457 / −0.042, and −0.254 and −0.258 in chart g;
- §5: +0.005, −0.018, and 2–3·10⁻⁵;
- §6: +0.00038 / +0.04258 and +0.00188 / −0.00615;
- §7: the slack figures.

*The offset bullet (61–66):* against §3.

*The margin bullet (67–76) against §8:*
- 1.26, 0.64, 1.36, 1.21, 2.29–2.52, 1.72;
- 57–58, 60–61, 61–62;
- 1.0.

**Within the report, small mismatches (all n).**
- §7 419: "𝒢^Φ alone is 0.508, 0.428, 0.617 and 0.473 (§4)". The last is Δ log₁₀ 𝒞_f. The f change in (2, D\*) is
  0.457 (§4 210, §0's table). "The rest" (422) uses 0.473 and gets +0.039; with 0.457 it would be +0.023. Name which.
- §8 487: Λ₃/q ≈ 10²⁷–2·10²⁸ is B-SOLV §12 item 5, not §12.L.
- §8 506–509: B-SOLV's §12 item 5 sized p against G0t's −26.10 and −29.17. The −26.01 and −29.10 quoted are G0v's,
  from B-SOLV's "state at 02:00". This gives 2.05 / 2.33 rather than 2.1 / 2.4 decades, and the p ranges do not change.
- §8 515: "In (2, D\*) the margin is 4.5 decades or more". It is 4.48 at the slack row, so "4.5" should be "4.4".
- §8 437: "failed at 3 cells by less than one decade". The worst is 1.22·10⁻⁵⁶ against 10⁻⁵⁷, which is 1.09 decades.
- Line 8: "under ulimit 2.5 GB". That holds for the k3scan jobs (`k3scan/job.sh`: `ulimit -v 2500000`). The evaluator
  runs were held by runR.sh's RSS watcher (kill above 2.5 GB, `run/runR.sh` 70), not a ulimit.

**"Computed" figures against records.**
- Every "(computed)" figure of §1–§7 re-reads from its record in S/pflt/run/:
  - §1's L/K₃ table from the KF1 records' `pflt.k3floor`;
  - §2's rows and pin rows;
  - §3's R-table;
  - §4's RGE/RGG 𝒞_f;
  - §5's T5 table and its attribution (pft fields);
  - §6's XF1 rows;
  - §7's C7/C7p/C7g/C7r/C7s rows and the front.
- §8's arithmetic re-computes.
- Two re-runs of my own reproduce the records exactly:
  - RC7p (1, D_A) gives the rule row and all 65 front points bit for bit;
  - RR5 (1, D_A) equals the XSC rule row field for field.

**Labels.** Mostly used as defined (17–20). Four places claim more than was done:
- **§5's switch table, 230: "as the text's faces".** The tau switch samples Σ₂ on grid rows only and keeps the
  evaluator's φ(u, v). The faces are the text's in position, not in the integrand's weight or the inner face's corner
  (M1).
- **§5 268–271 and the (1, D\*)/(2, D\*) rows of 255–256: "(computed)".** They are computed. But they measure the
  artefact of M1, not the text's S_F, and are read as the text's.
- **§0 and §7: the slack "range" is labelled computed** and is computed. The text reads it as the far end of what the
  text's forms can do (390–391, §0 "slack" column). That is an estimate, and below two known effects (M2, M1).
- **§8's "× 3.8" columns** are labelled as a case "in case the certificate's derivatives need it". The text says they
  do not (M3).

Elsewhere: "deduced" is used for code readings and arguments, "estimated" for the strip and the M = 184 parts, and
"read" for B-SOLV and P-RES2 figures, as defined.

## Files (S/rpflt/; md5, first eight hex digits)

- **Notes:** NOTES.md.
- **The evaluator copies:**
  - run/levelM_pf7.py (04ddb396) and run/levelM_pf5.py (e2ee917e): PREFLIGHT's, copied.
  - run/levelM_pf7c.py (265be42a): pf7 with the switches `corner` and `tauw`, built by run/mkpf7c.py; diff in
    d_pf7_pf7c.diff.
  - Diffs of PREFLIGHT's copies against levelM_dz.py: d_p1_pf5.diff, d_pf5_pf7.diff, d_pf7_pf8.diff.
- **Drivers:** run/pf.sh, run/runR.sh (PREFLIGHT's with the paths changed), run/c7p.sh, run/c7c.sh, run/r5.sh,
  run/r7s.sh, run/rc7cr.sh. Every start and end, with rc and peak RSS, is in run/runs.done.
- **Records:**
  - run/levelV_s1_4_-2.0_vq_dDK_RC7p.json (the C7p re-run, (1, D_A));
  - run/levelV_s1_4_-2.0_vq_dDK_RR5.json (R5);
  - run/levelV_s1_4_-2.0_vq_dDK_RC7cr.json (the text's faces, restricted lists; the full-rule RC7c left no record);
  - run/levelV_s1_4_-1.1_vq_dDK_RC7s.json ((1, D\*), restricted with the list maxima set).
- **Readers:** myfront.py (the rule, the same-floor and next-floor rows and the front, read from a record), shiftrule.py
  (the rule on a front shifted in f), anaCr.py (RC7cr against C7p; anaC.py was its full-rule twin, unused).
- **Faces:** sf/sfcheck.py (PREFLIGHT's `pf_sf` body on SLAB-G's dumps), sf/sfcheck2.py (with `corner`, `tauw`),
  sf/sfdirect.py and sf/sfdirect2.py (direct quadrature of the text's faces), sf/pffuncs.py.
- **The fixed copy:** PREFLIGHT.fixed.md, built by fixcopy.py from PREFLIGHT.orig.md (34f3da35) and fixvals.json.

md5s: PREFLIGHT.fixed.md 553c79a4; PREFLIGHT.orig.md 34f3da35; levelM_pf7c.py 265be42a;
levelV_s1_4_-2.0_vq_dDK_RC7p.json 03d56929; levelV_s1_4_-2.0_vq_dDK_RR5.json 48653176;
levelV_s1_4_-2.0_vq_dDK_RC7cr.json 03ea9e5e; levelV_s1_4_-1.1_vq_dDK_RC7s.json a09ea88e.
