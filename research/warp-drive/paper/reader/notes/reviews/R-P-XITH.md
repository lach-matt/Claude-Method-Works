# R-P-XITH: an independent review of proofs/P-XITH.md (lem:tl5-hfxi-theta)

**File reviewed.** research/warp-drive/paper/reader/proofs/P-XITH.md at ac6404a9 (branch ccr-af9edcf6-9a60sz), md5
7a972e36d06eb3895f4d40b35e46a93d, 329 lines. Its parts are:
- the chapter text, P:1–162, with P:163 blank (1 label);
- the Placement, P:164–267, with the new texts of items 2, 3 and 4 at P:199–216, P:225–230 and P:240–241;
- the Check against the theorems with index Θ, P:269–319;
- the crosswalk rows, P:321–329.

The writer's report is notes/reports/P-XITH.md. R-P-GRD23 gives the form of this reading. R-P-RIG0 and R-P-GRD23 are
the reviews of the two sections the lemma joins, sec:tl5-hfxi and sec:tl5-hftheta. Citations are P:n for the proof
file, 87:n for the chapter at HEAD and M:n for the merged chapter.

**Base.** chapters/87-ten-l5.md, md5 bd58f9c6cc528987e4e9cf78a1e59b6f, 10,292 lines. It is the same at 50f7165b (the
base the Placement names) and at ac6404a9 (HEAD).

**Verdict: CONFIRMED WITH THE FIXED COPY.** 0 Major, 0 minor, 3 nits.
- **(a) is right.** In the proofs of thm:tl5-hftheta4 and thm:tl5-hftheta, and of what they cite, the numbers 𝔵^z, 𝔵^ψ
  and 𝔵^ψ_q enter only as bounds of products, as absorption factors solved with a number below 1, in the induction of
  lem:tl5-hftheta-rec, in one identity, in the persistence through 𝔵^z < 1, and in the last claims at 𝔰₁^v. Each of the
  first five survives replacement by any upper bound below 1, and the last is not used for existence (§2).
- **No step uses the m1 comparisons at 𝔰₁ ≠ 𝔰₁^v.** In the proofs of the two theorems (87:9797–9871), 1/6 occurs
  once, in the last claims at 𝔰₁^v (87:9843). Neither 1/16 nor C₁^z ≤ C₁^x occurs there. The one use of 𝔰₁^v ≤ 1/16
  in the bounds (87:6655) only puts 𝔥 below 1 for lem:tl5-hfz-rec (§2).
- **(b) is right**, with its arithmetic, the cap and the inclusion of every 𝔰₁^Ξ (§3).
- **(c) and (d) are right** (§4, §5).
- **(e), (f) and (g) are right**, the range υ ∈ [1/7, 7] of lem:tl5-hfr-low included, for every 𝔥 < 1 (§6).
- **What the writer leaves unstated is rightly left unstated.** Nothing is claimed that is not proved, and nothing the
  evaluation needs is missing (§7).
- **The Placement merges as stated.** The merged chapter has the writer's md5, the label maps differ in the two stated
  entries, and every check passes. lem:tl5-hfxi-residual, def:tl5-hfxi-terms and both residual sentences are untouched
  (§1, §8).
- **The nits.**
  - n1 (notes): the factor 32k₃^Ξ/(8 + 5k₃^Ξ) exceeds 1 only for k₃^Ξ > 8/27.
  - n2 (chapter text): at a free 𝔰₁, 𝔵^ψ ≤ 𝔵^ψ_q is cited from the statement of lem:tl5-hfpsi-point, whose setting is
    𝔰₁^v; the exact route is its proof, as lem:tl5-hfxi-thresholds' proof says.
  - n3 (Placement): item 5's line positions and count assume item 4.
- **The optional pointer line: apply it** (§8).
- A tested fixed copy applies all three. The chapter text keeps its 162 lines and P:1–245 keep their lines, so no
  crosswalk line moves.

## 1. Mechanics

There are two scratch trees. The first is a git worktree at ac6404a9 (detached), in which the writer's text was merged
and tested; it is removed at the end. The second is `git archive HEAD` of paper/reader, in which the fixed copy was
merged and tested. The Placement is applied by my own merge script,
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpxith/tools/merge.py.
It reads the lemma (P:1–162) and the old and new texts of items 2–4 from the proof file by their line ranges, checks
that each old text occurs exactly once in the chapter, and applies the items from the bottom up.

- **Placement.**
  - Item 1: "in every interval that contains these. ∎" occurs once, at 87:10273. A blank line and the first line of
    rem:tl5-hfxi-what (87:10275) follow it.
  - Item 2's 13 old lines occur once, at 87:9898–9910. The new text has 18 lines, M:9899–9916: the first two old lines
    become three, the ten old lines 87:9900–9909 are M:9902–9911 byte for byte, and the last old line becomes five.
  - Item 3's old line occurs once, at 87:10283. The new text is six lines, M:10452–10457, and the last of them is the
    old line's second sentence on a line of its own. 87:10275–10282 are M:10444–10451 and 87:10284–10292 are
    M:10458–10466, byte for byte.
  - Item 4's old line occurs once, at 87:9894; the new text is M:9894–9895.
  - Everything else is carried: 87:1–9893 are M:1–9893, 87:9895–9897 are M:9896–9898, and 87:9911–10273 are
    M:9917–10279.
