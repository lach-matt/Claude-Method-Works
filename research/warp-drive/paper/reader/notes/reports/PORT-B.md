# PORT-B: the letter-free ports from Π to ℵ in Ball arithmetic

> **This copy carries R-PORT-B's fixes** (`S/reader/reviews/R-PORT-B.md`). It is based on the committed report (md5
> b02ac09a). Every changed passage is marked **[R-PORT-B]**. No number is changed.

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

**[R-PORT-B] What is compared at the nodes.** The nodes are the evaluator's; the quantity a cell is held against is not
always the evaluator's float:
- **Evaluator's own float:** item 1 (`_KJ`, `levelM_dz` 334–338), ϰ₀ (`levelM_dz` 412), and item 5's D and c₀.
- **The pipeline's own thin enclosure at the node:** item 2's 𝔟_Π^Λ, item 4's way 3 / If / Ih, and item 5's |D̂∂_γ|.
  Item 4's "text float" (`progx.way3`) takes the evaluator's float fields λ̄_M, 𝔨_∥, c and 𝔨_γ, and the point
  enclosures of 𝔲₀, |D̂∂_γ|, 𝔨₀^j, d_K² and |D̂T| (`portrun.py` 389–395).

The evaluator's own C_S integrand is formed at its own 𝔲₀ and weight, so it cannot be compared cell by cell.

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

**Selftest** (`kdirL.selftest()`):
- The 2×2 λ_max is monotone in its entries.
- The evaluator's bisection min_θ max(A0 + a/θ, B0 + b/(1 − θ)) equals the text's closed form to 2.95e-14. Both reduce
  to the secular equation 1 = a/(λ − A0) + b/(λ − B0).
- (b) of lem:tl5-hflambda-dir (87:11438), 𝔨_ℓ^Λ ≤ 𝔨_ℓ and 𝔨_dir^Λ ≤ 𝔨_dir, holds on random fields, with ratio [0.073,
  0.9994].

**[R-PORT-B] In `kdirL.run()`, not the selftest:** 400 thin-point enclosures contain the evaluator's `_KJ`, with relative
width ≤ 5.2e-13. The selftest's item (4) at `kdirL.py` 171 is an empty comment.

**Negative controls**, each rejected:

| control | result |
|---|---|
| the tr M⁻¹ weight moved into 𝔨_ℓ^Λ | violates 𝔨_ℓ^Λ ≤ 𝔨_ℓ at 19,991 of 20,000 |
| 𝔨̃ kept in the (1,1) entry | violates (b) at 4,128 of 20,000 |
| thin point × (1 + 1e-7) (in `run()`) | accepted 0 times |
| the wrong sign (in `run()`) | accepted 0 times |

**Finding.** (b) also holds with the off-diagonal sign flipped, (1 + κ′/c): 0 failures in 20,000 fields and 0 in 400,000
wide fields.

**[R-PORT-B] Why.** (b) holds for any off-diagonal β with |β| ≤ a := |T|⁻²𝔨̃_γ, whatever its sign. Put A0 = |T|⁻²𝔨_γ,
B0 = λ_M⁻¹𝔨_γ, b = 𝔨_ℓ and b′ = 𝔨_ℓ^Λ, so that a ≤ A0 and b′ ≤ b. For a unit vector (x, y) and any t ∈ (0, 1),
2|xy| ≤ x²/t + ty² gives

    A0x² + 2βxy + (a + b′)y² ≤ (A0 + a/t)x² + (a(1 + t) + b′)y².

Here a(1 + t) + b′ = t·a(1 + 1/t) + (1 − t)·b′/(1 − t) ≤ max(A0 + a/t, B0 + b/(1 − t)). Hence λ_Λ is at most that
maximum for every t, so λ_Λ ≤ 𝔨_dir. Together with B0 ≤ 𝔨_dir, this gives 𝔨_dir^Λ ≤ 𝔨_dir. The sign of β is never used.
(That the larger eigenvalue rises with β² is not the reason: it makes the flipped λ larger, not smaller.)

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

**What it moves.** Over the cover, 𝔨_dir^Λ upper / 𝔨_dir upper is [min, median, max].

**[R-PORT-B] Sources.** The two columns come from different cell sets:
- the ratio column is over the EntryPi cover (`portrun_s*` logs, `cover Lambda2`);
- the sup column is over the order-1 tables (`kdirL_s*.json`).

For 1A, the EntryPi cover's own sups are 2.9824 → 2.8863.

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

