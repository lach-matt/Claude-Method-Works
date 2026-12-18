# R-PORT-B: an independent reading of PORT-B's letter-free ports

Reader: R-PORT-B (independent). Date: 2026-12-06.

`S` is the session scratchpad: `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`.

**What I read**
- The report, `notes/reports/PORT-B.md` (b02ac09a, 497 lines, as committed at 1d4fa7ab). `S/reader/reports/PORT-B.md`
  (29dc0210, 453 lines) is the same text wrapped at a different width. **Line numbers below are those of the repository
  copy.**
- PORT-B's code and outputs in `S/portb/`. Every md5 the report lists matches the file on disk (code, JSON, NOTES.md).
- The text, `chapters/87-ten-l5.md` (6a21e38a), at every line the report cites, and at 3676–3735 (the frame, ω_i, 𝔇_V),
  4540 (𝔡), 4613 (ϰ₀), 7312–7318 (𝔠^D, 𝔠^(D,7)), 10818–10846 (𝔟_o, 𝔟_Π, C₁^Π, Σ^Π, s_Π), 11048–11104 (λ̄_M, d_K,
  𝔨_(γ∥), the three ways), 11436–11452 (lem:tl5-hflambda-dir), 11739–11758 (the counts) and 11908–11920 (𝔎^ℵ).
- The evaluator `S/comb27/levelM_dz.py` (38c26247) at 74, 278–412, 728–764, 1376–1422 and 1689; COMB27's `runC.sh`,
  `cases.sh` and `envs.txt`.
- RIG-S3-A2.md (status words, §2b, §3), SCOPE-R §2.1 and §4(c), R-RIG-AUD1 and R-RIG-AUD2. The engine PORT-B runs on
  (`S/portb/tmk.py` 2e5430af, `ball.py` 379625b6) is byte-identical to the copy R-RIG-AUD2 confirmed with its fixes.

**Where things ran.** Everything I ran is under `S/rportb/`. PORT-B's code and outputs were copied unchanged to
`S/rportb/code/`; reruns wrote into `S/rportb/st/` and `S/rportb/rerun/`; `S/rportb/g0` and `S/rportb/g0c` are symlinks so
that the code's relative paths resolve. Every job ran through a copy of PORT-B's `job.sh`: autogroup 10, OOM score 800,
`nice -n 19`, one thread, `ulimit -v 2500000`, one job at a time, started only with more than 4,000 MB available, each
under an explicit timeout. I edited no repository file and nothing under `S/portb/`, `S/rig*`, `S/comb27/` or
`S/scoper/`, and committed nothing.

**Labels.** *Reproduced*: I reran it and got the same numbers. *Checked*: I read the code against the text and found it
right. *Proved*: the argument is given here.

---

## Verdict: **CONFIRMED WITH THE FIXED COPY**

Every enclosure PORT-B builds is sound, every transcription I checked is right, every selftest passes again with the
numbers the report quotes, and every rerun reproduces PORT-B's JSON field for field. One claim of proof overreaches: item
2 calls "Proved" what is formed with A2's FLOAT stub providers (M1). It is a relabelling; no value changes. The fixed copy
is `S/rportb/PORT-B.fixed.md`.

| item | verdict |
|---|---|
| 1. Λ1, 𝔨_dir^Λ per order-1 cell | **confirmed**: transcription exact, enclosure outward, 0 failed cells, nodes reproduced |
| 2. Λ2, 𝔨_dir^Λ through 𝔟_Π, Σ^Π, s_Π, C₁, C_(1,ϱ) | **confirmed as letter-free parts**; "Proved" for Σ^Π, s_Π, C₁^Π, C₁^G, k_rec and the entry is wrong: they are FLOAT through the stubs (M1) |
| 3. ℵ2, counts by kind and 𝔎^ℵ | **confirmed**; two wording slips in the controls table (n1, n2) |
| 4. Π1, way 3, C_P⁰, ϰ₀, SH_KEEP | **confirmed**; SH_KEEP's conditions incomplete (m1), L0 mislabelled (m2), ϰ₀'s three steps unproved in the report and proved here (m4) |
| 5. Π2, the transport pairs | **confirmed** |
| 6. Seed 1's order-2 table | **confirmed**: every cell's bound holds, the table covers D*, and `done = False` only means the budget ran out; the report should say so (m5) |
| The finding that (b) survives the flipped sign | **true**, and proved here for every off-diagonal of modulus at most \|T\|⁻²𝔨̃_γ |

## 1. Findings, by grade

### Major

