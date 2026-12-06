# PORT-B: the letter-free ports from Π to ℵ in Ball arithmetic

Builder PORT-B, 2026-12-06. Work package B of SCOPE-R (§2.1 rows Λ1, Λ2, ℵ2, Π1, Π2, plus seed 1's order-2 table).

- **Text:** `chapters/87-ten-l5.md`, written below as 87:line.
- **Evaluator:** `S/comb27/levelM_dz.py` (38c26247, COMB27), read and never altered.
- **Pipeline:** RIG-S3-A2's `S/rig5w/entry_pi2.py` (c598e160), copied into `S/portb/` and subclassed, not edited.
- **Working directory:** everything is in `S/portb/`. `S` =
  `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`.
- **Repository:** no file was edited and nothing was committed.

**Arithmetic.** TMK/Ball outward rounding (`rnew.ArRig`, `pw.smooth`).

**Cells.** The tables' own (t, σ, x) cells:
- the order-1 tables `sup_s{1,2}_{A,S}`;
- the EntryPi cover (cover 64,32,8; nref 12; rule C; Z0 = 6.7; sflat 3e-4);
- the stub providers exactly as in A2.

**Comparison nodes.** The evaluator's own grid at `levelM_dz` 74: 48 Chebyshev–Lobatto nodes in t, 37 in σ, and 15 Gauss
nodes in x.

**Cases.**

| case | μ | y0h fraction |
|---|---|---|
| (1, A) | 1e-5 | 0.01 |
| (2, A) | 3e-5 | 0.03 |
| (1, S) | 1e-6 | 0.001 |
| (2, S) | 3e-6 | 0.003 |

---

## Item 1 — Λ1: 𝔨_dir^Λ per cell

**Proved.** An outward enclosure of 𝔨_dir^Λ = max(λ_Λ, λ_M⁻¹𝔨_γ) at 87:11442 (eq:tl5-hflambda-kdir), on every cell of
all four order-1 tables.
- λ_Λ is the larger eigenvalue of the 2×2 matrix with diagonal |T|⁻²𝔨_γ and |T|⁻²𝔨̃_γ + 𝔨_ℓ^Λ, and off-diagonal |T|⁻²(1
  − κ′/c).
- 𝔨_ℓ^Λ = R⁻²e^(2(P+Q))|∂_γ^∥|²𝔨_(E₁) + 𝔨̃_γ tr M⁻¹.
- The old 𝔨_dir of 87:10718 is enclosed beside it.
- No cell failed its enclosure.
- c ≥ (1 − 1/1.21)/2 ≈ 0.087 > κ′ on the chart, so 1 − κ′/c > 0. The code handles either sign anyway.

**Code.** `kdirL.py` (a5a168bb), with its selftest. Outputs `kdirL_s{1,2}_{A,S}.json`:
- 1A 0a5b3eb8, 2A 35a63246, 1S b9faf605, 2S 73940339.

**Selftest.**
- The 2×2 λ_max is monotone in its entries.
- The evaluator's bisection min_θ max(A0 + a/θ, B0 + b/(1 − θ)) equals the text's closed form to 2.95e-14. Both reduce
  to the secular equation 1 = a/(λ − A0) + b/(λ − B0).
- (b) of lem:tl5-hflambda-dir (87:11438), 𝔨_ℓ^Λ ≤ 𝔨_ℓ and 𝔨_dir^Λ ≤ 𝔨_dir, holds on random fields, with ratio [0.073,
  0.9994].
- 400 thin-point enclosures contain the evaluator's `_KJ`, with relative width ≤ 5.2e-13.

**Negative controls**, each rejected:

| control | result |
|---|---|
| the tr M⁻¹ weight moved into 𝔨_ℓ^Λ | violates 𝔨_ℓ^Λ ≤ 𝔨_ℓ at 19,991 of 20,000 |
| 𝔨̃ kept in the (1,1) entry | violates (b) at 4,128 of 20,000 |
| thin point × (1 + 1e-7) | accepted 0 times |
| the wrong sign | accepted 0 times |

**Finding.** (b) also holds with the off-diagonal sign flipped, (1 + κ′/c): 0 failures in 20,000 fields and 0 in 400,000
wide fields. The larger eigenvalue rises with the off-diagonal entry's square, so (b) has slack here and does not rest
on the sign.

**Evaluator.**
- `SK_JNT = 1` (`_KJ`) is the text's 𝔨_dir^Λ exactly.
- `SD_KDIR` = min(bisection, `_KJ`), and the bisection equals the text's 𝔨_dir. There is no evaluator–text difference.
- At the nodes (13,320 / 13,320 / 26,187 / 26,575 node pairs), the cell's upper bound is at least the float everywhere:
  0 violations.

| case | cell upper / float |
|---|---|
| 1A | [1.00002, 1.031] |
| 2A | [1.00004, 1.026] |
| 1S | [1.00004, 1.263] |
| 2S | [1.0000001, 1.260] |

**What it moves.** Over the cover, 𝔨_dir^Λ upper / 𝔨_dir upper is [min, median, max]:

| case | ratio | sup 𝔨_dir → 𝔨_dir^Λ |
|---|---|---|
| 1A | [0.968, 0.976, 0.980] | 2.9826 → 2.8865 |
| 2A | [0.968, 0.968, 0.980] | 2.9826 → 2.8865 |
| 1S | [0.864, 0.970, 0.980] | 10.625 → 9.590 |
| 2S | [0.899, 0.906, 0.980] | 10.610 → 9.580 |

The upper end of 𝔨_dir^Λ lies below the *lower* end of 𝔨_dir on 83–93 % of cells.

**Still float.** Nothing in this item: it is letter-free, and every input is a tier-2 cell enclosure.

---

## Item 2 — Λ2: 𝔨_dir^Λ through 𝔟_Π, Σ^Π, s_Π, C₁ and C_(1,ϱ)

**The lines.**
- 𝔟_Π: 87:10823.
- C₁^Π: eq:tl5-hfpi-c1, 87:10829.
- Σ^Π, s_Π and C_(1,ϱ)^Π: 87:10843–10846. C_(1,ϱ)^Π is C_(1,ϱ)^j of eq:tl5-hfa-c1 (87:8839), with s_Π² in place of |∂_γ|².
- lem:tl5-hflambda-dir (c), 87:11438, says each function formed with 𝔨_dir^Λ is at most the one formed with 𝔨_dir, and
  that Σ^Π contains the old one.
- def:tl5-hflambda-constants, 87:11593, says "wherever it enters".

**Proved** on every EntryPi cover cell, with 𝔨_dir^Λ in place of 𝔨_dir:
- 𝔟_Π, C₁^Π, C₁^G and k_rec;
- Σ^Π membership and s_Π;
- the entry (1 − x^Π_q)⁻¹ max(g1 C_S^(h,Π), C_S^(f,Π), C₁^Π, k_rec^Π).

**Code.** `portrun.py` (fd285353), class `EntryPi3(entry_pi2.EntryPi)`:
- It adds lower ends of the face terms (K, κX, |D̂∂_γ|, 𝔨₀) and `kdirL.item3L`.
- It asserts that the old bracket is reproduced exactly. The old variant equals `entry_pi2.terms_upper` on 12 of 12
  checked cells.

**Outputs.**
- `portrun_s{S}_{D}.json`: 1A 1c6f65cc, 2A 7edddbd5, 1S 0fd62200, 2S 5d8e3223.
- `_cells.npz`: 9980f446, 811300ec, e448cdda, b52c3b6a.

**Query.** Starts from an 8³ grid and bisects every infinite cell and the top 16 finite cells per level, for at least 3
levels and until no cell is infinite. That gives 848 cells for A, 4,201 for 1S and 4,196 for 2S.

**Two variants.**
- **L (the text's port).** 𝔲₁ is kept as chosen, and 𝔨_dir^Λ enters everywhere else. This is exactly what lemma (c)
  covers.
- **L2.** 𝔲₁ is re-chosen by A2's rule with 𝔨_dir^Λ, with s_u rescanned. It came out the same: 16 for S, 64 for A. 𝔲₁ is
  a free weight, so this is a different choice and lemma (c) does not cover it.

**Lemma (c) checked per cell.** `b_le` (𝔟_Π^Λ ≤ 𝔟_Π) is true on every cell.

| case | 𝔟_Π^Λ / 𝔟_Π |
|---|---|
| A | ≈ 0.9999 |
| S | [0.998, 0.9997] |

The other bracket terms move the same way.

**Query moves, variant L.**

| case | C₁^Λ / C₁ | C₁^(G,Λ) / C₁^G | entry ratio | weighted-sup W move |
|---|---|---|---|---|
| (2, S) | [0.99926, 0.99982] | [0.9990, 0.99991] | [0.9990, 0.99991] | −0.097 % |
| (1, S) | [0.9992, 0.9999] | [0.9989, 0.9999] | — | −0.107 % |
| (1, A) | ≈ 0.9999 | ≈ 0.9999 | — | −0.0077 % |
| (2, A) | ≈ 0.9999 | ≈ 0.9999 | — | −0.0084 % |

**Variant L2.**

| case | W move | note |
|---|---|---|
| (2, S) | +0.30 % | entry [0.9965, 1.0068]; not monotone |
| (1, S) | +0.003 % | |
| (1, A) | −0.12 % | |
| (2, A) | −0.08 % | |

L2 can *raise* W because it changes 𝔲₁. So the port to carry is L.

**Σ^Π and C_(1,ϱ)^Π.**
- Σ^Π membership is proved on 100 % of cover cells under both 𝔨_dir and 𝔨_dir^Λ in 1A, 2A and 2S.
- In 1S it rises from 99.716 % to 99.728 %, which is the "contains" of (c).
- So Λ2 does not move C_(1,ϱ)^Π: C_(1,ϱ)^(Π,Λ) / C_(1,ϱ)^Π = 1 at every query cell.

**New: C_(1,ϱ)^Π itself.** It was not built in A2.
- Since k₂^z = (1 − 𝔰₁^v)⁻¹q₁ and 𝔵^z are numbers (87:6620, q₁ at 4486), C_(1,ϱ)^Π / C_(1,ϱ)^j is letter-free: (C_E0²
  w0⁶ sup v0⁶ R⁻³ u1⁻¹ s²)^½ against the same with |∂_γ|².
- Per cell it is [0.721, 0.78], and exactly 1 at the 1S cells outside Σ^Π.
- The sup ratio is 0.725 (A), 0.843 (1S) and 0.775 (2S).

**Evaluator.** At 1,200 nodes per case, the cell's 𝔟_Π(𝔨_dir^Λ) is at least the point's upper bound: 0 violations, with
ratio [1.0, ≈1.04, 1.2–1.43]. At the nodes, 𝔟_Π^Λ / 𝔟_Π is [0.988, 0.9998].

**Not ported.**
- 𝔜_(o,t) of lem:tl5-hfomega-mixed (eq:tl5-hfomega-factors, 87:11233) contains 𝔨_dir and is named in (c). It is not in
  `entry_pi2`, so it is not ported.
- S_M with 𝔨_dir^Λ is likewise not ported.

---

## Item 3 — ℵ2: counts by kind, 𝔎^ℵ, C_P′, 𝔎′

**Proved.** Ball enclosures of the counts of eq:tl5-hfaleph-counts (87:11755), with 𝔠^D and 𝔠^(D,7) of 87:7317–7318, and
of 𝔎^ℵ of eq:tl5-hfaleph-kd (87:11917) with C_P′ and 𝔎′. They are built as direct positive-sum counts:
- 𝔠^(o) = `cR27`;
- 𝔠^(δ) = `cO27`;
- 𝔠^(𝔷) = `cZ27`;
- 𝔎^ℵ = `KDn_`.

**Code.** `aleph.py` (533039ab). Its `evaluator_block` is a line-for-line transcription of the evaluator's round-27 P27
block (`levelM_dz` 2142–2210), using portb copies of `cg2.py` (a5736a32), `cg.py` (62a40396) and `k3b.py` (e1793a79).
The evaluator's block matches the text's counts exactly.

**Selftest** (n = 4,000 × 5 cases; `aleph_selftest.json` 4a50008b, `aleph.log` a41fb141):
- the add-up check is kept as a selftest: the kinds sum to the total, with the Ball intervals overlapping;
- the closed 𝔠^B values hold;
- every count is non-negative;
- 𝔠^(𝔷)_n = 0 for n ≤ 2;
- 𝔠^(D,7) ≤ 7^(n/2) 𝔠^D;
- 𝔎^ℵ ≤ 𝔎^D;
- 𝔎^ℵ is monotone in the letters.

**Negative controls**, each rejected:

| control | rejected at |
|---|---|
| 𝔠^(δ) keeping its 𝔠^B part, or (b1)(b1) in place of (b1 − 1)(b1 − 1) | 8,000 of 16,000 |
| k_A = k_B = 1e-3 (𝔎^ℵ > 𝔎^D) | 1,609 of 4,000 |

**Evaluator.**
- The evaluator's floats are contained, with maximum relative deviation 1.44e-15.
- The relative width of 𝔎^ℵ is ≤ 4.8e-14.
- `aleph_recorded.json` (0f2fb4f6): s = √μ Λ₁ from the evaluator's `cB_4` reproduces its recorded `cD_1` (min, median,
  max) and `cD7_1` median to 1e-12, in all 4 cases × 5 values of sb.

**What it moves.** 𝔎^ℵ / 𝔎^D over the selftest inputs, [min, median, max]:

| case | ratio |
|---|---|
| 1S | [0.0115, 0.205, 0.956] |
| 1A | [0.0123, 0.194, 0.965] |
| 2S | [0.0134, 0.173, 0.944] |
| 2A | [0.0098, 0.181, 0.933] |
| sb = 0.01 | [0.049, 0.508, 0.993] |

**Still float.** The inputs C_P⁰, C₁, C_P, k_A and k_B are per-cell numbers still to be supplied from the Π and Λ chain.
The counts themselves are exact.

---

## Item 4 — Π1: the third way per cell, C_P⁰, ϰ₀, SH_KEEP

### Definitions

- **Lemma.** lem:tl5-hfomega-zero (87:11086) with eq:tl5-hfomega-cs (87:11101), and 𝔨_(γ∥) from eq:tl5-hfomega-kgp
  (87:11055).
- **Way 3.** α = u0 + 4|D̂∂_γ| (with ℓ_γ = 0) and β = 1/u0, minimised over Θ_Ω = (0.3, 0.5, 0.7, 0.8, 0.9, 0.95, 0.98,
  0.995):
  - λ_θ = μαλ̄_M/θ;
  - z_θ = 4μα d_K² 𝔨₀^j / (1 − θ);
  - 𝔨_(1,θ) = max(𝔨_(γ∥)(β, λ_θ), z_θ);
  - 𝔨_(f,θ) = μα max(θ⁻¹ max(λ̄_M 𝔨_∥, 1 + c/κ′), 4(1 − θ)⁻¹(d_K² + |D̂T|²) 𝔨₀^j);
  - 𝔨_(h,θ) = max(𝔨_(γ∥)(y0h μ² β, λ_θ), y0h μ² α 𝔨₀^j + z_θ).
- **Minimum.** Taken with ways 1 and 2, the minimum of three ways.
- **Inputs.** d_K² = |DK12|² + |DK34|² + ¼ tr H0, from `tier2k.py` (6f68ab01). |D̂T| comes from its per-cell tier-2
  enclosure.

### Code and selftest

**Code.** `cs3.py` (b7b5fe90), swapped into the pipeline through `portrun.py`.

**Selftest.**
- Monotone in 7 ingredients over 20,000 inputs.
- **Negative control:** 𝔨_(γ∥) with its off-diagonal dropped, max(b11, l22), is rejected at 19,945 of 20,000. A first
  control on λ_min could never bite, since 𝔨_f ≥ λ_min, so it was replaced.
- Equals the evaluator's lines (`progx.way3` with DD2 = d_K² and L = 0) to 7.8e-15.
- The check 6·d_K² ≥ … holds.

### SH_KEEP settled: yes, it is the text's minimum of three ways

In `levelM_dz` 1406–1419:
- FW_ = way 1, max(α XS, β 𝔨₁);
- W2f_ = way 2;
- `sh_w2` returns min(min_θ max(E1, EB), W2f_o);
- gf_ = min(FW_, W2f_new).

That is the minimum of 87:11101, given U_A0 = U_B0 = 1 (`G0U_A`/`G0U_B` default 1, line 760) and P20K0 = 1 (so XS =
𝔨₀^j). COMB27 runs with SH_KEEP at its default of 1 (line 320).

**Evaluator–text differences**, where I follow the text:
1. **DD2 = 6·DZ1²** stands in for d_K² (`SH_DDF`; DZ1 = DZMP under dz1pt). This is a conservative upper bound; the text
   has d_K² exactly.
2. **α carries L0.** `G0V_L0` = 0.3, with grid `G0W_L0G` = 0, 0.1, 0.3, 1 per face. This is a form the evaluator chooses
   with its own e^(−L0(v_b − v)) weight. The text's α here has ℓ_γ = 0, and P21S/P21X are off in COMB27, so P21LG = 0.
3. Way 3, lines 369–405, is otherwise identical.

### Results on the cover

Way 3 wins on **100 %** of cover cells in all four cases, and If_lo ≤ If3 ≤ If holds.

| case | cover cells | If3 / If [min, med, max] | Ih3 / Ih [min, med, max] |
|---|---|---|---|
| (1, A) | 24,921 | [0.334, 0.575, 0.720] | [0.519, 0.697, 0.750] |
| (2, A) | 47,313 | [0.287, 0.663, 0.665] | [0.496, 0.663, 0.748] |
| (1, S) | 16,206 | [0.390, 0.674, 0.818] | [0.416, 0.728, 0.818] |
| (2, S) | 33,288 (= A2) | [0.367, 0.606, 0.806] | [0.555, 0.613, 0.806] |

**Which θ wins.** Counts of wins over θ ∈ Θ_Ω, index 0–7:

| case | f | h |
|---|---|---|
| (2, S) | [864, 88, 161, 1904, 3665, 4233, 22123, 250] | [7017, 307, 382, 858, 1404, 2707, 20480, 133] |
| (1, S) | [1005, 145, 174, 1536, 3720, 4324, 4962, 340] | [6636, 353, 389, 889, 1421, 2915, 3356, 247] |
| (1, A) | [4976, 214, 262, 4901, 7226, 7342, 0, 0] | [18250, 690, 531, 4669, 778, 3, 0, 0] |
| (2, A) | [31909, 178, 247, 6794, 7031, 1154, 0, 0] | [46568, 229, 207, 250, 59, 0, 0, 0] |

### C_P⁰ on the query cells

C_P⁰ = max(g1 C_S^(h,Π), C_S^(f,Π)).

| case | query cells | C_Sf3 / C_Sf | C_Sh3 / C_Sh | sup C_P⁰ old → new | weighted C_P⁰ move |
|---|---|---|---|---|---|
| (1, A) | 848 | [0.669, 0.797, 0.849] | [0.758, 0.833, 0.860] | 0.008339 → 0.006899 | −16.06 % |
| (2, A) | 848 | [0.644, 0.792, 0.805] | [0.780, 0.822, 0.861] | 0.01445 → 0.01149 | −19.72 % |
| (1, S) | 4,201 | [0.653, 0.801, 0.902] | [0.653, 0.848, 0.902] | 0.01628 → 0.01195 | −23.99 % |
| (2, S) | 4,196 | [0.696, 0.825, 0.890] | [0.762, 0.865, 0.890] | 0.01305 → 0.01151 | −13.45 % |

The weighted figure is μ⁻²e^(φ/2)·C_P⁰ over the query cells, from `wcp0.py` (e7229d0e) → `wcp0.json` (29072025).

### What Π1 moves in the entry and W: almost nothing

**k_rec sets the entry at every query cell.**
- k_rec / entry = 0.880 = 1 − x^Π_q.
- C_P⁰ is only 0.18–0.31 of the entry.
- So Π1 moves the entry by at most −7e-5 (entry_Π1 / entry_old ≥ 0.9998).

**Weighted-sup W move.**

| case | Π1 alone | Π1 with Λ2 (L) |
|---|---|---|
| 1A | −1.0e-5 | −8.7e-5 |
| 2A | −6.6e-5 | −1.50e-4 |
| 1S | −3.5e-6 | −1.08e-3 |
| 2S | −1.4e-5 | −9.85e-4 |

**(2, S) top cells at query level 3**, against A2's recorded values from a finer B&B:

| term | here, old → new | A2 recorded |
|---|---|---|
| C_Sf | 0.00585 → 0.00506 | 0.00466 |
| C_Sh·g1 | 0.00751 → 0.00650 | 0.00598 |
| C₁ | 0.01859 | 0.0132 |
| C₁^G (L) | 0.05064 → 0.05059 | 0.0360 |
| k_rec | 0.05146 → 0.05141 | 0.0366 |
| entry | 0.05848 → 0.05842 | 0.04155 |

### Nodes (1,200 per case)

- 0 violations of cell ≥ point for If3, Ih3, W3f, W3h, If and Ih. The point enclosures have relative width ≤ 4.2e-12.
- Cell / point:
  - If3: [1.002–1.005, ≈1.06–1.08, 1.11–1.22];
  - W3f: [1.0001, ≈1.01, 1.01–1.10].
- The text float, `progx.way3` with DD2 = d_K² and L = 0, is 1 ± 3e-13 over the point, and 0 cells lie below it.
- The evaluator's form (DD2 = 6·DZmax², L = 0.3) against the text:
  - f ≤ 1.0000002;
  - h up to 1.248 (1A), 1.341 (2A), 1.121 (1S) and 1.158 (2S).

  This is the cost of differences 1–2 above.

### ϰ₀ of 87:4613 per order-1 cell

**Definition.** ϰ₀ := (√5 + ½)|T|𝔤₀² + |D̂T| + ½|div T| + (√5 + ½)𝔡|T|, with:
- 𝔤₀ = √5 + ¼ (87:4419);
- 𝔡 := max |𝔇_V(A, B)| over unit V, A, B (87:4540).

**Enclosure.** ϰ₀ ≤ A|T| + B|D̂T|, with:
- A = (√5 + ½)𝔤₀² = 16.9103611304677;
- B = 3 + 4.5√5 = 13.0623058987491.

**This bound is my derivation; the text does not state it.** It uses three steps:
1. |div T| ≤ √5|D̂T| (the trace in the orthonormal frame, with signs ±1);
2. 𝔡 ≤ 4 max|ω(V)| (|𝔇_V(A, B)| ≤ 4|ω(V)| by Cauchy–Schwarz, with |A₀|² + |A_r|² ≤ 1);
3. |ω(V)| ≤ |D̂T| / |T|.

The evaluator (`levelM_dz` 412, `progx.kap0`) uses the same 𝔡 = 4·omop.

**Code.** `pi2kap.py` (377d9a56).

**Selftest.**
- 0 violations in 20,000 fields.
- The evaluator equals the definition exactly.
- **Negative control:** B without the 4 fails 20,000 of 20,000 at the bound.

**Results.**

| case | order-1 cells | ϰ₀ upper max | median |
|---|---|---|---|
| (1, A) | 19,833 | 20.96 | 16.87 |
| (2, A) | 18,220 | 18.58 | 16.86 |
| (1, S) | 25,025 | 32.93 | 16.89 |
| (2, S) | 25,452 | 24.86 | 16.90 |

- At the nodes (13,320 / 13,320 / 26,187 / 26,575 pairs): 0 violations. Cell / float is [1.0002, 1.009–1.089,
  1.106–1.464].
- **Negative control** (the lower ends used as upper): 11,021 / 11,505 / 20,795 / 22,252 violations.
- The float bound form is at least the float at every node, with ratio [1.0002, 1.30].

**Still float.**
- y0h, u0 and Z0 are free choices, as in A2.
- The (1 − x^Π_q)⁻¹ factor and k_rec carry the FLOAT stand-ins s1, xpsi, xpsiq, alphaA and varpi.

---

## Item 5 — Π2: the transport pairs (c₀, c₁) per cell and per 𝔲 ∈ U_Ω

**Lemma.** lem:tl5-hfomega-transport (87:11143–11148). The pairs are (u + 2r²u⁻¹|D̂∂_γ|², 2u⁻¹) or (u + 2r|D̂∂_γ|, u⁻¹).
- r = 3 for the options.
- r = 2 inside 𝔜^Ω_(2,t) of lem:tl5-hfomega-mixed (87:11221–11236, eq:tl5-hfomega-factors 11233).
- U_Ω = `SH_UGS` = exp(linspace(log 0.01, log 1e5, 97)) (`levelM_dz` 351).

**Proved.** The closed-form pairs are enclosed per order-1 cell and per 𝔲 ∈ U_Ω, from an outward enclosure of |D̂∂_γ|
per cell.

**Code.** `pi2kap.py` (377d9a56).

**Outputs.**
- `pi2kap_s{..}.json`: 1A 3caec5a8, 2A cd22abe2, 1S e7c3651c, 2S 4ebc31ab, plus `pi2kap_s2_S_n300.json` 49d44fd1.
- `pi2_s{..}.npz`: 1A d77e61ca, 2A 4cbe796f, 1S 73e968be, 2S acc704ca. Each holds the boxes, the Ddg up and lo ends, U
  and kap0_up.

**Selftest.**
- The pairs equal the evaluator's lines 1907 (r = 3: u + 18D²/u, 2/u; u + 6D + 6LG, 1/u) and 2096 (r = 2: u + 8D²/u; u +
  4D + 4LG), with LG = 0, to 4.4e-16.
