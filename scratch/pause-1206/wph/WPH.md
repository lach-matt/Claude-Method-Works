# WPH: the aggregate and the re-pin (work package H of SCOPE-R)

Builder WPH, 2026-12-06, for the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of
Vacuum Spacetimes". Scope: work package H of SCOPE-R (`notes/reports/SCOPE-R.md`, md5 3b66c0ee: §1.1 rows T5, A1, C3
and C4, §5 row H, §6 D1). H forms the closing of thm:tl5-hfaleph4 and Appendix C's targets from enclosures of the
constants, in outward-rounded scalar arithmetic over exact rationals, and re-pins them by the appendix's rule. It is
built and validated now, on the evaluator's float inputs, so that the re-pin is a run once the proved inputs arrive. S
is the session scratchpad; everything is in `S/wph/` (§8). No repository file was edited and nothing was committed.

Inputs read:
- `chapters/87-ten-l5.md`, md5 134adfed, 12,077 lines. Every 87:line below is this version's.
- `proofs/P-APPC2.md` (md5 443c510e).
- `notes/reports/SCOPE-R.md` (3b66c0ee), `notes/reports/PREFLIGHT.md` (4b14f8ac), `notes/reviews/R-PREFLIGHT.md`
  (5f20588d), `notes/reports/S-RIG.md` (f1f9d928), and `notes/reports/SLAB-G.md` for the shape of this report.
- The evaluator `S/comb27/levelM_dz.py` (md5 38c26247), copied to `S/wph/src/`.
- COMB27's records `S/comb27/levelV_s{1,2}_4_{-2.0,-1.1}_vq_dDK_XSC.json`, copied to `S/wph/rec/`: md5 957e33e6
  (1, D_A), 78a135c4 (2, D_A), cd280b4c (1, D*) and 69c73bb4 (2, D*).

The repository HEAD was 04820483 at the start and dfc504a6 at the end; the only file that changed between them is
`STATUS.md`.

## Summary

⟨SUMMARY⟩

## 1. Transcription

Every display below is copied from the file and line named. Where the text has no name for a quantity the evaluator
uses, the row says so and gives the text's definition the quantity bounds.

### 1.1 A1: the aggregate (def:tl5-hfaleph-constants 87:11959, thm:tl5-hfaleph4 87:11984)

- 87:11975–11976. S_F^ℵ, 𝔯^ℵ and ε^ℵ are S_F^Λ, 𝔯^Λ and ε^Λ formed with index ℵ. S_M^ℵ and ε_M^ℵ are S_M^Λ and ε_M^Λ so
  formed for N = 4.
- 87:11978:

      η_ℵ := 1 − max(ϑ₁, ϑ₂) − 𝔯^ℵ,   A_ℵ := η_ℵ^(−1/2) δ_w + η_ℵ⁻¹ (ε^ℵ + ε_M^ℵ),   B_ℵ := η_ℵ⁻¹ (S_F^ℵ + S_M^ℵ).

- 87:11980. For 𝔜 ≥ 0, 𝔰_*^ℵ[𝔜] is 𝔰_*^Λ[𝔜] formed with the constants with index ℵ.
- 87:11982. When 4A_ℵB_ℵ < 1:

      Y_ℵ := 2A_ℵ/(1 + (1 − 4A_ℵ B_ℵ)^(1/2)),   𝔰_*^ℵ := 𝔰_*^ℵ[Y_ℵ].

- 87:11986–11991, the hypotheses of thm:tl5-hfaleph4:
  - (a) η₀ < 𝔰₁;
  - (b) the rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i are admissible for (𝔅_N, E_o^N, E_i^N);
  - (c) η_ℵ > 0, the closing condition (87:11989)

        4 A_ℵ B_ℵ = 4 η_ℵ^(−3/2) (δ_w + η_ℵ^(−1/2) (ε^ℵ + ε_M^ℵ)) (S_F^ℵ + S_M^ℵ) < 1,

    and 𝔰_*^ℵ < 𝔰₁ (87:11991).