**M1. Item 2's "Proved" covers quantities formed with the FLOAT stub providers.** PORT-B.md 106–109, 159–161, 163–167;
also the moves at 138–155 and 299–322.
- *What is wrong.* Lines 106–109 say "Proved on every EntryPi cover cell" for 𝔟_Π, C₁^Π, C₁^G, k_rec, Σ^Π membership, s_Π
  and the entry. Every one of them is formed with A2's stand-ins:
  - `portrun.py` 94 and 100 (`_ells`) take 𝔵^ψ = 0.12, 𝔰₁ and α_A = 1 from the providers, so 𝔩_D^Θ, 𝔩_J^Θ, 𝔩_D^∂ and
    𝔩_J^∂, hence 𝔟_o, 𝔟_Π and C₁^Π, carry them;
  - 110 (`_bo_lo`) and 114–116 (`_bP_up`) add ϖ′ = 10⁻⁶;
  - 208 (`terms2`) puts 𝔰₁ and 𝔵^ψ_q into k_rec and into the factor (1 − 𝔵^Π_q)⁻¹ of the entry.

  RIG-S3-A2 labels exactly these objects "FLOAT ... letter-free parts PROVED for the stated choices", and PORT-B's own
  logs print `status FLOAT` (`portrun_s1_A.log` line 12). The report agrees at 478–479 ("Σ^Π membership and the
  (1 − x^Π_q)⁻¹ factor depend on them"), so it contradicts its own headline. The W moves (138–155, 315–322) and the
  weighted C_P⁰ (299–306) also carry the FLOAT rates placeholder.
- *What does hold without condition:*
  - the 𝔨_dir^Λ enclosure inside 𝔟_Π;
  - lemma (c)'s per-cell comparison `b_le`, 𝔟_Π^Λ ≤ 𝔟_Π. It holds for every value of the providers, because 𝔟_Π is
    increasing in 𝔨_dir and the 𝔩's are the same on both sides;
  - every letter-free ingredient.
- *What is conditional on the stubs:*
  - 100 % Σ^Π in 1A, 2A and 2S, and the 99.716 → 99.728 % in 1S;
  - C_(1,ϱ)^Π's gain of 0.72–0.78, which needs a cell to be in Σ^Π;
  - every C₁, entry and W ratio.
- *Fix.* Relabel 106–109 as "letter-free parts proved; FLOAT through the stub providers (and, for W and the weighted
  C_P⁰, the FLOAT rates)". Say at 159–167 that Σ^Π membership, and so s_Π, is decided with the stubs. The fixed copy does
  both. No number changes.

### Minor

**m1. SH_KEEP: the conditions under which the evaluator's minimum is the text's are incomplete.** PORT-B.md 265–266.
- *What is wrong.* The report names U_A0 = U_B0 = 1 and P20K0 = 1. The equality of `gf_`/`gh_` (levelM_dz 1418–1419)
  with the minimum of three ways at 87:11101 needs five more things:
  - **SH_ROT = 1.** `sh_w2` is reached only with SH_ROT or SH_JNT (1417). With SH_JNT alone, it returns the joint form
    `sh_jnt` (371–380), not way 3.
  - **SD_K1 = 1.** It is asserted at 353, and it is what makes way 1's `kk1` equal 𝔨_γ (294).
  - **SK_THC off.** With it on, 386–388 and 401–403 add max(min_θ E1, min_θ EB). That can lie *below* the text's
    min_θ max(E1, EB), so the evaluator would fall below the text.
  - **SH_DDF ≥ 1.** At 322, a smaller factor could take DD2 below d_K².
  - **LON on** (G0P_L, 733). U_A0 and U_B0 are gated by it (761–762).

  COMB27 satisfies all of them: `envs.txt` sets SH_ROT = 1; `runC.sh` q_dDK sets SD_K1 = 1 and P20K0 = 1; SK_THC, SH_DDF,
  G0P_L, G0U_A, G0U_B and SH_KEEP are unset, so they take their defaults. The verdict "yes" stands.
- *Fix.* List them (done in the fixed copy).

**m2. L0 is not an evaluator–text difference and not an "upper form".** PORT-B.md 270–272, 342–346, 488–489.
- *What is wrong.* levelM_dz 1383 says what G0V_L0 is: "the zeroth-order forms, weight exp(−L0 (v_b − v)) on v0^4,
  cost L0 in u_0^a". That is lem:tl5-hfomega-zero itself, at a family of non-constant forms with 4ℓ_γ = L0
  (α = 𝔲₀^a + 4ℓ_γ, 87:11088). COMB27 picks L0 per face from {0, 0.1, 0.3, 1}, which includes the constant forms.