- **The merged chapter** has 10,466 lines and md5 4f166a4b2b2cbeb53cdce1b3fa89129e, the writer's. The section is at
  M:9897–10466, the lemma at M:10281–10442 and the remark at M:10444–10466, as item 5 states.
- **Label map.** My dump of the assembler's map (scratchpad/rpxith/tools/labelmap.py) gives 5,439 labels at HEAD and
  5,440 merged. The two differ in exactly two entries: lem:tl5-hfxi-theta is new, as Lemma 57.305, and
  rem:tl5-hfxi-what moves from Remark 57.305 to Remark 57.306. Section 57.38 and every display keep their numbers; the
  last display is (57.218).
- **Checks of the writer's merge.**
  - `python3 lint.py --chapters`: 62 files, 5,440 labels, 0 hits;
  - `python3 assemble.py --check`: 0 problems;
  - the in-memory check (the assembled text linted in memory, nothing written): `[] 0`.
  - Plain assemble.py was never run.
- **Widths**, raw and with the labels resolved (my own scratchpad/rpxith/tools/widths.py).
  - The lemma: at most 120 raw and 120 resolved (M:10286, which is P:6).
  - Item 2: at most 120 except M:9908, which is the kept old line 87:9906 (121 raw, 108 resolved). Resolved, at most
    120 (M:9902, the kept old line 87:9900). The three new opening lines are at most 100, and the five new closing lines
    at most 116.
  - Item 3: at most 120 raw and 119 resolved (M:10455), as stated.
  - Item 4: 113 and 93 raw, 103 and 72 resolved, as stated.
  - The remark keeps four lines of 121 that are already at HEAD (87:10275, 10284, 10286, 10287); the draft does not
    touch them.
- **Form.**
  - The one label is lowercase.
  - No line of the new chapter text starts with "+ ", "- ", "* ", "> ", "#", "=" or "|".
  - The chapter text names no file or program and holds no code and no AI language. I searched it for file suffixes,
    "script", "program", "code", "file", "draft", proof-file names, "model" and tool names.
  - Its 42 distinct references all resolve: the check reports no undefined reference.
