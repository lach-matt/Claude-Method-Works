# G0s: the seventeenth sharpening (P-GRD17, the step at low levels word by word through the map of the recovery) on top of P-GRD15 and round 16, at the max-min points

Report only. I edited no repository file and committed nothing. Every run was launched from `scratchpad/g0s/` and ran
under `nice -n 19`, at most two at a time. No background command ran past 100 minutes. I touched no process except my own
jobs; the seed-1 reference solver (PID 11454) ran throughout. I read nothing under method/, drive/, extracted/ or
recovered/. G0r (`g0r/G0r.md`) is the baseline throughout; `g0r/` is left as it was.

**What I evaluated.** P-GRD17: sec:tl5-hfn, a draft for chapter 87, read from proofs/P-GRD17.md at 076b34f2 (md5
10d83c5c, lines 1–186; branch ccr-af9edcf6-9a60sz), with the writer's report notes/reports/P-GRD17.md. Both are copied to
`g0s/` (`P-GRD17_076b34f2.md`, `P-GRD17_report.md`). I applied it on top of G0r's code: P-GRD15 at both levels, and round
16 (def:tl5-hfk-constants, thm:tl5-hfk) at level 4, with G0r's refined ω grid (`k16f`) in all four cases.

**Implemented (lem:tl5-hfn-low, def:tl5-hfn-constants), level 6 only.** At every point p and every level x:
- 𝔨_rec^n(B) = 𝔨_♯(C₁^k(ΓB) + 𝔷₁^kμ^½C₁^l({B}) + 𝔷₂^kμC_S^f) + (1 − 𝔰₁^v)⁻¹μ𝔯_♯C_S^f, with C_S^h for B = ∅.
- 𝔐_n^(m) = max(𝔨_rec^n(∅), 𝔨_rec^n(B), |B| ≥ 1) + (1 − 𝔰₁^v)⁻¹α_𝔄^(m,μ)𝔐_p^(m) for m = 1, 2 (𝔨_rec^n(∅) alone at m = 0,
  which no constant at level 6 uses).
- 𝔐_n^(m) replaces k₁^(m,μ,p)𝔐_p^(m) in C_(∞,μ)^(m): m = m_P = 1 in C_P^v (and through it 𝔎, 𝔎^D, S_F and the closing),
  and m = N − 4 = 2 in 𝔰_\*'s term with A.
- The parts with ϱ and η₀ (C_P^ϱ, C_(P,0), and their 𝔰_\* forms) are kept, as the theorem keeps them. 𝔯 and ε are
  unchanged (ε^n = ε^f), both routes of eq:tl5-hff-routes are evaluated at every grid point, and the better is kept.

**Interpretation choices** (state them with the figures):
- **C₁^k(ΓB)** is round 16's construction at the count 7: K_rec(p) times the code's family constant C₁^l with ω(p) =
  𝔨_Γ/(√7K_rec) times the old factor on kind 2 (the nonlinear parts (43·7)^½𝔵^z(…)/(1 − 𝔵^z)) and kind 3 (𝔞_𝔄, through
  the stacked-rows bound with the rows weighted, as in G0r §G0r.4). ω(p) is rounded up to G0r's refined grid (18 values,
  0.378 to 0.8), which is conservative.
- **One C₁^k(ΓB) for every B.** The code's family constants depend on the family only through its count (G0r's
  convention, under which C₁^l({ZB}) was measured in §G0r.4 item 2). So C₁^k(ΓB) is the same for |B| = 0, 1, 2,
  C₁^l({B}) is the one-word C₁, and the maximum over B is the larger of B = ∅ (with C_S^h) and |B| ≥ 1 (with C_S^f).
- 𝔷₁^k and 𝔷₂^k are round 16's (𝔷₁^k = 3(|T|⁻²|D̂T|² + λ_M⁻¹Σ|D̂K_ab|²)^½, 𝔷₂^k = 2𝔨_Γ × the code's bound of |D̂²Z|).
  𝔨_♯ and (1 − 𝔰₁^v)⁻¹𝔯_♯ are the code's (formed at h = HMAX ≥ 𝔰₁^v).
- The coupling part is the code's: k₁^(m,μ,p) minus 𝔨_♯K_rec(1 + μ^½𝔷′) + μ^½(1 − 𝔰₁^v)⁻¹𝔯_♯, times 𝔐_p^(m) with C_S^h at
  b = 0 and C_S^f at b ≥ 1.
- **Checked in every run** (computed): 𝔐_n^(m) ≤ k₁^(m,μ,p)𝔐_p^(m) at every point, and its part without the couplings is
  ≤ (𝔨_♯K_rec(1 + μ^½𝔷′) + μ^½(1 − 𝔰₁^v)⁻¹𝔯_♯)𝔐_p^(m), as the last paragraph of lem:tl5-hfn-low proves.

**Unchanged.** Everything else is G0r's: lever 3a and route (𝔯) of P-GRD15, η₀ at its largest admissible value, 𝔶 at
s = 1, Y_f through the closing margin, 𝔤₁ at the largest 𝔰_♭, and G0r's main grid.

**Labels:**
- **computed**: floating point, mine; scripts under `scratchpad/g0s/` (§G0s.6);
- **deduced**: an argument or bookkeeping given here;
- **record**: G0r, P-GRD17 or its report, cited.