- *So:*
  - the evaluator's α with L0 = 0.3 is the text at another admissible choice, paid for by a smaller weight elsewhere;
  - the h ratio of up to 1.248–1.341 at 342–346 is that choice's integrand without the weight that pays for it, so it is
    not "the cost of differences 1–2" and errs on neither side as a whole;
  - only DD2 = 6·DZ1² (≥ d_K², since d_K² is a sum of six |D̂K_ab|², each at most DZ1²) and the triangle D (≥ |D̂∂_γ|)
    are upper forms of the text.
- *Fix.* Reword difference 2, the sentence at 346 and "What is left" #7 (done in the fixed copy).

**m3. The node comparisons of items 2, 4 and 5 are not against the evaluator's float, and the report does not say so.**
PORT-B.md 19–20, 169–170, 335–346, 430–433.
- *What is compared, per item:*
  - **Item 1.** The cell bound is compared with the evaluator's own `_KJ` (`progx.kdir_joint`), as the brief asked.
  - **Item 4, ϰ₀.** Compared with `levelM_dz` 412 (`progx.kap0`).
  - **Item 5.** Compared with the evaluator's D and c₀.
  - **Item 4, way 3 / If / Ih, and item 2's 𝔟_Π^Λ.** Here the "point" is the pipeline's own thin enclosure at the node
    (`portrun.node_terms`, `pi2kap` `Ddg_nodes_thin`), and the "text float" is `progx.way3` fed partly with the
    evaluator's float fields (λ̄_M, 𝔨_∥, c, 𝔨_γ) and partly with the point enclosures (u0, |D̂∂_γ|, 𝔨₀^j, d_K²,
    |D̂T| = (sumDZ2 − dK2)^½; `portrun.py` 389–395).
- *Why it is so.* The evaluator's own C_S integrand is formed at its own 𝔲₀, a different weight, so it cannot be compared
  cell by cell.
- *Assessment.* The checks are sound and pass. I reran 1A (section 2.4). But "the evaluator's own grid" at 19 reads as
  "the evaluator's float", which they are not.
- *Fix.* Say per item what is compared (done in the fixed copy).

**m4. ϰ₀: the three steps are right, but the report proves none of them, and its checks cannot test step 2.** PORT-B.md
358–363, 369, 486–487.
- *What is wrong.*
  - The report gives step 1 a one-line reason, step 2 a sketch, and step 3 no reason.
  - `pi2kap.selftest_kap0` draws fields that already obey the three inequalities, so it tests the algebra only.
  - At the nodes, the evaluator's 𝔡 is itself 4·omop, so the comparison cannot see step 2.
- *Assessment.* All three steps are correct, and step 2 is an equality. The proof is in section 2.5. The text does not
  need to state the bound: ϰ₀ is defined pointwise at 4613, and the per-cell bound belongs to the rigorous layer. But the
  appendix that quotes per-cell ϰ₀ should carry the derivation. The sentence at 369, "the evaluator equals the
  definition exactly", is true, and the reason is that step 2 is an equality.
- *Fix.* Add the proof (done in the fixed copy, under item 4).

**m5. Item 6 does not say what `done = False` means for the table's use, or that seed 1's first cover had failed
cells.** PORT-B.md 451–454.
- *Facts, checked in section 2.6:*
  - The run stopped because the budget was spent (2,432 computed + 8·64 > 2,600), with 1,744 cells still hot.
  - Every cell's bound holds, and the table covers D*.
  - The level-0 cover had cells whose enclosure failed (U = ∞ for all seven names at level 0); level 1 replaced them.
  - The gaps are wider than seed 2's (Rcal U/L − 1 = 16.0 against 4.8, 𝔯_♯ 13.0 against 4.2, C1 8.5 against 2.8).
  - The table *is* used: portrun's (1, A) and (1, S) runs look up z₁^υ, z₂^υ, 𝔯_♯, K_rec^r and 𝔨_Γ^υ in it.
- *Fix.* Add these facts (done in the fixed copy).

### Nits

- **n1.** PORT-B.md 205, the ℵ2 negative-control row.
  - The first control is 𝔠^(o) keeping 𝔠^(β) (`Kinds.cO(wrong=True)`), not 𝔠^(δ).
  - The counts are 8,000 of 8,000 (n = 3, 4) and 16,000 of 16,000 (n = 1–4; β₁β₁ for (β₁ − 1)(β₁ − 1)), not "8,000 of
    16,000".
