## 7. The integrals SLAB-G did not validate: 𝔯, ε and ε_M (brief item 7)

**What was run.** SLAB-G's patched evaluator ev/levelM_sg2.py (b736011e), in my copy of ev/ with chainE.sh's settings
(ev/chainE_r.sh, ev/chainE_r1.sh: a per-job timeout raised for D*, nothing else changed), dumped @@V7_CASES@@ at the
record optimum. Each dump's json equals the XSC record on every key (calc/cmprec.py). Then validate_r.py, copied as
code/validate_r2.py with two switches added: MODES, and SLABS = `mass` for validate.py's equal-mass slabs (mix 0.2). The
original validate_r.py builds **uniform** slabs, unlike the report's S_F/S_M validation (its §4); with it the r_M bound at K = 50
would carry the uniform slabs' slack (0.15 to 0.20 on S_M, report §5.2). code/validate_r3.py adds ONLY = S or SW, which
runs the S-norms (and 𝔯_w) alone, cheaply, at larger K, so that the slab slack can be told from the evaluator's error;
r_M is the expensive part (987 s of the 1,024 s at (1, D_A), K = 50).

Leaves (natural numbers; validate_r.py's docstring): Rrho, R0 are 𝔯_w's coefficients of ϱ and η₀; rMr, rM0 𝔯_M's;
eMc = ε_M/(ϱη₀); conv_s = 𝒮[s_N[2R̂ic]] per unit f, conv_r the 𝒮 of ε's ϱ part. Load checks in every case: E′ = E on
all seven leaves (the evaluator's formula from the dumped arrays reproduces the record's leaves exactly), ς_t as the
evaluator forms it equals the dumped one (sig_check 0), rates nonnegative, n_circ 0 (∘ never chosen).

The S-norms are formed twice: with **weight 1**, which is the evaluator's form and the text's 𝒮₀ (𝒮 with φ replaced by
0, 3937), and with **e^(−φ)**, the text's 𝒮 (3930–3932). φ ≥ 0 gives 𝒮 ≤ 𝒮₀ (3958). Which one bears on a target
depends on how the proof spends the weight: P-APPC2 bounds 𝒮[s₄[2R̂ic]] ≤ 2f 𝒮₀[𝒢] (10156) and spends e^(−φ) on its
element targets, f_ij = f e^(φ_ij/2) (P-APPC2 1216), so for f the weight-1 reading is the right one; for the ϱ part of ε
the text's 𝒮 applies directly, since ϱ is a constant.

@@V7_TABLES@@

@@V7_READING@@