**Checks** (computed).
- With P-GRD17 switched off (`G0S_N17=0`), the code reproduces G0r's level-6 headline to 0.001: −29.272 / −27.260 /
  −37.874 / −33.692 (at each case's optimal μ).
- With round 16 on, the level-4 main runs reproduce G0r's round-16 figures to 0.001: −21.652 / −20.597 / −28.486 /
  −25.662. These are also this report's level-4 figures, since P-GRD17 changes nothing at level 4.
- `levelS.py` is built by G0r's recipe (`g0l/levelZ_head.py` + `g0p/levelL_mid.py` + `levelS_tail.py`).
- The containment of lem:tl5-hfn-low holds at every point, μ and x of every level-6 run (6,688 checks):
  - 𝔐_n^(2)/k₁𝔐_p^(2) ≤ 0.41 (0.16–0.21 at the optima's x);
  - 𝔐_n^(1)/k₁𝔐_p^(1) ≤ 0.50 (0.35–0.41 there);
  - the part without the couplings is at most 0.50 of (𝔨_♯K_rec(1 + μ^½𝔷′) + μ^½(1 − 𝔰₁^v)⁻¹𝔯_♯)𝔐_p^(m).

**The confirmed text.** Round 17 was merged at 1a5b14bb as Section 57.32. The reader's fixed copy, proofs/P-GRD17.md at
b19817d3 (md5 abb90f19, read with `git show`, saved as `g0s/P-GRD17_b19817d3.md`), differs from the draft I implemented
in three passages of the chapter text, all wording:
- the last sentence of lem:tl5-hfn-fam's proof;
- "(J, C) with C ∈ 𝔚′" for "(J, B) with B ∈ 𝔚′";
- the first sentence of rem:tl5-hfn-what.

No display and no constant changes, so the figures here are those of the confirmed text (deduced from the diff).

---
## G0s.0 The headline (computed)

| | **seed 1, D_A** | **seed 2, D_A** | **seed 1, D\*** | **seed 2, D\*** |
|---|---|---|---|---|
| **level 6, P-GRD17** | **10^−28.46** | **10^−26.45** | **10^−37.14** | **10^−32.94** |
| G0r (P-GRD15), main grid | −29.27 | −27.26 | −37.87 | −33.69 |
| **gain** | **+0.808** | **+0.807** | **+0.732** | **+0.749** |
| writer (deduced): "about +0.65 to +0.70"; lower figure at fixed parameters | +0.69 | +0.69 | +0.65 | +0.67 |
| writer's upper figure −log₁₀ r + log₁₀ s + w, with s and w as measured here | 0.821 | 0.819 | 0.743 | 0.759 |
| the fall of 𝔰_\*'s θ-weighted supremum at the optimum | −0.808 | −0.807 | −0.732 | −0.749 |
| route (𝔰) in place of route (𝔯) | −30.86 | −27.85 | −39.42 | −33.88 |
| what binds afterwards | **f, through 𝔰_\*'s term with A**; closing 3.28 away | 2.65 | 4.91 | 4.44 |
| f / ϱ | −28.46 / −24.58 | −26.45 / −23.30 | −37.14 / −30.01 | −32.94 / −27.50 |
| optimum: μ; x; 𝔰₁^v; ϑ₁; ϑ₂; 𝔰_♭ | 10⁻⁵; 0.17; 3.98 × 10⁻⁵; 0.0057; 0.03; 10⁻⁴ | 3 × 10⁻⁵; 0.17; 1.73 × 10⁻⁵; 0.0019; 0.01; 10⁻⁴ | 10⁻⁶; 0.10; 1.36 × 10⁻⁵; 0.0013; 0.03; 10⁻⁴ | 3 × 10⁻⁶; 0.14; 4.53 × 10⁻⁶; 4.4 × 10⁻⁴; 0.01; 10⁻⁴ |
| log₁₀ S_F (G0r) | 18.66 (19.16) | 17.30 (17.81) | 25.18 (25.61) | 21.51 (21.98) |
| **level 4** (round 16, thm:tl5-hfk; P-GRD17 changes nothing here) | **10^−21.65** | **10^−20.60** | **10^−28.49** | **10^−25.66** |
| G0r (round 16) | −21.652 | −20.597 | −28.486 | −25.662 |
| gain | 0.000 | 0.000 | 0.000 | 0.000 |

- **The gain is the fall of the leading entry, one for one.** The optimum keeps G0r's parameters exactly: the same μ,
  pair (ϑ₁, ϑ₂), 𝔰_♭, x and route, and the same 𝔰₁^v, since none of the caps of 𝔰₁^v involves the entry. So f ∝
  𝔰₁^v/sup(C_(∞,μ)^(2)μ^(−3)e^(φ/2)) falls by exactly the fall of that supremum.
- **It exceeds the writer's per-case lower figures by 0.08–0.12, and the writer's "about +0.65 to +0.70" by up to 0.16.
  It sits 0.01 below the writer's own upper figure** once s and w are measured (§G0s.2).
  - The writer's lower figure (0.69 / 0.69 / 0.65 / 0.67) used r alone, and so set C₁^k = K_rec C₁^l and k₁ = 𝔨_♯K_rec.
  - The weighted image gives w = 0.05–0.10, the factor s gives 0.015–0.031, and the 𝔷₁ term and the couplings take back
    0.01.
- **Route (𝔯) is still the better route**, by 0.93–2.40. Route (𝔰) gains +0.53 / +0.60 / +0.55 / +0.63 from round 17,
  against G0r's route-(𝔰) records (−31.40 / −28.45 / −39.97 / −34.51). Those optima sit at small ϑ₂ (3 × 10⁻⁴ to 10⁻³)
  and x ≤ 0.04, as in G0r.
- **S_F falls by 0.49 / 0.51 / 0.43 / 0.47**, because 𝔐_n^(1) replaces k₁𝔐_p^(1) in C_P^v, which leads S_F's products.
  Since f rises by more than that, the closing comes 0.28–0.32 decades nearer: 3.60 → 3.28, 2.95 → 2.65, 5.21 → 4.91 and
  4.72 → 4.44. It costs nothing, because the closing is still 2.6–4.9 decades away.
- **Level 4 is unchanged**, as the text says (computed: the round-16 runs reproduce G0r to 0.001).

## G0s.1 What binds afterwards (computed)

**Level 6.**
- **f binds alone, through 𝔰_\*'s term with A.** The closing is 3.28 / 2.65 / 4.91 / 4.44 decades away.
- ϱ is 3.9 / 3.1 / 7.1 / 5.4 decades above f. It is bound by 𝔰_\*'s ϱ term. 𝔯's ϱ part is 1.57 / 1.00 / 3.53 / 2.86
  further, and ε's 2.77 / 3.71 / 1.98 / 4.06 further.
- **𝔰₁^v**, unchanged from G0r:
  - in D_A it sits at 𝔰₀/2 = 1/(4k₃), with ϑ's cap 1.48× / 1.14× higher and 𝔰_♭/2 1.26× / 2.89× higher;
  - in D\* it sits at ϑ's cap, with 1/(4k₃) 1.64× / 1.17× higher and 𝔰_♭/2 3.68× / 11.0× higher.
- **𝔰_\*'s supremum** (θ-weighted, μ^(−3)e^(φ/2), at the optimum's pair and x) is led by 𝔐_n^(2):

| entries of C_(∞,μ)^(2) at the supremum | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **𝔐_n^(2) over the next entry, C₁** | **+0.399** | **+0.390** | **+0.447** | **+0.444** |
| 𝔐_n^(2) over C_P⁰ | +0.637 | +0.837 | +0.587 | +0.908 |
| (G0r: k₁𝔐_p^(2) over C₁; over C_P⁰) | (+1.21; +1.45) | (+1.20; +1.64) | (+1.18; +1.32) | (+1.19; +1.66) |
| in 𝔐_n^(2) there: 𝔨_♯C₁^k(ΓB) / 𝔷₁ term / 𝔷₂ and 𝔯_♯ terms / couplings | 97.2 / 1.8 / 0.0 / 1.0 % | 97.4 / 2.4 / 0.0 / 0.2 % | 97.7 / 0.9 / 0.0 / 1.4 % | 97.9 / 1.1 / 0.0 / 1.0 % |
| which B leads 𝔨_rec^n | ∅ (C_S^h), at every point | ∅ | ∅ | ∅ |

- **C_P^v** is led by 𝔐_n^(1) at every point (seed 2 D\*: 98 %, with C_P⁰ at 2 %). At the optimum's x, θ-weighted, it
  is +0.396 / +0.389 / +0.443 / +0.440 over C₁ and +0.634 / +0.837 / +0.583 / +0.905 over C_P⁰.
- S_F is its products f₂𝔎^D, 5.9 / 6.1 / 6.5 / 6.5 decades above the linear part. 𝔎 is led by C_P^v𝔨_B at every point.
- **So after round 17 the level-6 targets are bound by** 𝔨_♯C₁^k(ΓB), the family of the seven words through the map, at
  97–98 % of the entry; by 𝔰₁^v (k₃ in D_A, the ϑ cap in D\*); and, 0.39–0.45 decades below, by the one-word C₁. The
  entry is now within half a decade of C₁, where it was 1.2 decades above in G0r.

**Level 4** (round 16; P-GRD17 changes nothing here; as G0r §G0r.4):
- The closing binds at seed 1 D_A (𝔰_\* 0.21 spare) and seed 2 D_A (0.29). 𝔰_\* binds at seed 1 D\* (the closing 0.37
  spare) and seed 2 D\* (0.01).
- f binds in all four. ϱ is 0.14 / 0.05 / 0.21 / 0.44 above it, bound by ε.
- 𝔰_\*'s θ-weighted supremum (its entries are C_P^v's at N = 4) is led by 𝔨_rec^k:
  - over the next entry by +0.393 / +0.387 / +0.416 / +0.439;
  - the next is C₁, except at seed 1 D\*, where C_P⁰ and C₁ are both 0.42 below;
  - over C_P⁰ by +0.45 / +0.63 / +0.42 / +0.89.