- **n2.** PORT-B.md 199, "𝔎^ℵ is monotone in the letters". Check (7) of `aleph.selftest` tests the *counts* in Λ₁..Λ₄.
  𝔎^ℵ inherits the monotonicity because its coefficients are non-negative, but that inheritance is not what is tested.
- **n3.** PORT-B.md 47–62.
  - The 400-point containment and the controls "thin point × (1 + 1e-7)" and "the wrong sign" run in `kdirL.run()`, not
    in `selftest()`.
  - `kdirL.py`'s selftest item (4) (line 171) is an empty comment.
  - `cs3.py`'s docstring item (3) (line 128) still describes the λ_min control that line 253 of the report says was
    replaced.
- **n4.** PORT-B.md 81–88, "What it moves". The ratio column is over the EntryPi cover (portrun logs, `cover Lambda2`),
  while the sup column is over the order-1 tables (`kdirL_s*.json`). For example, the EntryPi cover's sups for 1A are
  2.9824 → 2.8863, and the table prints 2.9826 → 2.8865. Each column is right for its own source; the caption should say
  which is which.
- **n5.** PORT-B.md 159. Σ^Π asks 𝔟_Π ≤ 𝔟_o "for each of these families" (87:10843): {B} with n = 1, Γ, and the υ-family
  ΓB. `portrun` checks n = 1 and n = 7. The υ-family is covered because, at A2's choice υ = υ₀(p) (the equaliser),
  𝔨_Γ^υ = 7^½K_rec^r and 𝔞_𝔄^υ(Γ) = K_rec^r𝔞_𝔄(Γ) exactly (entry_pi2 docstring). Its 𝔩's are then Γ's. Say so.
- **n6.** PORT-B.md 124–127, 156, on L2.
  - "Lemma (c) does not cover it" is right: (c) compares at fixed choices. But L2 is another admissible choice, not a
    wrong one.
  - Its s_u was scanned (`portrun.py` 134) with the *old* 𝔨_dir in 𝔟_Π, while its brackets use 𝔨_dir^Λ (147). The scan's
    objective is therefore not L2's own. This is harmless, since any s_u is valid, but "s_u rescanned with 𝔨_dir^Λ"
    overstates.
- **n7.** PORT-B.md 255 and 268–273.
  - "The check 6·d_K² ≥ … holds" is garbled. The check is that way 3 is nondecreasing in DD2, so DD2 = 6·d_K² can only
    raise it.
  - The differences list omits that the evaluator's α in way 3 also carries the triangle D of item 5
    (`d_ = Ddg`, levelM_dz 1405–1406). It errs high.
- **n8.** PORT-B.md 64–66. The finding about the flipped sign is true, but the reason given is not a reason. That the
  larger eigenvalue "rises with the off-diagonal entry's square" makes the flipped λ *larger*, which is the opposite of
  slack. The proof is in section 2.5.

### Observation (not a finding against the report; not traced further)

The evaluator multiplies C_(1,ϱ) by `SD_RRF` = max over its grid of |∂_γ^1|/|∂_γ| whenever SD_RHO is on, which COMB27's
SD_DIR = 1 implies (levelM_dz 290–293, 1376, 1689). That applies the Π gain at every point. The text grants it only on
Σ^Π (87:10843–10845, s_Π := |∂_γ| off Σ^Π). On PORT-B's evidence, which is FLOAT through the stubs, Σ^Π is the whole
cover in 1A, 2A and 2S and 99.7 % of it in 1S, so the difference would be confined to that 0.3 %.

---

## 2. The six checks

### 2.1 Transcription, symbol by symbol (checked)

**Λ1 (87:11442–11446, `kdirL.item3L`).**
- The two diagonal entries are |T|⁻²𝔨_γ and |T|⁻²𝔨̃_γ + 𝔨_ℓ^Λ. The off-diagonal is |T|⁻²(1 − κ′/c), with κ′ = 1/100
  enclosed by `ar.K(1, 100)`.
- 𝔨_ℓ^Λ = R⁻²e^(2(P+Q))·κ′²b2G·𝔨_(E₁) + 𝔨̃_γ·tr M⁻¹, where `ilam_terms[0]` is R⁻²e^(2(P+Q)) and the sum of the three
  `ilam_terms` is tr M⁻¹.
- The max with λ_M⁻¹𝔨_γ is taken last.
- The evaluator's `_KJ` (levelM_dz 334–338) is the same expression.
- The old 𝔨_dir of 87:10718 is the evaluator's bisection's closed form, with A0 = |T|⁻²𝔨_γ, a = |T|⁻²𝔨̃_γ,
  B0 = λ_M⁻¹𝔨_γ and b = λ_M⁻¹|∂_γ^∥|²𝔨_(E₁) + 𝔨̃_γ tr M⁻¹. Its secular equation is the one the report names.

