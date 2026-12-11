# WPH: the aggregate and the re-pin (work package H of SCOPE-R)

Builder WPH, 2026-12-06 and, after the weekly pause, 2026-12-11, for the reader's edition of "Five-Dimensional Vaidya
Black Holes as High-Frequency Limits of Vacuum Spacetimes". Scope: work package H of SCOPE-R
(`notes/reports/SCOPE-R.md`, md5 3b66c0ee: §1.1 rows T5, A1, C3 and C4, §5 row H, §6 D1). H forms the closing of
thm:tl5-hfaleph4 and Appendix C's targets from enclosures of the constants, in outward-rounded scalar arithmetic over
exact rationals, and re-pins them by the appendix's rule. It is built and validated now, on the evaluator's float
inputs, so that the re-pin is a run once the proved inputs arrive. S is the session scratchpad; everything is in
`S/wph/` (§7). No repository file was edited and nothing was committed.

⟦R-WPH: this is the reader's fixed copy (review `S/reader/reviews/R-WPH.md`). Each change is marked ⟦R-WPH: …⟧; no
figure of H's computation is changed, only statements about the comparison, the cause of F1, the WPF files, the
selftests' coverage and the costs.⟧

Inputs read:
- `chapters/87-ten-l5.md`, md5 134adfed, 12,077 lines. Every 87:line below is this version's.
- `proofs/P-APPC2.md` (md5 443c510e).
- `notes/reports/SCOPE-R.md` (3b66c0ee), `notes/reports/PREFLIGHT.md` (4b14f8ac), `notes/reviews/R-PREFLIGHT.md`
  (5f20588d), `notes/reports/S-RIG.md` (f1f9d928), and `notes/reports/SLAB-G.md` for the shape of this report.
- The evaluator `S/comb27/levelM_dz.py` (md5 38c26247), copied to `S/wph/src/`.
- COMB27's records `S/comb27/levelV_s{1,2}_4_{-2.0,-1.1}_vq_dDK_XSC.json`, copied to `S/wph/rec/`: md5 957e33e6
  (1, D_A), 78a135c4 (2, D_A), cd280b4c (1, D*) and 69c73bb4 (2, D*).

The repository HEAD was 04820483 at the start and 0b6d802d at the end. Between them `STATUS.md` changed,
`notes/reports/WPF.md` was added (md5 3aeb1e5c, WPF's interim report, at 3b3afd60 ⟦R-WPH: not 573e1a34, a STATUS
commit at which the file is unchanged⟧) and then revised (958e18bf, at 9b0a8735, with (1, D_A) complete) ⟦R-WPH: the
coordinator's record names the scratch copies of the same two texts, `S/reader/reports/WPF.interim1.md` (bf5932cc) and
`WPF.interim2.md` = `WPF.md` (3e81208d); each pair is the same text with different line breaks. Every WPF line number
below is of the repository file, 3aeb1e5c for the interim report and 958e18bf, the file now committed, for the
revision; against bf5932cc or 3e81208d the numbers point elsewhere⟧, and `notes/reports/PHI-F.md` (0c75dbcc) was added.
No input of H's transcription changed. I read WPF.md, both versions, for the interface (§2.6, §4.7 and finding F6), and
PHI-F.md's summary for the state of 𝒞_f's inputs (§2.6).

## Summary

1. **H is built (§2).** `h.py` (stdlib only) forms, for each candidate row:
   - the chain C3, T5, C4: ε_cl, ε_*, ε̄, f, η₀ with its three terms, ϱ with its three terms, and ϱ_t = ϱ/10;
   - A1 at the bounds and at the targets: η_ℵ, A_ℵ, B_ℵ, 4A_ℵB_ℵ and the display 87:11989, Y_ℵ, 𝔰_*^ℵ[Y_ℵ], seven
     holds in all;
   - the two conditions on 𝔰₁, the rule row and the same-floor row;
   - the exact pins ⌊100 log₁₀(bound/10)⌋/100, and the element targets f_ij and ϱ_ij.

   Every quantity is an interval of exact rationals rounded outward at 320 bits, or an exact rational budget. Every input
   carries a label, and every output the weakest of its inputs' labels. The input is one JSON per case (schema WPH/1,
   §2.3), and the output carries the picked row's choices exactly. Two tools for the proved run come with it (§2.7):
   `s1_choice`, an exact 𝔰₁ that satisfies the text by construction, and `run_blocked`, which streams a whole grid.
2. **Transcribed (§1)** from chapter 87 (md5 134adfed) and P-APPC2 (443c510e), with line numbers. The text has no names
   for the chain's coefficients; §1.2 identifies each one as a coefficient of a constant the text defines.
3. **Selftests (§3): 61 checks, all passing.** Among them are the brief's three negative controls:
   - a planted inversion of a rounding direction (caught twice);
   - three dropped terms (0.30 to 0.42 decades off the evaluator, each caught);
   - a wrong row (caught by an independent check).

   Further controls cover an inadmissible row, the evaluator's own float 𝔰₁, an 𝔰₁ one unit too large, broken
   closings, bad input, provisional pins one step too high and a planted tie fault in the blocked run. Three faults of
   H found on 2026-12-11 were fixed before this run (§3).
4. **Validation (§4), on COMB27's float inputs.** In all four cases and at both c_r, H reproduces exactly:
   - the record's rule row, its same-floor row and all four pins;
   - P-APPC2's printed pins: the rule row's in three cases, and the same-floor row's in (2, D*).

   Every continuous field agrees with the record to 1.4·10⁻¹⁴ decades as `validate.py` compares, and to 1.07·10⁻¹⁴
   (3 units in the last place of a double between 16 and 32) when the comparison's own logarithm is taken to 60
   digits ⟦R-WPH: corrected; see §4.2⟧.
   With T5 formed from its coefficients (an instrumented copy of the evaluator, all four cases), H also reproduces η₀
   and the same rows and pins.
5. **Findings (§4.8).**
   - F1: the evaluator's 𝔰₁ misses the text's 𝔵 condition by 10⁻¹⁸ to 10⁻¹⁶ on rows it keeps, the (2, D*) optimum
     among them. It moves no pin, and H's admissible rule then picks the printed (2, D*) row.
   - F2: R-PREFLIGHT's fl2 can round a target up by 10⁻¹¹ decades. It acts on no pin here.
   - F3: P-APPC2 does not state the budget split on which its targets depend.
   - F4: SCOPE-R's M5 wording.
   - F5: a remark on strictness.
   - F6: W's normalisation. WPF's interim report left the evaluator's factor qm_ out of W; H reproduces the records only
     with it in, and without it f's pin would move by 1.25 to 1.64 decades. WPF's revision of 2026-12-11 corrects the
     reading, so W now carries C_(E,0)(𝔶) as the evaluator's does. S_F and S_M must be formed with the same 𝔶.
   - **What WPF's W does to the margins (§4.7, FLOAT).** At the (1, D_A) rule row, WPF's W with PORT-B's proved
     letter-free parts (+0.6314 decades over the record) lowers both targets by 0.618 decades, to (−21.09, −21.24),
     because in D_A the closing binds by only 0.011 decades. The text's W on stub letters (+0.0499) already misses the
     printed pins by 0.036 decades. A1 holds at the lowered targets. At these inputs the printed (1, D_A) pins are not
     met; holding them would need the proved letters to lower W by more than 0.6 decades.
6. **Costs (§5).** H takes about 0.0024 CPU-seconds a row, so a proved re-pin on the candidate rows takes seconds per
   case. A whole grid (195,300 rows a case) is about 8 CPU-minutes a case, streamed with one row kept per distinct pin
   of f (tens of MB) ⟦R-WPH: not "a few rows"; see §5⟧.
7. **Left (§6).**
   - The proved inputs (§2.6, the table of what H needs), with W, S_F and S_M in one normalisation (F6).
   - The conditions H does not form: hypothesis (b), δ_w ≤ δ^Ξ, the data's η₀, and the certificates.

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
𝔵 = the least grid point at least xa − 10⁻¹⁵. ⟦R-WPH: corrected.⟧ The source of finding F1 (§4.8) is the float 𝔰₁
(levelM_dz.py 2498): on every row that fails, the double x/(0.625K₃ + x) lies above the exact value. On 15 of the 18
such rows the float xa (2507) then exceeds the grid point by up to 2.2·10⁻¹⁶ and the tolerance at 2513 admits it; on
the other 3 ((2, D*) c_r = 1 θ = 1; (1, D*) θ = 0.6875 at both c_r) the float xa equals the grid point and no
tolerance is used.

### 1.5 The targets and the re-pin (P-APPC2)

- 1216, eq:appc-target: f_ij := f e^(φ_ij/2), ϱ_ij := ϱ_t/(2𝒢^ϱ_ij). By 1218–1222, φ_ij is the minimum of φ over the
  points of U_ij in the tilted domain, and 𝒢^ϱ_ij the largest of 𝒢^Φ_J(V), |J| ≤ 3, formed with 1 in place of μ.
  f and ϱ_t are "the targets of the case", the table's 10^(pin).