- **Negative control:** 2r in place of 2r² is rejected at 19,555 of 20,000.
- Enclosure: 0 misses of 160,000.
- **Negative control:** D's lower end used as upper gives 159,996 misses.
- c₀ of pair 1 < pair 2 if and only if u > r|D̂∂_γ|.

**Results.**

| case | |D̂∂_γ| upper max |
|---|---|
| 1A | 0.434 |
| 2A | 0.337 |
| 1S | 1.425 |
| 2S | 0.844 |

- The median relative width of |D̂∂_γ| is 0.7–1.4 %, and of c₀ it is 1.7e-6 to 4.2e-4.
- Pair 1 is proved to have the smaller c₀ on a fraction 0.77–0.81 of (cell, 𝔲) for r = 2 and 0.74–0.79 for r = 3. Pair 2
  is proved smaller on 0.19–0.25.

**Nodes (1,500 per case).**
- The cell |D̂∂_γ| is at least the thin point everywhere: 0 violations, with cell / point [1.00000004–1.0029,
  ≈1.05–1.12, 1.17–1.70].
- c₀ at the nodes: 0 violations.

**Evaluator–text difference.** The evaluator's D = Ddv + κDdu (`levelM_dz` 283) is a triangle upper bound on |D̂∂_γ|,
not the quantity itself.
- It exceeds the text's cell bound at 8 (1A), 5 (2A), 1,096 (1S) and 2,640 (2S) node pairs.
- Evaluator D / thin point is [1.0000007, 1.198]. This is legitimate slack, not a miss.
- Evaluator c₀ / text c₀ is [1.0, 1.44].
- I follow the text.