**Λ2 (87:10818–10846, `portrun`/`entry_pi2.ells`).**
- 𝔟_o = |∂_γ|²(𝔩_D𝔨₂′^½ + 𝔩_J′(𝔨₂^j)^½)².
- 𝔟_Π = (𝔨_dir^½ + 𝔩_D^∂𝔨₂′^½ + 𝔩_J^(∂′)(𝔨₂^j)^½)², with 𝔩_J^(∂′) = 𝔩_J^∂ + |∂_γ|(2ϖ′)^½.
- The 𝔩's of 10833–10838 carry the family factor (43n)^½. 𝔞_𝔄(𝔚) = (43n/2)^½α_A enters only through the provider.
- s_Π := |∂_γ^1| on Σ^Π and |∂_γ| elsewhere. A cell not proved in Σ^Π takes max(|∂_γ|, |∂_γ^1|)², which is correct
  for a cell that may straddle Σ^Π.
- C_(1,ϱ)^Π is C_(1,ϱ)^j with s_Π² under the supremum.

**ℵ2 (87:11741–11755, 7315–7318, 11910–11918; `aleph.Kinds`, `aleph.Kaleph`).**
- β₁^≤ and β₁^> split on b − j ≤ a + 1.
- 𝔠^(β) is the part with k₂ ≥ N − 1 and k₄ = 0.
- 𝔠^(o) drops 𝔠^(β), removes the −1 through β₂(n) − 1 at k = (0, 0, 0, n), and adds 𝔰_♭𝔠^(3♮).
- 𝔠^(v), 𝔠^(δ) and 𝔠^(𝔷) carry 16λ̂λ̂ over (k₁, k₂), with the arguments (k₃, k₄) and (k₄, k₃) as in the text.
- 𝔠^(D,7) has λ̂(7ν′), 7^(min(k₃,k₄)/2) and χ.
- 𝔎^ℵ carries the weights μ^((j−j′)/2)𝔮_(jj′), C_P′ = max(C_P⁰, C₁), 𝔎′ = max(C_P⁰𝔨_A, C_P′𝔨_B) and the six terms of
  eq:tl5-hfaleph-kd in order.
- The add-up identity against k3b's difference form, at three values of 𝔰_♭, ties 𝔰_♭𝔠^(3♮) to the total.

**Π1 (87:11048–11101, `cs3.way3`).**
- λ_θ = μαλ̄_M/θ.
- z_θ = 4μαd_K²𝔨₀^j/(1 − θ).
- 𝔨_(f,θ) = μ max(α max(λ̄_M𝔨_∥, 1 + c/κ′)/θ, 4(1 − θ)⁻¹(d_K² + |D̂T|²)α𝔨₀^j).
- 𝔨_(h,θ) has 𝔶₀^hμ²β in 𝔨_(γ∥) and 𝔶₀^hμ²α𝔨₀^j + z_θ.
- The minimum is over the eight θ of Θ_Ω, then with ways 1 and 2. It is taken per cell on upper bounds, which bounds the
  pointwise minimum inside the supremum.
- d_K² = Σ_(a<b)|D̂K_ab|² is `tier2k`'s dK2, |DK12|² + |DK34|² + ¼Σ_s|D̂Z_s|². d_K² + |D̂T|² is `sumDZ2`, one enclosure.
- α = 𝔲₀ + 4|D̂∂_γ| (87:8910) with ℓ_γ = 0, since A2's forms are constant per face.

**ϰ₀ (87:4613, `pi2kap.kap0_consts`).**
- 𝔤₀ = √5 + ¼.
- A = (√5 + ½)𝔤₀² and B = 3 + 4.5√5, each rounded up: √5 is taken one ulp up, then `rup`.

**Π2 (87:11143–11148, `pi2kap.c0_encl`).**
- The pairs are (u + 2r²u⁻¹D², 2u⁻¹) and (u + 2rD, u⁻¹), with r = 3 and r = 2. They equal the evaluator's 1907 and 2096
  at LG = 0.

**Sides of every inequality.**
- Upper bounds go in wherever a quantity is increasing; `kdirL`, `cs3` and `entry_pi2` assert or test this.
- Lower bounds go only into 𝔟_o and the u1 rule's denominator.
- Σ^Π needs 𝔟_Π upper ≤ 𝔟_o lower on the whole cell.