- 1350: the targets are "each the bound divided by ten and rounded down to two decimals".
- 1355: "the rest of the data chosen again by the evaluation's rule", which is the first row of largest min(f, ϱ)
  (R-PREFLIGHT 429, reading P-APPC2 and COMB27's evaluator).
- 1359–1364: "In three cases these are the rule's optimum". For (2, D*) the table takes the θ = 0.8125 row, since "f
  rounds down to 10^(−24.70) in both rows, and this row's ϱ_t is 0.034 decades looser … for an f 0.0016 decades
  stricter". R-PREFLIGHT 433 names this the same-floor row: "the row of largest ϱ among the rows whose f/10 rounds down
  to the rule row's two decimals", and finds it admissible (439–443).
- R-PREFLIGHT 412 rounds with fl2(v) = ⌊100v + 10⁻⁹⌋/100 on log₁₀ of the float. H rounds exactly (§2.1); the two
  differ only within 10⁻¹¹ decades of a grid point (F2).

## 2. Machinery and interfaces

All of H is `S/wph/h.py` (stdlib only). `h.py run CASE.json [OUT.json]` runs a case, `h.py selftest` runs §3,
`h.py schema` prints the quantity table, and `h.py s1 X_Z K3 S_FLAT CK S_THETA [DIGITS]` prints the exact 𝔰₁ of a row
(§2.7). `run_case` holds every row; `run_blocked(case, block)` streams a case too large to hold (§2.7).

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
     "provisional": {"pin_rho_t": "-20.52", "pin_f": "-20.67"},   optional: pins set earlier (SCOPE-R D1), to be met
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
- `targets`: the pins of ϱ_t and f, the two labels, `all_hypotheses_hold`, the two budgets the data must then meet,
  δ^Ξ (`delta_budget`) and η₀ (`eta0_budget`), the picked row's choices as exact rationals (`choices`), and, when the
  case gives provisional pins, whether each is met and by how many decades (`provisional`);
- `elements`: f_ij and ϱ_ij, lower bounds rounded down to 12 digits, each with its label;
- per row: f, ϱ, η₀, ε̄, ε_cl, ε_* and the three terms of ϱ as intervals with their labels and log₁₀, which terms bind
  and whether the binding is certain, the budgets as exact decimals, the pins, the checks on 𝔰₁ with
  (5/8)𝔰₁K₃/(1 − 𝔰₁) enclosed, and A1 at the bounds and at the targets (holds, label, 4AB, 𝔰_*^ℵ, η_ℵ).

### 2.6 What H needs from the other packages

Every quantity is dimensionless, in the units of chapter 87, and is handed over as the number itself, not its
logarithm: a provider that holds ln or log₁₀ (as the evaluator and WPF's report do) must exponentiate with outward
rounding, upward for an upper bound. "State" is SCOPE-R's (P proved, N not built, F float only). Each per-row constant
depends on the row's choices, so a package must deliver it for every candidate row, or for each key it depends on (μ, θ =
log ν/log μ, s_b, 𝔵^z, ϑ₁, ϑ₂ and the options); r, sp and c_r enter H alone.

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
| W | upper | coefficient of 𝔜 in 𝔰_*^ℵ[𝔜] (7808), with C_(E,0)(𝔶) in the face constants, as S_F and S_M (F6) | WP-F, F9 (entry and W by branch and bound; WPF.md 958e18bf §4.1a: at (1, D_A), log₁₀ W = 11.9285 with PORT-B's proved letter-free parts, letters still stub) | μ, ν, 𝔵^z, 𝔰₁, s_b, the 𝔶-scale | F |
| s_rho, s_eta0 | upper | sup ν^(−2) C_((∞,ϱ),ν), sup ν^(−2) C_((∞,0),ν) (6314–6315) | WP-F (C_(1,ϱ), F7, and the C_∞ family) | ν, 𝔵 | F |
| C_f | upper | 𝒞_f = 2𝒮₀[𝒢] (10196–10201) | WP-C (𝒢^Φ_(j′)(μ) over D^κ, C1; PHI-F's code, about 290 CPU-h for the case-μ run, not yet run), with the 𝒮₀ norm of WP-G's machinery | μ | F (P-RES2 lattice floats; COMB27 still uses 7^(j′/2)√15 ρ⁻¹) |
| phi, per element | lower | φ_ij (P-APPC2 1218) | WP-E (exact piecewise-linear rates, phi.py) | the rates | F |
| G_rho, per element | upper | 𝒢^ϱ_ij (P-APPC2 1220; C2) | WP-C | the element's chart | F |
| the choices | exact | θ, μ, ϑ₁, ϑ₂, s_b, r, sp, c_r = 1, 𝔵^z, 𝔰₁ | the rule run itself: one row per candidate | — | — |

Every per-row constant is formed with the row's own choices, as the text forms it: with the row's 𝔰₁ in 𝔨_♯, the
numbers formed from 𝔥, the factors (1 − 𝔰₁)⁻¹, 𝔵^z, 𝔵^ψ, 𝔵^ψ_q and the term with ϱ of ε (def:tl5-hftheta-constants,
87:9817–9831), and with the row's 𝔰_♭ in 𝔤₁ = 1 + 2𝔰_♭ (def:tl5-hfs-bounds, 87:5623). The evaluator forms four of them
once per run, as list maxima (HMAX, R22 and R22Q, G1X at levelM_dz.py 849, 924–979, 1378). Those are valid upper
bounds, 0.008–0.016 decades conservative at the records' rows (R-PREFLIGHT 332–396), and H accepts either; the
per-row form is the text's and the better.

What H gives the other packages. The rows are fixed before the constants are formed, since every constant depends on
the row's choices. So H first hands over, per case, the candidate rows' choices as exact rationals (θ, μ, ϑ₁, ϑ₂, s_b,
𝔵^z, 𝔰₁; r, sp and c_r = 1 enter H alone). 𝔰₁ comes from `h.s1_choice` (§2.7) with the proved K₃ and the proved
lower bounds of c_*κ_m/2 and 𝔰_θ^Ξ, so that the row satisfies eq:tl5-hftheta-s1 by construction (F1). After the run,
`targets.choices` gives the picked row's choices exactly. WPF's report asks H for the per-case 𝔰₁, 𝔵^ψ and 𝔵^ψ_q
(WPF.md 958e18bf, §6 item 2, 703–704) and meanwhile reads the leaf's 𝔰₁ from the record; where that 𝔰₁ fails the 𝔵
condition (F1, the (2, D*) optimum among them) W must be formed at `s1_choice`'s value instead. H supplies 𝔰₁ and 𝔵^z.
𝔵^ψ and 𝔵^ψ_q are formed from them with WP-D's K₃ (lem:tl5-hfpsi-point, 87:9508–9523; 𝔵^ψ_q := 𝔵^ψ(ν) at 9510), which is
WP-F's and WP-D's work, not H's.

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
- η₀ ≤ H's `eta0_budget`, and ϱ ≤ ϱ_t and B^Ξ_ij ≤ f_ij on every element (lem:tl5-hfxi-residual (c), (d);
  eq:appc-target): WP-I's certificates;
- the options fixed on Borel sets, as lem:tl5-hfomega-mixed requires, with which S_F, S_M and the coefficients are
  formed: WP-G.

### 2.7 Two tools for the proved run: the exact 𝔰₁ and the blocked run

- `s1_choice(𝔵^z, K₃, s_b, c_*κ_m/2, 𝔰_θ^Ξ, digits)` returns the largest number of the given number of significant
  digits with 0 < 𝔰₁ ≤ min(s_b, c_*κ_m/2, 𝔰_θ^Ξ) and 𝔰₁ ≤ 8𝔵^z/(8𝔵^z + 5K₃), which is (5/8)𝔰₁K₃/(1 − 𝔰₁) ≤ 𝔵^z
  (eq:tl5-hftheta-s1 87:9822 with lem:tl5-hfxi-theta (a) and (b), 87:10341–10357, and eq:tl5-hfxi-x 87:9969–9970).
  It checks the result in exact arithmetic before returning it. Fed the proved K₃ (an upper bound) and the proved
  lower bounds of the two caps, it gives each candidate row an 𝔰₁ that satisfies the text by construction, which F1
  shows the evaluator's float 𝔰₁ does not always do. At (2, D*)'s optimum row it gives 5.01231·10⁻⁵ (6 digits) and
  5.01231274691·10⁻⁵ (12 digits), against the evaluator's 5.012312746917208·10⁻⁵, which fails the condition by
  9.5·10⁻¹⁸ in 𝔵 (computed, selftest group 11).
- `run_blocked(case, block)` streams the rows in loop order and keeps only the current rule row and, for each pin of
  f, the current row of largest ϱ, under both settings of `rule_over`. On a whole grid (§5) this replaces the ~7 GB
  that `run_case` would hold with a few rows. It gives `run_case`'s rows exactly, first of ties included (selftest
  group 13).

## 3. Selftests (`h_selftest.py`, `h.py selftest`)

`h_selftest.py` runs 61 checks in fourteen groups and exits 1 if any fails; `h.py selftest` calls it. The float
reference it compares against, `ref_row`, is a literal transcription of levelM_dz.py 2566–2586 in floats, written
separately from `h.py`. The last run passed all 61 (1.0 CPU-seconds, `selftest.log`).

One earlier run failed, and three faults of H were found later; all are recorded. On 2026-12-06 one check failed, the
planted inadmissible row: the planted row halved 𝒞_f only, and in the test row ϱ is the smaller of f and ϱ, so min(f, ϱ)
tied and the first row won. The planted row now halves every coefficient of f and of ϱ. The test was wrong, not H; that
log is kept in `run1/`. On 2026-12-11 three faults of H itself were found while reading the code to add checks, and
fixed before the run reported here:
- ϱ's label was the weakest of ϱ's and f's inputs, so a FLOAT 𝒞_f, which enters f alone, made ϱ FLOAT as well. That
  is conservative, but it is not "the weakest of its inputs". ϱ now carries its own inputs' label (group 8, two new
  checks).
- ε_* was formed with the factor 4 written in, so an override of the policy's share of 𝔰₁ for W·Y would have been
  ignored silently. It is now formed from `share_Y`, with the same value at the default (group 14).
- The repair of F1 lowered 𝔰₁ by a factor 1 − 2⁻²⁰⁰ below the boundary. It now uses the exact generator
  `s1_choice` (§2.7, group 11).

The negative controls, each of which must be caught:

| planted fault | how it is planted | caught by | size |
|---|---|---|---|
| a rounding direction inverted | `FLIP['round_down_dir']` makes the downward rounding of `_rnd` round up | the containment of the primitives: the rounding of 3.3·10⁻²¹ and of 1/3, and e^7.4, each fall outside their enclosures | 3 violations |
| the same, in the chain | the same switch, with the chain run at 24 bits | the containment of ε_cl and ε_* against a 60-digit decimal reference | the interval comes out empty (lower end above upper end) |
| a dropped term: S_M | `drop='S_M'` removes S_M from S_F + S_M | the chain against `ref_row` | 0.419 decades |
| a dropped term: c_εM η₀ | `drop='c_epsM'` removes it from the denominator of ϱ's first term (with 𝒞_ϱε and c_εM set so that the term carries half) | the same | 0.301 decades |
| a dropped term: r_M0 | `drop='r_M0'` removes it from η₀'s second term | the same | 0.339 decades |
| a wrong row | `run_case(..., wrong_row=k)` reports row k, the row after the rule row, as the rule row | `check_rule`, an independent check that no row has a larger min(f, ϱ) and no earlier row an equal one | caught |
| an inadmissible row with the largest min(f, ϱ) | a row with 𝔵^z = 0.1, below (5/8)𝔰₁K₃/(1 − 𝔰₁) ≈ 0.19998, and every coefficient of f and ϱ halved | the admissible rule takes row 0, the evaluator's rule (`rule_over: "all"`) row 1 | excluded |
| no admissible row | the same row alone | `run_case` refuses the case | refused |
| the closing broken | S_F × 20 and × 400 at the rule row's targets | A1: `closing_margin` false, and `closing` false | both caught |
| 𝔰₁ above its cap; 𝔵^z below 𝔵 | 𝔰₁ = 3.1·10⁻⁴ > s_b; 𝔵^z = 0.1 | `chk_s1_cap`, `chk_s1_x` | both caught |
| bad input | a missing quantity (W); c_r = 0.1 without `allow_cr`; an interval given for 𝔰₁ | the schema | each refused, with the reason |
| the evaluator's float 𝔰₁ | (2, D*)'s optimum row as recorded (𝔰₁ = 5.012312746917208·10⁻⁵, 𝔵 = 0.45, K₃ = 14363.906…) | the exact check of (5/8)𝔰₁K₃/(1 − 𝔰₁) ≤ 𝔵^z | fails by 9.5·10⁻¹⁸ (F1) |
| an 𝔰₁ one unit too large | `s1_choice`'s result plus one unit in its last digit, at 6 and 12 digits | the same exact check, or a cap | caught at both |
| a provisional pin one step too high | H's own pin of f, or of ϱ_t, plus 0.01 | `targets.provisional` | not met, each |
| the blocked run keeping the last of equal rows | `FLIP['blocked_last_of_ties']`, on two equal rows | comparison with `run_case` | row 1 against row 0, caught |

The positive checks:
- the rounding primitives contain their arguments (Fractions near 10⁻²¹, 10¹², −10⁻⁷ and 1/3 + 2⁻⁴⁰⁰; 1/3; a product
  and sum; e^7.4);
- the chain at 24 bits contains the 60-digit decimal reference for ε_cl and ε_*, strictly (smallest gap 2.3·10⁻²³);
- √2 to 2⁻³⁰⁰; 10^(n/100) for n = −2062, −2470, 0, 1, 1999, exact when 100 divides n and otherwise a bracket whose ends
  floor to n − 1 and n; ⌊100 log₁₀⌋ exact at 10⁻²⁰ and one part in 10³⁰ below it;
- R-PREFLIGHT's fl2 against the exact floor at a value 5·10⁻¹² decades below the grid point −20.62: fl2 gives −20.62,
  the exact floor −20.63 (F2);
- the chain against `ref_row`, with each of η₀'s three terms binding in turn (𝔰₁/2, the 𝔯 budget, 𝔰₁/L_η) and with
  each of ϱ's three terms binding in turn: f, ϱ, η₀ and log₁₀(ε_cl/ε_*) agree to 8.9·10⁻¹⁵ decades, and the binding
  term is the same;
- the rule row on four rows is the float evaluator's first row of largest min(f, ϱ); the same-floor row is the row of
  largest ϱ at the rule row's pin of f; on a sweep over r × sp (2 × 8, two base rows, 32 rows) H's rule picks the
  float evaluator's row;
- A1 at the rule row: at the bounds 4AB ≤ 1/10, 𝔰_*^ℵ < 𝔰₁ and η₀ < 𝔰₁; at the targets all seven holds; 4AB and the
  display 87:11989 enclose the same number (their enclosures overlap);
- labels: all PROVED gives PROVED; one MIXED, FLOAT or STUB coefficient of ϱ makes ϱ that label and leaves f PROVED; a
  FLOAT K₃, which enters no number, leaves the numbers PROVED and makes the targets FLOAT;
- one-sided bounds ({"hi": U}, {"lo": 0, "hi": U}, {"lo": L}) give the same budgets as point values;
- element targets on two synthetic elements: lower bounds within 10⁻¹⁰ of the float formulas;
- `s1_choice` at 6 and 12 digits satisfies both conditions on 𝔰₁ exactly and is the largest such number, the chain's
  interval checks pass at it, and at 12 digits it lies within 10⁻¹¹ (relative) below the evaluator's 𝔰₁;
- the output carries the picked row's choices as exact rationals;
- provisional pins equal to H's own are met;
- `run_blocked` equals `run_case` (rule row, same-floor row, both rules, pins) on the 32-row sweep and on the case with
  an inadmissible row, under both settings of `rule_over`, with blocks of 1, 5 and 1,000 rows;
- policy overrides take effect: `share_Y` = 1/4 halves ε_*, `closing` = 1/20 halves ε_cl, and `divisor` = 100 gives
  the bounds divided by 100 exactly.

Not tested by a selftest: the exponential at arguments outside the element targets' range (H uses it nowhere else),
and overrides of the other policy keys (the shares of 𝔰₁ for ϱ and η₀, the halves of r, η₀ ≤ 𝔰₁/2, δ^Ξ as a number).
⟦R-WPH: also not tested, though the code does each correctly on reading: (i) e^7.4 is compared to 10⁻¹⁵ relative, so
the series' remainder bound 2·term·t and the directed squarings are not tested at their own precision (the reader's
`S/rwph/tools/expcheck.py` checks exp_bounds and pow10_bounds against a 250-digit reference at 19 points: every
enclosure contains it); (ii) the checks of 1/3 and of a product and sum, and two of the four values given to
`_rnd` (2/7·10¹³ and −5/11·10⁻⁷), take its exact branch (denominator within 64 bits, numerator within 320), so they
exercise no rounding; (iii) nothing plants a budget taken at the upper end in place of the lower, which the
float-tolerance comparisons would not see.⟧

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
- f1 (log₁₀ f) and f15 (rt1, the term with ε̄, 𝒞_ϱε and c_εMη₀) ⟦R-WPH: where the closing binds (both D_A cases),
  f = sp·ε_cl/𝒞_f and 𝒞_f is rebuilt from f20, so f1 = f20 + log₁₀(2sp) and tests only sp and which term binds; f1
  is an independent test of ε_* in D*⟧;
- f2 (log₁₀ ϱ), f0 (min) and f3 (the binding term of ϱ);
- the rule row, the same-floor row and the pins.

The records cannot test T5: they carry η₀ and not R₀, r_M0 or L_η. Nor can they separate R_ϱ from r_Mϱ. §4.6 closes
that gap with an instrumented copy of the evaluator.

The record's own pins are computed with R-PREFLIGHT's fl2 on the record's floats: fl2(log₁₀ ϱ − 1) and
fl2(log₁₀ f − 1). The record's same-floor row is computed the same way, over the record's `rule_th` rows at the same
c_r. The XSC records have no front (`pfront`), which is the case R-PREFLIGHT 410–411 describes.

`validate.py` runs every case at c_r = 1 and at c_r = 0.1 with `rule_over: "all"`, the evaluator's rule, and
compares. `validate_t5.py` does the same on the instrumented records with T5 formed (§4.6). Both runs are logged in
`validate.log` and `validate_t5.log`, and their results are in `validate_out.json` and `validate_t5_out.json`; the
tables below are formatted from those files by `mkreport.py`.

### 4.2 Result

In all four cases, at both c_r, H's rule row and same-floor row are the record's, and their pins equal the record's
pins to the last digit. At c_r = 1 the printed pins of P-APPC2 (1239–1242, and 1249–1250 for (2, D_A)) are the rule
row's in (1, D_A), (1, D*) and (2, D_A) and the same-floor row's in (2, D*), as P-APPC2 1359–1364 says. Every
continuous field H forms agrees with the record to at most 1.4·10⁻¹⁴ decades in a logarithm and 1.1·10⁻¹⁶ in 𝔵, as
`validate.py` compares. The binding term of ϱ is the same on every row. ⟦R-WPH: corrected.⟧ `validate.py` takes
log₁₀ of H's lower ends as log₁₀(numerator) − log₁₀(denominator) in doubles (h.py 668–670), which errs by up to
1.39·10⁻¹⁴ on these rows, the size of the differences themselves. With that logarithm taken to 60 digits and rounded
once (`S/rwph/code_fix/wph/validate.py`), the largest difference is 1.07·10⁻¹⁴ (f0, f1, f2, f15: 3 units in the last
place of a double between 16 and 32), f12 4.2·10⁻¹⁵, f16, f17 and f20 3.6·10⁻¹⁵, and every row, pin and verdict is
unchanged. Those residuals are the evaluator's double rounding; H's numbers are enclosures at 320 bits. f12, the
difference of two logarithms near 20, sits near zero in some rows (−0.049 at (1, D_A) θ = 0.625), so a residual there
is many units in the last place of its own value. The rule-row and same-floor pins clear their grid points by at
least 5.29·10⁻⁴ decades (c_r = 1) and 8.08·10⁻⁴ (c_r = 0.1), and every row's pins by at least 1.5·10⁻⁴, so neither
the float rounding nor fl2's tolerance (F2) moves a pin here.