P21LG = 0 in COMB27, which is consistent with ℓ_γ = 0.

**What it moves.** The text's pairs are up to 1.44× smaller in c₀ than the evaluator's. They are not wired into W here,
because 𝔜^Ω is not in `entry_pi2`.

---

## Item 6 — seed 1's order-2 table

**Run.** `supbb.py 1 S 2 16 8 8 0.05 2600`, in `portb/o2/`:
- exit 0 after 647 s;
- 4 levels, 1,024 → 2,240 cells;
- done = False, the same shape as seed 2's run in `qO2b.log`.

**Outputs.** `o2/sup_s1_S_o2.npz` (4cc45d68) and `o2/sup_s1_S_o2.json` (f9e251a7).

**Result.**

| quantity | enclosure |
|---|---|
| DDZmax | [12.1235, 26.3355] |
| zp | [34.0277, 72.7235] |
| Rcal | [6.97169, 118.395] |
| C1 | [7.33221, 69.8506] |
| rsharp | [21.2756, 297.926] |
| HS | [13.9067, 67.0558] |
| DDT | [5.00117, 11.1537] |

- extra_sup: Krecr 3.0865, kGam 8.4493, DT 1.5305, sumDK2 30.968.
- There is no NaN or inf in the up or lo ends. One RuntimeWarning (`lf3`:146 sqrt) is a lower-side NaN that did not
  reach the table.