**[R-PORT-B] Status.** On every EntryPi cover cell, with 𝔨_dir^Λ in place of 𝔨_dir:

| object | status |
|---|---|
| the 𝔨_dir^Λ enclosure inside 𝔟_Π | PROVED |
| lemma (c) per cell, 𝔟_Π^Λ ≤ 𝔟_Π (`b_le`) | PROVED, for every value of the providers: 𝔟_Π is increasing in 𝔨_dir, and the 𝔩's are the same on both sides |
| 𝔟_Π, C₁^Π, C₁^G and k_rec | letter-free parts PROVED; **FLOAT** through A2's stub providers |
| Σ^Π membership and s_Π | letter-free parts PROVED; **FLOAT** through the stubs |
| the entry (1 − x^Π_q)⁻¹ max(g1 C_S^(h,Π), C_S^(f,Π), C₁^Π, k_rec^Π) | letter-free parts PROVED; **FLOAT** through the stubs |

The stubs enter at these lines:
- `portrun.py` 94 and 100 (`_ells`): 𝔵^ψ = 0.12, 𝔰₁ and α_A = 1. These set the four 𝔩's, hence 𝔟_o, 𝔟_Π and C₁^Π.
- 110 (`_bo_lo`) and 114–116 (`_bP_up`): ϖ′ = 10⁻⁶.
- 208 (`terms2`): 𝔰₁ and 𝔵^ψ_q enter k_rec and (1 − x^Π_q)⁻¹.

This is RIG-S3-A2's label for the same objects ("FLOAT ... letter-free parts PROVED for the stated choices"), and the run
logs print `status FLOAT`. The W moves and the weighted C_P⁰ below also carry the FLOAT rates placeholder.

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
  **[R-PORT-B]** L2 is another admissible choice, not a wrong one: (c) compares at fixed choices, so it neither covers
  nor excludes L2. Its s_u scan (`portrun.py` 134) formed 𝔟_Π with the *old* 𝔨_dir, while its brackets use 𝔨_dir^Λ
  (147). The scan's objective is therefore not L2's own. This is harmless, since any s_u is valid, but s_u was not
  rescanned with 𝔨_dir^Λ.

**Lemma (c) checked per cell.** `b_le` (𝔟_Π^Λ ≤ 𝔟_Π) is true on every cell.

| case | 𝔟_Π^Λ / 𝔟_Π |
|---|---|
| A | ≈ 0.9999 |
| S | [0.998, 0.9997] |

The other bracket terms move the same way.

**Query moves, variant L.** **[R-PORT-B]** All FLOAT through the stubs and, for W, the rates placeholder.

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

**Σ^Π and C_(1,ϱ)^Π.** **[R-PORT-B]** Membership is decided with the stub providers, so the percentages below are FLOAT.
- Σ^Π membership is shown on 100 % of cover cells under both 𝔨_dir and 𝔨_dir^Λ in 1A, 2A and 2S.
- In 1S it rises from 99.716 % to 99.728 %, which is the "contains" of (c).
- So Λ2 does not move C_(1,ϱ)^Π: C_(1,ϱ)^(Π,Λ) / C_(1,ϱ)^Π = 1 at every query cell.
- **[R-PORT-B] Families.** Σ^Π asks 𝔟_Π ≤ 𝔟_o for each of {B} (n = 1), Γ, and the υ-family ΓB (87:10843). `portrun`
  checks n = 1 and n = 7. The υ-family is covered exactly: at A2's υ = υ₀(p), 𝔨_Γ^υ = 7^½K_rec^r and
  𝔞_𝔄^υ(Γ) = K_rec^r𝔞_𝔄(Γ) (the `entry_pi2` docstring), so its 𝔩's are Γ's.

**New: C_(1,ϱ)^Π itself.** It was not built in A2.
- Since k₂^z = (1 − 𝔰₁^v)⁻¹q₁ and 𝔵^z are numbers (87:6620, q₁ at 4486), C_(1,ϱ)^Π / C_(1,ϱ)^j is letter-free: (C_E0²
  w0⁶ sup v0⁶ R⁻³ u1⁻¹ s²)^½ against the same with |∂_γ|².
