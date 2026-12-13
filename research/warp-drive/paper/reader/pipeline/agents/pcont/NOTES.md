# P-CONT notes

Started 2026-12-13 03:48 UTC. These notes written from 03:59 UTC (date -u).

## Files read (md5 at 03:59 UTC; repository HEAD 9e501f27, chapter md5s unchanged since 712a9292)

- chapters/87-ten-l5.md        102eaeba528380ac7603eeddbef2c08b (12,093 lines)
- chapters/01-introduction.md  4e6e04811fbff3a08f48bec349c51434
- chapters/00-front.md         4aff1eb53a06d5866215971edc4d3d64
- chapters/03-theorems.md      96b8f1503762381ac56b273b9ce5a9e6
- chapters/90-scope.md         6c2ae85849c0545e8bcda3128e836eee
- proofs/P-APPC2.md            a0e957744ba5f030344d021d992104e3
- notes/DECISIONS.md           0a9eb3735967b03ae47ff8187437f044
- notes/reports/SCOPE-W.md     e9aa2a37d7b00bfe8f5e21a8135b4be5
- notes/reviews/R-SCOPE-W.md   547fcd4cb9bbcfb1e7f297658a1ca4ca
- notes/reports/S-DATA.md      14cc57cfa82233d548f35dd6521c5a07
- notes/reports/S-DATA-LEMMAS.md 8463185c9d1c4fcabb66f09eb39644d4
- WRITER-BRIEF.md e78d2faab1864b4db0e4a1c1af80876b; STYLE.md 991a0b238a9ae05b937fe81a2a2d67a4

## Reading of the decision

DECISIONS 2026-12-13: conclusion about the background (the seed, the problem's data) and the vacuum family (the
vacuum solution g of the problem), ĝ an instrument. Read as: the conclusion names g and the data; ĝ appears only as
the reference metric of the gauge and in the proof. Closeness |g − ĝ|_k̂ < κ_m/2 goes into the proof and a remark,
not the conclusion. Recorded as an interpretation in the could-not-settle list.

## Chain of the proof (labels)

1. ĝ background on 𝒪̂ = {u < −1} ∩ {R > 0} ⊃ D̄ ∪ N⁺: lem:appc-approximant (a); R > 0 from lem:appc-analytic (iii) per
   element (under the certificates, which presuppose its hypotheses: prop:appc-element-bound) and convexity of the
   blend. Not stated in Appendix C as a consequence: the theorem's proof states it.
2. (X), (T): thm:tl5-xt (a) on N₀⁺ via lem:appc-approximant (b) (contact to order 3 in v, all orders in u, x);
   thm:tl5-xt (c) on N₁ with ε₀, ε₁, K̄₁ (proposed gauge markers). u⁺ ∈ (u*, min(u₀, −1)).
3. cor:tl5-wg-data-first-stage → G^♯ wave-gauge data on N⁺; thm:tl5-wg applies.
4. lem:appc-closing hypotheses: ϱ, 𝒮[s₄[2R̂ic]] from certificates [1a/2d/1d, targets]; δ_w ≤ ε^♯, η₀ ≤ η₀^♯ from
   lem:appc-data [lem-appc-data, data-*]. Gives (a), (c) of thm:tl5-hfaleph4.
5. (b) of thm:tl5-hfaleph4 from lem:tl5-hfxi-rates (a), rates entered with targets. Not certified by the element
   certificates (lem:appc-closing says so).
6. thm:tl5-hfaleph4 → solution on D^κ with Y_σ ≤ Y_ℵ; "other conclusions of thm:tl5-hf4": G-invariant vacuum in wave
   gauge, |g − ĝ|_k̂ < κ_m/2. (F4_W) gives data induced; (F2_W) uniqueness.
7. Restriction D^κ(D_A) ⊂ D^κ(D*).

## Sites

87: 20–23 (chapter opening), 602–604 (thm:ten-l5 closing), 2547–2549 (rem:tl5-wg-continuation last sentence, double
null), ~3570 paragraph after lem:tl5-continuation (thm:tl5-dn), 3617–3631 rem:tl5-beyond, ~4772–4785 paragraph after
thm:tl5-hf ("which this paper does not provide"), 12091–12093 rem:tl5-hfaleph-what last sentence.
01: 158–160, 198–200. 00: 38–39. 03: 401–404. 90: 260–263.

## Things to keep apart

- κ = 4 (Appendix C, order of contact) against κ, κ′ (tilts). The theorem writes the tilts as κ = κ′ = 1/100.
- def:tl5-problem's "solution" is double-null; the wave-gauge metric is not claimed to be one.

## Progress (2026-12-13 04:27 UTC)

- new-thm.txt final: lead + thm:tl5-beyond (a)-(c) + proof Steps 1-5 (step heads in the chapter's form, as at 87:2424).
  Fixes since the first draft: "level-four existence theorem"; the lead defines τ₁, τ₂; Step 1 cites the parameters
  marker and eq:appc-seedform for R = R_s on N₀⁺ (not lem:appc-approximant (b), whose hypothesis involves 𝒪); per-case
  corner bound (τ₁ < −4.16 < −2 for (1, D_A); < −1.46 < −11/10 for D*), since −1.47 is not below −2.
- sites/*.txt final; lint: only undefined-label and pending hits; chk.py: no line over 120.
- Labels: 61 cited; all defined at the md5s except thm:tl5-beyond (here) and lem:appc-data (S-DATA's proposal).
- HEAD at finish 1699697a; chapter md5s unchanged.
- P-CONT.md assembled by build.py from parts/*.md, new-thm.txt, sites/*.txt, old texts copied by line range.
- Checked unchanged: 24 "no background" sentences (none names hfaleph4), 87:1997, 2010-2011, 4747-4751, 5155-5160,
  5183; 01:198-200 handled by Appendix C's Placement.