- **Crosswalk.**
  - The three rows are ASCII, with four tab-separated columns.
  - The lemma's row goes after that of lem:tl5-hfxi-choices and before that of rem:tl5-hfxi-what, in chapter order.
  - P-XITH:1 holds {#lem:tl5-hfxi-theta}.
  - The rows of sec:tl5-hfxi and rem:tl5-hfxi-what keep their present source, name and note as prefixes, byte for byte.
    Their first sources, P-RIG0.md@2a368a83:1 and :380, hold the heading {#sec:tl5-hfxi} and {#rem:tl5-hfxi-what}.
  - The second sources, P-XITH:199 and :225, are the first lines of the new texts of items 2 and 3. They hold no label,
    and cannot: the labels are not in P-XITH. That is the convention of the rows that cite a placement text as a second
    source. P-UB3.md@c781c178 and P-TRF.md@72c1d4cd in crosswalk/03-theorems.tsv row 22 and
    crosswalk/71-explicit-constants.tsv rows 2, 5, 66 and 248 each pin the first line of a new block, which holds no
    label. No finding.
  - Item 4 leaves the row of rem:tl5-hftheta-what as it is. That matches the row of rem:tl5-hfpsi-what (row 558), which
    still cites only P-GRD22 although its remark ends with a pointer line (87:9642).

## 2. Part (a): every use of an 𝔵 survives an upper bound below 1

The proofs of thm:tl5-hftheta4 and thm:tl5-hftheta (87:9812–9850, 87:9866–9871) are those of the theorems with index ψ
with 𝔰₁ in place of 𝔰₁^v and four changes. The bounds come from lem:tl5-hftheta-small (87:9727) and
lem:tl5-hftheta-rec (87:9751) under 𝔰 ≤ 𝔰₁. I held each way of the proof against these texts.

- **eq:tl5-hftheta-s1.** Its first condition is the hypothesis of (a). Its second, 𝔰₁ sup (5/8)(1 − 𝔰₁)⁻¹ k₃ < 1, is the
  right side of the first inequality of eq:tl5-hfxi-x formed with 𝔰₁. That is at most 𝔵^(z,Ξ) < 1 (P:47–48).
- **(i) and (ii), the products and the absorptions.** lem:tl5-hftheta-small (iii) bounds each product of 𝔰 with a
  constant of absorption by the exact 𝔵^z, 𝔵^ψ or 𝔵^ψ_q formed with 𝔰₁, so by the corresponding bound. Each absorption
  m ≤ ℓ + y m′, m′ ≥ 0, is solved with the bound 𝔵′ < 1 in place of y. The closures check:
  - R^Ξ := (L + 2𝔵′X)/(1 − 𝔵′) gives R^Ξ(1 − 𝔵′) = L + 2𝔵′X, that is L + 𝔵′(2X + R^Ξ) = R^Ξ;
  - 𝔰_g ≤ m + 𝔵′𝔰_g gives 𝔰_g ≤ m/(1 − 𝔵′), and t ≤ 1 + 𝔵′t gives t ≤ 1/(1 − 𝔵′), as 𝔰_g(p) and t are finite.
  Each needs only y ≤ 𝔵′ < 1. The denominators (1 − 𝔵^(z,Ξ))⁻¹, (1 − 𝔵^(ψ,Ξ))⁻¹ and (1 − 𝔵^(ψ,Ξ)_q)⁻¹ are finite and
  positive.
- **At N = 4, lem:tl5-hfpsi-point.** def:tl5-hfpsi-constants replaces the factor (1 − 𝔵^ψ)⁻¹ of its part (a) by the
  factor (1 − 𝔵^ψ_q)⁻¹ of (b). With bounds this becomes (1 − 𝔵^ψ)⁻¹ ≤ (1 − 𝔵^(ψ,Ξ)_q)⁻¹. It uses 𝔵^ψ ≤ 𝔵^ψ_q, which
  holds at any 𝔰₁ because k₃^ψ ≤ k₃^ψ(ν) at every point (87:9509) and the factor (5/8)(1 − 𝔰₁)⁻¹𝔰₁ is common; and
  𝔵^ψ_q ≤ 𝔵^(ψ,Ξ)_q (P:50). The draft cites the statement of the lemma for the first inequality (n2).
- **(iii), the induction of lem:tl5-hftheta-rec.** The step (87:9767–9771) applies lem:tl5-hfpsi-nl with X := X^Θ and
  w_C P in place of its P. It gives (1 − 𝔰₁)⁻¹|𝔑′_C| ≤ 𝔵^ψ μ^(−(|C|+1)/2)(2𝒥_g + X^Θ) + 𝔵^z w_C P with the exact 𝔵's.
  The factors are nonnegative, so the bounds may replace them.
  - The fixed points: (1 − 𝔵^(ψ,Ξ))X^(Θ,Ξ) = k₁^D𝒟_g + (k₁^(j,μ,p) − k₁^D + 2𝔵^(ψ,Ξ))𝒥_g, and
    (1 − 𝔵^(z,Ξ))P^Ξ = k₂^zϱ(p).
  - The linear part, at most μ^(−(|C|+1)/2)(k₁^D𝒟_g + (k₁^(j,μ,p) − k₁^D)𝒥_g) + w_C k₂^zϱ(p), plus the nonlinear terms
    is then exactly μ^(−(|C|+1)/2)X^(Θ,Ξ) + w_C P^Ξ. The induction closes.
  - The same holds in the form with k₁^(D,r) and k₁^r.
  - No order between 𝔵^(ψ,Ξ) and 𝔵^(z,Ξ) is needed. The record's "𝔵^ψ ≤ 𝔵^z < 1" (87:9771) only keeps 1 − 𝔵^ψ positive,
    which 𝔵^(ψ,Ξ) < 1 does directly.
- **(iv), the identity.** For every x < 1, 2𝒥_g + (k₁^D𝒟_g + (k₁^p − k₁^D + 2x)𝒥_g)/(1 − x) equals
  (k₁^D𝒟_g + (k₁^p − k₁^D + 2)𝒥_g)/(1 − x). This is the identity of 87:9826 at x = 𝔵^(ψ,Ξ). thm:tl5-hftheta takes this
  change from the proof of thm:tl5-hftheta4 (87:9868–9869), so naming that proof covers both.
- **The parts with ϱ.** They keep 𝔵^z, which becomes 𝔵^(z,Ξ) through P^Ξ. The products with ϱ are at most 𝔰₁ k₂^z ϱ
  under 𝔰 ≤ 𝔰₁, with no 𝔵.
- **(v), the persistence.** At level four it uses a bound of |D̂²Ψ_B| by a constant times 𝒥₁ + ϱ, which needs only the
  exact 𝔵^z < 1 (87:9835–9840). That holds, as 𝔵^z ≤ 𝔵^(z,Ξ) < 1. No constant of the theorem is formed from that bound.
- **(vi), the last claims.** They compare the exact constants at 𝔰₁ = 𝔰₁^v and are not used for existence. They stand as
  stated, and (d) is their form with bounds.
- **Step 1.** It uses η₀ < 𝔰₁ and 𝔰_*^Θ < 𝔰₁ with the constants of (a), and then 𝔰₁ ≤ c_*κ_m/2 and 𝔰₁ ≤ 𝔰_(θ,Θ). After
  that it uses 𝔰₁ ≤ 𝔰_♭ ≤ 1/8 for |H| ≤ 1/8 (87:9816–9820, 87:9836).
- **The m1 comparisons.** lem:tl5-hftheta-small excepts them in its statement, and its proof (87:9747–9749) uses the
  properties 𝔰₁^v ≤ 1/16, 𝔵 ≤ 1/4 and 𝔵^z ≤ 1/6 only in comparisons.
  - In the proofs of the two theorems (87:9797–9871), 1/6 occurs once: in the last claims, "𝔵^z ≤ 1/6 by
    [[lem:tl5-hfz-abs]]" at 87:9843, at the exact 𝔰₁^v.
  - Neither 1/16 nor C₁^z ≤ C₁^x occurs there. C₁^z ≤ C₁^x is stated at 87:6704, as a last claim of lem:tl5-hfz-c1.
  - In the bounds, 87:6655 uses 𝔰₁^v ≤ 1/16 only to apply lem:tl5-hfz-rec with 𝔥 = 𝔰₁^v. lem:tl5-hftheta-small (ii)
    replaces that by 𝔥 < 1.
  - The writer's statement that thm:tl5-hftheta4 uses 𝔵^z ≤ 1/6 only in its last claims, at 𝔰₁^v, is right.

## 3. Part (b): the conditions from bounds

- **The equivalence.** For 0 < 𝔰₁ ≤ 𝔰_♭ ≤ 1/8, (5/8)(1 − 𝔰₁)⁻¹𝔰₁k < 1 is 5𝔰₁k < 8 − 8𝔰₁, that is 𝔰₁(8 + 5k) < 8, that
  is 𝔰₁ < 8/(8 + 5k).
- **eq:tl5-hftheta-s1.** As 𝔰₁ is a number and k₃^Ξ ≥ sup k₃,
  𝔰₁ sup (5/8)(1 − 𝔰₁)⁻¹k₃ ≤ (5/8)(1 − 𝔰₁)⁻¹𝔰₁k₃^Ξ = 𝔵^(z,Ξ) < 1. The first condition follows from 𝔰_θ^Ξ ≤ 𝔰_(θ,Θ).
- **The 𝔵's of lem:tl5-hfxi-thresholds (b) formed with 𝔰₁.** They use k₃^ψ ≤ k₃ at every point (87:9436, in
  lem:tl5-hfpsi-nl) and k₃^ψ(ν) ≤ k₃ at N = 4 (87:9509–9510). So min(k₃^(ψ,Ξ), k₃^Ξ) ≥ sup k₃^ψ and
  min(k₃^(ψ,Ξ)(ν), k₃^Ξ) ≥ sup k₃^ψ(ν), which gives eq:tl5-hfxi-x with 𝔰₁. min(·, k₃^Ξ) ≤ k₃^Ξ gives the order, and all
  three lie in [0, 𝔵^(z,Ξ)] ⊂ [0, 1). Nothing in this uses 𝔰₁ ≤ 1/16.
- **The cap.** lem:tl5-hftheta-quasi (c) (87:9668) defines 𝔰_(θ,Θ) with the infima over D^κ, so positive lower bounds
  m₁, m₂ give 0 < min(ϑ₁m₁, ϑ₂m₂) ≤ 𝔰_(θ,Θ). Its (c) also states 𝔰_(θ,Θ) ≥ (2√2 + 1)𝔰_(θ,v), which R-P-GRD23 §2
  confirmed, so (2√2 + 1)𝔰_θ′ ≤ 𝔰_(θ,Θ) for every 𝔰_θ′ ∈ (0, 𝔰_(θ,v)].
- **Every 𝔰₁^Ξ qualifies.** 𝔰₁^Ξ = min(min(𝔰_♭, 1/(2k₃^Ξ))/2, c_*κ_m/2, 𝔰_θ^Ξ) is positive. It is at most 𝔰_♭/2 ≤ 𝔰_♭,
  at most c_*κ_m/2, and at most 𝔰_θ^Ξ ≤ 𝔰_(θ,v) ≤ 𝔰_(θ,Θ). Its 𝔵^(z,Ξ) ≤ (5/8)(16/15)(1/4) = 1/6 < 1 (87:9988–9991), so
  𝔰₁^Ξ < 8/(8 + 5k₃^Ξ).
- **The factor.** 8/(8 + 5k) against 1/(4k) is the factor 32k/(8 + 5k).
  - It increases in k, tends to 32/5 = 6.4, and equals 1 at k = 8/27, where both numbers are 27/32.
  - For k₃^Ξ ≤ 8/27 neither condition binds, as both exceed 1/8 ≥ 𝔰_♭; the draft's "larger" holds only above 8/27 (n1).
  - The new condition binds against 𝔰_♭ only for k₃^Ξ > 56/5, where the factor lies in (5.6, 6.4).
- **The remark's comparison.** "𝔰_♭ in place of 𝔰_♭/2, 𝔰₁ < 8/(8 + 5k₃^Ξ) in place of 𝔰₁ ≤ 1/(4k₃^Ξ) and a cap up to
  𝔰_(θ,Θ) ≥ (2√2 + 1)𝔰_(θ,v) in place of 𝔰_(θ,v)" lists the three terms of 𝔰₁^Ξ and their replacements, and makes no
  claim on the factor.

## 4. Part (c): monotonicity in 𝔰₁

- **Where 𝔰₁ enters.** By def:tl5-hftheta-constants, 𝔰₁ enters the Θ constants where 𝔰₁^v enters the ψ constants:
  - 𝔨_♯(𝔰₁) and the numbers of lem:tl5-hfr-rec and lem:tl5-hfr-fam formed with 𝔥 = 𝔰₁ (lem:tl5-hfk-rec forms no
    𝔥-number besides 𝔨_♯);
  - the factors (1 − 𝔰₁)⁻¹ and the factors 𝔰₁ of ϱ in the errors;
  - the 𝔵's, which (a) replaces by fixed numbers.
- **The proof of monotonicity.** The proof of lem:tl5-hfxi-thresholds (c) (87:9993–10000) is on 𝔥 ∈ [0, 1) and
  s ∈ [0, 1), and here 𝔰₁ ≤ 1/8.
- **Where 𝔰₁ does not enter.** 𝔰_(θ,Θ) does not depend on 𝔰₁. Neither do k₃, k₃^ψ or k₃^ψ(ν), which are formed from
  counts, couplings and μ (eq:tl5-hfpsi-x).
- **Which way the closing conditions move.**
  - A larger 𝔰₁ raises the constants, so it lowers η_Θ and raises A_Θ, B_Θ, Y_Θ and 𝔰_*^Θ. Each condition η_Θ > 0,
    4A_ΘB_Θ < 1 and the left side of 𝔰_*^Θ < 𝔰₁ gets harder.
  - 𝔰₁ enters the other way only as the right side of η₀ < 𝔰₁ and 𝔰_*^Θ < 𝔰₁, which a larger 𝔰₁ makes easier.
  - The caps of eq:tl5-hftheta-s1 bound it from above.
  - This is the trade-off the remark of sec:tl5-hftheta names (87:9885–9886). The sentence added to rem:tl5-hfxi-what
    says the same through "the same holds with 𝔰₁ in place of 𝔰₁^Ξ and 𝔰_*^Θ in place of 𝔰_*^ψ".
- **The 𝔵's of (b)** are (5/8)𝔰₁(1 − 𝔰₁)⁻¹ times nonnegative numbers free of 𝔰₁, so nondecreasing. With fixed
  k₃-bounds, a larger 𝔰₁ needs larger 𝔵's, which (c) says.

## 5. Part (d): constant by constant

- **(a) applies.** 𝔰₁^Ξ ≤ 𝔰₁^v = min(𝔰₀/2, c_*κ_m/2, 𝔰_(θ,v)) ≤ min(𝔰_♭, c_*κ_m/2, 𝔰_(θ,Θ)), and the 𝔵's satisfy
  eq:tl5-hfxi-x with 𝔰₁^Ξ.
- **The two sets formed with the same numbers.**
  - The recovery constants are formed with 𝔥 = 𝔰₁^Ξ in both, and so are 𝔨_♯, K_rec^r, the 𝔷's, 𝔨_Γ^υ, 𝔞_𝔄^υ(ΓB),
    (1 − 𝔰₁^Ξ)⁻¹ and the factors 𝔰₁^Ξ of ϱ. They are equal.
  - θ̂₁ and θ̂₂ enter only the step that forms the cap, and the cap enters only eq:tl5-hftheta-s1 (87:9843–9844). No
    constant changes.
  - The parts with ϱ carry 𝔵^(z,Ξ) in both: P, P_ϱ, C_(1,ϱ), ς_t, the terms with ϱ of the products and of ε. They are
    equal.
  - The parts with 𝒟_g and 𝒥_g differ. X^Θ has 1 − 𝔵^(ψ,Ξ) and 2𝔵^(ψ,Ξ) in place of 1 − 𝔵^(z,Ξ) and 2𝔵^(z,Ξ). In 𝔨_A,
    λ_t^μ, λ_t^(μ,2), 𝔩_D, 𝔩_J and 𝔩^ψ(𝔙), the denominators 1 − 𝔵^(z,Ξ) become 1 − 𝔵^(ψ,Ξ), and 𝔵^ψ already stands in
    the numerators (87:9519 against 87:9787).
  - (k + 2x)/(1 − x) has derivative (2 + k)/(1 − x)² > 0 for k ≥ 0, and 1/(1 − x) increases on [0, 1). So with
    𝔵^(ψ,Ξ) ≤ 𝔵^(z,Ξ) < 1, each replaced number is at most the one it replaces.
  - Every constant is nondecreasing in these numbers, as in the last claims of thm:tl5-hftheta4.
- **η, A, B, Y and 𝔰_*.**
  - η_Θ ≥ η_ψ through 𝔯^Θ ≤ 𝔯^ψ.
  - With η_ψ > 0: A = η^(−1/2)δ_w + η⁻¹(ε + ε_M) and B = η⁻¹(S_F + S_M) are nonincreasing in η and nondecreasing in the
    constants, so A_Θ ≤ A_ψ and B_Θ ≤ B_ψ.
  - With 4A_ψB_ψ < 1: Y = 2A/(1 + (1 − 4AB)^(1/2)) is nondecreasing in A and B, and 𝔰_*[𝔜] in 𝔜 and in the constants.
- **The hypotheses transfer.** η₀ < 𝔰₁^Ξ = 𝔰₁. Hypothesis (b) is the same. η_Θ ≥ η_ψ > 0, 4A_ΘB_Θ ≤ 4A_ψB_ψ < 1 and
  𝔰_*^Θ ≤ 𝔰_*^ψ < 𝔰₁. eq:tl5-hftheta-s1 holds by (a).
- **At N = 4**, 𝔵^(ψ,Ξ)_q enters both sets in the same way, so (d) rightly asks no order for it.

## 6. Parts (e), (f) and (g)

- **(e).** Hypothesis (b) of the Θ theorems (87:9801–9802, 87:9857) is that of the ψ theorems, with the same ϑ₁, ϑ₂,
  a_o and a_i. 𝔅_N, E_o^N and E_i^N are formed from the blocks and the couplings at H = 0 (def:tl5-hf-blocks,
  def:tl5-hf-coupling), with no 𝔰₁, cap or θ̂. So lem:tl5-hfxi-rates (c) applies verbatim.
  - The phrase "with or without the replacements" is not needed here. None of the replaced numbers enters hypothesis
    (b), and lem:tl5-hfxi-rates (c) does not carry the phrase either. lem:tl5-hfxi-choices does not carry it, and (g)
    follows them.
- **(f).** δ_w enters only A (87:10234–10235). The proof of lem:tl5-hfxi-data (a) uses only that A is nondecreasing in
  δ_w and 𝔰_*[𝔜] in 𝔜, which hold with index Θ. Part (b) concerns δ_w and the data on N, common to all the theorems.
- **(g).** lem:tl5-hftheta-quasi uses no free function. lem:tl5-hftheta-small and lem:tl5-hftheta-rec use them only
  through the lemmas they apply, with 𝔥 = 𝔰₁.
  - **lem:tl5-hfr-low.** Its proof (87:8616–8622) uses 𝔥 only through the numbers it forms and 𝔨_♯² > 4𝔨_tr².
  - I re-derived 𝔨_T(υ)² + 6𝔨_R(υ)² = 7𝔨_♯² + (3υ + 6υ⁻¹ − 9)𝔨_tr², with 3υ + 6υ⁻¹ ≤ 45 on [1/7, 7]. I also
    re-derived 𝔨_R(υ)² ≤ 𝔨_♯² + 6𝔨_tr² and 𝔨_T(υ)² ≤ 𝔨_♯² + 18𝔨_tr².
  - From 𝔨_♯² = 1 + (2 + √2𝔥)²/(1 − 𝔥)² and 𝔨_tr² = (1 + 𝔥/√2)/(1 − 𝔥)²,
    𝔨_♯² − 4𝔨_tr² = 1 + 2𝔥(𝔥 + √2)/(1 − 𝔥)² > 0 for every 𝔥 ∈ [0, 1).
  - So υ ∈ [1/7, 7] serves at 𝔥 = 𝔰₁ ≤ 1/8, as (g) says.

## 7. What the writer leaves unstated (item 6 of the brief)

- **The m1 comparisons.** Rightly not stated: they are false in general for the numbers of (a).
  - At 𝔰₁ ≤ 1/8 the exact 𝔵^z is at most (5/7)𝔰₁ sup k₃.
  - 𝔵^z ≤ (2/3)𝔰₁ sup k₃ needs (5/8)(1 − 𝔰₁)⁻¹ ≤ 2/3, that is 𝔰₁ ≤ 1/16.
  - (k + 2x)/(1 − x) ≤ 2(k + 1) is x(4 + 2k) ≤ k + 2, that is x ≤ 1/2, for every k ≥ 0.
  - Neither is needed (§2).
- **𝔵^(z,Ξ) ≤ 1/6 only at 𝔰₁^Ξ.** Rightly left as it is. (a) allows any 𝔵^(z,Ξ) < 1. At 𝔰₁ = 𝔰₁^Ξ the bound is
  lem:tl5-hfxi-thresholds (b)'s own claim, which (b)'s last sentence makes available and its proof uses (P:110).
- **min(𝔵^(ψ,Ξ), 𝔵^(z,Ξ)).** A note is enough.
  - The minimum satisfies eq:tl5-hfxi-x, since k₃^ψ ≤ k₃ at every point. So (d)'s hypothesis 𝔵^(ψ,Ξ) ≤ 𝔵^(z,Ξ) costs
    nothing.
  - The numbers of (b) and of lem:tl5-hfxi-thresholds (b) meet it by construction.
- **Claimed but not proved:** nothing.
- **Needed but not claimed:** nothing for the use sec:tl5-hfxi serves.
  - The equality clause of thm:tl5-hftheta4 ("with equality when 𝔵^z is taken for 𝔵^ψ in X^Θ") has no counterpart in
    (d), and an evaluation needs none.
  - A comparison of Θ constants at an 𝔰₁ above 𝔰₁^Ξ with ψ constants is not claimed, and would be false in general,
    since a larger 𝔰₁ raises the constants. (c) states the direction instead.

## 8. Form, placement, concurrency and the pointer line

- **Placement.** The lemma goes between lem:tl5-hfxi-choices and rem:tl5-hfxi-what. The reason given is right: the
  remark's new sentence cites the lemma, and the four lemmas keep their texts.
- **The opening.** 13 lines become 18, and 87:9900–9909 are kept byte for byte (§1).
  - "Of these, the first, the fifth, the sixth and part (c) of the fourth name [[thm:tl5-hfpsi4]] and
    [[thm:tl5-hfpsi]]" is exact. In sec:tl5-hfxi the ψ theorems are named by the statements of lem:tl5-hfxi-thresholds
    (87:9913), lem:tl5-hfxi-rates (c) (87:10201), lem:tl5-hfxi-data (87:10222) and lem:tl5-hfxi-choices
    (87:10246–10247).
  - They are named by no other statement. def:tl5-hfxi-terms, lem:tl5-hfxi-couplings and lem:tl5-hfxi-residual
    concern objects common to all the theorems, as the opening says.
- **The remark's sentence** restates (b) and (c) without claiming more. Its "(k + 2x)/(1 − x)" leaves k unnamed, as the
  last claims of thm:tl5-hftheta4 do (87:9845).
- **The optional pointer line (item 4): apply it.** After the merge, sec:tl5-hfxi covers the Θ theorems too. Left as
  it is, the line placed directly after the remark on the Θ theorems would say that the section concerns the ψ theorems
  only. The new line costs one line and moves no number. I ran the checks with it.
- **Concurrency with P-RES2.**
  - def:tl5-hfxi-terms (87:10002–10023) and lem:tl5-hfxi-residual (87:10115–10186) lie in 87:9911–10273, which
    M:9917–10279 carries byte for byte.
  - The remark's residual sentence (87:10286–10288) is in the unchanged tail.
  - The opening's residual sentence (87:9905–9906) is in the kept lines.
  - If P-RES2 lands first, items 2 and 3 apply as item 6 says.
- **Names.** X^(Θ,Ξ), P^Ξ, R^Ξ, A_Θ^Ξ, Y_Θ^Ξ, 𝔰_*^(Θ,Ξ) and 𝔰_θ′ occur nowhere in 87. m₁ occurs once, at 87:4964, as a
  count local to that proof, as item 7 says. 𝔵′ is used as in the proof of lem:tl5-hfxi-thresholds.

## 9. Findings

**n1 (nit), P:296, the Check: the factor of the threshold.**
- **The text.** "larger by the factor 32k₃^Ξ/(8 + 5k₃^Ξ), which tends to 6.4 for large k₃^Ξ". The writer's report
  (line 34) repeats it.
- **Why.** The factor is below 1 for k₃^Ξ < 8/27. There, both conditions exceed 27/32 > 𝔰_♭, so neither binds. The
  chapter text makes no claim on the factor.
- **Fix (applied).** "larger by the factor 32k₃^Ξ/(8 + 5k₃^Ξ) when k₃^Ξ > 8/27, which tends to 6.4 for large k₃^Ξ (for
  k₃^Ξ ≤ 8/27 both are at least 27/32 > 𝔰_♭ and neither binds)". The paragraph re-wraps within its five lines P:296–300,
  which become P:297–301.