- Per cell it is [0.721, 0.78], and exactly 1 at the 1S cells outside Σ^Π.
- The sup ratio is 0.725 (A), 0.843 (1S) and 0.775 (2S).
- **[R-PORT-B] What the ratio is.** By 87:3687, ∂_γ^0 = Ω̂(c − κ′)/√c and ∂_γ^1 = Ω̂(c + κ′)/√c. So on a cell in Σ^Π the
  ratio is about |∂_γ^1|/|∂_γ| ≤ (c + κ′)/(2(c² + κ′²))^½, which runs from 0.78 to 0.72 over c ∈ [0.087, 0.5].
  - It is a geometric gain of about 1/√2: ∂_γ's E₀ and E₁ components are nearly equal, and s_Π keeps only the E₁ one.
  - The factor is letter-free. Whether a cell receives it depends on Σ^Π, which is FLOAT through the stubs.

**Evaluator.** At 1,200 nodes per case, the cell's 𝔟_Π(𝔨_dir^Λ) is at least the point's upper bound: 0 violations, with
ratio [1.0, ≈1.04, 1.2–1.43]. At the nodes, 𝔟_Π^Λ / 𝔟_Π is [0.988, 0.9998]. **[R-PORT-B]** "The point" here is the
pipeline's own thin enclosure at the node (`portrun.node_terms`), not the evaluator's float.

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
- **[R-PORT-B]** the counts are monotone in the letters Λ₁..Λ₄ (check (7)). 𝔎^ℵ inherits this because its
  coefficients are non-negative; 𝔎^ℵ itself is not what the check tests.

**Negative controls**, each rejected:

| control | rejected at |
|---|---|
| **[R-PORT-B]** 𝔠^(o) keeping 𝔠^(β) (`Kinds.cO(wrong=True)`) | add-up fails at 8,000 of 8,000 (n = 3, 4) |
| **[R-PORT-B]** β₁β₁ in place of (β₁ − 1)(β₁ − 1) | add-up fails at 16,000 of 16,000 (n = 1–4) |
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
  control on λ_min could never bite, since 𝔨_f ≥ λ_min, so it was replaced. **[R-PORT-B]** `cs3.py`'s docstring item
  (3) still describes the λ_min control; the code runs the off-diagonal one.
- Equals the evaluator's lines (`progx.way3` with DD2 = d_K² and L = 0) to 7.8e-15.
- **[R-PORT-B]** Way 3 is nondecreasing in DD2, so the evaluator's DD2 = 6·d_K² can only raise it.

### SH_KEEP settled: yes, it is the text's minimum of three ways

In `levelM_dz` 1406–1419:
- FW_ = way 1, max(α XS, β 𝔨₁);
- W2f_ = way 2;
- `sh_w2` returns min(min_θ max(E1, EB), W2f_o);
- gf_ = min(FW_, W2f_new).

That is the minimum of 87:11101, given U_A0 = U_B0 = 1 (`G0U_A`/`G0U_B` default 1, line 760) and P20K0 = 1 (so XS =
𝔨₀^j). COMB27 runs with SH_KEEP at its default of 1 (line 320).

**[R-PORT-B] The full set of conditions.** The equality also needs:
- **SH_ROT = 1.** `sh_w2` is reached only with SH_ROT or SH_JNT (1417). With SH_JNT alone it returns the joint form
  `sh_jnt` (371–380), not way 3.
- **SD_K1 = 1** (asserted at 353). This makes way 1's `kk1` equal 𝔨_γ (294).
- **SK_THC off.** With it on, 386–388 and 401–403 add max(min_θ E1, min_θ EB), which can lie below the text's
  min_θ max(E1, EB).
- **SH_DDF ≥ 1** (322). A smaller factor could take DD2 below d_K².
- **LON on** (G0P_L, 733). U_A0 and U_B0 are gated by it (761–762).

COMB27 meets all of them: `envs.txt` sets SH_ROT = 1; `runC.sh` q_dDK sets SD_K1 = 1 and P20K0 = 1; SK_THC, SH_DDF,
G0P_L, G0U_A, G0U_B and SH_KEEP are left at their defaults.

**Evaluator–text differences**, where I follow the text:
1. **DD2 = 6·DZ1²** stands in for d_K² (`SH_DDF`; DZ1 = DZMP under dz1pt). This is a conservative upper bound: d_K² is a
   sum of six |D̂K_ab|², each at most DZ1². The text has d_K² exactly.
2. **[R-PORT-B] α carries the triangle D.** The evaluator's α in way 3 uses `d_ = Ddg` (`levelM_dz` 1405–1406), the
   triangle bound of item 5, in place of |D̂∂_γ|. It errs high.
3. Way 3, lines 369–405, is otherwise identical.

