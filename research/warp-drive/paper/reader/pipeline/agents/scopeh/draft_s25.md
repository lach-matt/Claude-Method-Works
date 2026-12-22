### 2.6 Checks (computed)

- **Switches off.** The dump run (level 6, seed 1 D_A, μ = 10⁻⁵, every switch off) gives an rf block identical to round
  24's record, with no differences. Every block the later builds added is under its switch (SH_CSTAR included), and the one changed
  expression (the 𝔩_D, 𝔩_J of the first-order step) keeps its old form in the `else` branch of SH_EX1.
- **Settings.** The 𝔫-rule weight (0.5), the caps and the R22 lines of every relaunched log agree line by line with
  p24n's logs for the same case.
- **Each record re-checks itself.** cmpH.py recomputes the max-min at the record's own parameters from its entries and
  gets the recorded figure in every level-four run, and gives the figure with the old S_M at those parameters (§2.2).
- **SH_EX1 against the text.** With 𝔵 := 𝔵^ψ, the text's 𝔩_J^Π (87:10780) expands to
  𝔵(k₁^r − k₁^(D,r) + 2) + 𝔰₁(1 − 𝔵)(k₁^r − k₁^(D,r)), over 1 − 𝔵^ψ. That is the evaluator's SH_EX1 branch with 𝔥 for 𝔰₁.
  The old branch has 𝔥(k₁^r − k₁^(D,r) + 2𝔵) and the factor F_A, so it is larger term by term (deduced).
- **Memory.** Peak resident memory per job was 1.1 GB in D_A and 1.9 GB in D\* at both levels (hwm.txt).