**n2 (nit), P:67–68, proof of (a) (ii): the order 𝔵^ψ ≤ 𝔵^ψ_q at a free 𝔰₁.**
- **The text.** "as 𝔵^ψ ≤ 𝔵^ψ_q ≤ 𝔵^(ψ,Ξ)_q by [[lem:tl5-hfpsi-point]], (1 − 𝔵^ψ)⁻¹ ≤ (1 − 𝔵^(ψ,Ξ)_q)⁻¹."
- **Why.**
  - lem:tl5-hfpsi-point is stated under 𝔰 ≤ 𝔰₁^v with numbers formed with 𝔰₁^v (87:9465–9480).
  - lem:tl5-hftheta-small carries it to 𝔰₁, but excepts comparisons of constants with those they replace, and
    (1 − 𝔵^ψ_q)⁻¹ is what replaces (1 − 𝔵^ψ)⁻¹.
  - The order holds at every 𝔰₁ because its proof uses only k₃^ψ ≤ k₃^ψ(ν) at every point (87:9509). That is how
    lem:tl5-hfxi-thresholds' proof cites it (87:9980–9981).
  - The second inequality is P:50.
- **Fix (applied).** "by that of (b); here 𝔵^ψ ≤ 𝔵^ψ_q ≤ 𝔵^(ψ,Ξ)_q, the first inequality by the proof of
  [[lem:tl5-hfpsi-point]], which uses only k₃^ψ ≤ k₃^ψ(ν) at every point, so (1 − 𝔵^ψ)⁻¹ ≤ (1 − 𝔵^(ψ,Ξ)_q)⁻¹." The two
  lines P:67–68 stay two lines (120 and 107 characters, at most 109 resolved).

