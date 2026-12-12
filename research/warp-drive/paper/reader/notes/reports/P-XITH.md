# P-XITH: the bounds lemmas of sec:tl5-hfxi for the theorems with index Θ

Draft: S/pxith/P-XITH.md, md5 7a972e36d06eb3895f4d40b35e46a93d, 329 lines. It is drafted against
paper/reader/chapters/87-ten-l5.md at HEAD 50f7165b (md5 bd58f9c6, 10,292 lines). No repository file was edited and
nothing was committed. The draft and this report are in the scratchpad.

## What the draft does

The draft adds one new lemma, lem:tl5-hfxi-theta, "(The theorems with index Θ evaluated from bounds.)". It has 162 lines
and sits in sec:tl5-hfxi between lem:tl5-hfxi-choices and rem:tl5-hfxi-what. Its parts:

- (a) thm:tl5-hftheta4 and thm:tl5-hftheta hold with any 𝔰₁ ≤ min(𝔰_♭, c_*κ_m/2, 𝔰_(θ,Θ)). They also hold with any upper
  bounds 𝔵^(z,Ξ), 𝔵^(ψ,Ξ), 𝔵^(ψ,Ξ)_q in [0, 1) of the right sides of eq:tl5-hfxi-x formed with that 𝔰₁. Such an 𝔰₁ then
  satisfies eq:tl5-hftheta-s1.
- (b) The conditions on 𝔰₁ can be checked from k₃^Ξ ≥ sup k₃ and a lower bound 𝔰_θ^Ξ of 𝔰_(θ,Θ). The condition is 𝔰₁ <
  8/(8 + 5k₃^Ξ). Every 𝔰₁^Ξ of lem:tl5-hfxi-thresholds (b) qualifies.
- (c) Monotonicity in 𝔰₁.
- (d) With the same numbers, each constant with index Θ is at most its ψ counterpart.
- (e), (f), (g) Rates (c), data and choices for the Θ theorems.

The draft makes three other edits:

- It extends the opening of sec:tl5-hfxi to the Θ theorems.
- It adds one sentence to rem:tl5-hfxi-what.
- It adds an optional pointer line in rem:tl5-hftheta-what.

## What carries over

All four statements carry over, each checked against the Θ theorems and not by analogy.

- **Thresholds.** These carry over as (a)–(d). The changes:
  - 𝔰₁ is free, so only its conditions need checking.
  - The cap is 𝔰_♭, not 𝔰_♭/2.
  - 𝔰₁ ≤ 1/(4k₃^Ξ) becomes 𝔰₁ < 8/(8 + 5k₃^Ξ). This is larger by the factor 32k/(8 + 5k), which tends to 6.4.
  - The θ cap may go up to 𝔰_(θ,Θ) ≥ (2√2 + 1)𝔰_(θ,v).
- **Suprema.** eq:tl5-hftheta-s1 has sup k₃ only in 𝔵^z < 1, plus the two infima. 𝔵^z, 𝔵^ψ and 𝔵^ψ_q each carry one
  supremum. X^Θ has no supremum of its own and takes one only through 𝔵^ψ; P carries 𝔵^z. Every supremum may be replaced
  by an upper bound and every infimum by a lower bound. The induction of lem:tl5-hftheta-rec closes with any bounds
  below 1.
- **Rates (c).** Holds as it stands. 𝔅_N, E_o^N and E_i^N depend only on the background (couplings at H = 0), and
  hypothesis (b) is the same as for the ψ theorems.
- **Data.** Holds with index Θ and threshold 𝔰₁. δ_w enters only A_Θ. Its part (b) holds as it stands.
- **Choices.** Holds. The point to check was υ ∈ [1/7, 7] in lem:tl5-hfr-low with 𝔥 = 𝔰₁ up to 1/8. The proof needs only
  𝔨_♯² > 4𝔨_tr², which holds for every 𝔥 < 1, because 𝔨_♯² = 1 + 2𝔥(𝔥+√2)/(1−𝔥)² + 4𝔨_tr².

## What fails or is not stated

Nothing of the four statements fails. The following are not stated, because they are not true in general:

- **The two m1 comparisons.** These are 𝔵^z ≤ 2𝔵/3 ≤ 1/6 of lem:tl5-hfz-abs and C₁^z ≤ C₁^x of lem:tl5-hfz-c1, and they
  are not met for the numbers of (a). With a free 𝔰₁ ≤ 1/8 the exact 𝔵^z is at most (5/7)𝔰₁ sup k₃, while the 2/3 bound
  needs 𝔰₁ ≤ 1/16. Also, (k + 2𝔵)/(1 − 𝔵) ≤ 2(k + 1) fails for 𝔵 > 1/2. Neither comparison is needed: they enter only
  comparisons of constants, and the proof of thm:tl5-hftheta4 uses 𝔵^z ≤ 1/6 only in its last claims, at the exact 𝔰₁^v.
- **𝔵^(z,Ξ) ≤ 1/6.** Not claimed for the numbers of (a). It does hold when 𝔰₁ = 𝔰₁^Ξ.
- **Comparisons across different bounds.** A Θ constant formed with one set of bounds is not compared with a ψ constant
  formed with another. (d) compares only constants formed with the same numbers, and needs 𝔵^(ψ,Ξ) ≤ 𝔵^(z,Ξ).

A note in the draft's check section, not stated in the lemma: if 𝔵^(ψ,Ξ) exceeds 𝔵^(z,Ξ), an evaluation may use their
minimum, because k₃^ψ ≤ k₃.

## Numbers that move

Only one printed number changes: rem:tl5-hfxi-what moves from Remark 57.305 to Remark 57.306. The new lemma is Lemma
57.305. The label maps before and after the merge differ only in that entry and the new label (5,439 labels → 5,440).

No display number or section number changes. The chapter goes from 10,292 to 10,466 lines.

## Concurrency with P-RES2

lem:tl5-hfxi-residual and def:tl5-hfxi-terms are not touched. Nor is the remark's sentence on the residual
(10286–10288). The opening's lines 9900–9909 are kept byte for byte, including the residual sentence, as are the
remark's lines 10284–10292.

## Tests

The tests ran in S/pxith/tree, a copy of the reader tree with the merged chapter (md5 4f166a4b2b2cbeb53cdce1b3fa89129e,
10,466 lines). All were run under nice -n 19.

| Test | Result |
| --- | --- |
| lint --chapters | 0 hits, 5,440 labels |
| assemble --check | 0 problems |
| in-memory check of the assembled text | [] 0 |

The longest line of the assembled lemma is 120 characters. Every new or changed line is at most 120 characters, also
once its labels resolve. The only exception is old line 9906 (121 characters), which is quoted and kept unchanged. Plain
assemble.py was never run.