---

## What is left

1. **The letters.** The providers s1, xpsi, xpsiq, alphaA and varpi are FLOAT stand-ins, and the rates are a FLOAT
   placeholder. Σ^Π membership and the (1 − x^Π_q)⁻¹ factor depend on them.
2. **The free weights.** 𝔲₀, 𝔲₁, Z0 and y0h are choices, not proofs. The Λ2 port to carry keeps 𝔲₁ fixed (variant L).
3. **Not ported.** 𝔜_(o,t), 𝔜^Ω with the transport pairs, and S_M with 𝔨_dir^Λ, although lem (c) covers 𝔜_(o,t).
4. **ℵ2's inputs** are still per-cell numbers to be supplied.
5. **The query is coarse** next to A2's B&B (87k cells). Its absolute sups are not comparable — for example 1A gives
   8.82e12 here against A2's recorded upper 1.32e12 in `rig5w/W_s1_A_mu1e-05_P0_CZ6.7_y0.01_r12_G.json`. Only its ratios
   are reported as moves.
6. **The ϰ₀ bound steps** (𝔡 ≤ 4 max|ω| and |ω| ≤ |D̂T|/|T|) are mine and should be checked into the text, or the
   per-cell bound should be replaced by a direct enclosure of 𝔡.
7. **The evaluator stands as it is.** Its DD2 = 6·DZ1², its L0 and its triangle D are upper forms of the text, so where
   it is larger the text's quantity is what was ported.

## Files

All in `S/portb/`:
- **Code:** `cs3.py` b7b5fe90, `portrun.py` fd285353, `pi2kap.py` 377d9a56, `wcp0.py` e7229d0e, `kdirL.py` a5a168bb,
  `aleph.py` 533039ab, `tier2k.py` 6f68ab01, `progx.py` 87cb0076, `job.sh` ab46a7fc.
- **Notes:** `NOTES.md` 24a99fa4.
- **Logs:** `run_2S.log`, `run_rest.log`, `smoke.log`, `pi2kap_test.log`, `wcp0.log`, `aleph.log`.