**n3 (nit), P:250–251, Placement item 5: the positions assume item 4.**
- **The text.** "The chapter grows from 10,292 to 10,466 lines: sec:tl5-hfxi at 87:9897–10466, the lemma at
  87:10281–10442, the remark at 87:10444–10466."
- **Why.** Item 4 adds a line before the section and "may be left out". Without it the merged chapter has 10,465 lines,
  the section is at 87:9896–10465, the lemma at 87:10280–10441 and the remark at 87:10443–10465, which I checked on a
  merge without item 4. The printed numbers are the same either way.
- **Fix (applied).** It appends "These positions and the count are with item 4; without it the chapter has 10,465 lines
  and each position is one less." Item 5 grows by one line, after P:225.

## 10. The fixed copy

/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpxith/P-XITH.fixed.md

- md5 41c48fb9a11cef43d8955a2704628236, 330 lines. Its parts are:
  - the chapter text, P:1–162, with P:163 blank (1 label);
  - the Placement, P:164–268, with the new texts at P:199–216, P:225–230 and P:240–241 as before;
  - the Check, P:270–320;
  - the crosswalk rows, P:322–330.
- **How it was made.**
  /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpxith/tools/fixxith.py
  applies each fix to the writer's file.
  - Each old text occurs exactly once in its range.
  - Each range is re-wrapped at 120. The chapter-text range keeps its line count.
  - The wrapper never starts a line with a forbidden marker.
  - Placement item 8 now names the md5 of the merged fixed chapter, bc1425dd.