### 2.2 Soundness of the enclosures (checked)

**Rounding.**
- Every float that enters is outward: `lmax2_ud` (16U, and a lower end never above the larger diagonal), `rup`/`rdn` on
  every product of uppers, the constants A and B, and the d_K² and sumDZ2 sums (8U + ETA).
- κ′ and √43, √301 and √7 are enclosed or rounded up.
- The engine is the audited one.

**Monotonicity.**
- λ_max is nondecreasing in its diagonal entries and in |b|, and sees b only through b². This is tested, and a λ_min
  control is rejected.
- `way3` is nondecreasing in its seven ingredients (tested on 20,000 inputs).
- 𝔟_Π and 𝔟_o are nondecreasing in every 𝔩 and in 𝔨_dir (A2's selftest).
- c₀ is nondecreasing in D (tested).
- ϰ₀'s bound is linear with positive coefficients.
- The counts are nondecreasing in the letters (tested).

**Inputs.**
- Every geometric input is a tier-0/1/2 cell enclosure. |D̂T| is `tier2k`'s DT, never the approximant's float.
- The only float stand-ins are A2's stub providers and the rates placeholder, both labelled in the code (`Provider` status
  FLOAT). The report mislabels their consequences (M1).

**Cell coverage.** I ran `S/rportb/work/chk_cover.py` (→ `chk_cover.json`) on all six tables. The order-2 tables were
tested on both domains, since the (·, S) table serves D_A too.
- Each table is the cells of an initial grid over [t₀, t₁] × [−1, 1]² that `Domain.flags` cannot prove disjoint from
  D^κ, bisected adaptively, children again filtered by `flags`.
- 20,000 random points per table, of which those provably in D^κ were 18,914–19,559: **0 lie outside every cell**.
- Every up end is finite, no lo or up end is NaN, and lo ≤ up everywhere.
- So "every cell" means every cell of a cover of D^κ. The union contains D^κ and overhangs its boundary: 76–86 % of cells
  lie provably inside.
- D* is nearly the whole chart (cell volume 7.89–8.00 of 8); D_A is t ∈ [−1, −0.0234].
- A lookup cell that meets no table cell gets +∞ (`entry_pi2.Table.upper`). Sound.
- Suprema over a cover overestimate on boundary cells. That is harmless for upper bounds, and lower bounds are taken only
  at points proved inside.

### 2.3 Selftests and negative controls (reproduced)

`S/rportb/st/selftests.log`. All four exit 0, with the report's numbers to the digit:
- `kdirL.py selftest`: monotone; bisection = closed form to 2.95e-14; (b) on 20,000 fields, [0.07313, 0.9994];
  wrong-sign info 0 of 20,000.
- `cs3.py`: monotone in 7; equal to `progx.way3` to 7.8e-15.
- `pi2kap.py`: pairs to 4.4e-16; enclosure 0 misses of 160,000; ϰ₀ bound 0 violations.
- `aleph.py selftest`: ALEPH_N = 4000 × 5 cases; add-up, containment, 𝔎^ℵ ≤ 𝔎^D and the split all hold; err27 ≤ 7.0e-14.

Each negative control fails for the right reason, and each would catch its error:

| control | rejected | the error it catches |
|---|---|---|
| λ_min in the monotonicity check | yes | a check too weak to tell an increasing function from a decreasing one |
| tr M⁻¹ weight in 𝔨_ℓ^Λ | 19,991 / 20,000 | the eigendirection weight R⁻²e^(2(P+Q)) replaced by the trace |
| 𝔨̃ kept in a11 | 4,128 / 20,000 | the old κ_T entry left in λ_Λ |
| thin point × (1 + 1e-7); wrong sign (run, points) | 0 accepted | a transcription off by more than the enclosure's width; the sign of κ′/c |
| 𝔨_(γ∥) without its off-diagonal | 19,945 / 20,000 | max of the diagonal (below λ_max: unsound) |
| 2r for 2r² | 19,555 / 20,000 | the first transport pair's coefficient |
| D's lower end as upper | 159,996 / 160,000 | a reversed end |
| B without the 4 | 20,000 / 20,000 at the bound | the factor of 𝔡 ≤ 4 max\|ω\| |
| 𝔠^(o) keeping 𝔠^(β); β₁β₁ | 8,000 / 8,000; 16,000 / 16,000 | double counting the (β) monomials; the −1 of β₁ |
| k_A = k_B = 10⁻³ | 1,609 / 4,000 | 𝔎^ℵ ≤ 𝔎^D outside its hypothesis k_B ≥ 1 |

