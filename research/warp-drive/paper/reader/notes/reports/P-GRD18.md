# P-GRD18: writer's report (sec:tl5-hfr; the recovery's factor split between T and the rotations, at p and on the faces)

Writer's report as handed back (saved here by the coordinator). Lever D holds in a corrected form and is drafted at both
levels. It is not ‖𝒲_p‖ on a split vector, because no such split exists. It is a change of the weights of 𝒳_p, plus a
second site that needs no weights: the recovery at the face points. No optional item beyond that was found cheap and
fully provable.

**File:** research/warp-drive/paper/reader/proofs/P-GRD18.md, md5 b1c1748044d019b0d28efab88d9586ae, 580 lines, copied
once.
- Base: HEAD 884de114, chapter md5 e4e83684, 8228 lines.
- Layout: chapter text 1–358 (16 labels), Placement 359–382, Comparison 383–560, crosswalk rows 561–580.
- Assembled numbering:
  - Section 57.33;
  - Lemmas 57.260–57.263 (rec, face, fam, low);
  - Definition 57.264;
  - Theorems 57.265 (thm:tl5-hfr4, N = 4) and 57.266 (thm:tl5-hfr, N ≥ 6);
  - Remark 57.267;
  - displays (57.184)–(57.190).
- Index letter **r**. Checked by grep: A_r, η_r, ε^r, 𝔯^r, S_F^r, 𝔰_*^r, 𝔐_r, 𝔨_rec^r, C₁^r, K_rec^r, 𝔨_T, 𝔨_R, 𝔨_tr,
  K_♯^υ and υ occur nowhere in chapter 87. Two near-clashes a reader may flag:
  - B_r occurs once as a sub-word, ℒ^(B_r);
  - the proof-local ξ₀ and ξ₁ also occur at 87:2703–3786 with another meaning.
- Drafts are in scratchpad/reader/pgrd18/: src.md, rest.md, ptr.txt, tools/ (adds reflow.py), num/spot.py, num/cond.py,
  num/gains.py, and tree/. No handoff note was needed.

## 1. Lever D: scoped, corrected, proved

**The exact norm of 𝒲_p** (𝔥 = 0; 𝒞, 𝓡̂ and 𝔣 kept apart):
- Take the leaf frame as the eigenframe of M, with λ₁ = λ_M ≤ λ₂ ≤ λ₃ and row norms ρ_j = λ_j^(−½).
- Then ‖𝒲_p‖² is the largest root Λ of |T|⁻²/(Λ − |T|⁻²) + Σ_j ρ_j²/(Λ − ρ_j²) = 1, and 2K_rec² < ‖𝒲_p‖² ≤ K_rec^r(0)²,
  with equality iff λ₁ = λ₂ = λ₃.
- Given |T| and λ_M alone the exact value is K_rec^r(0)² = |T|⁻² + 2λ_M⁻¹ + (|T|⁻⁴ − |T|⁻²λ_M⁻¹ + 4λ_M⁻²)^½. Where |T|⁻¹
  leads this is ≈ 2|T|⁻² + 1.5λ_M⁻¹.
- The coordinator's heuristic max(2K_rec², K_rec² + |T|⁻² + 3λ_M⁻¹) is a valid bound but larger: 2.231 against 2.127 in
  units of |T|⁻² at r = 0.278. The form with Σρ_j² bounds ‖𝒲_p‖² but not K_rec^r(0)².
- Using λ₂ and λ₃ would gain at most about 0.01 decades at the measured points.

**With 𝔥, H^11, 𝒞 and 𝓡̂ handled as in lem:tl5-hfz-rec:**
- 𝔨_tr² := (1 + 𝔥/√2)/(1 − 𝔥)², 𝔨_T(υ)² := 𝔨_♯² − 3(1 − υ)𝔨_tr², 𝔨_R(υ)² := 𝔨_♯² + (υ⁻¹ − 1)𝔨_tr². At 𝔥 = 0 these are 2 +
  3υ and 4 + υ⁻¹, and both equal 𝔨_♯² at υ = 1.
- The bound through X is (𝔨_T²X_T + 𝔨_R²X_R)^½ for every υ > 0. X_T is the part of X through T (it holds the entry
  (0,0)); X_R is the part through the rotations (the entries (j,j)).
- On unweighted vectors the factor is K_rec^r := min_υ max(𝔨_T|T|⁻¹, 𝔨_Rλ_M^(−½)) ≤ 𝔨_♯K_rec, given as an explicit
  larger root in |T|, λ_M and 𝔥.
- K_rec^r/(𝔨_♯K_rec) lies in [(2/5)^½, 1] where T leads and in [(4/5)^½, 1] where the rotations lead.

