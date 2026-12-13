### 4.4 The differences, one by one

Mode E leaves no difference above rounding in any case (§4.3). Every difference below appears only when one of the
evaluator's choices is replaced by the text's, and each is signed (positive: the evaluator is above), sized and
attributed.

**(a) 𝔤₁ in C_P⁰ and C_(P,0)⁰. Attributed to the evaluator; the evaluator is above the text.**
- The text: C_P⁰ := max(𝔤₁C_S^h, C_S^f) and C_(P,0)⁰ := max(𝔤₁C_(0,0)^h, C_(0,0)) (7968–7969), with 𝔤₁ := 1 + 2𝔰_♭
  (5623) at the case's 𝔰_♭: 1.0006, 1.0002, 1.002 and 1.0002 in the four cases.
- The evaluator: `G1X = 1 + 2*max(SBLIST)` = 1.02 (levelM_dz 1378), formed once per μ outside the loop over 𝔰_♭ and used
  in `CP0v` and `CP00v` (1732). Its 𝔨_B uses the loop's own 𝔤₁ (2106–2108), so only the zeroth-order entries carry 1.02.
- The size is exactly G1X/𝔤₁ − 1 wherever 𝔤₁C_S^h is the larger branch, and at every node of every case it is:
  +1.939 %, +1.980 %, +1.796 % and +1.980 % on C_P⁰ and C_(P,0)⁰.
- It passes unchanged to every product whose maximum takes the C_P⁰ branch at a node: C_P^v, C_(P,0)^v, C_P′, 𝔎, 𝔎₀,
  𝔎′, 𝔎^D, 𝔎^D₀, 𝔎^ℵ, 𝔞_o, 𝔞_i and the η₀ coefficients 𝔟_o, 𝔟_i. C_(P,ϱ)^v, 𝔎_ϱ, 𝔎^D_ϱ and the ϱ coefficients do not
  contain C_P⁰ and do not move.
- At the suprema, which are what the closing reads, it moves 𝔎^ℵ, 𝔞_o and 𝔞_i by +0.0047 to +0.0066 decades
  (+0.0066, +0.0047, +0.0057 and +0.0056 in the four cases), 𝔎′ by +0.0083 at (1, D_A) only, and C_P⁰ and C_(P,0)⁰
  themselves by +0.0077 to +0.0085. The suprema of C_P^v, 𝔎 and 𝔎^D do not move: at the
  nodes that attain them C_P^v's maximum is taken by C₁ or 𝔨_rec, not by C_P⁰.
- On the triples of P3 only 𝔰_P⁰ moves at its supremum (by the factor 𝔤₁/G1X), and 𝔓′'s first entry at (1, D_A).
- **Consequence.** The evaluator's figures are upper bounds of the text's on this count, so nothing it printed is
  undercut. A proved run with the text's 𝔤₁ gains up to 0.0085 decades on C_P⁰ and up to 0.0066 on 𝔞_o and 𝔞_i.

**(b) 𝔵^ψ in 𝔨_A. Attributed to the evaluator; the evaluator is above the text.**
- The text: 𝔵^ψ of eq:tl5-hfpsi-x (9465), formed with the case's 𝔰_♭ and 𝔰₁^v; it enters 𝔨_A as
  (k₁^μ + 2𝔵^ψ)/(1 − 𝔵^ψ) (6578–6579 with index Θ, 9827–9829).
- The evaluator: x·R22, where R22 is the largest of the record's ratios over the run's grid of (𝔰_♭, θ) at the case's
  μ. The choice is one point of that grid, so x·R22 is at least x times the ratio at the choice.
- At the choice the ratio gives 𝔵^ψ = 3.38 × 10⁻⁴, 4.29 × 10⁻⁴, 3.25 × 10⁻⁴ and 4.55 × 10⁻⁴, against x·R22 =
  6.60 × 10⁻⁴, 1.54 × 10⁻³, 7.28 × 10⁻⁴ and 1.05 × 10⁻³.
- Mode R: 𝔨_A moves by +0.056 to +0.060 %, +0.19 to +0.21 %, +0.058 to +0.076 % and +0.086 to +0.113 %; its supremum by
  +0.00024, +0.00082, +0.00025 and +0.00037 decades.
- No product supremum moves. 𝔎 and 𝔎′ do not move at any node (there C_P^v𝔨_B, resp. C_P′𝔨_B, is the larger branch),
  and so neither do 𝔎^ℵ, 𝔞_o and 𝔞_i. In D* 𝔎₀, 𝔎^D₀ and the η₀ coefficients move at some nodes, by up to +6.4 × 10⁻⁴ (1, D*) and
  +1.0 × 10⁻³ (2, D*) relative, below their suprema.
- **Consequence.** The text's 𝔨_A is the smaller; on the products read at the suprema the choice costs nothing.

**(c) 𝔵^ψ_q in the factor (1 − 𝔵^ψ_q)⁻¹. Bounded, not measured.**
- The evaluator's record keeps the ratio behind 𝔵^ψ_q (R22Q, the P22T3 branch) only as its maximum over the run, not per
  (𝔰_♭, θ). So mode R cannot put the text's value at the choice in its place.
- Bound: the factor lies between 1 and 1/(1 − x·R22Q), so replacing x·R22Q by any value in [0, x·R22Q] moves it, and
  every product it multiplies, by at most log₁₀(1/(1 − x·R22Q)): 0.00505, 0.00842, 0.00971 and 0.00872 decades, with
  the evaluator above.
- Attributed to the evaluator if the value at the choice is smaller, which (b) makes likely but does not prove.

**(d) What is not a difference.**
- The second replacement of index ℵ (𝔎^ℵ in place of 𝔎^D wherever it enters, 11969–11972) is made by the evaluator
  too: after its P27 block the array `KD` that 𝔞_o and 𝔞_i read is `KDn_`, its 𝔎^ℵ, exactly (`KD = KDn_` in §4.3), and
  𝔞_o recomputed from the dumped C_P^v, 𝔎^ℵ, 𝔣₀ and 𝔣₂^o equals the dumped `e['ao']` exactly (`ao` recheck 0). WPP
  forms 𝔎^D (from `KDf`) and 𝔎^ℵ separately and reproduces both.
- The three reading points of §1.2 (𝔨_B as max(𝔷, 𝔤₁) in 𝔎′ and 𝔎^ℵ; 𝔮^Ξ for 𝔮; the triples as coefficients) are
  read the same way by the evaluator, so mode E cannot test them. They are stated as readings, not as checks.

