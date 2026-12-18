# SCOPE-D: the direction-resolved first-order step, scoped and priced

Scope only. I edited no repository file and committed nothing. I read nothing under method/, drive/, extracted/ or
recovered/. g0w/ is untouched: I copied its program and printers into scratchpad/scoped/ and read its records in place.
- **Jobs.** One at a time, each under `nice -n 19`. After the coordinator's CPU message every job ran at autogroup
  nice 10:
  - the queue already running stayed in the autogroup the coordinator had set to 10, which I checked;
  - each later job ran in its own session that set `echo 10 > /proc/self/autogroup` first (`chain.sh`, `chainw.sh`).

  Before the message, the first three jobs and a five-second spot check (spot.py) ran at nice 19 alone.
- **Processes.** I touched no process but my own, and stopped none of my jobs. I stopped only my own launchers and
  schedulers, by TaskStop or by exact PID:
  - a pending launcher that would have started jobs outside the autogroup policy;
  - chain 16306, which would have lived past about 100 minutes;
  - chain 27287, whose wait could never fire;
  - chain 16133 and its scheduler 24762, to trim the plan; their running job (24764/24765) ran on to its end.

  No job was cut, and no record lost.
- **Chapter 87.** It changed under me (56924576, 9,641 lines, md5 0061f4d3; no text or label changed). I cite by label,
  with line numbers at 56924576. I measured the shifts as +54 for old lines in (1266, 3971] and +173 after, checking
  each cited line by its md5 (the message said +53 and +171). The evaluator does not read the chapter, and the records
  are unaffected.

**Labels:**
- **computed**: floating point, mine; programs and records under scratchpad/scoped/ (§5);
- **deduced**: an argument given here;
- **record**: G0w (notes/reports/G0w.md, records in g0w/), P-GRD19, P-GRD21 or chapter 87, cited.

**Summary.**
- **(i)–(iii) hold, and (ii) holds in a stronger form than P-GRD21 §1 (d) states (deduced).** Column 1 of D̂²Ψ(∂_γ, ·)
  does not keep 𝔨₂′. Through the commutator and the trace (lem:tl5-hf-recovery), its entries (1, 0) and (0, 0) combine
  into |T|⁻¹ D̂_(∂̃_γ) ℒ_TΨ, the derivative along ∂̃_γ := ê₄ + κ′ê₃. The trace's rotation entries are leaf derivatives.
  Only these keep full gradients:
  - the E₁-derivatives of the rotation words, with the coefficient κ′|b̂|e^ζ of the shift;
  - the couplings 𝔄, the nonlinear part and the residual inside 𝔣, and the term H·D̂²Ψ. These now carry |∂_γ^1| in place
    of |∂_γ|; |∂_γ^1| is 2^(−1/2) times the evaluator's bound of |∂_γ|.
- **The new constant (deduced; computed).** The leading part of the transport, |∂_γ|² (k₁^(D,r))² 𝔨₂′, becomes 𝔨_dir,
  formed from the directional constants of the face density at the point. 𝔨_dir/(|∂_γ|² K_rec² 𝔨₂′) is 0.04–0.06 in
  D_A and 0.04–0.33 in D\*. The root of the bracket falls by 0.30–0.80 decade (median 0.65–0.72), and the new bound is
  the smaller one at every point of every constant evaluated. So C₁^(υ,ψ)(ΓB) (the entry), 𝔨_rec and the one-word C₁
  fall by 0.18–0.33 decade at G0w's optimum.
- **Found on the way (deduced).** 𝔨₁ (lem:tl5-hf-sobolev) carries the 3 of (x + y + z)² ≤ 3(x² + y² + z²). The
  Cauchy–Schwarz inequality with the density's own weights gives 𝔨_γ = 1 + κ′/c + κ′²b̂²e^(2ζ)/((c + κ′)Ω̂²), which is
  0.34–0.37 times 𝔨₁ and attained. It lowers every C_S, and so C_P⁰, by 0.078–0.100 decade.
- **The price (computed).** D alone (the direction-resolved step) lifts nothing in D_A, where C_P⁰ leads afterwards.
  K alone (𝔨₁ → 𝔨_γ) lifts only where C_P⁰ was the ceiling. Together (DK) they give:

  | DK | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
  |---|---|---|---|---|
  | level 6 | +0.084 | +0.078 | +0.142 | +0.143 |
  | level 4 | +0.085 | +0.069 | +0.121 | +0.135 |

  Afterwards C_P⁰ leads 𝔰_\*'s supremum in all eight cases, by 0.04–0.29 decade over the entry (𝔨_rec at level 4). The
  closing binds at level 4 seed 2 D_A.
@SUMMARY_TAIL@
