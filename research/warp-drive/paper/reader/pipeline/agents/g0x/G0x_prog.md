
**The program.** The writer's `p23n/levelH.py` is G0w's `levelG.py` (md5 ee03a96b) with the writer's `mkH.py` applied. I
rebuilt it here from a copy of `levelG.py` with a copy of `mkH.py` (`mkHr.py`): `levelH_rebuilt.py` equals
`p23n/levelH.py` byte for byte (md5 20ad723f; computed). On it:
- `mkX.py` writes `levelX.py` (md5 44a5c1e8), adding only switches that are inert when unset:
  - `G0X_CZ=1`, the containment: the old quasilinear factors (min over the curves of min(c, κ′)/(c + κ′) and of
    κc/(1 + κc), each divided by √2 + ½, as before `P23TH`) in place of the least factors, 𝔰₁ = 𝔰₁^v = min(𝔰₀/2, c_\*κ_m/2, the run's cap) taken through
    the free path (𝔵^z computed exactly, with no clamp at 1/4), and 𝔵^z in place of 𝔵^ψ at every site of
    lem:tl5-hftheta-rec (R(μ) := 1 there). The least factors are still formed and recorded (`caps.c1new`, `c2new`, and
    per row `capvn` = 𝔰_(θ,Θ), `sbv` = 𝔰_♭), so that the record says whether the old choice is admissible in the new
    definition;
  - `G0N_CAPF`, G0w's price 𝔰_θ × 2, now scales HMAX (the bound on 𝔰₁ used in 𝔨_♯, (1 − h)⁻¹ and 𝔨_tr) with the cap,
    as the cap is what 𝔰₁ is bounded by; at CAPF = 1 the product is exact and nothing changes.
- `mkX2.py` writes `levelX2.py` (md5 8d4748aa), adding `G0X_MULTI=v,sf,cv`: the rule is evaluated again on the same
  constants in further modes, each kept apart in the record (`rule_v`, `rule_sf`, `rule_cv`): **v** is 𝔰₁ = 𝔰₁^v (the
  thresholds of P-GRD22, 𝔰₀/2 with the cap 𝔰₀ = min(𝔰_♭, 1/(2 sup k₃))), **sf** is S_F ÷ 2 in the closing, **cv** is
  ε's coefficient of ϱ ÷ 2. Every constant is formed once, before the rule's loop, and the switches these modes stand for
  (`P23FREE`, `P23SB`, `G0U_SFS`, `G0V_CVRS`) are read only in that loop (read in the code; and the checks below), so a
  mode gives what a run with that one switch changed gives. With `G0X_MULTI` unset `levelX2.py` runs `levelX.py`'s path.
- The writer's switches: `P23TH` (the least factors, change 3), `P23FREE` with `P23SB` (𝔰₁ free with the cap 𝔰_♭,
  changes 1 and 4: the candidates for 𝔰₁ are min(cap, x/((5/8) sup k₃ + x)) for every x level of the grid, cap =
  min(𝔰_♭, c_\*κ_m/2, 𝔰_(θ,Θ)), so that 𝔵^z = x where the cap does not bind), `P23REC` (𝔵^ψ in X^Θ, change 2; the
  parts with ϱ keep 𝔵^z). I read the writer's patch against the four changes of the brief and found each where it
  belongs (the factor formulas are the brief's 2cκ′/(c² + κ′²) and 2κc/(1 + κ²c²), minimised over the curves).

**Settings.** G0w's headline settings (`G0V_ONE=1`, L per face from {0, 0.3, 1, 2, 3, 5, 10, 30}, `G0V_LS=3`,
`P20K0=1`, 𝔫 by the rule w = ½, `P22NL=1 P22T3=1`, the zeroth-order forms with L₀ from {0, 0.1, 0.3, 1} at `G0V_L0`
0.3), each case at **one μ: G0w's optimum**, which is also the writer's in all eight cases (level 6 and level 4: 10⁻⁵ /
3 × 10⁻⁵ / 10⁻⁶ / 3 × 10⁻⁶). The machine was shared with three long jobs not mine and a job ran at about a fifth of a
core, so the three- and four-value μ grids were not affordable; §G0x.6 says what the single μ costs. With the round-23
switches on, as the writer: the 𝔰_♭ grid {10⁻², 10⁻³, 3 × 10⁻⁴, 10⁻⁴, 10⁻⁶} at level 4 and {10⁻³, 3 × 10⁻⁴, 10⁻⁴,
10⁻⁶} at level 6 (G0w's: {10⁻², 10⁻⁴, 10⁻⁶}, {10⁻⁴, 10⁻⁶, 10⁻⁸}), and the x grid extended by `G0L_XL` to 0.95 (the
writer's), and further by 0.96, 0.97, 0.98, 0.99, 0.995, 0.999 (mine). Runners `runX.sh`,
`runX2.sh`; queues `q*.txt` run by `schedX2.sh`.

**Labels:**
- **computed**: floating point, mine; scripts under `scratchpad/g0x/` (§G0x.7);
- **deduced**: an argument or bookkeeping given here;
- **record**: G0w, P-GRD23, the writer's report or records (`p23n/`), or R-P-GRD23, cited.