#### Rows, pins and margins, c_r = 1 (the text's form)

| case | rule row, H / record | pins ϱ_t / f, H | record | printed | same-floor row, H / record | pins, H | record | margins (rule f, ϱ; same-floor f, ϱ) |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | th0.6875 / θ 0.6875 | -20.47 / -20.62 | -20.47 / -20.62 | -20.47 / -20.62 | th0.625 / θ 0.625 | -20.27 / -20.62 | -20.27 / -20.62 | 0.0025, 0.0022, 0.0005, 0.0069 |
| (2, D*) | th0.875 / θ 0.875 | -24.70 / -24.70 | -24.70 / -24.70 | -24.66 / -24.70 | th0.8125 / θ 0.8125 | -24.66 / -24.70 | -24.66 / -24.70 | 0.0067, 0.0095, 0.0050, 0.0038 |
| (1, D*) | th0.75 / θ 0.75 | -27.53 / -27.70 | -27.53 / -27.70 | -27.53 / -27.70 | th0.75 / θ 0.75 | -27.53 / -27.70 | -27.53 / -27.70 | 0.0029, 0.0015, 0.0029, 0.0015 |
| (2, D_A) | th0.75 / θ 0.75 | -19.41 / -19.53 | -19.41 / -19.53 | -19.41 / -19.53 | th0.75 / θ 0.75 | -19.41 / -19.53 | -19.41 / -19.53 | 0.0012, 0.0019, 0.0012, 0.0019 |

| case | A1 at the rule row: bounds | targets | 4AB ≤ (bounds; targets) | 𝔰_*/𝔰₁ ≤ (bounds; targets) | ε̄ set by | ϱ term |
|---|---|---|---|---|---|---|
| (1, D_A) | all hold | all hold | 0.0999; 0.0546 | 0.7372; 0.5131 | closing | rt1 |
| (2, D*) | fails s1_x | fails s1_x | 0.0100; 0.0055 | 0.7382; 0.5165 | s_* | rt1 |
| (1, D*) | all hold | all hold | 0.0192; 0.0103 | 0.7393; 0.5127 | s_* | rt1 |
| (2, D_A) | all hold | all hold | 0.0999; 0.0548 | 0.7394; 0.5154 | closing | rt1 |

| case | evaluator's rule | admissible rule, pins | rows failing the 𝔵 condition (excess of (5/8)𝔰₁K₃/(1 − 𝔰₁) over 𝔵^z) | after lowering 𝔰₁: rule, pins, same-floor; all admissible; largest Δlog₁₀ of f, ϱ |
|---|---|---|---|---|
| (1, D_A) | th0.6875 | th0.6875, -20.47 / -20.62 | th0.875 (+5.5e-18), th1.0 (+4.7e-18) | th0.6875, -20.47 / -20.62, th0.625; yes; 2.0e-13 |
| (2, D*) | th0.875 | th0.8125, -24.66 / -24.70 | th0.5 (+6.6e-17), th0.6875 (+6.3e-17), th0.75 (+1.3e-16), th0.875 (+9.5e-18), th1.0 (+2.1e-18) | th0.875, -24.70 / -24.70, th0.8125; yes; 1.5e-12 |
| (1, D*) | th0.75 | th0.75, -27.53 / -27.70 | th0.6875 (+1.6e-17) | th0.75, -27.53 / -27.70, th0.75; yes; 1.1e-13 |
| (2, D_A) | th0.75 | th0.75, -19.41 / -19.53 | th0.625 (+6.1e-17), th0.875 (+3.0e-18), th1.0 (+1.1e-17) | th0.75, -19.41 / -19.53, th0.75; yes; 6.8e-13 |

#### Signed differences H − record, c_r = 1 (decades for logarithms; over the seven rows of each case)

| field | (1, D_A) | (2, D*) | (1, D*) | (2, D_A) |
|---|---|---|---|---|
| f1 log₁₀ f | [0, +1.1e-14] | [-3.6e-15, +1.1e-14] | [-1.1e-14, +7.1e-15] | [+3.6e-15, +1.1e-14] |
| f2 log₁₀ ϱ | [-7.1e-15, +1.1e-14] | [-3.6e-15, +3.6e-15] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +7.1e-15] |
| f0 min | [-7.1e-15, +1.1e-14] | [-3.6e-15, +1.1e-14] | [-1.1e-14, +7.1e-15] | [+3.6e-15, +7.1e-15] |
| f15 rt1 | [-7.1e-15, +1.1e-14] | [-3.6e-15, +3.6e-15] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +7.1e-15] |
| f12 log₁₀(ε_cl/ε_*) | [-1.4e-14, +8.4e-15] | [-5.3e-15, +9.1e-15] | [-7.2e-15, +1.1e-14] | [-8.5e-15, +1.2e-14] |
| f14 η | [0, 0] | [0, 0] | [0, 0] | [0, 0] |
| f21 xa | [-1.4e-17, 0] | [-1.1e-16, 0] | [-1.1e-16, +1.1e-16] | [-1.4e-17, +5.6e-17] |
| f16 rt2 (round trip) | [0, +1.1e-14] | [-3.6e-15, +3.6e-15] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +7.1e-15] |
| f17 rt3 (round trip) | [-1.2e-14, +1.2e-14] | [-3.6e-15, +7.1e-15] | [0, +1.1e-14] | [-7.1e-15, +1.1e-14] |
| f20 (round trip) | [-1.1e-14, 0] | [-1.1e-14, +7.1e-15] | [-7.1e-15, +1.1e-14] | [-3.6e-15, +1.1e-14] |
| f4 η₀ (round trip) | [-3.6e-15, 0] | [-3.6e-15, 0] | [-3.6e-15, 0] | [-3.6e-15, 0] |
| f3 binding term of ϱ | 0 mismatches | 0 mismatches | 0 mismatches | 0 mismatches |

#### Rows, pins and margins, c_r = 0.1 (the evaluator's hypothetical)

| case | rule row, H / record | pins ϱ_t / f, H | record | printed | same-floor row, H / record | pins, H | record | margins (rule f, ϱ; same-floor f, ϱ) |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | th0.6875 / θ 0.6875 | -20.47 / -20.62 | -20.47 / -20.62 | – | th0.75 / θ 0.75 | -19.99 / -20.62 | -19.99 / -20.62 | 0.0064, 0.0022, 0.0031, 0.0090 |
| (2, D*) | th0.8125 / θ 0.8125 | -24.49 / -24.66 | -24.49 / -24.66 | – | th0.875 / θ 0.875 | -24.06 / -24.66 | -24.06 / -24.66 | 0.0051, 0.0048, 0.0042, 0.0099 |
| (1, D*) | th0.75 / θ 0.75 | -27.23 / -27.68 | -27.23 / -27.68 | – | th0.75 / θ 0.75 | -27.23 / -27.68 | -27.23 / -27.68 | 0.0008, 0.0026, 0.0008, 0.0026 |
| (2, D_A) | th0.75 / θ 0.75 | -19.41 / -19.53 | -19.41 / -19.53 | – | th0.8125 / θ 0.8125 | -19.00 / -19.53 | -19.00 / -19.53 | 0.0051, 0.0019, 0.0040, 0.0010 |

| case | A1 at the rule row: bounds | targets | 4AB ≤ (bounds; targets) | 𝔰_*/𝔰₁ ≤ (bounds; targets) | ε̄ set by | ϱ term |
|---|---|---|---|---|---|---|
| (1, D_A) | fails closing_margin | all hold | 0.1004; 0.0546 | 0.7394; 0.5133 | closing | rt1 |
| (2, D*) | all hold | all hold | 0.0108; 0.0057 | 0.7604; 0.5187 | s_* | rt1 |
| (1, D*) | all hold | all hold | 0.0201; 0.0104 | 0.7620; 0.5150 | s_* | rt1 |
| (2, D_A) | fails closing_margin | all hold | 0.1004; 0.0549 | 0.7416; 0.5156 | closing | rt1 |

| case | evaluator's rule | admissible rule, pins | rows failing the 𝔵 condition (excess of (5/8)𝔰₁K₃/(1 − 𝔰₁) over 𝔵^z) | after lowering 𝔰₁: rule, pins, same-floor; all admissible; largest Δlog₁₀ of f, ϱ |
|---|---|---|---|---|
| (1, D_A) | th0.6875 | th0.6875, -20.47 / -20.62 | none | th0.6875, -20.47 / -20.62, th0.75; yes; 0.0e+00 |
| (2, D*) | th0.8125 | th0.8125, -24.49 / -24.66 | th0.5 (+6.6e-17), th0.6875 (+6.3e-17), th0.75 (+1.3e-16) | th0.8125, -24.49 / -24.66, th0.875; yes; 1.5e-12 |
| (1, D*) | th0.75 | th0.75, -27.23 / -27.68 | th0.6875 (+9.7e-17) | th0.75, -27.23 / -27.68, th0.75; yes; 1.7e-12 |
| (2, D_A) | th0.75 | th0.75, -19.41 / -19.53 | th0.625 (+6.1e-17), th0.875 (+1.6e-17), th1.0 (+1.1e-17) | th0.75, -19.41 / -19.53, th0.8125; yes; 6.8e-13 |

#### Signed differences H − record, c_r = 0.1 (decades for logarithms; over the seven rows of each case)