**The kinds split the scalar bound, not the vector.** They are parts of the face-integrand bounds, joined by Minkowski's
inequality and by the suprema. So v = v₁ + v₂₃ does not exist. The form in which the lever applies:
- the face inequality yields X_T and X_R as the squares of Ã₀ and of the Ã_j;
- any weight pair dominating the recovery's form may go into 𝒳_p, and (𝔨_T(υ), 𝔨_R(υ)) is that set;
- one υ serves all three kinds: kind 1 takes K_♯^υ ≥ K_rec^r, kind 2 takes 𝔨_Γ^υ, kind 3 takes 𝔞_𝔄^υ.
- A υ per kind needs a two-track face lemma. The variant that drops kind 1's joint bound loses: 0.81 against 0.65.

**Sites:**
- At p, taken at both levels: 𝔨_rec^(·,k) (87:7959–7962) and 𝔨_rec^n(B) (87:8108).
- At the face points, taken at both levels: k₁^D = 𝔨_♯K_rec (87:6650) and k₁^(j,ν′,p) (87:6649), in 𝔩_D, 𝔩_J and the M_g
  bounds. The recovery there acts on unweighted families, so K_rec^r replaces 𝔨_♯K_rec. This lowers every C₁(𝔚),
  including the one-word ceiling C₁ and kind 1 of C₁^k and C₁^k(ΓB).
- Not taken (unweighted, lead nowhere in G0s): the level-6 parts with ϱ and η₀ (87:8126), the products, and 𝔩(𝔙₂).
- No recovery, so not sites: C_S and C_P⁰.

**What was proved:**
- **lem:tl5-hfr-rec**: (a) the identities at υ = 1, the closed form of K_rec^r and K_rec^r ≤ 𝔨_♯K_rec; (b) the split
  bound eq:tl5-hfr-rec, which at υ = 1 is eq:tl5-hfk-rec; (c) eq:tl5-hfz-rec with K_rec^r in place of 𝔨_♯K_rec.
- **lem:tl5-hfr-face**: the M_g bounds, eq:tl5-hfp-words and the first-order step with K_rec^r, giving C₁^r(𝔚) ≤ C₁^l(𝔚).
- **lem:tl5-hfr-fam**: lem:tl5-hfk-fam and lem:tl5-hfn-fam with the split weights, giving C₁^υ(ΓB). At υ = 1, C₁^υ(ΓB) ≤
  𝔨_♯C₁^k(ΓB).
- **lem:tl5-hfr-low** (N ≥ 6, υ ∈ [1/7, 7]): 𝔐_r^(m) replaces k₁𝔐_p^(m) in the part with ℰ_g. The old parts with ϱ and
  η₀ are kept, which is proved valid on that range.
- **def:tl5-hfr-constants**, **thm:tl5-hfr4** (N = 4) and **thm:tl5-hfr** (N ≥ 6).

## 2. Containment, checks, crosswalk

**Labels (16):** sec:tl5-hfr, lem:tl5-hfr-rec, eq:tl5-hfr-rec, lem:tl5-hfr-face, lem:tl5-hfr-fam, eq:tl5-hfr-fam,
lem:tl5-hfr-low, eq:tl5-hfr-low, def:tl5-hfr-constants, eq:tl5-hfr-krec, eq:tl5-hfr-constants, thm:tl5-hfr4,
eq:tl5-hfr-closing4, thm:tl5-hfr, eq:tl5-hfr-closing, rem:tl5-hfr-what.

**Containment:**
- At υ ≡ 1:
  - 𝔨_rec^r ≤ 𝔨_rec^k; 𝔨_rec^(ϱ,r) and 𝔨_rec^(0,r) equal the k ones;
  - 𝔐_r ≤ 𝔐_n;
  - C₁^r(𝔚) ≤ C₁^l(𝔚) always.
- Hence each index-r constant is at most its index-k or index-n counterpart, Y_r ≤ Y_k or Y_n, and 𝔰_*^r ≤ the old 𝔰_*.
  The hypotheses of thm:tl5-hfk and thm:tl5-hfn imply those of the new theorems.
- No earlier text is edited, so the present closing conditions stay valid.
- The new constants enter both 𝔰_* and the closing condition: through C_P^v, 𝔎, 𝔎^D and S_F at N = 4, and through
  C_(∞,μ)^(m) at N ≥ 6.
- For υ ≢ 1 nothing is claimed smaller than before; the theorems hold with their own constants.

**Checks** (fresh scratch tree, section merged):
- `lint.py --chapters`: 62 files, 5368 labels, 0 hits.
- `assemble.py --check`: 0 problems.
- In-memory check: `[] 0`.
- Numbering: 0 of 5352 existing numbers change; 16 are added.
- Lines: chapter text ≤ 120 characters, also resolved; notes ≤ 121; no forbidden line starts; no file or program names
  in the chapter text.
- Crosswalk: 517 rows in order, ASCII.
- Pointer line (114 characters, 109 resolved): "[[sec:tl5-hfr]] splits the factor of the recovery between T and the
  rotations ([[thm:tl5-hfr4]], [[thm:tl5-hfr]])."