- C_P^v at x_D is led by 𝔨_rec^k at 100 / 100 / 100 / 96 % of the points (C_P⁰ holds 4 % at seed 2 D\*).
- S_F's products lead its linear part by 4.2 / 4.4 / 4.9 / 4.9. 𝔎 is led by C_P^v𝔨_B.

## G0s.2 The quantities the writer asked for (computed)

The optimum's μ, pair and x are those of §G0s.0. They are G0r's, so old and new constants are compared at one point.
**The operative point** is the one holding 𝔰_\*'s θ-weighted supremum. It is the same point before and after round 17,
and the target moves with the entry there.

**1. 𝔐_n^(m) against k₁𝔐_p^(m)** (log₁₀), at the three points (coordinator's request):

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **𝔐_n^(2) / k₁𝔐_p^(2), at the operative point** | **−0.808** | **−0.807** | **−0.732** | **−0.749** |
| 𝔐_n^(1) / k₁𝔐_p^(1), at the operative point | −0.481 | −0.472 | −0.430 | −0.424 |
| at the point holding sup C_P^v (G0r's, where k₁𝔐_p^(1) leads): m = 1 / m = 2 | −0.516 / −0.844 | −0.554 / −0.885 | −0.465 / −0.771 | −0.531 / −0.855 |
| at the point holding sup k₁𝔐_p^(2): m = 1 / m = 2 | −0.518 / −0.846 | −0.554 / −0.885 | −0.465 / −0.771 | −0.531 / −0.855 |
| sup 𝔐_n^(m) / sup k₁𝔐_p^(m), unweighted, the optimum's x: m = 1 / m = 2 | −0.501 / −0.830 | −0.502 / −0.837 | −0.465 / −0.771 | −0.531 / −0.855 |
| the same at x = 𝔵_D = 0.05 | −0.469 / −0.728 | −0.462 / −0.731 | −0.447 / −0.704 | −0.487 / −0.755 |

- The two unweighted points coincide in three cases. At seed 1 D_A they are neighbouring points, and the ratios agree to
  0.002.
- The fall is 0.04–0.14 smaller at the operative point than at the unweighted suprema, because s is smaller there (item
  2).
- 𝔐_n^(1) falls about 0.33 less than 𝔐_n^(2), as 𝔐_p^(1) has one family fewer: 𝔐_p^(1)/𝔐_p^(2) =
  10^(−0.33/−0.34/−0.31/−0.33) there.

**2. s = k₁/(𝔨_♯K_rec)**:

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **at the operative point, k₁ = k₁^(2,μ,p) (log₁₀ s)** | **1.058 (+0.024)** | **1.075 (+0.031)** | **1.037 (+0.016)** | **1.035 (+0.015)** |
| the same without the couplings, (𝔨_♯K_rec(1 + μ^½𝔷′) + μ^½𝔯_♯)/(𝔨_♯K_rec) | 1.056 | 1.074 | 1.034 | 1.033 |
| at the point holding sup C_P^v; at the point holding sup k₁𝔐_p^(2) | 1.184; 1.206 | 1.327; 1.327 | 1.150; 1.150 | 1.350; 1.350 |

- s is μ^½𝔷′ and μ^½𝔯_♯/(𝔨_♯K_rec) at the point, plus the couplings (0.1–0.3 % of k₁).
- s is larger at the unweighted suprema, where μ^½𝔷′ and μ^½𝔯_♯/(𝔨_♯K_rec) are larger, than at the operative point.

**3. C₁^k(ΓB) against K_rec C₁^l(ΓB)** at level 6:

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **C₁^k/(K_rec C₁^l) at the operative point (log₁₀ = −w)** | **0.802 (−0.096)** | **0.802 (−0.096)** | **0.890 (−0.051)** | **0.860 (−0.066)** |
| ω(p) there (the grid value used); K_rec | 0.457 (0.46); 1.059 | 0.456 (0.46); 1.039 | 0.684 (0.70); 1.091 | 0.611 (0.62); 1.115 |
| at the point holding sup C_P^v | 0.814 | 0.814 | 0.880 | 0.868 |
| unweighted sup ratio at the optimum's x (median) | −0.089 (−0.122) | −0.086 (−0.099) | −0.055 (−0.081) | −0.061 (−0.087) |
| the same at x = 𝔵_D (median) | −0.062 (−0.094) | −0.063 (−0.073) | −0.046 (−0.066) | −0.045 (−0.065) |
| (level 4, G0r round 16, at sup 𝔨_rec^k, x = 𝔵_D) | (0.850) | (0.866) | (0.901) | (0.902) |
| **r = C₁^l({ZB})/𝔐_p^(2)**: operative point; sup C_P^v point; sup k₁𝔐_p^(2) point | −0.701; −0.699; −0.698 | −0.692; −0.696; −0.696 | −0.676; −0.664; −0.664 | −0.678; −0.677; −0.677 |

- **w is larger at level 6 than at level 4 in D_A** (0.096 against 0.06–0.07), for two reasons:
  - the level-6 optimum sits at x = 0.17, where kind 2's nonlinear parts weigh more (at x = 𝔵_D the sup ratio is −0.06);
  - ω at the operative point is 0.46, against 0.50 at level 4's.
- In D\* ω is larger (0.61–0.70), so w is smaller.
- r is the same at all three points to 0.012. G0r's −0.70 / −0.70 / −0.66 / −0.68 at the optimum's x holds at the
  operative point too.

**4. The share of the coupling part (1 − 𝔰₁^v)⁻¹α_𝔄^(m,μ)𝔐_p^(m) in 𝔐_n^(m):**

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **m = 2; m = 1, at the operative point** | **1.00 %; 0.23 %** | **0.19 %; 0.04 %** | **1.40 %; 0.35 %** | **1.00 %; 0.24 %** |
| at the point holding sup C_P^v: m = 2; m = 1 | 1.94 %; 0.45 % | 2.65 %; 0.61 % | 1.17 %; 0.29 % | 2.08 %; 0.49 % |
| the same part's share of k₁𝔐_p^(m) before (operative point, m = 2; m = 1) | 0.15 %; 0.08 % | 0.03 %; 0.01 % | 0.26 %; 0.13 % | 0.18 %; 0.09 % |

- The couplings keep 𝔐_p^(m), so their share rises by the fall of the rest, ×5.4–6.7.
- They are still at most 1.4 % of the entry at the operative point (2.7 % at the named points).
- The writer's open item, "the couplings could use 𝔐_p^(m−1)" (𝔐_p^(1)/𝔐_p^(2) = 10^(−0.31 to −0.34)), is therefore worth
  ≤ 0.003 decades at the operative point (deduced: log₁₀ 1/(1 − 0.014 × 0.51)).

**The bookkeeping of the gain** (deduced from the table): 𝔐_n^(2)/k₁𝔐_p^(2) at the operative point is
(C₁^k/K_rec C₁^l) · r · s⁻¹ divided by the leading term's share. In log₁₀:
- −0.096 − 0.701 − 0.024 + 0.012 = −0.809 at seed 1 D_A, against −0.808 measured;
- −0.096 − 0.692 − 0.031 + 0.011 = −0.808 at seed 2 D_A, against −0.807;
- −0.051 − 0.676 − 0.016 + 0.010 = −0.733 at seed 1 D\*, against −0.732;
- −0.066 − 0.678 − 0.015 + 0.009 = −0.750 at seed 2 D\*, against −0.749.

## G0s.3 The prices of the next levers, on the new optimum (computed, hypothetical scalings, not proved)

**Level 6** (against the P-GRD17 targets of §G0s.0):

| lever | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **the leading entry's C₁ part, C₁^k(ΓB) ÷ 2** (in 𝔨_rec^n) | **+0.289** | **+0.290** | **+0.291** | **+0.292** |
| after it, 𝔐_n^(2) over C₁ at 𝔰_\*'s supremum | +0.110 | +0.100 | +0.156 | +0.152 |
| **𝔨_♯K_rec ÷ 2** (𝔨_♯ ÷ 2 in all of 𝔨_rec^n: the leading and the 𝔷 terms) | **+0.297** | **+0.300** | **+0.295** | **+0.297** |
| after it, 𝔐_n^(2) over C₁ | +0.102 | +0.090 | +0.152 | +0.147 |
| **𝔰₁^v × 2 through k₃ ÷ 2 in the threshold**, the caps kept, x following (an upper figure: 𝔵^z clamped at 1/4) | **−0.034** (×1.26, held by 𝔰_♭/2; x 0.17 → 0.25) | **+0.112** (×2.00, at ϑ₂ = 0.03) | **0.000** (×1.00, held by ϑ's cap) | **+0.109** (×2.34, at ϑ₁ = 0.0013, ϑ₂ = 0.03) |
| **𝔰₁^v × 2 after all its caps**, x following (an upper figure) | **+0.168** | **+0.168** | **+0.032** | **+0.116** |
| **lever C** (the writer's): k₃^z = (5/8)(1 − 𝔰₁^v)⁻¹k₃ in the threshold, so 𝔰₁^v rises up to 1.6× and 𝔵^z → 1/4; the caps kept | **−0.034** (×1.26, 𝔰_♭/2) | **+0.015** (×1.60, at ϑ₂ = 0.03) | **0.000** (ϑ's cap) | **+0.011** (×1.87, at ϑ₂ = 0.03) |
| lever C with 𝔰_♭ raised (3 × 10⁻⁴ and 10⁻³ added to the grid) | +0.038 (×1.48, then ϑ's cap; 𝔰_♭ = 3 × 10⁻⁴) | +0.015 | not run (𝔰_♭/2 is 3.7× above 𝔰₁^v) | not run (11×) |
| (writer, deduced, lever C before the cost through 𝔵^z) | (≤ +0.10; +0.17 with 𝔰_♭ raised) | (≤ +0.06) | (0) | (0) |
| **C₁ (one word) ÷ 2** (the entry C₁ of C_(∞,μ) and C₁^l({B}) in the 𝔷₁ term) | **+0.004** | **+0.005** | **+0.002** | **+0.002** |
| after it, 𝔐_n^(2) over the next entry | +0.634 (C_P⁰) | +0.686 (C₁) | +0.586 (C_P⁰) | +0.742 (C₁) |
| C₁^k(ΓB) ÷ 2 and C₁ ÷ 2 together | +0.297 | +0.300 | +0.295 | +0.297 |
| after it, 𝔐_n^(2) over the next entry | +0.341 (C_P⁰) | +0.391 (C₁) | +0.293 (C_P⁰) | +0.448 (C₁) |
| (G0r, on P-GRD15: 𝔐_p's C₁ part ÷ 2) | (+0.286) | (+0.295) | (+0.276) | (+0.295) |
| ε's coefficient of ϱ × 0.1 | 0.000 | 0.000 | 0.000 | 0.000 |

- **The leading entry's C₁ part and 𝔨_♯K_rec each pay nearly their whole 0.30** (+0.29 and +0.30). 𝔨_♯C₁^k(ΓB) is
  97–98 % of 𝔐_n^(2) at the supremum, and the 𝔷₁ term that 𝔨_♯ also carries brings the rest. Neither moves the optimum's
  parameters.
- **But each is the last halving that pays in full.** After either, 𝔐_n^(2) leads C₁ at 𝔰_\*'s supremum by only
  0.09–0.16. A second halving would therefore pay at most 0.09–0.16, until C₁ (the one-word constant) took the supremum,
  and then C_P⁰, 0.24 / 0.45 / 0.14 / 0.47 below C₁ (deduced from the margins).
- **𝔰₁^v does not pay its doubling.**
  - Through k₃ ÷ 2 with the caps kept it reaches × 2 in only two cases, and there only by moving to a larger ϑ pair.
  - At seed 1 D_A, 𝔰_♭/2 stops it at × 1.26, and x's step to 0.25 then costs more than the rise brings. At seed 1 D\*,
    ϑ's cap holds it.
  - Even with every cap lifted, × 2 pays only +0.03 to +0.17 of its 0.30. x follows 𝔰₁^v (𝔵^z from 0.10–0.17 to the
    clamp 1/4), and the nonlinear parts (43·7^b)^½𝔵^z/(1 − 𝔵^z) raise the entry by 0.13–0.27 (computed: the entries at
    the supremum).
  - Both × 2 figures are upper figures. They clamp 𝔵^z at 1/4 where it would be 0.27–0.31, and a doubled 𝔰₁^v breaks the
    chapter's 𝔵 = 𝔰₁^v sup k₃ ≤ 1/4 (87:6357, 6488).
- **Lever C, the honest form, is worth −0.034 to +0.038.** Its threshold with k₃^z lets 𝔰₁^v rise 1.26–1.87×, but x
  rises to 1/4 with it, and that takes nearly all the gain. The writer's "at most +0.10 (+0.17) / +0.06, less its cost"
  is right in sign and order; the cost is the larger part.
- **C₁ (the one-word constant) leads nowhere**, so C₁ ÷ 2 pays only +0.002 to +0.005, through the 𝔷₁ term.
  - C₁ is the ceiling of the other levers. With C₁^k ÷ 2 and C₁ ÷ 2 together, the gain is the 𝔨_♯ ÷ 2 figure exactly
    (+0.295 to +0.300).
  - After that, 𝔐_n^(2) leads the next entry by 0.29–0.45, and the next is now C_P⁰ at seed 1 (D_A and D\*).
  - A further halving of the entry would therefore pay about 0.3 only if C₁ and C_P⁰ fell with it.

**Level 4** (round 16's optimum, thm:tl5-hfk):

| lever | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **kind 1 of C₁^(Γ,l) taking ω** (all three kinds at ω: C₁^k = K_rec ω C₁^(Γ,l)) | **+0.255** | **+0.221** | **+0.120** | **+0.131** |
| what remains of G0r's "equal shares" bracket after round 16: −log₁₀(ω/(C₁^k/K_rec C₁^(Γ,l))) at sup 𝔨_rec^k, ω at its grid value (deduced) | 0.231 | 0.221 | 0.152 | 0.146 |
| (G0r's bracket, against round 15: −log₁₀ ω) | (0.31) | (0.29) | (0.20) | (0.20) |
| the optimum after it: μ; what binds | 3 × 10⁻⁶ (from 10⁻⁵); 𝔰_\* (closing 0.01) | 3 × 10⁻⁵; the closing (𝔰_\* 0.33) | 10⁻⁶; 𝔰_\* (closing 0.33) | 3 × 10⁻⁶; the closing (𝔰_\* 0.01) |
| after it, 𝔨_rec^k over the next entry at 𝔰_\*'s supremum | +0.109 (C_P⁰) | +0.128 (C₁) | +0.296 (C_P⁰) | +0.299 (C₁) |
| (G0r, on P-GRD15: 𝔨_rec^p's C₁ term ÷ 2) | (+0.285) | (+0.254) | (+0.295) | (+0.293) |

- **Kind 1 taking ω is worth +0.12 to +0.26 at level 4.** In D_A it pays its whole remaining bracket, at seed 1 a little
  more because the optimum moves to μ = 3 × 10⁻⁶.
- In D\* it pays +0.12 / +0.13, below the 0.15 the bracket gives at the unweighted supremum. 𝔰_\*'s θ-weighted supremum
  falls by exactly the gain (computed: 20.336 → 20.216 at seed 1 D\*), so ω is larger at the operative point than at the
  unweighted supremum (deduced).
- In D_A the closing and 𝔰_\* then nearly balance (0.01 and 0.33 spare), and 𝔨_rec^k is only 0.11–0.13 above the next
  entry. So the kind-1 lever is about the last one at level 4 that 𝔨_rec^k alone can pay for, short of a lower C₁ or
  C_P⁰.
- The bracket is smaller than G0r's because round 16 already took ω on kinds 2 and 3. What is left is ω against round
  16's ratio C₁^k/(K_rec C₁^(Γ,l)) = 0.850 / 0.866 / 0.901 / 0.902.

## G0s.4 For the rule: f and ϱ apart at the optima (computed, except where marked deduced)

- **f** bounds the residual weighted, to orders ≤ N (≤ 4 at level 4).
- **ϱ** bounds it unweighted, to orders ≤ N − 1 (≤ 3 at level 4), as in S-RULE §1.
- Figures are log₁₀ at the max-min optimum of each case. One tenth is the same figure minus 1.

**Level 4, round 16's constants (thm:tl5-hfk, the last level-4 theorem):**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | x | 𝔰₁^v | ϑ₁; ϑ₂ | 𝔰_♭; θ | split; η₀ | f bound by | ϱ bound by (the other two bounds) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−21.65** | **−21.51** | f, by 0.14 | **−22.65; −22.51** | 10⁻⁵ | 0.06 | 5.0 × 10⁻⁵ | 0.0057; 0.03 | 10⁻⁴; 13/16 | 0.95; 10^−18.0 | the closing (𝔰_\* 0.21 away) | ε (𝔯: −18.99; 𝔰_\*: −15.35) |
| **(2, D\*)** | **−25.66** | **−25.22** | f, by 0.44 | **−26.66; −26.22** | 3 × 10⁻⁶ | 0.14 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; ⅞ | 0.95; 10^−19.0 | 𝔰_\* (closing 0.01 away) | ε (−21.12; −17.61) |
| **(1, D\*)** | **−28.49** | **−28.28** | f, by 0.21 | **−29.49; −29.28** | 10⁻⁶ | 0.03 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; ⅞ | 0.95; 10^−19.6 | 𝔰_\* (closing 0.37 away) | ε (−24.95; −19.52) |
| (2, D_A) | −20.60 | −20.55 | f, by 0.05 | −21.60; −21.55 | 3 × 10⁻⁵ | 0.05 | 1.97 × 10⁻⁵ | 0.0019; 0.01 | 10⁻⁴; ⅞ | 0.95; 10^−17.6 | the closing (𝔰_\* 0.29 away) | ε (−18.16; −14.90) |

All four at level 4 take route (𝔰) (route (𝔯) is N ≥ 6), the weights 𝔶 at s = 1, the 𝔯 budget 10⁻³ and 𝔤₁ at
𝔰_♭ = 10⁻⁴.

**Level 6, P-GRD17 (thm:tl5-hfn), for comparison:**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | x | 𝔰₁^v | ϑ₁; ϑ₂ | 𝔰_♭; θ | split; η₀ | f bound by | ϱ bound by (𝔯; ε) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−28.46** | **−24.58** | f, by 3.89 | **−29.46; −25.58** | 10⁻⁵ | 0.17 | 3.98 × 10⁻⁵ | 0.0057; 0.03 | 10⁻⁴; 1 | 0.999; 10^−21.6 | 𝔰_\* (closing 3.28 away) | 𝔰_\*'s ϱ term (−23.01; −21.81) |
| **(2, D\*)** | **−32.94** | **−27.50** | f, by 5.45 | **−33.94; −28.50** | 3 × 10⁻⁶ | 0.14 | 4.53 × 10⁻⁶ | 4.4 × 10⁻⁴; 0.01 | 10⁻⁴; 1 | 0.999; 10^−24.2 | 𝔰_\* (4.44) | 𝔰_\* (−24.64; −23.44) |
| **(1, D\*)** | **−37.14** | **−30.01** | f, by 7.13 | **−38.14; −31.01** | 10⁻⁶ | 0.10 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; 1 | 0.999; 10^−25.0 | 𝔰_\* (4.91) | 𝔰_\* (−26.48; −28.03) |
| (2, D_A) | −26.45 | −23.30 | f, by 3.15 | −27.45; −24.30 | 3 × 10⁻⁵ | 0.17 | 1.73 × 10⁻⁵ | 0.0019; 0.01 | 10⁻⁴; 1 | 0.999; 10^−20.7 | 𝔰_\* (2.65) | 𝔰_\* (−22.30; −19.59) |

All four at level 6 take route (𝔯), option (b) (θ = 1), the 𝔯 budget 10⁻³ and 𝔶 at s = 1.

- **f is the stricter in every case at both levels.**
  - At level 4 it is stricter by 0.05–0.44 only, because the split of ε (0.95) balances the two.
  - At level 6 it is stricter by 3.2–7.1 decades.
  - This reverses S-RULE §1's record, where ϱ was binding (G0g's targets, f −30.2 / −28.5 / −36.9 / −33.4 and ϱ −32.4 /
    −30.9 / −39.6 / −36.9 in the order s1 D_A, s2 D_A, s1 D\*, s2 D\*). Those were set on far weaker constants.
- **At level 4 the pair can be traded along the split** (deduced, from the rule's formulas at the optimum's other
  parameters). f moves by log₁₀(sp/0.95) and ϱ by log₁₀((1 − sp)/0.05), until 𝔯's or 𝔰_\*'s bound on ϱ takes over:

| split sp (f; ϱ) | 0.99 | 0.95 (the optimum) | 0.8 | 0.5 |
|---|---|---|---|---|
| (1, D_A) | −21.63; −22.21 | −21.65; −21.51 | −21.73; −20.91 | −21.93; −20.51 |
| (2, D\*) | −25.64; −25.92 | −25.66; −25.22 | −25.74; −24.62 | −25.94; −24.22 |
| (1, D\*) | −28.47; −28.98 | −28.49; −28.28 | −28.56; −27.68 | −28.76; −27.28 |
| (2, D_A) | −20.58; −21.25 | −20.60; −20.55 | −20.67; −19.95 | −20.88; −19.55 |

- So if the order-≤ 3 unweighted bound is the costlier one to certify, the rule can buy 1.0 decade of ϱ for 0.28 of f
  (sp = 0.5). Every split is admissible; the max-min pair is only the balanced one.
- At level 6 ϱ is set by 𝔰_\*'s ϱ term, not by ε, so the split does not move it. f falls by log₁₀(sp/0.999).

## G0s.5 Caveats

- **One C₁^k(ΓB) for every B.** The code's family constants depend on a family only through its count. So C₁^l(ΓB) is
  the count-7 constant for every |B| ≤ 2, as C₁^l({ZB}) was in G0r §G0r.4. A constant that also saw the length of ZB
  could differ; the lemma needs only C₁^k(ΓB) ≤ K_rec C₁^l(ΓB), which holds (computed).
- **ω(p)** is rounded up to G0r's refined grid (18 values), which is conservative, as C₁ is nondecreasing in ω. At the
  operative points the rounding costs 0.003–0.010 of ω (0.457 → 0.46, 0.684 → 0.70, 0.611 → 0.62).
- **𝔞_𝔄^k(ΓB)** is the code's stacked-rows bound with the rows weighted, as in round 16 (G0r §G0r.6), not the operator
  norm. Kind 3 was 0.3–1.5 % of C₁^(Γ,l) at level 4 (G0r §G0r.4, record), so this is worth ≤ 0.003 decades there.
  I did not measure the kinds at level 6.
- **The θ-weighted supremum** is formed with the code's μ^(−N/2)e^(φ/2) at the optimum's pair (ϑ₁, ϑ₂). The diagnostics
  of §G0s.2 are at that pair and the optimum's x. The per-(pair, x) record of every run (`patt[N][μ]['ssup']`) carries
  the same lead and margin at every grid point.
- **The prices** (÷ 2, × 2) are scalings of one term each, not proved bounds.
  - In the 𝔰₁^v prices, x follows 𝔰₁^v through 𝔵^z = 𝔰₁^v k₃(5/8)(1 − 𝔰₁^v)⁻¹. That is the cost through 𝔵^z the writer
    names.
  - The code clamps 𝔵^z at 1/4, the top of the x grid. The two × 2 prices meet the clamp where the true 𝔵^z would be
    0.27–0.31, so they are upper figures. A doubled 𝔰₁^v also breaks 𝔵 = 𝔰₁^v sup k₃ ≤ 1/4 (87:6357, 6488), which the
    absorptions use.
  - Lever C is run with k₃ × 0.6257 = (5/8)/0.999 in the threshold, so that 𝔵^z ≤ 0.2498 < 1/4 at every 𝔰₁^v ≤ 10⁻³.
  - The x grid steps from 0.17 to 0.25. At seed 1 D_A, 𝔰₁^v × 1.26 gives 𝔵^z = 0.197, charged at 0.25, so that price
    is pessimistic by the grid step.
  - 𝔨_♯ and (1 − 𝔰₁^v)⁻¹ are kept at h = HMAX, which is below the doubled 𝔰₁^v in some rows of the outright × 2. 𝔨_♯(h)
    changes by less than 10⁻³ there (deduced from its form at h ≤ 10⁻⁴).
- **η₀** is at its largest admissible value (the code's convention since G0m), as in G0r.
- **The runner during the run.** `runS.sh` was replaced through `mv`, never rewritten in place, three times: variants
  added, and a skip check on flag files.
  - Queue C skipped the joint price (flag `skip_c1kc1e`) and the D\* cases of lever C with 𝔰_♭ raised (`skip_k3sb_-1.1`),
    so that no background command passed 100 minutes. Each skip is logged as "skipped" in `schedC.out`.
  - Queue D then ran the joint price, with the first flag removed.
  - `levelS.py` was rebuilt once while queue A ran, through `mv`, to add the named-point ratios of the diagnostic
    (`G0S_DG` only), before any job that uses them started. The jobs then running had already read the file.

## G0s.6 Files (under `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0s/`)

- **The texts.**
  - `P-GRD17_076b34f2.md` (md5 10d83c5c): the draft that was implemented.
  - `P-GRD17_b19817d3.md` (md5 abb90f19): the confirmed copy.
  - `P-GRD17_report.md`: the writer's report.
- **The program.** `patchS.py` builds `levelS_tail.py` from `g0r/levelR_tail.py`. `levelS.py` = `g0l/levelZ_head.py` +
  `g0p/levelL_mid.py` + `levelS_tail.py`. `ceq.py` is G0m's.
- **Switches.**
  - `G0S_N17`: round 17 at N ≥ 6 (default on).
  - Prices: `G0S_C1K` (C₁^k(ΓB) in 𝔨_rec^n), `G0S_KS` (𝔨_♯ in 𝔨_rec^n), `G0S_C1E` (the one-word C₁ at level 6),
    `G0S_K3S` (k₃ in the threshold), `G0S_S1M` (𝔰₁^v after its caps), `G0S_K1W` (level 4: kind 1 takes ω).
  - `G0S_DG=t1,t2,x`: the full diagnostic at that pair and x.
  - All of G0r's switches still work. Every run sets `G0R_K16=1` with G0r's refined `G0R_OMG` grid.
- **The runner.** `runS.sh SEED N U* VARIANT [MU [DG]]` runs one case at nice 19. Its variants are `main`, `off`,
  `smoke`, `smoff`, `dg`, `c1k`, `ks`, `k3`, `k3sb`, `s1m`, `c1e`, `c1kc1e`, `ksc1e` and `k1w`.
- **The queues.** `schedS.sh QUEUE` runs a queue two at a time: `jobs0.txt` (smoke), `jobsA.txt` (main and the checks),
  `jobsB.txt` (made by `mkB.py`: the diagnostics and the first prices) and `jobsC.txt` (the 𝔰₁^v and C₁ prices).
- **The printers.**
  - `ruleS.py TAG [N]`: targets, what binds, the caps of 𝔰₁^v, the lead of 𝔰_\*'s supremum, the round-17 ratios.
  - `dgS.py`: §G0s.2 at the operative and the named points.
  - `sumS.py`: every variant against G0r and against the main run.
  - `item5.py`: §G0s.4.
- **The records.** `levelV_s<seed>_<N>_<u*>_s<variant>.json` (main: `_s`) and logs `r_*.log`.
- The report's parts are `G0s_head.md`, `G0s_body.md`, `G0s_prices.md`, `G0s_item5.md` and `G0s_tail.md`.