| field | (1, D_A) | (2, D*) | (1, D*) | (2, D_A) |
|---|---|---|---|---|
| f1 log₁₀ f | [0, +1.1e-14] | [-3.6e-15, +7.1e-15] | [0, +7.1e-15] | [+3.6e-15, +1.1e-14] |
| f2 log₁₀ ϱ | [-3.6e-15, +1.4e-14] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +1.1e-14] | [-3.6e-15, +1.1e-14] |
| f0 min | [0, +1.1e-14] | [-3.6e-15, +7.1e-15] | [0, +7.1e-15] | [+3.6e-15, +1.1e-14] |
| f15 rt1 | [-3.6e-15, +1.4e-14] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +1.1e-14] | [-7.1e-15, +1.1e-14] |
| f12 log₁₀(ε_cl/ε_*) | [-1.4e-14, +8.4e-15] | [-5.3e-15, +1.1e-14] | [-8.0e-15, +8.0e-15] | [-8.5e-15, +1.2e-14] |
| f14 η | [0, 0] | [0, 0] | [0, 0] | [0, 0] |
| f21 xa | [0, +1.4e-17] | [-1.1e-16, 0] | [-1.1e-16, +1.1e-16] | [-1.4e-17, +5.6e-17] |
| f16 rt2 (round trip) | [0, +1.1e-14] | [0, +3.6e-15] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +7.1e-15] |
| f17 rt3 (round trip) | [-1.2e-14, +1.2e-14] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +1.1e-14] | [-7.1e-15, +1.1e-14] |
| f20 (round trip) | [-1.1e-14, 0] | [-1.1e-14, +7.1e-15] | [-7.1e-15, +1.1e-14] | [-3.6e-15, +1.1e-14] |
| f4 η₀ (round trip) | [-3.6e-15, 0] | [-3.6e-15, 0] | [-3.6e-15, 0] | [-3.6e-15, 0] |
| f3 binding term of ϱ | 0 mismatches | 0 mismatches | 0 mismatches | 0 mismatches |

### 4.3 Case by case

**(1, D_A)**, record 957e33e6, μ = 10⁻⁵. Rule row θ = 0.6875 with ϱ_t = 10^(−20.47), f = 10^(−20.62), as printed; the
data of that row are P-APPC2 1356–1358's (ϑ₁ = 0.005613, ϑ₂ = 0.03, s_b = 3·10⁻⁴, split 0.99, 𝔵^z = 0.2, r = 10⁻³),
and log₁₀ϱ − log₁₀f is 0.1497 at the bounds against the printed 0.150 (1365). The same-floor row is θ = 0.625,
(−20.27, −20.62). A1 holds at the rule row at the bounds and at the targets. Two of the seven rows, θ = 0.875 and 1,
fail the 𝔵 condition exactly (F1); neither is the rule row, so the admissible rule is the same row.

**(2, D*)**, record 69c73bb4, μ = 3·10⁻⁶. Rule row θ = 0.875, (−24.70, −24.70); same-floor row θ = 0.8125,
(−24.66, −24.70), which is the printed pair. H measures the θ = 0.8125 row 0.0343 decades looser in ϱ_t and 0.00163
decades stricter in f than the rule row, against P-APPC2 1362–1363's 0.034 and 0.0016; the gap ϱ − f of the printed
row is 0.0388 against 0.039; the printed data (θ = 0.8125, ϑ₁ = 0.001289, ϑ₂ = 0.03, s_b = 10⁻⁴, split 0.95,
𝔵^z = 0.8) are the row's. The rule row, the optimum, fails the 𝔵 condition at the record's 𝔰₁ by 9.5·10⁻¹⁸ (F1), so
H's default admissible rule takes θ = 0.8125, the printed row. With 𝔰₁ lowered just below the boundary the optimum
holds and its pins do not move (§4.5). Five of the seven rows fail the condition in the record's digits.

**(1, D*)**, record cd280b4c, μ = 10⁻⁶. Rule row and same-floor row θ = 0.75, (−27.53, −27.70), as printed, with the
printed data (ϑ₁ = 0.004297, ϑ₂ = 0.1, s_b = 10⁻³, split 0.95, 𝔵^z = 0.65); gap 0.1686 against 0.169. A1 holds. One
row, θ = 0.6875, fails the 𝔵 condition (F1).

**(2, D_A)**, record 78a135c4, μ = 3·10⁻⁵. Rule row and same-floor row θ = 0.75, (−19.41, −19.53), the pair P-APPC2
1249–1250 gives in the text, with data ϑ₁ = 0.001871, ϑ₂ = 0.01, s_b = 10⁻⁴, split 0.99, 𝔵^z = 0.25; gap 0.1207
against 0.121. A1 holds. Three rows, θ = 0.625, 0.875 and 1, fail the 𝔵 condition (F1).

**c_r = 0.1.** The records also carry the evaluator's rows with c_r = 0.1, a hypothetical in which the coefficient
𝒞_ϱε is a tenth of the text's. H reproduces them with `allow_cr`, and with the same exactness. A1, which uses the
text's 𝒞_ϱε, fails its 1/10 margin at the rule row's bounds in (1, D_A) and (2, D_A) (4AB ≤ 0.10037 at the bounds,
against 1/10) and holds at the targets in all four. The pins of the c_r = 0.1 rows are not targets of the text, and none
is printed.

### 4.4 The rule over the admissible rows

H's default rule ranges over the admissible rows (§2.3); the evaluator's over all. On the records they differ in one
case only: (2, D*) at c_r = 1, where the admissible rule is the printed row θ = 0.8125 and the evaluator's is θ = 0.875
(F1). In the other three cases the rule row is admissible, and so is the same-floor row in all four.

### 4.5 Lowering 𝔰₁ to the 𝔵 condition (F1)

For each row that fails (5/8)𝔰₁K₃/(1 − 𝔰₁) ≤ 𝔵^z in exact arithmetic, `validate.py` replaces 𝔰₁ by
`h.s1_choice(𝔵^z, K₃, s_b, c_*κ_m/2, 𝔰_θ^Ξ, 12)`, the largest 12-digit number under the three caps and under
8𝔵^z/(8𝔵^z + 5K₃), checked exactly, and reruns the row. The terms of the chain proportional to 𝔰₁ (ε_*, 𝔰₁/L_ϱ, and
η₀'s 𝔰₁/2 and 𝔰₁/L_η where T5 is formed) are re-formed. The constants formed with 𝔰₁ are kept at the larger 𝔰₁'s
values: 𝒞_ϱε is proportional to 𝔰₁, and 𝔨_♯ and (1 − 𝔰₁)⁻¹ rise with it, so these stay upper bounds (deduced from
their forms; not checked for every constant). The relative change of 𝔰₁ is at most 4.0·10⁻¹². In every case and at both
c_r the repaired rows become admissible and no pin moves; the rule row and the same-floor row are unchanged. In (2, D*)
at c_r = 1 the evaluator's optimum θ = 0.875 then satisfies the 𝔵 condition with its pins (−24.70, −24.70) unchanged,
and the same-floor row is still θ = 0.8125, the printed one. So F1 moves no figure of the records; it matters because a
proved re-pin must take an 𝔰₁ that satisfies the text exactly, which `s1_choice` gives.

### 4.6 T5 formed: the instrumented evaluator

The records carry η₀ but not R₀, r_M0 or L_η, so on them T5 is a round trip (§4.1). To test H's T5, `ev/levelM_wph.py`
is a copy of levelM_dz.py with one added statement after line 2593, which writes into each recorded row's field 29 the
inputs the chain at 2566–2586 used: lSF, lSM, lsupW, conv_s, cvr, Rrho, rMr, R0, rM0, eMc, lrs and les, and s1, eta0,
r, sp, c_r, ϑ₁ and ϑ₂. It changes no computed value. It was run with COMB27's environment for the XSC records
(`ev/chainH2.sh` on 2026-12-06 for (1, D_A) and (2, D*); `ev/chainH3.sh`, the same with VmHWM polled and a
2.5 GB cap, on 2026-12-11 for (1, D*) and (2, D_A)), from `S/wph`, writing only there. `validate_t5.py` first checks
that every row of the instrumented record equals the XSC record's, field for field (fields 0–28, and field 29 less the
read-out), then builds cases with T5 "form" (R₀ = R0, r_M0 = rM0, s_η0 = exp(les)/4, R_ϱ = Rrho and r_Mϱ = rMr
separately, the rest as named), every input FLOAT, and compares η₀, the binding term of η₀, c_εMη₀ (f19), the three
terms of ϱ, f, ϱ, the rule and same-floor rows and the pins. Here f4 and f19 are independent tests, since η₀ is formed
from its coefficients.

**Result (computed).** All four cases: in (1, D_A), (2, D*), (1, D*), (2, D_A) the instrumented rows equal the XSC
record's field for field. With T5 formed from R₀, r_M0 and L_η, H reproduces the record's η₀ (f4) within 1.4·10⁻¹⁴
decades and every other logarithmic field within 1.4·10⁻¹⁴, with 0 mismatches of the binding term of ϱ or of η₀. The
binding term of η₀ at every rule row is (r/2)/(R₀ + r_M0). The rule row, the same-floor row and all pins equal the
record's in every case, at both c_r.

#### T5 formed (instrumented records)