### 2.4 Node comparison (reproduced on a sample)

In `S/rportb/rerun/`, `rerun.log`, I reran `kdirL.py run 1 A`, `kdirL.py run 2 S`, `pi2kap.py 1 A 1500` and `portrun.py 1
A`. Each reproduces PORT-B's JSON field for field: the only differences are the timing fields.

**The nodes.**
- They are the evaluator's own: `progx.egrid` is levelM_dz 74's grid (48 and 37 Chebyshev–Lobatto, 15 Gauss).
- `progx.nodes` evaluates the same approximant file the evaluator reads.
- Each node lies in exactly one cell: distinct nodes = node–cell pairs.
- Nodes outside the cover (453 of 26,640 for D*) are rightly not compared.

**The quantity.**
- Item 1 compares with the evaluator's `_KJ`: 0 violations, ratios as quoted.
- ϰ₀ compares with levelM_dz 412: 0 violations, with the lower-ends control at 11,021 in 1A as quoted.
- Item 5 compares with the evaluator's triangle D and c₀. The cell is below the evaluator's D at 8 node pairs in 1A,
  as quoted. That is correct, because the evaluator's D is a larger quantity: its ratio to the thin point is ≥ 1.0000007.
- Items 2 and 4 compare with the pipeline's own thin enclosures, which is m3.

**Ratios.** Every ratio the report quotes for 1A and 2S reproduces.

### 2.5 The claims beyond the build

**SH_KEEP.** It is the text's minimum of three ways under the conditions of m1, all met by COMB27.

**L2.** The report is right in substance that lemma (c) compares at a fixed 𝔲₁, so L is the port the lemma licenses.
The wording is corrected in n6.

**ϰ₀ ≤ A|T| + B|D̂T| (proved).** The frame F = (E₀, E₁, f₁, f₂, f₃) is k-orthonormal (87:3685–3691). |·| is the k-norm,
which is the Frobenius norm of frame components for tensors of every type. |T| = 2√cΩ̂ and E₀ = T/|T|.

1. **|div T| ≤ √5|D̂T|.** div T is the trace of the (1,1)-tensor D̂T, Σ_M (D̂T)^M_M, a sum of five frame components. By
   Cauchy–Schwarz it is at most √5(Σ_M((D̂T)^M_M)²)^½ ≤ √5|D̂T|.
2. **𝔡 = 4 max_(|V|=1)|ω(V)|, with |ω(V)| := (Σ_(i≥1)ω_i(V)²)^½.** Write ω·A_(·N) := Σ_(i≥1)ω_iA_(iN). Then
   𝔇_V(A, B) = 4Σ_N((ω·A_(·N))B_(0N) + A_(0N)(ω·B_(·N))) (87:3725).

   Cauchy–Schwarz over N, then over i, gives |𝔇_V(A, B)| ≤ 4|ω|(|A_r||B₀| + |A₀||B_r|), where A₀ is row 0 and A_r the
   rows i ≥ 1. Cauchy–Schwarz in ℝ² gives |A_r||B₀| + |A₀||B_r| ≤ |A||B|.

   Equality is attained by A_(i0) = ω_i/|ω| and B₀₀ = 1, all other components 0. Both have norm 1, and they give
   𝔇_V = 4|ω(V)|. 4540 allows any 2-tensors (3721–3725), so 𝔡 equals 4 max|ω|. That is why the evaluator's 4·omop *is*
   𝔡 (report line 369).
3. **|ω(V)| ≤ |D̂T|/|T| for |V| = 1.** D̂_VT = V(|T|)E₀ + |T|D̂_VE₀, and D̂_VE₀ = Σ_(i≥1)ω_i(V)F_i has no E₀ component
   (ĝ(E₀, E₀) = −1 is constant, 87:3734). So the components i ≥ 1 of D̂_VT are |T|ω_i(V). Hence
   |ω(V)| ≤ |T|⁻¹|D̂_VT| ≤ |T|⁻¹|D̂T||V|, since the operator norm is at most the Frobenius norm.

Then ϰ₀ ≤ (√5 + ½)𝔤₀²|T| + (1 + √5/2 + 4(√5 + ½))|D̂T| = A|T| + B|D̂T|, with B = 3 + 4.5√5.

**(b) of lem:tl5-hflambda-dir with any off-diagonal β, |β| ≤ |T|⁻²𝔨̃_γ (proved). This includes both 1 ∓ κ′/c.**