**Spot checks** (nice 19, all computed):
- the bound of lem:tl5-hfr-rec (b) holds on 20,000 random frames with 𝔥 ≤ 1/2 (largest ratio 0.90);
- it is attained at 𝔥 = 0 (adversarial ratio 1 − 3·10⁻¹⁴);
- the closed form matches the numerical minimum;
- ‖𝒲_p‖ equals the secular root to 10⁻¹³ and never exceeds K_rec^r(0);
- the υ-range conditions hold with margin.

**Crosswalk rows** (P-GRD18.md@PENDING:<line>): sec:tl5-hfr 1, lem:tl5-hfr-rec 23, eq:tl5-hfr-rec 45, lem:tl5-hfr-face
93, lem:tl5-hfr-fam 141, eq:tl5-hfr-fam 153, lem:tl5-hfr-low 183, eq:tl5-hfr-low 189, def:tl5-hfr-constants 227,
eq:tl5-hfr-krec 238, eq:tl5-hfr-constants 258, thm:tl5-hfr4 260, eq:tl5-hfr-closing4 265, thm:tl5-hfr 299,
eq:tl5-hfr-closing 304, rem:tl5-hfr-what 327.

## 3. Deduced gains: upper figures, every supremum at one point

Order: seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*.

- **The ratio r = λ_M^(−½)/|T|⁻¹ at p.**
  - Level 6: 0.277 / 0.276 / 0.616 / 0.519, from ω(p) in G0s §G0s.2 item 3, assuming T leads there.
  - Level 4: 0.346 / 0.367 / 0.549 / 0.552 (G0q §G0q.2 item 2).
- **Site at p, kind 1, upper:**
  - level 6: falls 0.186 / 0.186 / 0.122 / 0.146;
  - level 4: falls 0.178 / 0.175 / 0.139 / 0.138;
  - this assumes kind 3 falls no more than kind 2, as G0s's code treats it; otherwise the ceiling is 0.199.
- **Site at p with one υ (an estimate, not a bound):**
  - model: kind 1 at 0.70 of K_rec C₁^l, kinds 2 and 3 taking 𝔨_Γ^υ;
  - level 6: 0.132 / 0.133 / 0.081 / 0.098 (υ ≈ 1/7, 1/7, 0.28, 0.18);
  - level 4: 0.115 / 0.109 / 0.087 / 0.086.
- **Site at the faces:**
  - per-point factor at the G0q face ratios (level 4, P-GRD14 optimum): at the median, falls of 0.195 / 0.195 / 0.177 /
    0.178;
  - in D_A, falls of 0.170–0.198 at every face point;
  - this applies only to the k₁-carried share of each C₁(𝔚), which is not reported; the ceiling is 0.199.
- **Through the theorems:**
  - Level 6 answers one for one. The upper figure is 0.385 / 0.385 / 0.321 / 0.345, capped by C_P⁰ (0.637 / 0.837 /
    0.587 / 0.908 below). C₁, which sits 0.40–0.45 below the entry, falls at the faces too.
  - Level 4: the upper figure is 0.377 / 0.374 / 0.338 / 0.337, capped by C_P⁰ (0.45 / 0.63 / 0.42 / 0.89). Both 𝔰_* and
    the closing move.

## 4. What the evaluator should measure

- **At the level-6 operative points and the level-4 𝔰_* supremum:**
  - |T|⁻¹ and λ_M^(−½), and which leads;
  - K_rec^r/(𝔨_♯K_rec);
  - the shares of kinds 1, 2 and 3 in C₁^k(ΓB) and C₁^k;
  - the best υ on a grid (1/7 … 1 at level 6, from 0.05 at level 4);
  - optionally λ₂ and λ₃.
- **At the face points:**
  - K_rec^r(q)/(𝔨_♯K_rec(q)) where the suprema of the C₁^(U,l), C₁^(D,l) and C₁^(J,l) integrands sit;
  - the share of those integrands carried by k₁^D and by the 𝔨_♯K_rec part of k₁^p, at both levels.
- **The new targets:** the fall of the one-word C₁ and what binds next.
- **Check:** with υ ≡ 1 and 𝔨_♯K_rec at the faces, the code should reproduce G0s.

## 5. Left open

- A υ per kind, and the exact eigenvalue norm with λ₂ and λ₃. Both need the face inequality restated in more components.
- K_rec^r at the unweighted sites not taken.
- C_P⁰ is untouched.
- At level 4, a small υ can raise 𝔨_rec^(ϱ,r): 𝔨_Γ^υ exceeds 𝔨_♯𝔨_Γ below υ = 2r². Check this against ϱ there.

No repository file other than proofs/P-GRD18.md was written; nothing was committed; PID 11454 was not touched.