| case | rows identical to the _XSC record | c_r | rule row, H / record | pins, H / record | same-floor, H / record | pins, H / record | η₀ term binding at the rule row | A1 at the rule row (bounds; targets) |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | yes | 1 | th0.6875 / θ 0.6875 | -20.47 / -20.62 / -20.47 / -20.62 | th0.625 / θ 0.625 | -20.27 / -20.62 / -20.27 / -20.62 | (r/2)/(R₀ + r_M0) | all hold; all hold |
| (1, D_A) | yes | 0.1 | th0.6875 / θ 0.6875 | -20.47 / -20.62 / -20.47 / -20.62 | th0.75 / θ 0.75 | -19.99 / -20.62 / -19.99 / -20.62 | (r/2)/(R₀ + r_M0) | fails closing_margin; all hold |
| (2, D*) | yes | 1 | th0.875 / θ 0.875 | -24.70 / -24.70 / -24.70 / -24.70 | th0.8125 / θ 0.8125 | -24.66 / -24.70 / -24.66 / -24.70 | (r/2)/(R₀ + r_M0) | fails s1_x; fails s1_x |
| (2, D*) | yes | 0.1 | th0.8125 / θ 0.8125 | -24.49 / -24.66 / -24.49 / -24.66 | th0.875 / θ 0.875 | -24.06 / -24.66 / -24.06 / -24.66 | (r/2)/(R₀ + r_M0) | all hold; all hold |
| (1, D*) | yes | 1 | th0.75 / θ 0.75 | -27.53 / -27.70 / -27.53 / -27.70 | th0.75 / θ 0.75 | -27.53 / -27.70 / -27.53 / -27.70 | (r/2)/(R₀ + r_M0) | all hold; all hold |
| (1, D*) | yes | 0.1 | th0.75 / θ 0.75 | -27.23 / -27.68 / -27.23 / -27.68 | th0.75 / θ 0.75 | -27.23 / -27.68 / -27.23 / -27.68 | (r/2)/(R₀ + r_M0) | all hold; all hold |
| (2, D_A) | yes | 1 | th0.75 / θ 0.75 | -19.41 / -19.53 / -19.41 / -19.53 | th0.75 / θ 0.75 | -19.41 / -19.53 / -19.41 / -19.53 | (r/2)/(R₀ + r_M0) | all hold; all hold |
| (2, D_A) | yes | 0.1 | th0.75 / θ 0.75 | -19.41 / -19.53 / -19.41 / -19.53 | th0.8125 / θ 0.8125 | -19.00 / -19.53 / -19.00 / -19.53 | (r/2)/(R₀ + r_M0) | fails closing_margin; all hold |

| field | (1, D_A) c_r 1 | (1, D_A) c_r 0.1 | (2, D*) c_r 1 | (2, D*) c_r 0.1 | (1, D*) c_r 1 | (1, D*) c_r 0.1 | (2, D_A) c_r 1 | (2, D_A) c_r 0.1 |
|---|---|---|---|---|---|---|---|---|
| f4 η₀ (formed) | [0, +1.4e-14] | [0, +1.1e-14] | [0, +1.1e-14] | [0, +1.1e-14] | [0, +1.1e-14] | [0, +1.1e-14] | [0, +1.1e-14] | [0, +1.1e-14] |
| f19 log₁₀ c_εMη₀ | [-4.4e-15, +1.8e-15] | [-3.6e-15, +1.8e-15] | [-4.4e-15, +1.8e-15] | [-3.6e-15, +1.8e-15] | [-3.6e-15, 0] | [-1.8e-15, +2.7e-15] | [-3.6e-15, 0] | [-3.6e-15, 0] |
| f16 rt2 | [0, +1.1e-14] | [0, +1.1e-14] | [0, +1.1e-14] | [0, +3.6e-15] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +1.1e-14] | [-3.6e-15, +1.1e-14] | [-3.6e-15, +1.1e-14] |
| f17 rt3 | [-1.2e-14, +1.2e-14] | [-1.2e-14, +1.2e-14] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +1.1e-14] | [-3.6e-15, +1.1e-14] | [-1.2e-14, +1.1e-14] | [-1.2e-14, +1.1e-14] |
| f15 rt1 | [-3.6e-15, +1.1e-14] | [-3.6e-15, +1.4e-14] | [-3.6e-15, +3.6e-15] | [-7.1e-15, +7.1e-15] | [-3.6e-15, +1.1e-14] | [-7.1e-15, +1.1e-14] | [-3.6e-15, +7.1e-15] | [-7.1e-15, +1.1e-14] |
| f20 | [-1.4e-14, -3.6e-15] | [-1.4e-14, -3.6e-15] | [-7.1e-15, +3.6e-15] | [-7.1e-15, +3.6e-15] | [-7.1e-15, +7.1e-15] | [-7.1e-15, +7.1e-15] | [-1.1e-14, +7.1e-15] | [-3.6e-15, +7.1e-15] |
| f12 | [-1.4e-14, +8.4e-15] | [-1.4e-14, +8.4e-15] | [-5.3e-15, +9.1e-15] | [-5.3e-15, +1.1e-14] | [-7.2e-15, +1.1e-14] | [-8.0e-15, +4.4e-15] | [-8.5e-15, +1.2e-14] | [-8.5e-15, +1.2e-14] |
| f1 log₁₀ f | [-3.6e-15, +1.4e-14] | [0, +1.1e-14] | [-3.6e-15, +1.1e-14] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +7.1e-15] | [0, +7.1e-15] | [+3.6e-15, +1.1e-14] | [-7.1e-15, +7.1e-15] |
| f2 log₁₀ ϱ | [-3.6e-15, +1.1e-14] | [-3.6e-15, +1.4e-14] | [-3.6e-15, +3.6e-15] | [-7.1e-15, +7.1e-15] | [-3.6e-15, +1.1e-14] | [-7.1e-15, +1.1e-14] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +1.1e-14] |
| f0 | [-3.6e-15, +1.4e-14] | [0, +1.1e-14] | [-3.6e-15, +1.1e-14] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +1.1e-14] | [0, +7.1e-15] | [+3.6e-15, +7.1e-15] | [-7.1e-15, +7.1e-15] |
| f14 η | [0, 0] | [0, 0] | [0, 0] | [0, 0] | [0, 0] | [0, 0] | [0, 0] | [0, 0] |
| f21 xa | [-1.4e-17, 0] | [0, +1.4e-17] | [-1.1e-16, 0] | [-1.1e-16, 0] | [-1.1e-16, +1.1e-16] | [-1.1e-16, +1.1e-16] | [-1.4e-17, +5.6e-17] | [-1.4e-17, +5.6e-17] |
| mismatches of the binding term of ϱ, of η₀ | 0, 0 | 0, 0 | 0, 0 | 0, 0 | 0, 0 | 0, 0 | 0, 0 | 0, 0 |

### 4.7 W's normalisation (F6), and WPF's W at (1, D_A)

The evaluator multiplies W by qm_ = max(q₂, q₃), YQ's factor for the row's 𝔶-scale (levelM_dz.py 806–813
⟦R-WPH: CSH is at 806⟧, 830–835, 2557), and S_F by the same factor (2542). Its LSUP (2265) is formed before the loop
over the 𝔶-scale s_ (2539). On every rule row the records carry s_ = 1, where log₁₀ qm_ is −1.389 in (1, D_A), −1.520 in
(2, D*), −1.639 in (1, D*) and −1.270 in (2, D_A) (record field 26, read). WPF's interim report (repository md5
3aeb1e5c, lines 61, 134–135, 552 of that file; ⟦R-WPH: the coordinator's bf5932cc is the scratch copy of the same text,
where these lines are others⟧) reproduced LSUP's node maximum exactly, read qm_ as "the ν⁻² terms of 6314" and left it
out of W. Its revision of 2026-12-11 (958e18bf, lines 29–30, 64–65, 138–140, 557–559 and §4.1a at 599–610) withdraws
that reading: qm_ is the leaf factor C_(E,0)(𝔶)/C_(E,0)(1,1) and part of W, and PORT-B's face constants carry C_(E,0)(𝔶)
themselves. That is the normalisation in which H reproduces the records. The first table measures what the interim
reading would have done.

`wnorm.py` reruns H on the records' rows (c_r = 1) with W divided by qm_ and S_F, S_M as recorded. Each variant is run
at the rows' own splits and again with every row swept over the fifteen splits; the two agree in every case. Computed,
every input FLOAT. The evaluator's per-θ optimum over s_b, ϑ₂, r and 𝔵 is not redone, so a pin here is the best of the
records' rows, not a re-optimised pin.

| case | ε̄ set by at the rule row; log₁₀(ε_cl/ε_*) (field 12) | pins ϱ_t / f as recorded (rule row) | with W/qm_ (rule row) | change of f's pin |
|---|---|---|---|---|
| (1, D_A) | closing; −0.011 | −20.47 / −20.62 (θ 0.6875) | −21.61 / −21.96 (θ 0.625) | −1.34 |
| (2, D*) | ε_*; +1.000 | −24.70 / −24.70 (θ 0.875); printed row −24.66 / −24.70 | −26.22 / −26.22 (θ 0.875); admissible rule −26.18 / −26.22 (θ 0.8125) | −1.52 |
| (1, D*) | ε_*; +0.716 | −27.53 / −27.70 (θ 0.75) | −29.17 / −29.34 (θ 0.75) | −1.64 |
| (2, D_A) | closing; −0.009 | −19.41 / −19.53 (θ 0.75) | −20.31 / −20.78 (θ 0.6875) | −1.25 |