Put A0 = |T|⁻²𝔨_γ, a = |T|⁻²𝔨̃_γ, B0 = λ_M⁻¹𝔨_γ, b = 𝔨_ℓ and b′ = 𝔨_ℓ^Λ. Then
𝔨_dir = min_(t∈(0,1)) max(A0 + a/t, B0 + b/(1 − t)). We have a ≤ A0, because 𝔨̃_γ ≤ 𝔨_γ, and b′ ≤ b.

For a unit vector (x, y) and any t ∈ (0, 1), using 2|xy| ≤ x²/t + ty²:

    A0x² + 2βxy + (a + b′)y² ≤ (A0 + a/t)x² + (a(1 + t) + b′)y².

Now a(1 + t) + b′ = t·a(1 + 1/t) + (1 − t)·b′/(1 − t), a convex combination, so it is at most
max(a + a/t, b′/(1 − t)) ≤ max(A0 + a/t, B0 + b/(1 − t)). Hence λ_max ≤ max(A0 + a/t, B0 + b/(1 − t)) for every t, and so
λ_max ≤ 𝔨_dir. With B0 ≤ 𝔨_dir, this gives 𝔨_dir^Λ ≤ 𝔨_dir. The argument never uses the sign of β.

**The two evaluator–text differences.**
- DD2 = 6·DZ1² ≥ d_K² errs high, since d_K² is a sum of six terms each at most DZ1².
- The triangle D = Ddv + κDdu ≥ |D̂∂_γ| errs high, by the triangle inequality. At the nodes it is ≥ the thin point
  (ratio ≥ 1.0000007).
- L0 is not a difference (m2).

**C_(1,ϱ)^Π / C_(1,ϱ)^j = 0.72–0.78 per cell.**
- ∂_γ = ê₄ − κ′ê₃ + (shift). By 87:3687, ∂_γ^0 = Ω̂(c − κ′)/√c and ∂_γ^1 = Ω̂(c + κ′)/√c. So
  |∂_γ^1|/|∂_γ| ≤ (c + κ′)/(2(c² + κ′²))^½. On the chart (c ∈ [0.087, 0.5]) that is 0.78 down to 0.72, which is the
  report's range. 1/√2 is the limit c ≫ κ′.
- Its meaning: on Σ^Π the supremum in C_(1,ϱ) is formed with the E₁-component of ∂_γ alone, and that component is about
  1/√2 of ∂_γ because its E₀ and E₁ components are nearly equal.
- The factor itself is geometric and letter-free. Whether a cell gets it depends on Σ^Π, which is FLOAT (M1).
- At the 1S cells not proved in Σ^Π the ratio is exactly 1, as the report says.

### 2.6 Item 6: seed 1's order-2 table (checked)

**What the run did.**
- `supbb.py` stops when no cell is hot, or when the next level would exceed the budget. Here
  2,432 + 8·min(1,744, 64) = 2,944 > 2,600.
- `done = False` therefore means only that the bound on the supremum was not tightened to tol = 0.05. The [L, U] are
  still proved, merely wide.

**Every cell's enclosure holds.**
- Each cell's up end bounds its quantity at every point of the cell, and refinement only replaces a cell by its children.
- At level 0 some cells' enclosures failed. `evaluate` gives them up = ∞, so U = ∞ for all seven names. Their score is
  infinite, so they were bisected first, and every name is finite from level 1 on. Since failure sets every name at
  once, no EXTRA name is left infinite either.
- The final table has no ∞ and no NaN. Its cells cover D* and D_A: 0 of about 19,000 inside points uncovered on each
  (section 2.2).
- The `lf3`:146 warning is on the lower side only: √(A·L) of the lower ends. It did not reach the table.

**Seed 2's table had the same shape and was accepted.** It ran with the same invocation (`--hot 64` is the default), 16 ×
8 × 8, for 4 levels, ending at 2,288 cells with `done = False`. RIG-S3-A2 §2b accepted it as "PROVED enclosures ...
stopped on the cell budget, so the gaps are cell size".

**Seed 1 differs in two ways.**
- It had failed cells at level 0. Seed 2 had none.
- Its gaps are wider, so its lookups are coarser: conservative, not unsound.

**It is in use.** `portrun` (1, A) and (1, S) read it: `tab sup_s1_S_o2.npz` in their logs.

---

## 3. Files

All under `S/rportb/`:
- `NOTES.md`: my log.
- `work/chk_cover.py` and `work/chk_cover.json`: the coverage check.
- `st/selftests.log`: the four selftests.
- `rerun/rerun.log` and `rerun/*.json`: the reruns.
- `code/`: the unchanged copies.
- `PORT-B.fixed.md`: the fixed copy of the report.