- **Re-merged in a fresh tree** (`git archive HEAD`), it passes every check:
  - the items are found at 87:9894, 87:9898–9910, 87:10273 and 87:10283, as before;
  - the chapter becomes 10,466 lines, md5 bc1425ddf99bb7ab2a82a14d062f36eb, and differs from the writer's merge only at
    M:10347–10348 (n2);
  - lint: 62 files, 5,440 labels, 0 hits;
  - check: 0 problems;
  - the in-memory check: `[] 0`;
  - the label map differs from HEAD's only in lem:tl5-hfxi-theta (Lemma 57.305) and rem:tl5-hfxi-what (Remark 57.305
    → 57.306);
  - chapter-text lines are at most 120 characters, also resolved, apart from the kept old line 87:9906 (121, P:208);
    the notes are at most 121, apart from the rows;
  - no forbidden line start in the chapter text, and no file or program name and no code there;
  - the three rows are the writer's, byte for byte.
- **Crosswalk lines that moved: none.**
  - P:1–245 are the writer's lines except P:67–68, which keep their count.
  - The pins 1, 199 and 225 hold the same lines: the label, and the first lines of the new texts of items 2 and 3.
  - The file grows by one line, in Placement item 5, after P:225.
- The repository was not touched, and nothing was committed. The worktree was removed with `git worktree remove
  --force`, as its chapter had been changed. scratchpad/bsolv/, scratchpad/prodprep/, scratchpad/pres2/,
  scratchpad/pgrd24/, scratchpad/p24n/, scratchpad/g0x/ and the running processes were not touched. My computations
  (the merges, the label maps, the width counts, lint, the assembler check and the in-memory check) ran one at a time,
  at nice 19, under the autogroup setting.