So ε_* binds in D*, and in D_A the closing binds by 0.009 to 0.011 decades only. A change of W's normalisation by qm_
moves every f pin by 1.25 to 1.64 decades, many times the gaps ϱ − f the appendix prints (0.039 to 0.169 decades,
P-APPC2 1364–1365). With WPF's revision W carries C_(E,0)(𝔶), as the evaluator's does; H still needs S_F and S_M
formed with the same 𝔶 (the evaluator's carry qm_, 2542), which is for WP-G to state when it delivers them.

**What WPF's W does to the (1, D_A) margins.** WPF measured W at the (1, D_A) rule row's leaf (𝔰₁ = 1.16365·10⁻⁴, the
record's θ = 0.6875 row; WPF.md 582, 646): in the record's normalisation, log₁₀ W is 11.297089 in the record,
[11.346979, 11.347022] for the text's W on stub letters (+0.0499), and 11.928498 with PORT-B's proved letter-free parts
in place of the stub (+0.6314; an upper bound, letters still stub; WPF.md 610–616). `wnorm.py` reruns that row alone
with W raised by each, the evaluator's other inputs kept, and asks H whether the printed pins (−20.47, −20.62) are
still met (`provisional`). Computed, every input FLOAT:

| W at the (1, D_A) rule row | ε̄ set by | pins ϱ_t / f | printed pins met | slack in ϱ_t, f (decades) | A1 at the targets |
|---|---|---|---|---|---|
| the record's | closing | −20.47 / −20.62 | yes | +0.0022, +0.0025 | all seven hold |
| × 10^0.0499 (text W, stub letters) | ε_* | −20.51 / −20.66 | no | −0.0366, −0.0363 | all seven hold |
| × 10^0.6314 (text W, proved letter-free parts) | ε_* | −21.09 / −21.24 | no | −0.6181, −0.6178 | all seven hold |

The best split stays 0.99 in both. Since the closing binds by only 0.011 decades in D_A, almost all of a rise in W
passes into the targets: 0.6314 decades of W cost 0.618 decades of each target. The printed (1, D_A) pins are therefore
not met by the text's W even on stub letters, by 0.036 decades, and with the proved letter-free parts by 0.618 decades
(FLOAT: every other input is the evaluator's, and the letters are the stub's). This is a re-pin, not a failure: the
targets fall and A1 still holds at them, and SCOPE-R D1 leaves the choice between re-pinning and holding provisional
pins to the coordinator. On the rule row alone; other rows need W measured at their own leaves, and the row the rule
picks may change (with the +0.0499 applied to every row as if uniform, the rule moves to θ = 0.625 and the pins become
−20.27 / −20.63).

⟦R-WPH, FLOAT: what the lowered ϱ pin does to the production's margin (PREFLIGHT §8). The element targets are
ϱ_ij = ϱ_t/(2𝒢^ϱ_ij) with 𝒢^ϱ_ij formed with 1 in place of μ on the element's chart (P-APPC2 1216–1222), so they
move one for one with the pin: 0.62 decades here, the pin's fall. From the present pin, element (2,1)'s margin over
the expected B₃ ≈ 1.2·10⁻²⁴ goes from 1.26 to 0.64 (PREFLIGHT's line for −21.09), 0.37 after R-PHI-C's allowance of
up to 0.27. PREFLIGHT's 0.78 is at RC7cr's rule row (θ 0.75, 𝔵 0.17, ϱ_t −20.94121, the text's faces and C7's
changes), a leaf where W was not measured; if the same 0.618 passed there, the pin would be −21.56 and the margin
0.17 (0.15 if the whole 0.6314 passed), and with the allowance −0.10 to −0.12: the expected own part would then
exceed ϱ_21. The p = 52 floor keeps about one decade (1.86 → 1.25, 0.98 with the allowance).⟧

### 4.8 Differences and findings

Every difference between H and the records is in §4.2's tables: signed, at most 1.4·10⁻¹⁴ decades as compared
and 1.07·10⁻¹⁴ when the comparison is exact, and then the evaluator's float rounding ⟦R-WPH: corrected;
§4.2⟧. None moves a row or a pin. The findings are:

| # | finding | size | attributed to |
|---|---|---|---|
| F1 | The evaluator's 𝔰₁ does not satisfy the 𝔵 condition of eq:tl5-hfxi-x (87:9969–9970), (5/8)𝔰₁K₃/(1 − 𝔰₁) ≤ 𝔵^z, exactly, on rows it records: at c_r = 1, θ = 0.875 and 1 in (1, D_A); 0.5, 0.6875, 0.75, 0.875 and 1 in (2, D*), the optimum among them; 0.6875 in (1, D*); 0.625, 0.875 and 1 in (2, D_A). It forms 𝔰₁ = 𝔵/(0.625K₃ + 𝔵) in floats (levelM_dz.py 2498), above the exact value on every such row, and then accepts the least grid 𝔵 at least xa − 10⁻¹⁵ (2513); ⟦R-WPH: the tolerance admits the grid point on 15 of the 18 rows at both c_r; on 3 the float xa (2507) equals it⟧. No printed row is affected. Lowering 𝔰₁ to the boundary moves no pin (§4.5). | excess 2·10⁻¹⁸ to 1.3·10⁻¹⁶ in 𝔵; replacing 𝔰₁ by `s1_choice` at 12 digits changes it by at most 4.0·10⁻¹² (relative) and log₁₀ f, log₁₀ ϱ by at most 1.7·10⁻¹²; no pin moves | the evaluator |
| F2 | R-PREFLIGHT's fl2(v) = ⌊100v + 10⁻⁹⌋/100 (R-PREFLIGHT 412) rounds a value within 10⁻¹¹ decades below a grid point up to that point, which is the wrong side for a target that must be a lower bound. H uses the exact floor. It does not act here: every rule-row and same-floor pin clears its grid point by at least 5.29·10⁻⁴ decades, and every row's by 1.5·10⁻⁴ ⟦R-WPH: "5.3·10⁻⁴" was the measured 5.290·10⁻⁴ rounded up⟧. | 10⁻¹¹ decades; no pin affected | R-PREFLIGHT (the review's procedure) |
| F3 | P-APPC2 1231–1234 defines the targets as "one tenth of the bound that its closing needs", but the bound depends on how the closing's budget is split, and the appendix does not state the split: what sp divides, the 1/10 margin with √0.9 in ε_*, δ^Ξ = ε̄, the shares 1/2, 1/4, 1/4 of 𝔰₁, η₀ ≤ 𝔰₁/2 and the halves of r. These are S-RIG's (74–83) and the evaluator's (2566–2586). H takes them as an explicit policy (§2.4). | the pins depend on it at the level of the whole budget | the appendix |
| F4 | SCOPE-R row M5 (194) says δ_w's budget runs "through the split sp". In the chain δ^Ξ = ε̄ in full, not a share of it, and sp splits ε̄ between f and ϱ only (§1.3). | wording | SCOPE-R |
| F5 | The chain gives 𝔰_*^ℵ ≤ 𝔰₁ at the bounds, with equality possible if every budget is tight at once; the theorem needs strict inequality (87:11991). At the targets it is strict with room (𝔰_*/𝔰₁ ≤ 0.517 (0.737–0.739 at the bounds) at the four rule rows). H checks it strictly at both. | none on these rows | the chain (S-RIG), a remark |
| F6 | W's normalisation, between the evaluator and WP-F's interim report; **withdrawn on WP-F's side by its revision of 2026-12-11.** The evaluator's ε_* uses lsupW = LSUP[xl] + ln qm_ (levelM_dz.py 2557), where qm_ = max(q₂, q₃) is YQ's factor for the row's 𝔶-scale s_ (830–835), q_r = (C2(RK(r), 𝔶₀, 𝔶₁)/C2(RK(r), 1, 1))^(1/2) (806–813); the same qm_ multiplies S_F (2542). LSUP (2265) is formed before the loop over s_ (2539), so the 𝔶-scale reaches W only through qm_. H reproduces the records only with W in that normalisation. WPF's interim report (repository md5 3aeb1e5c, lines 61, 134–135, 552 of that file; its scratch copy, bf5932cc in S/reader/reports, has the same text on other lines ⟦R-WPH⟧) read qm_ as "the ν⁻² terms of 6314" and left it out of W; in the code it is a factor, and the ν⁻² terms enter the chain separately as 𝔰₁/L_ϱ and 𝔰₁/L_η (2576 and 2574 ⟦R-WPH: not 2575–2577⟧). WPF's revision (958e18bf, the file now committed, lines 29–30, 64–65, 138–140, 557–559, §4.1a 599–610; ⟦R-WPH: the coordinator's 3e81208d is its scratch copy, same text on other lines⟧) corrects this: qm_ = C_(E,0)(𝔶)/C_(E,0)(1,1) is part of W, and PORT-B's face constants carry C_(E,0)(𝔶) themselves. What remains is the interface rule: S_F and S_M must be formed with the same 𝔶 (§6 item 2). | had W been taken without qm_ beside the evaluator's S_F and S_M (computed, FLOAT, on the records' rows): f's pin −1.34, −1.52, −1.64, −1.25 decades in (1, D_A), (2, D*), (1, D*), (2, D_A) (§4.7) | WP-F's interim report, corrected by WP-F; H's measurement confirms that the corrected normalisation is the one the records need |
| N1 | None of the chain's names (R₀, r_M0, L_η, R_ϱ, r_Mϱ, L_ϱ, 𝒞_ϱε, c_εM, c_r, r, sp, ε̄) occurs in chapter 87; §1.2 identifies each as a coefficient of a quantity the text defines. P-APPC2 1358–1359 says it uses "the evaluation's names where the text has none". | – | the text and appendix, a note |
| N2 | ε_M in its base form (87:4994) has a term in ϱ²; from index s on (5847, 6312, 7199) it is ϱη₀ times one integral, the form H and the evaluator use. | – | a note on the text |
| N3 | The c_r = 0.1 rows are a hypothetical of the evaluator; A1 with the text's 𝒞_ϱε fails its margin at the bounds in (1, D_A) and (2, D_A) (4AB ≤ 0.10037 there, against 1/10). | – | the evaluator, a note |

## 5. Costs for the proved run

All figures are process time (CPU-seconds), measured with `ev/cpu.py` and `ev/cpu2.py` (getrusage of the child) or
`time.process_time`, on this container while production, the reference solve and four other builders held the cores
(load average 8–9). Every job ran at nice 19, single-threaded, one at a time. Peak memory is the child's ru_maxrss and,
for the 2026-12-11 runs, VmHWM polled from /proc every 2 s, with the child killed above 2.5 GB (never triggered).

H itself (`cost.py`, on two validation cases, each swept over r ∈ {10⁻³, 3·10⁻³} and the evaluator's fifteen splits,
7 × 2 × 15 = 210 rows; run of 2026-12-11):

| case | chain alone | chain, A1 at bounds and targets, rule | the same at 128 bits | whole job |
|---|---|---|---|---|
| (1, D_A), c_r = 1 | 0.0008 s/row | 0.0024 s/row | 0.0018 s/row | 1.1 s CPU, 25 MB peak |
| (2, D*), c_r = 1 | 0.0009 s/row | 0.0024 s/row | 0.0018 s/row | 1.1 s CPU, 25 MB peak |

⟦R-WPH: `cost.log` of that run has 0.0026 s/row for (2, D*) and 0.0020 at 128 bits in both cases; the reader's rerun
gave 0.0025 and 0.0025, and 0.0019 and 0.0017 at 128 bits (load noise; the estimates below stand).⟧

At 128 bits the rule row and both pins are the same as at 320 bits in both cases. The default stays 320; 128 is
enough for these magnitudes but has not been checked against a planted near-tie. The per-row figures of the
2026-12-06 run were 0.0037–0.0041 s/row under heavier load; the work is the same.

The sweep picks, over r × sp with the record's other choices and η₀ held at the record row's value (T5 "given"), row
θ = 0.6875, r = 10⁻³, sp = 0.99 in (1, D_A), the record's rule row, and θ = 0.875, r = 10⁻³, sp = 0.9 in (2, D*),
the split P-APPC2 1361–1362 gives for the rule's optimum. (computed; with T5 "given" η₀ does not follow r, so this is
a consistency check, not a reproduction of the evaluator's sweep.)

The other short jobs: `h_selftest.py` 1.0 s, `validate.py` 0.3 s, `validate_t5.py` 0.2 s, `wnorm.py`
5.3 s (all four cases with sweeps, and the rule-row runs of §4.7); each under 25 MB.

For the proved run:
- **On the candidate rows** (the validation's shape: per case, the seven per-θ rows, each swept over r × sp): 210
  rows, about 0.5 CPU-seconds per case at 320 bits, a few seconds for all four cases. (computed above)
- **On COMB27's whole grid**: 7 θ × 5 s_b × 6 ϑ₂ × 31 𝔵^z × 2 r × 15 sp = 195,300 rows per case at c_r = 1, about
  470 CPU-seconds per case at 320 bits and about half an hour for four cases (estimated from the per-row figure).
  `run_case` would hold about 16 kB a row, some 3.0 GB, above the 2.5 GB limit ⟦R-WPH: measured with tracemalloc on
  210 rows (16.2 kB a row retained); the 36 kB and 7 GB came from a peak that holds three result lists⟧; `run_blocked`
  (§2.7) keeps the rule row and one row per distinct pin of f under each setting of `rule_over` ⟦R-WPH: 53 and 98 of
  210 rows in the two cases measured; on a grid at most about 200 rows a decade of f's spread, tens of MB⟧.
- In either shape H is a small part of the run. The constants are the cost: each candidate row needs every upper and
  lower bound of §2.6 at its (μ, θ, s_b, 𝔵^z, ϑ₁, ϑ₂, 𝔰₁), from the other packages.

The instrumented evaluator (§4.6) is not part of the proved run. Measured for the record, one case at a time:

| case | CPU-seconds (user + sys) | peak memory | wall | date |
|---|---|---|---|---|
| (1, D_A) | 212.5 (200.3 + 12.2) | 1,056 MB (ru_maxrss) | 1,133 s | 2026-12-06 |
| (2, D*) | 360.6 (337.6 + 22.9) | 1,846 MB (ru_maxrss) | 1,920 s | 2026-12-06 |
| (1, D*) | 222.5 (219.2 + 3.2) | 1,845 MB (VmHWM and ru_maxrss) | 1,120 s | 2026-12-11 (rerun; the 2026-12-06 run was cut off by the pause) |
| (2, D_A) | 116.3 (114.3 + 2.0) | 1,056 MB (VmHWM and ru_maxrss) | 644 s | 2026-12-11 |

## 6. What is left

1. **The proved inputs** (§2.6): every upper and lower bound of the table, per candidate row. Nothing in H waits on
   anything else.
2. **W, S_F and S_M in one normalisation (F6).** WPF's revision settles W's: it carries C_(E,0)(𝔶), as the
   evaluator's does. S_F and S_M must be formed with the same 𝔶 when WP-G delivers them; a mismatch by the factor qm_
   would move f's pin by 1.25 to 1.64 decades (§4.7).
   - WPF's W with the proved letter-free parts already lowers the (1, D_A) targets by 0.618 decades on the rule row
     (FLOAT, §4.7). At those inputs the printed pins are not met there; holding them would need the proved letters
     to lower W by more than 0.6 decades. The other cases' W is not yet measured.
3. **The re-pin run.** One WPH/1 record per case:
   - each candidate row's choices, with 𝔰₁ from `s1_choice` and the proved K₃, c_*κ_m/2 and 𝔰_θ^Ξ (F1);
   - the constants per (μ, θ, s_b, 𝔵^z, ϑ₁, ϑ₂, 𝔰₁), formed with the row's own choices (§2.6);
   - the sweep over r and sp.

   `h.py run` then gives the rule row, the same-floor row, the pins, both labels, the budgets δ^Ξ and η₀ the data must
   meet, the picked row's choices and the element targets. With `provisional`, it also says whether pins set earlier
   are met (SCOPE-R D1). Which of the rule row and the same-floor row is printed is the coordinator's decision
   (R-PREFLIGHT 439–443); H gives both, and `pick` selects. A whole grid goes through `run_blocked`, which has no
   command-line entry yet: it is two lines in a driver.
4. **The budgets the data must meet.** δ_w ≤ δ^Ξ and η₀ ≤ the η₀ budget are conditions on the data. H prints them and
   does not check them.
5. **T5 against the text's own η₀.** The η₀ budget is a choice of the chain. Whether the data's η₀ meets it is WP-I's
   question. The data's η₀ is that of lem:tl5-hf-linfty (87:4485), the supremum over N₀ ∩ Q(u*, v*) of
   max(𝔰, |Ψ_C|, |D̂Ψ_C|). The instrumented runs (§4.6) test only that H forms the evaluator's η₀ budget from its
   coefficients. They say nothing about the data's η₀.
6. **c_r.** H's default is the text's c_r = 1. COMB27's rows with c_r = 0.1 are reproduced only as a hypothetical
   (`allow_cr`). A1, which uses the text's 𝒞_ϱε, fails its margin at their bounds in two cases (§4.3, N3).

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

| file | md5 | what |
|---|---|---|
| `h.py` | f9c4165b | H: arithmetic, schema, chain, A1, rule, same-floor, pins, element targets, s1_choice, run_blocked |
| `h_selftest.py` | 432052c0 | the selftests (§3) |
| `conv.py` | da36e584 | records → WPH/1 cases (T5 given) |
| `validate.py` | c774dbfa | validation against the records (§4.2–4.5) |
| `validate_t5.py` | d6e07970 | validation with T5 formed (§4.6) |
| `wnorm.py` | af3e969f | W's normalisation, and WPF's W at the (1, D_A) rule row (§4.7) |
| `cost.py` | 01991f5b | per-row cost (§5) |
| `mkreport.py` | f017d13b | §4 tables |
| `mkfinal.py` | 74e0ee1f | this report's assembly |
| `quick.sh` | f57decce | the short runs in order |
| `ev/levelM_wph.py` | 7acb7dbd | levelM_dz.py with one read-out statement after line 2593 |
| `ev/chainH3.sh` | 3b87ed20 | the instrumented runs of 2026-12-11 |
| `ev/chainH2.sh` | d148ff46 | the instrumented runs of 2026-12-06 |
| `ev/cpu.py` | 163b0410 | CPU and ru_maxrss of a child |
| `ev/cpu2.py` | 8d5560ae | the same, with VmHWM polled and a 2.5 GB cap |
| `selftest.log` | 1558b23e | output |
| `validate.log` | ff5eb7c5 | output |
| `validate_out.json` | 6eff072f | output |
| `validate_t5.log` | c05b69f3 | output |
| `validate_t5_out.json` | 97191bb5 | output |
| `wnorm.log` | e1e36e21 | output |
| `wnorm_out.json` | dfd9cf40 | output |
| `cost.log` | 0981f4af | output |
| `cpu_quick.log` | 47033ec4 | output |
| `ev/cpu.log` | fea4d0ae | output |
| `ev/runs.log` | d670f786 | output |
| `levelV_s1_4_-2.0_vq_dDK_WPH.json` | 3d9610d6 | instrumented record (§4.6) |
| `levelV_s2_4_-1.1_vq_dDK_WPH.json` | 0159aa6d | instrumented record (§4.6) |
| `levelV_s1_4_-1.1_vq_dDK_WPH.json` | ffd31f05 | instrumented record (§4.6) |
| `levelV_s2_4_-2.0_vq_dDK_WPH.json` | c7c6eec0 | instrumented record (§4.6) |
| `src/levelM_dz.py` | 38c26247 | copy of COMB27's evaluator |
| `rec/levelV_s1_4_-2.0_vq_dDK_XSC.json` | 957e33e6 | COMB27's record, copied |
| `rec/levelV_s2_4_-2.0_vq_dDK_XSC.json` | 78a135c4 | COMB27's record, copied |
| `rec/levelV_s1_4_-1.1_vq_dDK_XSC.json` | cd280b4c | COMB27's record, copied |
| `rec/levelV_s2_4_-1.1_vq_dDK_XSC.json` | 69c73bb4 | COMB27's record, copied |
| `NOTES.md` | a69f4558 | working notes |

The case files are in `S/wph/cases/` (`<tag>_cr<c>.json`, T5 given; `<tag>_form_cr<c>.json`, T5 formed). The 2026-12-06
logs, and the files changed on 2026-12-11 as they were before, are in `S/wph/run1/`.
