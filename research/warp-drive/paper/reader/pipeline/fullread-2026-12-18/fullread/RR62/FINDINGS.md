# RR62: referee findings

**Unit.** RR62. Chapter 58 (Scope) and Appendix A (Standard results).

**Files read in full**

| file | md5 | lines |
|---|---|---|
| `/tmp/claude-0/s/973586964190/scratchpad/pubaudit/front-c/90-scope.md`, read as the text of Ch 58 | 47528907a90942e4d8a49f8fe47343bb | 1–278 |
| `P/chapters/95-standard-results.md` (App A) | 8060f7c5ec3f4d858cfd4281fd01d3e2 | 1–1456 (the whole file; UNITS gives 1–1457, but the file has 1456 lines) |

For reference, the repository copy `P/chapters/90-scope.md` (md5 6c2ae85849c0545e8bcda3128e836eee, 273 lines) differs
from the fixed copy only at fixed-copy lines 146–156 and 263–267. Brief md5: 0d7c848d6551a8aee25fcf8b6b5d3a4c.

**Times (date -u).** Start Fri Dec 18 07:22:24 UTC 2026. End Fri Dec 18 07:41:16 UTC 2026.

**What was checked by computation, and with which tool** (all scripts are in `checks/` and run with plain `python3`)

- `checks/scope_numbers.py`: every number that Ch 58 quotes, recomputed from the cited statements. It uses exact
  integers and fractions, sympy, and python-flint arb balls. Covered:
  - r_q⁸ = 72μ²l5⁴;
  - the jump 8π⁴/27 in the fourth derivative of sin⁴(π(v − 1/2)/3) at v = 1/2;
  - 409 · 0.0024433 < 1, and 2¹⁹⁶ > 10⁵⁹;
  - the six constants 2.2456·10⁹, 0.3168, 4.7158·10¹⁰, 6.654, 2.163·10¹⁰ and 3.052 from 3(1 − 2·10⁻⁵)·max(g⁻²,
    (13γ_C/40)²), with 27360/1088 ≤ 25.15;
  - 1.403·10²⁰ → 2.946·10²¹ and −1.351·10²¹;
  - 21·1.2250·10²⁷ = 2.5725·10²⁸;
  - the exact integers D_NM, 21D_NM + 6 and 22D_NM + 345 against their printed bounds;
  - 72^(1/4) and 0.72^(1/4) against 2.91 and 0.92;
  - −0.7698 < u₀ < −0.7697, from 2u + ln((1 − u)/(1 + u)) = 1/2.
- `checks/ki03_potentials.py` (sympy, exact):
  - V_T (5.6) and V_V (5.15) of [KI03] follow from (5.3) and (5.11) under Φ = r^(n/2)H_T and Φ = r^(−n/2)Ω, for
    n = 2, …, 6;
  - Q (3.7) at n = 2, K = 1, λ = 0 gives Zerilli's potential exactly;
  - at n = 3, M = 0, Q gives ((l + 1)² − 1/4)/r²;
  - r_h = (2M)^(1/(n−1)) and κ_n = (n − 1)/(2r_h) for n = 2, …, 6.
- `checks/racz_symmetrizer.py` (sympy, exact, slice dimension n = 3 and 4), on the appendix's transcription of [Rac16]:
  - H of (4.21) makes H B^(K) symmetric for every K, with B^(K) of (4.20);
  - the Schur complement of H's (n, n) entry is −(K^E_E/κ)γ̂, which gives the appendix's claim that H > 0 exactly where
    κK^E_E < 0;
  - det(ξ_ρ + B^(K)ξ_K) = (N̂²/K^E_E)(ξ_ρ − N̂^Kξ_K)^(n−2) times the quadratic (4.22), which gives (4.23).
- `checks/appendix_numbers.py` (python-flint arb, sympy):
  - (2/π)(γ + log(4/π)) = 0.5212516…;
  - the semi-axes of E_ρ add to ρ;
  - T_n^(p)(1) equals the right side of [DS41] (19) for 1 ≤ p ≤ n ≤ 12;
  - DLMF (10.28.2) at 20 points; (10.30.2) and (10.7.7) as z → 0; (10.2.5) at z = 10⁶;
  - Ω_(d−2) = |S^(d−2)|;
  - the exponent and convexity identities in the proof of thm:std-gn-moser.
- Quotations compared with the cited works themselves, fetched by arXiv identifier only:
  - [KI03] hep-th/0305147v3: (2.7)–(2.8), (2.14)–(2.16), (3.1)–(3.7), (5.2)–(5.16), with the page numbers;
  - [HKW18] 1809.05144v1: Theorem 2 on p. 4, and (19)–(20) on p. 6;
  - [Rac16] 1508.01810v3: (4.19)–(4.23), footnote 6, Lemma 4.1 and Theorem 4.3.

  Every quotation checked matches, page numbers included.

The rest was checked by hand. In Ch 58, all 137 cross-references resolve, and each claim was read against the statement
it cites. In App A, every proof in the appendix was followed line by line.

## Counts

M: 0. m: 0. n: 1.

## Findings

### RR62-n1 (n). An inference that does not follow from the printed bounds

**Where.** `/tmp/claude-0/s/973586964190/scratchpad/pubaudit/front-c/90-scope.md`, lines 77–80.

**Text.**