How H forms them (`aggregate` in `h.py`), at given numbers f, ϱ, η₀ and δ (exact rationals):
- 𝔯^ℵ ≤ (R_ϱ + r_Mϱ) ϱ + (R₀ + r_M0) η₀, an upper bound (the coefficients are §1.2's);
- η_ℵ ≥ 1 − max(ϑ₁, ϑ₂) − (that upper bound). A and B are formed at this lower end, since both fall as η rises;
- ε^ℵ ≤ 𝒞_f f + 𝒞_ϱε ϱ, with factor 1 on 𝒞_ϱε (the text's form; c_r is the evaluator's, §1.3);
- ε_M^ℵ ≤ c_εM ϱ η₀;
- δ_w is replaced by a budget δ^Ξ, as lem:tl5-hfxi-data (a) allows (87:10274–10277: "If the hypotheses of the theorem
  hold with δ^Ξ in place of δ_w, in A_ψ, in the closing condition and in 𝔰_*^ψ, then they hold as stated"). H's default
  is δ^Ξ = ε̄, the evaluator's model (S-RIG 81–82: "the closing is taken with δ_w ≤ ε"). The data must then satisfy
  δ_w ≤ δ^Ξ, which part (b) bounds (87:10279–10282) and which H does not check;
- 4AB, and separately the display's right-hand side 4η^(−3/2)(δ + η^(−1/2)(ε + ε_M))(S_F + S_M). The two enclosures
  must overlap (a selftest);
- Y_ℵ at the upper ends of A and B, since Y rises with both;
- 𝔰_*^ℵ[Y] ≤ W·Y + s_ϱ ϱ + s_η0 η₀, by linearity in 𝔜 (87:7808: "The term of 𝔰_*^c[𝔜] with A_l is a(p) 𝔜 with
  a(p) ≥ 0, and its other terms do not depend on 𝔜 and are nonnegative"; 𝔰_*^ℵ[𝔜] inherits the form through 11980).

H reports seven holds: η_ℵ > 0; 4AB < 1 (the theorem's); 4AB ≤ 1/10 (the margin the chain budgets); 𝔰_*^ℵ < 𝔰₁;
η₀ < 𝔰₁; and the two conditions on 𝔰₁ (§1.4). Hypothesis (b) is not H's (§2.6).

### 1.2 Where the chain's coefficients are defined

None of R₀, r_M0, L_η, R_ϱ, r_Mϱ, L_ϱ, 𝒞_ϱε, c_εM, c_r, r, sp and ε̄ occurs in chapter 87 (searched). They are S-RIG's
names (S-RIG 71–72, 76–79) and the evaluator's. SCOPE-R row T5 says R₀, r_M0 and L_η "are not built". Each is a
coefficient of ϱ or of η₀ in a constant the text defines:

| H name | evaluator | the text's quantity it bounds | 87:line, first form and the forms at level four |
|---|---|---|---|
| R_ϱ, R₀ | `Rrho`, `R0` | the coefficients of ϱ and η₀ in the 𝔯_w part of 𝔯^ℵ. 𝔯_w := ∫_(−10)^(u*) sup_(Σ₁(t,v*)) (𝔞_o (C_(∞,ϱ) ϱ + C_(∞,0) η₀)) dt + ∫_(1/2)^(v*) sup_(Σ₂(u*,t)) (𝔞_i (…)) dt, so R_ϱ := ∫ sup 𝔞_o C_(∞,ϱ) + ∫ sup 𝔞_i C_(∞,ϱ), and R₀ the same with C_(∞,0) | 4621–4622 (def:tl5-hf-constants); 𝔯_(w,g) 5457, 𝔯_(w,s) 5837 |
| r_Mϱ, r_M0 | `rMr`, `rM0` | the coefficients of ϱ and η₀ in the 𝔯_M part: 𝔯_M^u := μ^(−3/2) ∫ w_t [𝔨₂]_t^(1/2) (𝔠^Mq₁ 𝔛^u_(1,t) (𝔜′^u_(1,t) ϱ + 𝔜″^u_(1,t) η₀) + 𝔠^Mq₂ (𝔛^u_(2,t) 𝔜″^u_(2,t) η₀ + 𝔛′^u_(2,t) 𝔜_(2,t) ϱ)) dt | 4993 (𝔯_M = ∫ m_t [𝔨₂]_t^(1/2) (2ϱ + η₀) dt); 𝔯_(M,s) 5845; 𝔯_(M,q) 6310–6311; 𝔯_M^u 7197–7198 |
| 𝒞_f | `conv_s` | 2𝒮₀[𝒢]: "If f ≥ 0 and B^Ξ_ℓ ≤ f e^(φ_ℓ/2) for every ℓ … then 𝒮[s_N[2R̂ic]] ≤ 2f 𝒮₀[𝒢]" | lem:tl5-hfxi-residual (c) 10196–10201; 𝒢 with 𝒢^Φ, lem:tl5-hfphi-residual (b) 10591–10598 |
| 𝒞_ϱε (with c_r) | `cvr` = `conv_r`·4𝔰₁/(1 − 𝔵) | the coefficient of ϱ in ε^ℵ. ε^w := 𝒮[s_N[2R̂ic] + 2𝔰₁^v 𝔤_ϱ^v k₂ ϱ] (87:6486) gives ε ≤ 𝒮[s_N[2R̂ic]] + ϱ 𝒮[2𝔰₁ 𝔤_ϱ k₂] | ε_w 4614; ε_(w,q) 6308; ε^w 6486 |
| c_εM | `eMc` | the coefficient of ϱη₀ in ε_M^ℵ: ε_M^u := μ^(−3/2) ϱ η₀ ∫ w_t 𝔠^Mq₂ 𝔛′^u_(2,t) 𝔜″^u_(2,t) dt | 4994 (ε_M = μ² ϱ (ϱ + η₀) ∫ m_t dt); ε_(M,s) 5847; ε_(M,q) 6312; ε_M^u 7199 |
| W | `exp(lsupW)` | the coefficient of 𝔜 in 𝔰_*^ℵ[𝔜]: sup_p a(p) | 7808–7810; 𝔰_(*,q) 6314–6315 |
| s_ϱ = L_ϱ/4 | `exp(lrs)/4` | sup_p ν^(−2) C_((∞,ϱ),ν)(p), the coefficient of ϱ in 𝔰_*^ℵ[𝔜] | 6314–6315; evaluator 2248: `lrs = log(4 ν^-2 max CSN[0])` |
| s_η0 = L_η/4 | `exp(les)/4` | sup_p ν^(−2) C_((∞,0),ν)(p), the coefficient of η₀ in 𝔰_*^ℵ[𝔜] | 6314–6315; evaluator 2248: `les = log(4 ν^-2 max CSN[1])` |

Each coefficient so defined is a sum of separate suprema, and it bounds the supremum of the sum, since ϱ and η₀ are
nonnegative numbers: def:tl5-hf-constants takes them at the point with τ₁ = u*, τ₂ = v* (87:4609–4610), where they are
the suprema over Q(u*, v*) of lem:tl5-hf-linfty (87:4484–4485). In the base form ε_M has a term in ϱ² (87:4994). From
the forms with index s on (5847, 6312, 7199) it is ϱη₀ times one integral, and that is the form the evaluator and H
use. 𝒞_f, 𝒞_ϱε and c_εM need μ, θ, 𝔰₁ and 𝔵 of the row; W, s_ϱ and s_η0 need ν = μ^θ.

### 1.3 C3, T5, C4: the chain (S-RIG 74–83; levelM_dz.py 2566–2586)

The text does not form the targets. P-APPC2 defines them (1231–1234): "ϱ_t is one tenth of the bound that its closing
needs of the number ϱ of [[lem:tl5-hf-linfty]] at level four …; and f is the number for which 2f 𝒮₀[𝒢] is one tenth of
the bound that its closing needs of 𝒮[s₄[2R̂ic]]". "The bound that its closing needs" is S-RIG's chain (S-RIG 74–79),
which is the evaluator's (levelM_dz.py 2566–2586). With r the budget of 𝔯^ℵ and sp the split of ε̄:

    η := 1 − max(ϑ₁, ϑ₂) − r,      K_c := 4η^(−3/2)(1 + η^(−1/2)),      K_a := η^(−1/2) + η⁻¹,
    ε_cl := 0.1/(K_c (S_F + S_M)),   ε_* := 𝔰₁ (1 + √0.9)/(4 K_a W),   ε̄ := min(ε_cl, ε_*),   f := sp ε̄/𝒞_f,   (C3)
    η₀ := min(𝔰₁/2, (r/2)/(R₀ + r_M0), 𝔰₁/L_η),                                                          (T5)
    ϱ := min((1 − sp) ε̄/(c_r 𝒞_ϱε + c_εM η₀), (r/2)/(R_ϱ + r_Mϱ), 𝔰₁/L_ϱ),      ϱ_t := ϱ/10.              (C4)

Why the chain gives A1. H checks it at every row as well; this is the argument the check tests.
- 𝔯^ℵ ≤ (R_ϱ + r_Mϱ)ϱ + (R₀ + r_M0)η₀ ≤ r/2 + r/2 = r, so η_ℵ ≥ η.
- With c_r = 1: ε^ℵ + ε_M^ℵ ≤ 𝒞_f f + 𝒞_ϱε ϱ + c_εM ϱ η₀ ≤ sp ε̄ + (1 − sp) ε̄ = ε̄.
- With δ^Ξ = ε̄: A_ℵ ≤ ε̄(η^(−1/2) + η⁻¹) = K_a ε̄ and B_ℵ ≤ (S_F + S_M)/η. Since K_c = 4η⁻¹K_a, this gives
  4A_ℵB_ℵ ≤ K_c ε̄ (S_F + S_M) ≤ 0.1.
- So Y_ℵ ≤ 2A_ℵ/(1 + √0.9) ≤ 2K_a ε̄/(1 + √0.9), and W·Y_ℵ ≤ 𝔰₁/2 exactly when ε̄ ≤ ε_*.
- s_ϱ ϱ ≤ 𝔰₁/4 and s_η0 η₀ ≤ 𝔰₁/4. So 𝔰_*^ℵ ≤ 𝔰₁ at the bounds, with equality only if every budget is tight at
  once. At the targets (ϱ/10, f/10) it is strict with room.
- η₀ ≤ 𝔰₁/2 < 𝔰₁: hypothesis (a), as a budget the data must meet.

What H adds to the chain: the factor c_r = 1 is the text's (the evaluator's 0.1 is a hypothetical, refused unless a
case sets `allow_cr`), and the shares 1/2, 1/4, 1/4, the 𝔰₁/2 cap, the halves of r, the margin 1/10 and δ^Ξ = ε̄ are a
policy with these defaults (§2.4), every number exact.

### 1.4 What 𝔰₁ must satisfy

- eq:tl5-hftheta-s1 (87:9822):

      0 < 𝔰₁ ≤ min(𝔰_♭, c_* κ_m/2, 𝔰_(θ,Θ)),      𝔰₁ sup_(D^κ) (5/8) (1 − 𝔰₁)⁻¹ k₃ < 1.

- lem:tl5-hfxi-theta (b) (87:10350–10357): for every k₃^Ξ ≥ sup k₃ and 𝔰_θ^Ξ ∈ (0, 𝔰_(θ,Θ)], each 𝔰₁ with
  0 < 𝔰₁ ≤ min(𝔰_♭, c_* κ_m/2, 𝔰_θ^Ξ) and 𝔰₁ < 8/(8 + 5k₃^Ξ) satisfies eq:tl5-hftheta-s1; min(ϑ₁m₁, ϑ₂m₂) is such an
  𝔰_θ^Ξ.
- (a) (87:10341–10348) with eq:tl5-hfxi-x (87:9969–9970): the constants are formed with an 𝔵^(z,Ξ) ∈ [0, 1) that
  satisfies 𝔵^(z,Ξ) ≥ 𝔰₁ sup (5/8)(1 − 𝔰₁)⁻¹ k₃; "𝔵^(z,Ξ) may be any number of [𝔵^z, 1)" (87:10430).

H checks, exactly: 𝔰₁ ≤ min(s_b, lower bound of c_*κ_m/2, lower bound of 𝔰_θ^Ξ); and (5/8) 𝔰₁ K₃/(1 − 𝔰₁) ≤ 𝔵^z < 1,
with K₃ an upper bound and 𝔵^z the row's. The evaluator chooses 𝔰₁ freely (P23FREE, levelM_dz.py 2490–2521):
s1 = min(smax, x/(0.625 K₃ + x)) over its 𝔵 grid, smax = min(s_b, c_*κ/2, capv), then xa = 0.625·s1·K₃/(1 − s1) and
𝔵 = the least grid point at least xa − 10⁻¹⁵. That tolerance is the source of finding F1 (§4.7).

### 1.5 The targets and the re-pin (P-APPC2)

- 1216, eq:appc-target: f_ij := f e^(φ_ij/2), ϱ_ij := ϱ_t/(2𝒢^ϱ_ij). By 1218–1222, φ_ij is the minimum of φ over the
  points of U_ij in the tilted domain, and 𝒢^ϱ_ij the largest of 𝒢^Φ_J(V), |J| ≤ 3, formed with 1 in place of μ.
  f and ϱ_t are "the targets of the case", the table's 10^(pin).
- 1350: the targets are "each the bound divided by ten and rounded down to two decimals".
- 1355: "the rest of the data chosen again by the evaluation's rule", which is the first row of largest min(f, ϱ) (R-PREFLIGHT 429,
  reading P-APPC2 and COMB27's evaluator).
- 1359–1364: "In three cases these are the rule's optimum". For (2, D*) the table takes the θ = 0.8125 row, since "f
  rounds down to 10^(−24.70) in both rows, and this row's ϱ_t is 0.034 decades looser … for an f 0.0016 decades
  stricter". R-PREFLIGHT 433 names this the same-floor row: "the row of largest ϱ among the rows whose f/10 rounds down
  to the rule row's two decimals", and finds it admissible (439–443).
- R-PREFLIGHT 412 rounds with fl2(v) = ⌊100v + 10⁻⁹⌋/100 on log₁₀ of the float. H rounds exactly (§2.1); the two
  differ only within 10⁻¹¹ decades of a grid point (F2).

## 2. Machinery and interfaces

All of H is `S/wph/h.py` (stdlib only). `h.py run CASE.json [OUT.json]` runs a case, `h.py selftest` runs §3, and
`h.py schema` prints the quantity table.

### 2.1 Arithmetic

- Every quantity is an interval `I(lo, hi, label)` with Fraction endpoints, or an exact Fraction. After each operation
  the endpoints are rounded outward to 320 significant bits (`_rnd`). Small exact values pass through unrounded.
- Square roots use integer square roots of the scaled numerator, rounded down for the lower end and up for the upper.
- e^x (only in the element targets) uses argument halving, a Taylor polynomial with a bound on its remainder, and
  squaring, with directed rounding at each step.
- The pin ⌊100 log₁₀ x⌋ is exact: H finds the integer n with 10ⁿ ≤ x¹⁰⁰ < 10ⁿ⁺¹ by comparing big integers.
- 10^(n/100) is exact when 100 divides n; otherwise it is bracketed by integer 100th roots.
- Budgets are rounded down to 24 significant digits (`round_down_dec`) and are exact from there on: ε̄ before f and ϱ
  are formed, then η₀, f and ϱ. The targets are these budgets divided by ten, exactly.
- Every target and budget is monotone in each constant. f, ϱ and η₀ fall, and 𝔯^ℵ, ε^ℵ, ε_M^ℵ, A, B, Y and 𝔰_*^ℵ rise,
  as an upper-bounded constant rises. The checks on 𝔰₁ use only the upper end of K₃ and the lower ends of c_*κ_m/2 and
  𝔰_θ^Ξ. So H holds an upper-bounded constant at its upper bound and a lower-bounded one at its lower bound; a provider
  gives one number each, and a lower end given with an upper-bounded constant is ignored.

### 2.2 Labels

The order is STUB < FLOAT < MIXED < PROVED. Choices (θ, μ, ϑ₁, ϑ₂, s_b, r, sp, c_r, 𝔵^z, 𝔰₁) are exact numbers fixed by
the evaluation and carry no weakness: arithmetic on choices alone is PROVED. Every formed interval carries the weakest
label of the intervals it was formed from. The output carries two labels:
- `label_numbers`, the weaker of f's and ϱ's (what the pins are computed from);
- `label`, which also takes in the label of A1 at the targets, and so every constant A1 and the checks on 𝔰₁ use (K₃,
  c_*κ_m/2 and 𝔰_θ^Ξ among them).

A pin is a proved target only if `label` is PROVED and `all_hypotheses_hold` is true. Even then it stands only beside the
conditions H does not check (§2.6).

### 2.3 The input record, schema WPH/1

One JSON object per case:

    {"schema": "WPH/1",
     "case": {...},                          free metadata, carried to the output (tag, u*, the case's μ and c_*)
     "default_label": "PROVED" | "MIXED" | "FLOAT" | "STUB",
     "policy": {...},                        optional overrides of §2.4, as exact strings
     "T5": "form" | "given",                 "given" (validation only) takes η₀ as an input
     "allow_cr": false,                      c_r ≠ 1 is refused unless true
     "pick": "rule" | "same-floor" | k,      which row the targets and element targets are taken from
     "rule_over": "admissible" | "all",      the rows the rule ranges over (default "admissible", see below)
     "common": {QUANTITY: SPEC, ...},        quantities shared by every row
     "sweep": {"r": [...], "c_r": [...], "sp": [...]},  optional: every row repeated over these lists, r outermost and
                                             sp innermost, the evaluator's loop order (row ids "<id>|r=…,sp=…")
     "rows": [{"id": ..., QUANTITY: SPEC, ..., "record": {...}}, ...],
     "elements": [{"id": "(i,j)", "phi": SPEC, "G_rho": SPEC}, ...]}

The rule ranges by default over the admissible rows: those at whose targets all seven holds of §1.1 are true. With
"all" it ranges over every row, as the evaluator does. Both rows are reported whatever the setting, and a case with no
admissible row is refused.

A SPEC is a JSON number (read as the exact binary double), a string (an exact decimal such as "1.25e-3", or "p/q"), or
an object {"value": v} / {"hi": U} / {"lo": L}, each with an optional "label". A choice must be one exact number; an
interval for a choice is refused. A row lacking any needed quantity is refused, and the refusal names it.

| quantity | kind | what it is (87:line) | needed |
|---|---|---|---|
| theta, mu | choice | θ (ν = μ^θ, 6303) and μ; recorded with the row | no |
| vartheta1, vartheta2 | choice | ϑ₁, ϑ₂ of η_ℵ (11978) and of 𝔰_θ^Ξ | yes |
| s_flat | choice | 𝔰_♭ of eq:tl5-hftheta-s1 (9822) | yes |
| r, sp, c_r | choice | the evaluator's budget of 𝔯^ℵ, the split of ε̄, the factor on 𝒞_ϱε (P-APPC2 1358; the text has c_r = 1) | yes |
| x_z | choice | 𝔵^(z,Ξ), the 𝔵 the constants are formed with (10341) | yes |
| s1 | choice | 𝔰₁ (9822) | yes |
| cK, s_theta | lower bound | c_*κ_m/2 (T1) and 𝔰_θ^Ξ = min(ϑ₁m₁, ϑ₂m₂) (T2; 10350–10357) | yes |
| K3 | upper bound | k₃^Ξ ≥ sup_(D^κ) k₃ (T3) | yes |
| S_F, S_M | upper bound | S_F^ℵ, S_M^ℵ (11975) | yes |
| W, s_rho, s_eta0 | upper bound | the coefficients of 𝔜, ϱ and η₀ in 𝔰_*^ℵ[𝔜] (§1.2) | yes (s_eta0 for T5 "form") |
| C_f, C_rho_eps, c_epsM | upper bound | 𝒞_f, 𝒞_ϱε, c_εM (§1.2) | yes |
| R_rho, r_Mrho, R_0, r_M0 | upper bound | the coefficients of ϱ and η₀ in 𝔯^ℵ (§1.2) | yes (R_0, r_M0 for T5 "form") |
| eta0 | given | η₀ itself, for T5 "given" (validation only; keeps its label) | for "given" |
| phi, G_rho (elements) | lower bound, upper bound | φ_ij, 𝒢^ϱ_ij (P-APPC2 1216–1222) | for element targets |

Every quantity is a dimensionless number, in the units of chapter 87.

### 2.4 The policy (the evaluator's budget split, every number exact)

| key | default | meaning |
|---|---|---|
| closing | 1/10 | 4AB is budgeted at most this (S-RIG 82, "a factor ten of margin"); ε_* uses √(1 − closing) |
| share_Y, share_rho, share_eta0 | 1/2, 1/4, 1/4 | the parts of 𝔰₁ given to W·Y, s_ϱϱ and s_η0η₀ (L_ϱ = 4s_ϱ, L_η = 4s_η0) |
| eta0_s1 | 1/2 | η₀ ≤ 𝔰₁/2 |
| r_rho, r_eta0 | 1/2, 1/2 | the halves of r given to the ϱ and η₀ parts of 𝔯^ℵ |
| divisor | 10 | target = bound/10 (P-APPC2 1350) |
| delta | eps_bar | δ^Ξ = ε̄ (or an exact number) |

### 2.5 The output, schema WPH-out/1

`h.py run` writes:
- `rule_row`, `same_floor_row`, `picked_row`, under the setting `rule_over`, and beside them `rule_row_all` (the
  evaluator's rule), `rule_row_admissible` and `inadmissible_rows`;
- `targets`: the pins of ϱ_t and f, the two labels, `all_hypotheses_hold`, and the two budgets the data must then meet,
  δ^Ξ (`delta_budget`) and η₀ (`eta0_budget`);
- `elements`: f_ij and ϱ_ij, lower bounds rounded down to 12 digits, each with its label;
- per row: f, ϱ, η₀, ε̄, ε_cl, ε_* and the three terms of ϱ as intervals with their labels and log₁₀, which terms bind
  and whether the binding is certain, the budgets as exact decimals, the pins, the checks on 𝔰₁ with
  (5/8)𝔰₁K₃/(1 − 𝔰₁) enclosed, and A1 at the bounds and at the targets (holds, label, 4AB, 𝔰_*^ℵ, η_ℵ).

### 2.6 What H needs from the other packages

Every quantity is dimensionless, in the units of chapter 87. "State" is SCOPE-R's (P proved, N not built, F float
only). Each per-row constant depends on the row's choices, so a package must deliver it for every candidate row, or
for each key it depends on (μ, θ = log ν/log μ, s_b, 𝔵^z, ϑ₁, ϑ₂ and the options); r, sp and c_r enter H alone.

| H input | bound | the text's quantity (87:line) | from (SCOPE-R row) | depends on | state |
|---|---|---|---|---|---|
| cK | lower | c_*κ_m/2 (9822) | rig2/thresholds.py, RIG-S2 (T1) | the case | P: c_* = 3/8 (D_A), 21/242 (D*) |
| s_theta | lower | 𝔰_θ^Ξ = min(ϑ₁m₁, ϑ₂m₂) (10350–10357) | rig2/thresholds.py's m₁, m₂ (T2) times the row's ϑ | ϑ₁, ϑ₂ | P |
| K3 | upper | k₃^Ξ ≥ sup_(D^κ) k₃ (9822) | WP-D: k3b over the jets pass's stored letters (T3) | μ, θ, s_b | N: only lower bounds exist (RIG-LIE2) |
| S_F, S_M | upper | S_F^ℵ, S_M^ℵ (11975) | WP-G, M1–M4 (SLAB-G's slab machinery) | μ, θ, s_b, 𝔵, options | F (stub letters) |
| R_rho, R_0 | upper | coefficients of ϱ, η₀ in 𝔯_w (4621) | WP-G (𝔯 on τ-slabs), with C_(∞,ϱ), C_(∞,0) from WP-F | same | F |
| r_Mrho, r_M0 | upper | coefficients of ϱ, η₀ in 𝔯_M^u (7197–7198) | WP-G | same | F |
| C_rho_eps | upper | coefficient of ϱ in ε^ℵ (6486) | WP-G (ε's S-norms) | same, and 𝔰₁ | F |
| c_epsM | upper | coefficient of ϱη₀ in ε_M^u (7199) | WP-G | same | F |
| W | upper | coefficient of 𝔜 in 𝔰_*^ℵ[𝔜] (7808) | WP-F, F9 (entry and W by bnbW) | ν, 𝔵 | F |
| s_rho, s_eta0 | upper | sup ν^(−2) C_((∞,ϱ),ν), sup ν^(−2) C_((∞,0),ν) (6314–6315) | WP-F (C_(1,ϱ), F7, and the C_∞ family) | ν, 𝔵 | F |
| C_f | upper | 𝒞_f = 2𝒮₀[𝒢] (10196–10201) | WP-C (𝒢^Φ_(j′)(μ) over D^κ, C1), with the 𝒮₀ norm of WP-G's machinery | μ | F (P-RES2 lattice floats; COMB27 still uses 7^(j′/2)√15 ρ⁻¹) |
| phi, per element | lower | φ_ij (P-APPC2 1218) | WP-E (exact piecewise-linear rates, phi.py) | the rates | F |
| G_rho, per element | upper | 𝒢^ϱ_ij (P-APPC2 1220; C2) | WP-C | the element's chart | F |
| the choices | exact | θ, μ, ϑ₁, ϑ₂, s_b, r, sp, c_r = 1, 𝔵^z, 𝔰₁ | the rule run itself: one row per candidate | — | — |

The case choices (P-APPC2 1354–1358, runC.sh):
- μ = 10⁻⁵ for (1, D_A), 3·10⁻⁶ for (2, D*), 10⁻⁶ for (1, D*) and 3·10⁻⁵ for (2, D_A);
- c_* = 3/8 in D_A and 21/242 in D*;
- Θ_Ω, U_Ω and the choice of options as P-APPC2 1245–1248 states them;
- the candidate grids COMB27 swept: θ ∈ {0.5, 0.625, 0.6875, 0.75, 0.8125, 0.875, 1}, s_b ∈ {10⁻², 10⁻³, 3·10⁻⁴, 10⁻⁴,
  10⁻⁶}, ϑ₂ ∈ {3·10⁻⁴, 10⁻³, 3·10⁻³, 10⁻², 3·10⁻², 0.1}, r ∈ {10⁻³, 3·10⁻³}, fifteen splits from 0.999 to 0.001, and 31
  values of 𝔵^z from 0 to 0.95 (the evaluator's `G0L_XL`).

Conditions H does not form, which must stand beside its output:
- hypothesis (b) of thm:tl5-hfaleph4, the rates admissible: WP-E;
- δ_w ≤ δ^Ξ, H's `delta_budget` (lem:tl5-hfxi-data (b), 87:10279–10282): the data;
- η₀ ≤ H's `eta0_budget`, and ϱ ≤ ϱ_t and B^Ξ_ij ≤ f_ij on every element (lem:tl5-hfxi-residual (c), (d); eq:appc-target):
  WP-I's certificates;
- the options fixed on Borel sets, as lem:tl5-hfomega-mixed requires, with which S_F, S_M and the coefficients are
  formed: WP-G.

## 3. Selftests (`h_selftest.py`, `h.py selftest`)

⟨SELFTESTS⟩

## 4. Validation against the evaluator, case by case

### 4.1 The inputs, and which comparisons are independent

`conv.py` turns each record into two WPH/1 cases, one per c_r (`cases/<tag>_cr1.json`, `_cr0.1.json`). Each case has
seven rows, the record's `rule_th` rows: per θ, the evaluator's best row over s_b, ϑ₂, r, sp and 𝔵. Every input is
labelled FLOAT, and T5 is "given". A record row's fields are laid out at levelM_dz.py 2596–2599. From them, in floats as
the evaluator computes (LN = ln 10):

| H input | from the record row |
|---|---|
| choices | θ, ϑ₁, ϑ₂, r, s_b, μ, sp (fields 5–11), 𝔰₁ (13), 𝔵^z = the evaluator's 𝔵 (22), c_r from the key |
| S_F, S_M | exp(f23·LN − ln 8√2), exp(f24·LN) |
| W | exp(lsupW·LN), with lsupW from field 29 |
| cK, s_theta, K3 | field 29's cK, capv and k3 |
| C_f | exp(ln ½ + lclose − f20·LN), with lclose recomputed in float as at levelM_dz.py 2570–2571 |
| C_rho_eps, c_epsM | exp(f18·LN)/c_r and exp(f19·LN)/exp(f4·LN) |
| R_rho + r_Mrho | (r/2)/exp(f16·LN), with r_Mrho = 0 |
| s_rho | (𝔰₁/exp(f17·LN))/4 |
| eta0 | exp(f4·LN) |

Some fields reconstruct an input, so reproducing them is a round trip and not a test: f16 (rt2), f17 (rt3), f20, f4
(η₀), f18 and f19. The other fields are independent tests of what H forms from the inputs:
- f14 (η) and f21 (the evaluator's xa = (5/8)𝔰₁K₃/(1 − 𝔰₁));
- f12 ((ln ε_cl − ln ε_*)/LN), which tests K_c, K_a, ε_cl and ε_*;
- f1 (log₁₀ f) and f15 (rt1, the term with ε̄, 𝒞_ϱε and c_εMη₀);
- f2 (log₁₀ ϱ), f0 (min) and f3 (the binding term of ϱ);
- the rule row, the same-floor row and the pins.

The records cannot test T5: they carry η₀ and not R₀, r_M0 or L_η. Nor can they separate R_ϱ from r_Mϱ. §4.6 closes
that gap with an instrumented copy of the evaluator.

The record's own pins are computed with R-PREFLIGHT's fl2 on the record's floats: fl2(log₁₀ ϱ − 1) and
fl2(log₁₀ f − 1). The record's same-floor row is computed the same way, over the record's `rule_th` rows at the same
c_r. The XSC records have no front (`pfront`), which is the case R-PREFLIGHT 410–411 describes.

⟨VALIDATION⟩

## 5. Costs for the proved run

⟨COSTS⟩

## 6. What is left

1. **The proved inputs** (§2.6): every upper and lower bound of the table, per candidate row. Nothing in H waits on
   anything else.
2. **The re-pin run.** One WPH/1 record per case, with the constants per (μ, θ, s_b, 𝔵^z, ϑ₁, ϑ₂) and the sweep over r
   and sp. `h.py run` then gives the rule row, the same-floor row, the pins, both labels, the budgets δ^Ξ and η₀ the
   data must meet, and the element targets. Which of the rule row and the same-floor row is printed is the
   coordinator's decision (R-PREFLIGHT 439–443); H gives both and `pick` selects.
3. **𝔰₁ exactly (F1).** The proved run must take 𝔰₁ and 𝔵^z as exact rationals that satisfy (5/8)𝔰₁K₃/(1 − 𝔰₁) ≤ 𝔵^z
   with the proved K₃. H refuses a row that does not (its `all_hypotheses_hold` is false), whatever its pins. A
   generator that, for a given 𝔵^z, takes the largest exact 𝔰₁ ≤ min(s_b, c_*κ_m/2, 𝔰_θ^Ξ) with
   𝔰₁ ≤ 8𝔵^z/(8𝔵^z + 5K₃) (rounded down) is a few lines and is not written.
4. **The budgets the data must meet.** δ_w ≤ δ^Ξ and η₀ ≤ the η₀ budget are conditions on the data. H prints them and
   does not check them.
5. **T5 against the text's own η₀.** The η₀ budget is a choice of the chain. Whether the data's η₀ (lem:tl5-hf-linfty
   87:4485, the supremum over N₀ ∩ Q(u*, v*) of max(𝔰, |Ψ_C|, |D̂Ψ_C|)) meets it is WP-I's. ⟨T5LEFT⟩
6. **c_r.** H's default is the text's c_r = 1. COMB27's rows with c_r = 0.1 are reproduced only as a hypothetical
   (`allow_cr`); A1, which uses the text's 𝒞_ϱε, fails its margin at their bounds in two cases (§4.3, N3).
7. **A whole grid.** H keeps every row in memory. On the candidate rows (seven per case, swept over r × sp) that is
   nothing; on COMB27's whole grid it would be about 7 GB (§5), so such a run must be cut into blocks in loop order and
   merged: the first block's row of largest min(f, ϱ) wins ties, and the same-floor row needs, per pin of f, the row of
   largest ϱ. The merge is not written.
8. **The instrumented test of T5 in every case.** ⟨T5LEFT2⟩

### Not checked

- **The coefficients' identification beyond the lines quoted.** §1.2 traces each coefficient through the forms at
  4621–4622, 4993–4994, 5457, 5837–5847, 6308–6315, 6486 and 7197–7199 and through def:tl5-hfaleph-constants. I did not
  read every intermediate definition between index u and index ℵ for a change of form; by 87:11959–11976 the ℵ
  constants are the Λ constants "formed with" other letters, which keeps the form.
- **That the evaluator's numbers are what §1.2 says.** H takes Rrho, R0, rMr, rM0, eMc, cvr, conv_s, lsupW, lrs and
  les as given, and the instrumented run only reads them out. Whether they bound the text's integrals is WP-G's and
  SLAB-G's question.
- **δ_w.** H uses the budget δ^Ξ = ε̄ and does not bound δ_w.
- **The element targets on real elements.** No φ_ij or 𝒢^ϱ_ij exists yet. The formula is selftested on synthetic
  elements only.
- **Rows outside COMB27's records.** The validation covers the records' rows: per case and c_r, the best row for each θ
  (`rule_th`, seven rows) and the rule rows (`rule`). It does not re-derive the evaluator's per-θ maximum over s_b, ϑ₂,
  r, sp and 𝔵 (the sweep selftest checks that H's rule picks the evaluator's row over r × sp on synthetic rows).
- **Ties in the rule.** H keeps the first of equal rows, in the evaluator's loop order. A tie in min(f, ϱ) can arise
  only where ϱ is the smaller and is bound by its second or third term, which do not depend on sp; f is the smaller in
  all four cases (P-APPC2 1364), so none arises here.

## 7. Files (all in `S/wph/`; md5 measured at assembly)

⟨FILES⟩