**[R-PORT-B] L0 is not a difference.** `G0V_L0` = 0.3, with grid `G0W_L0G` = 0, 0.1, 0.3, 1 per face, is, by
`levelM_dz` 1383, "the zeroth-order forms, weight exp(−L0 (v_b − v)) on v0^4, cost L0 in u_0^a". That is
lem:tl5-hfomega-zero at a family of non-constant forms with 4ℓ_γ = L0 (α = 𝔲₀^a + 4ℓ_γ, 87:11088). It is the text at
another admissible choice, paid for by a smaller weight elsewhere, so it is not an upper form and errs on neither side.
The port here takes the constant forms, ℓ_γ = 0. P21S/P21X are off in COMB27, so P21LG = 0.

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
**[R-PORT-B]** The weighted move also carries the FLOAT rates placeholder.

### What Π1 moves in the entry and W: almost nothing

**k_rec sets the entry at every query cell.**
- k_rec / entry = 0.880 = 1 − x^Π_q.
- C_P⁰ is only 0.18–0.31 of the entry.
- So Π1 moves the entry by at most −7e-5 (entry_Π1 / entry_old ≥ 0.9998).

**Weighted-sup W move.** **[R-PORT-B]** FLOAT through the stubs and the rates placeholder.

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

- **[R-PORT-B]** "Point" is the pipeline's own thin enclosure at the node (`portrun.node_terms`), not the evaluator's
  float.
- 0 violations of cell ≥ point for If3, Ih3, W3f, W3h, If and Ih. The point enclosures have relative width ≤ 4.2e-12.
- Cell / point:
  - If3: [1.002–1.005, ≈1.06–1.08, 1.11–1.22];
  - W3f: [1.0001, ≈1.01, 1.01–1.10].
- The text float, `progx.way3` with DD2 = d_K² and L = 0, is 1 ± 3e-13 over the point, and 0 cells lie below it.
  **[R-PORT-B]** It is fed the evaluator's float fields and the point enclosures (see "What is compared at the nodes").
- The evaluator's form (DD2 = 6·DZmax², L = 0.3) against the text:
  - f ≤ 1.0000002;
  - h up to 1.248 (1A), 1.341 (2A), 1.121 (1S) and 1.158 (2S).

  **[R-PORT-B]** The part due to DD2 = 6·DZmax² is an upper form and errs high. The part due to L = 0.3 is the integrand
  at another admissible form choice, without the weight e^(−L0(v_b − v)) that pays for it. So the ratio as a whole is not
  "the cost" of an evaluator–text difference and errs on neither side.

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

**[R-PORT-B] Proof of the three steps.** The frame F = (E₀, E₁, f₁, f₂, f₃) is k-orthonormal (87:3685–3691), |·| is the
k-norm (the Frobenius norm of frame components), and E₀ = T/|T|.
1. div T is the trace of the (1,1)-tensor D̂T, a sum of five frame components (D̂T)^M_M. By Cauchy–Schwarz it is at most
   √5(Σ_M((D̂T)^M_M)²)^½ ≤ √5|D̂T|.
2. Write ω·A_(·N) := Σ_(i≥1)ω_iA_(iN). Then 𝔇_V(A, B) = 4Σ_N((ω·A_(·N))B_(0N) + A_(0N)(ω·B_(·N))) (87:3721–3725).
   - Cauchy–Schwarz over N and then over i gives |𝔇_V| ≤ 4|ω|(|A_r||B₀| + |A₀||B_r|), with A₀ the row 0 and A_r the rows
     i ≥ 1.
   - Cauchy–Schwarz in ℝ² gives |A_r||B₀| + |A₀||B_r| ≤ |A||B|.
   - Equality is attained by A_(i0) = ω_i/|ω| and B₀₀ = 1, all other components 0, both of norm 1.

   So **𝔡 = 4 max_(|V|=1)|ω(V)| exactly**, and this is why the evaluator's 4·omop *is* 𝔡.
3. D̂_VT = V(|T|)E₀ + |T|D̂_VE₀. D̂_VE₀ = Σ_(i≥1)ω_i(V)F_i has no E₀ component, since ĝ(E₀, E₀) = −1 is constant
   (87:3734). So the components i ≥ 1 of D̂_VT are |T|ω_i(V), and |ω(V)| ≤ |T|⁻¹|D̂_VT| ≤ |T|⁻¹|D̂T||V|.

Then ϰ₀ ≤ (√5 + ½)𝔤₀²|T| + (1 + √5/2 + 4(√5 + ½))|D̂T| = A|T| + B|D̂T|.

