## 4. Obstructions and caveats

- **Some of the evaluator's inputs are not valid bounds** (S-RIG, notes/reports/RIG-S3-A2.md at 8f29e4d3, record).
  - DZ1 = {1: 2.19, 2: 1.78} (levelJ.py:18), used as max_Z |D̂Z|, holds only at (1, D_A): the proved suprema are
    2.1399 / 1.9582 / 2.5162 / 2.1795 at (1, D_A) / (2, D_A) / (1, D\*) / (2, D\*).
  - DZ2 (levelJ.py:90, 736) falls below the proved lower bound at three seed-1 points.
  - zfr (𝔷, levelJ.py:337) is exceeded at 2 of 180 points, by up to 1.022. ZT holds in every case.

  My copy inherits all four unpatched (levelK.py:19, 91, 369, 750, 768). **Every gain in this report is a difference
  between two runs that share these inputs, so the gains should mostly stand.** DZ-FIX is measuring how far the pinned
  targets move; I did not duplicate it. From the code of levelK.py, this is what runs through them:
  - **𝔨_rec and 𝔐^(2).** 𝔷₁′ = 3 (ZT² + 6 DZ1²)^(1/2) and 𝔷₂′ = 2√7 DZ2 (:789–790) enter both entries, and 𝔨₁ =
    K_♯ K_rec (1 + 𝔷′) + … (:792). The coupling α_𝔄 is built from the Lie terms 3√7 DZ1 and 2√7 DZ2 of the zeroth-order
    step (:100–103, :124–126). With the proved DZ1 at D\*, 𝔷₁′ rises by 14 % / 22 % (s1 / s2), and the term with 𝔷₁
    (1.6 % / 2.3 % of 𝔨_rec, §1.3) adds about 0.001 / 0.002 decade (deduced). The coupling's DZ1 part rises too, by an
    amount I did not measure.
  - **J** acts on the transport term, which carries none of the four. Their growth only dilutes J's share of the entry,
    so J's gains may fall by a few per cent of themselves (deduced), not more.
  - **The C_S levers.** C_S (C_P⁰'s entry, the third way, C_S^h) carries μ𝔷² and d² = 6 DZ1² (:315–316), so Θ, D and
    the per-class way run through them. D's +0.0007 was measured at s1 D_A, where DZ1 holds. Where DZ1 must rise, the
    term D removes grows as DZ1², so D's fall of C_P⁰ would be larger than the 0.455 decade measured.
  - **P, P′ and X** act on S_M. The new factors carry none of the four: 𝔛^Ω_(1,t) (its 𝔨₂, 𝔨₂′, 𝔨₀^j and ϖ₁ come
    from the couplings' b, the face constants and the Lie constants of 𝒳, :129, :915, :939, :1737–1739), the new 𝔜
    with its direction-resolved column (SH_YCOL, :1794) and 𝔜′. The old 𝔜^l_(1,t) does carry them, through
    𝔩(𝔙₂) = [K_♯ K_rec (1 + μ^(1/2) 𝔷′) + … + α terms]_t (:1744, :1748). But it sits on the side of the condition that a
    larger value only loosens, and P10 drops that term, so the certificate stands. Every face takes the new option in
    every run measured (new_share 1), so the value of S_M carries none of them. I did not trace S_F or 𝔛₂'s λ̃.
    Their gains are exposed instead through what binds after them. After K, 𝔰_\* binds through 𝔨_rec at s1 and lies 0.022
    from binding at s2, where the writer's optima had it 0.049 / 0.058 away. If valid inputs raise 𝔨_rec, 𝔰_\* falls in
    every run and binds at K's point first. Held at the two optima, K's gain would fall by at most 0.049 / 0.036, to the
    difference of 𝔰_\* between them, 0.103 / 0.198 (deduced from the records; the rule re-optimises both runs, so this
    is an estimate, not a bound). That could happen in every case but s1 D_A through DZ1, and at s1 D_A through DZ2
    and 𝔷.
  - **The two ceilings of §2.1** (K, no S_M; K, no closing) are set on 𝔰_\*'s side, by leps_s (levelK.py:2336), which
    falls one for one with lsupW, the supremum of 𝔰_\*'s entries. So they carry DZ1, DZ2 and the coupling through
    𝔨_rec and are the most exposed figures of §2.1. S_M's value carries none of the four (above) and S_F I did not
    trace, so the lead of S_F over S_M after K is exposed, if at all, through S_F.
  - **Other figures that move with the inputs:** the coupling figure (halving it buys 0.027 / 0.011 at L4 D\*) and
    every lead between entries in §6's table.

- **The grid.** Every face supremum in the records is a maximum over the evaluator's nodes, as in every round. SK_YT's
  test and P10's lower bound use the same nodes and the same exact functions (|∂_γ|², (∂_γ^1)², 𝔳₀⁶ R⁻³), so they
  certify on the grid exactly as the writer's records do, no more.
- **One μ.** Every gain is at the writer's optimal μ for its case; with μ free it can only be larger.
- **P changes a definition the review leaned on.** R-P-GRD25 m1 restricts the carry-over of lem:tl5-hfxi-theta (d) at
  level four to an admissible choice. With "admissible in products" the restriction reads the same, since 𝔛^Ω_(1,t)
  carries none of 𝔰₁, 𝔵^z, 𝔵^ψ, so its forms with Ξ are itself; but the sentence at 87:11407–11408 must be rewritten with
  the products, and the reviewer will want the comparison of (d) through the constants with index Π re-read with it.
- **P's 𝔜 half is certified by a measurement, not by the text.** P10 shows the condition 𝔜_(o_t,t) ≤ 𝔜_(∘,t) holds in the
  text's forms with 0.048 decade to spare at the writer's optimum and 0.371 at K's (s1; [[P10s2b]]). A writer who adopts
  P should carry P10 (or its stronger form with the dropped terms restored) as a check of each run; a run in which the
  margin turned negative would be admissible only in the evaluator's forms, as round 25's were.
- **X rests on a clause read from a proof.** The split |Ψ|² = 𝔨₀^j P₀, |D̂Ψ|² ≤ 𝔨₂′ P₁, P₀ + P₁ ≤ e_o + κ′ e_i is in the
  proof of lem:tl5-hfj-face (a) (87:9172–9174), not its statement; it must be promoted to the statement. The second fact,
  that the remainders R′_(J,B) of μ² X₁ are zeroth order, is stated at 87:7171–7174 (in the proof of lem:tl5-hfu-mixed) for the same remainders. The words of
  𝒟_g and 𝒵_g must be checked to lie in ε_g's set with their weights, each word counted once; I checked the lengths
  (JB of length 2 to 4, σB of 2 to 3, ε_g over |C| ≤ 4) but not the weights 𝔬_C line by line.
- **SK_YT reads 𝔲_M back from the old 𝔜′.** The program does not store 𝔲_M; P5 recovers it per face from the old part with
  ϱ. It comes out on the evaluator's own grid of weights to 10⁻¹² (§2.6), but a writer should pass 𝔲_M explicitly.
- **J is exact, so it is the last of 𝔨_dir.** It is attained by a frame on every node; any further fall of C₁'s transport
  term needs a different form of the transport, not a sharper constant.
- **U touches fourteen statements** (§3), all of them a range or a citation of it. Containment is not at issue (the
  theorems hold for every υ in the range and the rule chooses), but the edit is wide for a gain at one case.
- **The C_S levers are dead at both levels** (with the present DZ1 and 𝔷; see the first bullet). Θ measured 0.0000, D [[D1c]]; the per-class way can only lower C_S, which
  enters no lead entry by more than 2 × 10⁻⁴ (𝔨_rec) or through an elasticity of about 0.004 (𝔐^(2), R-P-GRD25 n2).
- **The deduced figures** (§2.5) read the supremum point and are upper figures for the fall of their entry.
- **Appendix C.** Every gain above changes the level-four figures that Appendix C pins. I did not work on Appendix C;
  A-APPC3 is re-pinning it, and a round 26 that adopts P or X would hand it new targets.