## Verdict

**CONFIRMED WITH THE FIXED COPY.** 0 Major, 0 minor, 3 nits. All three are applied in the fixed copy, md5
41c48fb9a11cef43d8955a2704628236, and checked.
- **The Θ theorems may be evaluated from bounds.**
  - Any 𝔰₁ ≤ min(𝔰_♭, c_*κ_m/2, 𝔰_(θ,Θ)) with upper bounds below 1 of the right sides of eq:tl5-hfxi-x satisfies
    eq:tl5-hftheta-s1.
  - Every use of an 𝔵 in the proofs survives the replacement: the denominators, X^Θ's induction, the factor of
    lem:tl5-hfpsi-point at N = 4, the parts with ϱ and the persistence.
  - The m1 comparisons and 𝔵^z ≤ 1/6 are used only in the last claims, at 𝔰₁^v.
- **The conditions are checkable from k₃^Ξ and 𝔰_θ^Ξ.** They are 𝔰₁ < 8/(8 + 5k₃^Ξ), 𝔰₁ ≤ 𝔰_♭, 𝔰₁ ≤ c_*κ_m/2 and a cap
  up to 𝔰_(θ,Θ) ≥ (2√2 + 1)𝔰_(θ,v). Every 𝔰₁^Ξ of lem:tl5-hfxi-thresholds (b) qualifies.
- **(c), (d), (e), (f) and (g) hold.** With the same numbers and 𝔵^(ψ,Ξ) ≤ 𝔵^(z,Ξ), each Θ constant is at most its ψ
  counterpart, and the rates, the data and the choices carry over.
- **Apply the optional pointer line.**