> d is at most an integer below 1.42556 × 10³⁸ … The order of the approximant of [[thm:settling]] is
> K = d_1 + 14 = 22d + 306 + L_P, with L_P ≤ 43 an explicit number of derivatives, so that at that point K is at most
> an integer below 3.13622 × 10³⁹ ([[prop:uc-data-order]]).

**What is wrong.** "So that" presents the bound on K as a consequence of the two bounds printed just before it. It does
not follow from them: with d < 1.42556·10³⁸ and L_P ≤ 43, the bound is K < 22 · 1.42556·10³⁸ + 349 = 3.136232·10³⁹, which
exceeds 3.13622·10³⁹. Even with the bound L_P ≤ 39 that holds at that point, the bound is 3.136232·10³⁹.

The stated bound is nevertheless true. [[prop:uc-data-order]] (d) obtains it from the exact integer D_NM of
[[thm:uc-integer]]: K ≤ 22D_NM + 345 = 3,136,219,596,789,292,205,972,468,737,074,811,160,325 < 3.13622·10³⁹. With the
exact D_NM, even 22D_NM + 349 lies below 3.13622·10³⁹. No conclusion changes. However, a reader who checks the arithmetic
from the printed figures finds the sentence false.

**Evidence.** `checks/scope_numbers.py`, the lines marked D_NM and FINDING n1.

**Repair** (local; it is also in patches.json). The cited proposition carries the proof.

- old: `so that at that point K is at most an integer below 3.13622 × 10³⁹ ([[prop:uc-data-order]]). The`
- new: `and at that point K is at most an integer below 3.13622 × 10³⁹ ([[prop:uc-data-order]]). The`

## Hard steps checked and found right

- App A, thm:std-hormander-cauchy:
  - the reduction to compact support (local finiteness, and closedness of A + J₊(0));
  - the slab estimate by induction on derivatives, using time reversal;
  - the s ≤ 0 case by duality with G*₋, with χw supported in the slab and the support of the solution.
- App A, thm:std-gn-moser:
  - the integration by parts with τ|τ|^(p−2) and the Hölder exponents;
  - a_j² ≤ 2s a_(j−1)a_(j+1);
  - convexity of d_j giving a_j ≤ (2s)^(j(s−j)/2) a₀^(1−j/s) a_s^(j/s);
  - the product step, and the extension by Fatou.
- App A, cor:std-moser-product (1)–(3), cor:std-kato-ponce, cor:std-zero-sobolev (a)–(d) (the weights, the transposed
  kernel, the three exhaustive cases of k), and thm:std-mazzeo-melrose (5).
- App A, the derived consequences of the quoted results:
  - the Rácz symmetrizer: Schur complement and characteristic directions, by computation;
  - the [KI03] potentials, by computation and against the source;
  - the [HKW18] horizon and surface gravity;
  - [Tre19]'s constant, and the semi-axes of E_ρ;
  - the [DS41] derivative formula;
  - the DLMF small-z and large-z forms.
- Ch 58, the explicit constants (lines 63–91). The chain from 3(1 − 2·10⁻⁵)·max(g(z)⁻², (13γ_C/40)²) to the six printed
  figures was checked, together with the safe direction of 25.15 > 27360/1088, the exact integers of [[thm:uc-integer]],
  and the statements on μ(h), h_μ, μ♭ and h♭ against [[thm:tr-transfer]], [[prop:tr-mu-small]], [[rem:tr-scope]],
  [[thm:tr-flat]] and [[prop:tr-flat-lower]].
- Ch 58, the gauges (lines 160–185). Checked against:
  - [[prop:np-10-1]] (iv-b): the τ⁻² energy rate, R⁵, the datum Q₀ transversal to the horizon, and that the scalar part
    of that datum cannot be dropped, by [[lem:np-10-1b]];
  - [[thm:harmonic-rate]] (a)–(c), [[thm:gd-2-3]] and [[prop:gd-r2-13]] (c).
- Ch 58, further families and localised data (lines 186–240). Checked against:
  - [[thm:two-dusts]], [[cor:class-two-dust]] (the inner sphere is not decided), and (V1)–(V3) of [[thm:vlasov]];
  - [[thm:charge-sign]] (a)–(c), mapped onto the three cases of the chapter;
  - [[thm:loc-bent-slice]] (0.0011596 ≤ 0.0012) and [[prop:loc-band]];
  - [[thm:civp-large]], [[thm:loc-cone-development]], [[cor:loc-axis-cones]] ([0, 7.2] × [0, 4.5]),
    [[thm:civp-axes]] (no focal sphere, through [[def:civp-axes-data]]), and the section's three shell results.
- Ch 58, at 10 l5 (lines 242–271). Checked against:
  - [[prop:tl5-scales]];
  - [[thm:ten-l5]] (b)–(c): the strip for u* < u₀; leaves with −1 < u < 0 inside the generator R = 1; marginally outer
    trapped sections with innermost point at u ≤ −1;
  - [[cor:tl5-cip-staged]] (C³ gluing), [[prop:tl5-cip-unique]];
  - [[thm:tl5-hf]] and its variants (u* < −1, and the closing condition among the hypotheses), and [[rem:tl5-beyond]].
- Ch 58, the remaining sections: every claim in sec:scope-domain, sec:scope-after and sec:scope-observations was read
  against its cited statement, and no discrepancy was found.
