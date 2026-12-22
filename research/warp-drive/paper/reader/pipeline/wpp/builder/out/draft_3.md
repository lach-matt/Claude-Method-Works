## 3. Selftests (`wpp_tests.py selftest`, run [[DATE]]: all pass)

Every test asserts; a failure stops the run. Each has at least one negative control: a deliberately wrong variant that
the test must catch, and does. Output: `out/selftest.json` (md5 in §7).

| test | what is checked | how | negative control (must fail, and does) |
|---|---|---|---|
| T1, T2 exact counts | 𝔠^♮_n, 𝔠^♮_n(ν), 𝔠^D_n, 𝔠^(D,7)_n, the five kinds and 𝔠^ϱ_n, n = 0…4, as Balls | a second, independent transcription of the text's counts (def:tl5-hfs-bounds 5622–5641, eq:tl5-hfs-cn 5634–5637, 7360–7363, eq:tl5-hfaleph-counts 11803–11810, eq:tl5-hfe-rho 7557–7558) in exact arithmetic over ℚ(√5, √7) (Fraction coordinates on 1, √5, √7, √35), on [[SETS]] sets of rational letters (one the letter-free floor) and three μ; each Ball must contain the exact value. The add-up identity (b) (11823–11824) is checked exactly, and 0 ≤ 𝔠^(D,7)_n ≤ 7^(n/2)𝔠^D_n, 𝔠^D_n ≤ 𝔠^(2♮)_n. [[CHECKS]] checks | χ ignored (χ(0,0,2,2) = 1): 𝔠^(D,7)_4 changes, while n = 3 is unchanged (χ acts at n = 4 only); β₂'s inner range 8 in place of its own; 𝔠^(β) counted with k₄ ≤ 1: the add-up fails |
| T3 𝔮^Ξ | 𝔮^Ξ_(jj′) of eq:tl5-hfxi-recursion (10082) | [[T3N]] random coupling sets: the Ball recursion encloses the evaluator's float recursion (levelM_dz 147–162, transcribed); 𝔮_10, 𝔮_21, 𝔮_20, 𝔮_32, 𝔮_31 by hand | C(j, m) for C(j, m+1): [[T3NEG]] entries fall outside |
| T4 𝔠^Mq | 𝔠^Mq₁, 𝔠^Mq₂ (6214) | exact in ℚ(√5) and ℚ at the five 𝔰_♭ of the evaluator's grid; the evaluator's floats (2131) differ by at most [[T4D]] | 𝔤₀ for 𝔤₀ + √5: the evaluator's float falls outside |
| T5 products | 𝔨_A, 𝔨_B, the factor, the C_P's, 𝔎's, 𝔎^D's, 𝔎^ℵ, 𝔞_o, 𝔞_i, 𝔟's | two cases of [[T5N]] random inputs at the evaluator's magnitudes: the Ball assembly encloses the evaluator's float assembly (1737, 1832–1835, 2084, 2099, 2192–2203, 2210, transcribed), largest deviation [[T5D]]; the text's identities hold on Balls: C_P′ ≤ C_P^v, 𝔎′ ≤ 𝔎, 𝔎^ℵ ≤ 𝔎^D, 𝔨_B ≥ 1, the triples of thm:tl5-hfaleph4 nested; the Θ form of 𝔨_A at 𝔵^ψ = 0 lies below the first form 2k₁^μ + 2 (5770) | 𝔵^ψ_q < 0 is refused by the assertion, and with the factor 1/1.9 it would give C_P′ > C_P^v at [[T5NEG1]]; 𝔨_A = 𝔨_B = 10⁻³ (< 1) gives 𝔎^ℵ > 𝔎^D at [[T5NEG2]] |
| T6 provider | `WPPProvider.cell` encloses the products on cells | a base of monotone closed forms (exact enclosures, label PROVED) on [[T6N]] cells; [[T6S]] sampled points inside the cells; every sampled value of 𝔨_A, C_P^v, 𝔎, 𝔎^ℵ, 𝔎^D₀, 𝔞_o, 𝔟_o's η₀ coefficient, 𝔤_(𝒥,s) and 𝔤_ϱ^l lies inside its cell's enclosure; the label passes through (PROVED in, PROVED out); 𝔠^Mq₁ as a PROVED scalar | the reading at the cell's centre in place of the enclosure: 𝔎^ℵ exceeded at [[T6NEG]] |
| T7 store | the per-cell-id store against the per-request path | SLAB-G's own `Cells` (`lib/slabg.py`), 30 base cells, then children added by `Cells.children`; every requested `cell` and `corners` of the six kept names equal to the per-request path, largest deviation [[T7D]]; the store's builds are lean; 𝔤_(𝒥,s) and 𝔤_ϱ^l asked of the lean provider come from the full path and equal it exactly; a lean P1 has no 𝔤's | values looked up by position in the request instead of by cell id: [[T7NEG]] |
| PORT-B | `aleph.selftest` (PORT-B's own, imported unchanged) | the add-up identity on Balls, the evaluator's counts, 𝔎^D and 𝔎^ℵ contained at 1000 inputs in five settings | PORT-B's own: 𝔠^(o) keeping 𝔠^(β), β₁β₁ for (β₁ − 1)(β₁ − 1), 𝔨_A = 𝔨_B = 10⁻³ |

Cost of the run: [[STCOST]].

What the selftests do not check: they test the transcription against a second transcription (T1, T2) and the evaluator
(T3–T5), and the enclosure against sampling (T6). A misreading shared by the text's two transcriptions here and by the
evaluator would pass. The three reading points of §1.2 are of that kind and are stated as readings.