The selftest below draws fields that already obey the three inequalities, so it checks the algebra only. The node
comparison cannot see step 2, because the evaluator's 𝔡 is itself 4·omop. The proof above is what carries the bound.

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
  ≈1.05–1.12, 1.17–1.70]. **[R-PORT-B]** The thin point is the pipeline's own enclosure at the node (`pi2kap`
  `Ddg_nodes_thin`). The evaluator's own D and c₀ are compared below.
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

**[R-PORT-B] What `done = False` means.**
- **Why it stopped.** The run stopped on the cell budget, not on a failure. After level 3, 2,432 cells had been computed
  and 1,744 were still hot, and 2,432 + 8·min(1,744, 64) = 2,944 > 2,600. The bound on the supremum was not tightened to
  tol = 0.05.
- **The enclosures hold.** Each cell's up end bounds its quantity on the whole cell, and refinement only replaces a cell
  by its children.
- **Failed cells at level 0.** Some level-0 cells' enclosures failed. `supbb` gives such a cell up = ∞ for every name,
  so U = ∞ for all seven at level 0. Those cells score highest and were bisected first, and every name is finite from
  level 1 on.
- **Coverage.** The table's cells cover D* and D_A: in R-PORT-B's check, 0 of about 19,000 points provably inside were
  left uncovered.
- **Compared with seed 2.** Seed 2's table (`rig5w/qO2b.log`, same invocation) also ended with `done = False`, at 2,288
  cells, and RIG-S3-A2 §2b accepted it. Seed 1 differs in two ways:
  - it had failed cells at level 0, which seed 2 did not;
  - its relative gaps U/L − 1 are wider: Rcal 16.0 against 4.8, 𝔯_♯ 13.0 against 4.2, C1 8.5 against 2.8.

  Its lookups are therefore coarser: conservative, not unsound.
- **Use.** `portrun` (1, A) and (1, S) read this table for z₁^υ, z₂^υ, 𝔯_♯, K_rec^r and 𝔨_Γ^υ.

---

## What is left

1. **The letters.** The providers s1, xpsi, xpsiq, alphaA and varpi are FLOAT stand-ins, and the rates are a FLOAT
   placeholder. Σ^Π membership and the (1 − x^Π_q)⁻¹ factor depend on them. **[R-PORT-B]** So do the 𝔩's, hence 𝔟_o,
   𝔟_Π, C₁^Π, C₁^G, k_rec, s_Π, the entry and every W move. Item 2's results are letter-free parts PROVED and FLOAT
   through these.
2. **The free weights.** 𝔲₀, 𝔲₁, Z0 and y0h are choices, not proofs. The Λ2 port to carry keeps 𝔲₁ fixed (variant L).
3. **Not ported.** 𝔜_(o,t), 𝔜^Ω with the transport pairs, and S_M with 𝔨_dir^Λ, although lem (c) covers 𝔜_(o,t).
4. **ℵ2's inputs** are still per-cell numbers to be supplied.
5. **The query is coarse** next to A2's B&B (87k cells). Its absolute sups are not comparable — for example 1A gives
   8.82e12 here against A2's recorded upper 1.32e12 in `rig5w/W_s1_A_mu1e-05_P0_CZ6.7_y0.01_r12_G.json`. Only its ratios
   are reported as moves.
6. **The ϰ₀ bound steps** (𝔡 ≤ 4 max|ω| and |ω| ≤ |D̂T|/|T|) are mine. **[R-PORT-B]** They are proved in item 4, and
   step 2 is an equality. The text need not state the bound, since ϰ₀ is defined pointwise at 4613, but the appendix
   that quotes per-cell ϰ₀ should carry the proof.
7. **The evaluator stands as it is.** **[R-PORT-B]** Its DD2 = 6·DZ1² and its triangle D are upper forms of the text and
   err high; where it is larger, the text's quantity is what was ported. Its L0 is not an upper form: it is the text at
   another admissible form choice (ℓ_γ = L0/4, with its weight), and errs on neither side.

## Files

All in `S/portb/`:
- **Code:** `cs3.py` b7b5fe90, `portrun.py` fd285353, `pi2kap.py` 377d9a56, `wcp0.py` e7229d0e, `kdirL.py` a5a168bb,
  `aleph.py` 533039ab, `tier2k.py` 6f68ab01, `progx.py` 87cb0076, `job.sh` ab46a7fc.
- **Notes:** `NOTES.md` 24a99fa4.
- **Logs:** `run_2S.log`, `run_rest.log`, `smoke.log`, `pi2kap_test.log`, `wcp0.log`, `aleph.log`.
