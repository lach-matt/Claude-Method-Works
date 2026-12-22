# SCOPE-R: what remains to prove Appendix C's targets after round 27, and in what order

S = the scratchpad. All work is in S/scoper/: NOTES.md, labels.txt, k3probe/ and k3run/. No repository file was edited,
nothing was committed, and nothing was written in the repository root. S/bsolv/ and S/prodprep/ were not touched, and
no running process was touched. S/rig*, S/srig/, S/comb27/, S/dzfix/, S/pgrd27/, S/appc4/ and S/rappc4/ were only read;
what was needed was copied into S/scoper/. Nothing under method/, drive/, extracted/ or recovered/ was read. No Workflow
tool and no subagents. Every computation ran alone, at nice 19, autogroup 10, oom_score_adj 800, BLAS threads 1, with
more than 11,600 MB available at its start; peak RSS 1,845 MB, the longest 5 minutes 21 seconds of wall time.

Sources: chapters/87-ten-l5.md (md5 6a21e38a, 12,022 lines; line numbers below are this text's), proofs/P-APPC2.md
(md5 443c510e, 1,537 lines), notes/DECISIONS.md, and the reports S-RIG, P-RIG0, RIG-S1, RIG-S2, RIG-LIE, RIG-LIE2,
RIG-S3, RIG-S3-A, RIG-S3-A2, RIG-FAST, RIG-COND, DZ-FIX, DZ-FIX2, P-RES2, P-GRD24 to P-GRD27, COMB27 and A-APPC4. Where
a state decides a row, the code was opened: rig5w/cs.py, rig5w/lf3.py, rig5w/entry_pi2.py, rig4l2/k3b.py and
comb27/levelM_dz.py.

Labels: **(computed)** read from a run record or computed here; **(deduced)** read from the chapter or the code, or
argued from them; **(estimated)** a cost or size not measured; **(read)** taken from a report without re-deriving it.
Case order is (1, D_A), (2, D_A), (1, D*), (2, D*) unless a table says otherwise. Appendix C's own order,
(1, D_A), (2, D*), (1, D*), (2, D_A), is used only where its figures are quoted as printed.

## 0. Summary

**The inventory** (§1) has 40 rows. Thirty-nine are constants or groups of constants; the fortieth is δ_w, a budget
rather than an evaluated constant. By state:

| state | rows |
|---|---|
| PROVED | 8 |
| letter-free PROVED with float letters | 2 |
| built for index Π, needing a port | 5 |
| float only | 16 |
| not built | 8 |
| budget (δ_w), not evaluated | 1 |

Nothing that depends on the letters, the couplings or the rates is proved. Everything at index Ω, Λ or ℵ that is not a
letter-free point function exists only in the evaluator, as floats on its grid.

**Two findings change the targets before any proof is attempted.**

1. **K₃ is the growth model's float, and in (1, ·) it is below a proved lower bound** (computed, §1.2, §7).
   - The records carry the K₃ the evaluator used: 2,749.65, 8,209.20, 5,669.59 and 14,363.9 (the (2, D*) pins' row,
     θ = 0.8125: 26,013.3).
   - At COMB27's own (μ, θ, s_b), RIG-LIE2's proved points give K₃ ≥ 3,801.29 at (1, D_A) and ≥ 7,002.10 at (1, D*).
     These are ×1.382 and ×1.235 the values used.
   - Re-running the COMB27 evaluator at the case's fixed choice, with K₃ floored at that bound, gives:
     - (1, D_A): f −0.001 and ϱ −0.094 decades.
     - (1, D*): f −0.007 and ϱ −0.147 decades.
     - With K₃ = 1.08 L, the slack a cover is likely to leave: (1, D_A) f −0.001, ϱ −0.061; (1, D*) f −0.040.
   - **The ϱ_t pins of (1, D_A) and (1, D*) do not survive a proved K₃.** The f pin of (1, D*) is on the edge.
   - In (2, ·) no violation is shown: the points RIG-LIE2 proved give 5,644.80 and 7,626.19 at COMB27's θ, below the
     values used. Those are lower bounds at points, not the cases' suprema.
2. **f is still formed with 7^(j′/2) √15 ρ⁻¹, which is not a bound** (read: P-APPC2 1250–1253 and 1405, A-APPC4 1.7,
   P-RES2).
   - Re-formed with 𝒢^Φ_(j′) of lem:tl5-hfphi-residual (b), log₁₀ 𝒞_f rises by 0.509, 0.428, 0.616 and 0.473
     (P-RES2's v4w e).
   - f is divided by 𝒞_f, so **every f pin falls by roughly 0.43–0.62 decades** (estimated: P-RES2 measured 𝒞_f at its
     own choices, not COMB27's).
   - Seed 1's global chart recovers 0.254 and 0.358 of that, less any rise of B^Ξ.

**So the present pins cannot be proved as they stand.** The margins between the pins and their records are 0.0012 to
0.0050 decades. The plan below proves the constants and then re-pins once, from the proved figures, with the rule the
appendix already uses (bound/10, rounded down). The author's decision of 2026-12-04 is to prove the targets; that the
targets so proved will be lower than the printed ones is a consequence the coordinator should put to the author
(§6, D1).

**The port Π → ℵ (§2)** is eleven items. The letter-free ones are small:
- 𝔨_dir^Λ;
- the third way of C_S^Ω;
- the transport pairs;
- the counts by kind.

The large ones are:
- α_𝔄^(j,ν′,ℵ), which exists at no index;
- the face integrals S_F, S_M, 𝔯 and ε, with the options fixed on Borel sets.

What a port is worth is that round's measured gain in f:

| round | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| Ω (round 25) | +0.384 | +0.304 | +0.117 | +0.036 |
| Λ (round 26) | +0.152 | +0.234 | +0.009 | +0.006 |
| ℵ (round 27) | +0.100 | +0.339 | +0.022 | +0.009 |

In D* the ports are worth little; in D_A they are most of the target.

**The dependency graph (§3)** has five layers:
1. what is proved;
2. letter-free work that can be built now;
3. the letters, which need the K₃ cover;
4. the couplings, which need the same order-five jets;
5. the aggregates, then S5's certificates.

The cover, the coupling norms and a proved 𝒢^Φ need the same jets on the same cells. **They should be one pass.**

**The four open points (§4):**
- **(a)** Cover D^κ, not the evaluated set. Per-cell enclosures replace per-point values. Suprema go by branch and
  bound; the face integrals go as sums over τ-slabs.
- **(b)** Fix the options piecewise constant on the slabs' t-intervals, a finite union of intervals and so Borel. On
  each slab take the least *upper bound* of the slab's contribution, ∘ winning ties. The rule lifts; its cost is
  measurable in float now.
- **(c)** Bound |D̂T| by its per-cell enclosure, already proved in all four cases. It enters the third way of C_S^(f,Ω)
  (𝔨_(f,θ), 87:11092) and ϰ₀ (87:4613) as a bound term, so it is needed at WP-B and WP-G. It needs neither the letters
  nor the production.
- **(d)** Build the face integrals on the text's τ-slabs directly. τ₁ and τ₂ are linear in (u, v), so a cell's τ-range
  is exact, and face.py and phi.py already work in τ. Measured on G0w, moving to D^κ with φ in τ moved f by +0.146,
  −0.017, +0.675 and +0.316 (RIG-S1).

**Work packages (§5)**, nine. Costs per package are in §5. The whole route is about 110–620 core-hours, dominated by
the jets pass at 80–520 (estimated).

**Order (§6):** A, B and C now (float pre-flight, letter-free ports, the 𝒢^Φ code). After production: the jets pass,
then E, F, G and H, then S5. A builder could start WP-A and WP-B today.

The report is at S/reader/reports/SCOPE-R.md.

## 1. Inventory

### 1.1 The table

Rounds: 19 hfa, 20 hfj, 21 hfχ, 22 hfψ, 23 hfΘ, 24 hfΠ, 25 hfΩ, 26 hfΛ, 27 hfℵ. "S0" is sec:tl5-hfxi (P-RIG0) and
"Φ" is sec:tl5-hfphi (P-RES2); "≤ 18" means a section from before round 19.

States: **P** = PROVED (where, against which definition); **LF** = letter-free PROVED with float letters; **Π** = built
for index Π and needing a port; **F** = float only; **N** = not built.

**Thresholds and smallness:** hypothesis (a), 𝔰_*^ℵ < 𝔰₁ and eq:tl5-hftheta-s1.

| # | constant | governing definition (87:line) | last changed | state | where, and what decides it |
|---|---|---|---|---|---|
| T1 | c_* in the cap c_*κ_m/2 | def:tl5-hf-constants 4604; lem:tl5-hfxi-theta (a) 10281 | 23 | **P** | rig2/thresholds.py: exactly 3/8 (D_A) and 21/242 (D*), as RIG-S2 proved. The evaluator uses the same values (A-APPC4 1.2). |
| T2 | 𝔰_(θ,Θ) cap, = min(ϑ₁m₁, ϑ₂m₂) | lem:tl5-hfxi-theta (b) 10281 | 23 | **P** | rig2/thresholds.py proves m₁ and m₂. The cap is linear in ϑ, so COMB27's ϑ is arithmetic on proved numbers; the records' capv = c2coef·ϑ₂ (computed). |
| T3 | K₃ = sup_(D^κ) k₃^♮(ν), the second condition of eq:tl5-hftheta-s1, and so 𝔰₁ and 𝔵^z | lem:tl5-hfy-abs 6528, k₃^♮ 6031, eq:tl5-hftheta-s1 9779, lem:tl5-hfxi-thresholds (b) 9918 | 23 | **N** | rig4l2/k3b.py has k₃^♮(ν) in Ball arithmetic, and only lower bounds L exist (RIG-LIE2). COMB27's K₃ is the growth model's float, below L in (1, ·) (§1.2). |
| T4 | k₃^ψ and k₃^ψ(ν) suprema, and so 𝔵^ψ and 𝔵^ψ_q | eq:tl5-hfpsi-x 9422, lem:tl5-hfpsi-point 9465 | 22 / 23 | **N** | k3b.k3psi is in Ball arithmetic; there is no cover. |
| T5 | η₀ against 𝔰₁, hyp. (a): App C's budget η₀ = min(𝔰₁/2, (r/2)/(R₀ + r_M0), 𝔰₁/L_η) | lem:tl5-hf-linfty 4479; thm:tl5-hfaleph4 (a) 11929 | ≤ 18 / App C | **F** | The evaluator only; the coefficients R₀, r_M0 and L_η are not built. |

**Rates:** hypothesis (b).

| # | constant | governing definition (87:line) | last changed | state | where, and what decides it |
|---|---|---|---|---|---|
| R1 | the rates a_o and a_i (and ϑ₁, ϑ₂) | def:tl5-hf-rates 3875 | ≤ 18 | **F** | The evaluator's LP rates/(1 − t) are on u, not τ (A-APPC4 1.2); rig5w uses g0c's placeholder rates. |
| R2 | admissibility for (𝔅_N, E_o^N, E_i^N): 𝔅_N through ℭ^Ξ (ℳ_(m,ϰ), ℱ_(m,ϰ), ℋ_m), and Ē_o, Ē_i | eq:tl5-hf-bn 4265; lem:tl5-hf-allocation 3891; def:tl5-hfxi-terms 10008; lem:tl5-hfxi-couplings 10030; lem:tl5-hfxi-rates 10193 | S0 (unchanged at ℵ) | **N** | RIG-S3 rows R1 and R2. Not in any code. |
| R3 | φ and φ_ij | eq:appc-target (P-APPC2 1216) | ≤ 18 | **P** (given exact PL rates) | rig5w/phi.py: exact rational, outward-rounded. Its inputs (R1) are float. |

**Letter-free point functions.**

| # | constant | governing definition (87:line) | last changed | state | where, and what decides it |
|---|---|---|---|---|---|
| G1 | \|T\|, \|D̂T\|, max\|D̂Z\| (DZ1), 𝔷 (Gram form) | 87:3980, 5226 | ≤ 18 (Gram: S3-A2) | **P** | Per cell, and suprema over D^κ in all four cases: rig5w/tier2g.py, sup_s*_*_o1.npz (RIG-S3-A2 item 1). |
| G2 | \|D̂²Z\|, 𝔷′, ‖𝓡̂‖, ‖𝒞_(·1)‖, 𝔯_♯ | 87:5226ff, 8426 | ≤ 18 | **P** on cells | rig5w/order2.py. The supremum is enclosed for (2, D*) only (sup_s2_S_o2.npz); seed 1's order-2 table is not built. |
| G3 | Λ^R_0 = sup\|R̂\| | — | ≤ 18 | **P** | rig3c, bnbfull.py: all four cases, gaps 0.18–0.99 %, 2,824–6,358 cells, 84–189 s each (RIG-COND). |
| G4 | 𝔨_γ and the exact \|∂_γ\|; 𝔨_𝒳, 𝔗, K_rec^r, 𝔨_Γ^υ, 𝔷₁^υ, 𝔷₂^υ | eq:tl5-hfpi-dir 10659; lem:tl5-hfr-rec 8426 | 24 / ≤ 18 | **P** | rig5w/lf3.py, enclosed and contained at every test point (RIG-S3-A2 item 3). |
| G5 | λ̄_M, d_K², 𝔨_(γ∥)(β, λ) | lem:tl5-hfomega-rot; eq:tl5-hfomega-kgp | 25 | **P** | lf3.py and order2.py (RIG-S3-A2 item 6). |
| G6 | ϰ₀, 𝔞_o, 𝔞_i | def:tl5-hf-constants 4604 (ϰ₀ 4613) | ≤ 18 | **F** | Only the evaluator assembles them. ϰ₀'s inputs are P (G1); 𝔞_o and 𝔞_i need k₁ (F5). |

**Zeroth order.**

| # | constant | governing definition (87:line) | last changed | state | where, and what decides it |
|---|---|---|---|---|---|
| Z1 | C_S^(f,Ω) and C_S^(h,Ω): three ways, θ ∈ Θ_Ω | lem:tl5-hfomega-zero 11086 | 25 | **Π** | cs.py has the two ways of eq:tl5-hfa-cs with 𝔨_γ, not the third (read in the code). The third way's inputs are P (G1, G5). A Π bound is a valid upper bound of the Ω one (a minimum of three ways). |
| Z2 | C_P⁰ = max(𝔤₁C_S^(h), C_S^(f)) | def:tl5-hfa-constants 8959 | 25 (through Z1) | **Π** | cs.py C_P^(0,Π) and W_P0^♭ (RIG-S3). |
| Z3 | the transport pairs (c₀, c₁) = (𝔲 + 2r²𝔲⁻¹\|D̂∂_γ\|², 2𝔲⁻¹) and (𝔲 + 2r\|D̂∂_γ\|, 𝔲⁻¹) | lem:tl5-hfomega-transport 11143 | 25 | **F** | Closed forms; \|D̂∂_γ\| is P (RIG-S3 D1); only the evaluator forms the pairs. |

**First order and the recovery.**

| # | constant | governing definition (87:line) | last changed | state | where, and what decides it |
|---|---|---|---|---|---|
| F1 | 𝔨_dir^Λ | eq:tl5-hflambda-kdir 11442 | 26 | **Π** | lf3.py has round 24's eq:tl5-hfpi-kdir (read in the code); the Gram form is not built. |
| F2 | 𝔟_Π, Σ^Π, s_Π with 𝔨_dir^Λ | lem:tl5-hfpi-c1 10816; lem:tl5-hflambda-dir (c) | 26 | **Π** | entry_pi.integrand_C1, assembled and selftested with 𝔨_dir. |
| F3 | ϖ₁ and ϖ′ | 87:5791, 6480 | ≤ 18 | **N** | Need Λ₁ and Λ₂ (letters). |
| F4 | α_𝔄^(j,ν′,ℵ), with ℳ^ℵ and a_C^ℵ ≤ \|C\|ℳ^ℵ | eq:tl5-hfaleph-alpha 11836 | 27 | **N** | Built at no index: "not built anywhere yet" (RIG-S3-A2 §8). The evaluator's SL_K1L2 uses a float l² bound. |
| F5 | k₁^(j,ν′), k₁^(j,ν′,z), k₁^(j,ν′,p), k₁^(j,ν′,r), k₁^(D,r) | 87:5641–5643, 6615–6619, 6822, 8501 | 27 (through F4) | **N** | Need F4, the letters and K_rec. |
| F6 | 𝔩_D^Ω, 𝔩_J^Ω, 𝔩^(Ω,∂), and the families 𝔞_𝔄(B), 𝔞_𝔄(𝔚), 𝔞_𝔄(𝔙) | eq:tl5-hfomega-fam 11179; eq:tl5-hfaleph-family | 25 / 27 | **N** | RIG-S3 row L2/L3, never built: they need 𝔵^ψ and α. |
| F7 | C₁^Π(𝔚), C₁^Π, C₁^(Γ,Π), C₁^(υ,Π)(ΓB), C₁^(υ,Π), C_(1,ϱ)^Π, in their Λ/ℵ forms | eq:tl5-hfpi-c1 10829 | 27 | **Π** | entry_pi with FLOAT letters (entry_pi2.py: s1, xpsi, alphaA = 1.0 and varpi = 10⁻⁶ are stubs, read in the code). |
| F8 | 𝔨_rec = C₁^υ + 𝔷₁^υμ^½C₁^r + 𝔷₂^υμC_S^h + (1 − 𝔰₁)⁻¹μ𝔯_♯C_S^h | eq:tl5-hfr-krec 8643 | 27 (through its inputs) | **LF** | entry_pi.krec; the letter-free parts (G4, G2) are P and the letters are stubs. It binds 𝔰_* in D* and is the runner-up in D_A (COMB27 §3). |
| F9 | the entry (1 − 𝔵_q)⁻¹ max(C_P⁰, C₁, 𝔨_rec) and W = sup μ⁻² e^(φ/2) entry, 𝔰_*'s 𝔜 term | lem:tl5-hfv-rec 6366; eq:tl5-hfq-constants 6272 | 27 (through its inputs) | **LF** | bnbW.py and entry_pi2.py. W ∈ [3.74·10¹⁵, 7.60·10¹⁶] at (2, D*) with stubs, FLOAT (RIG-S3-A2). |

**Products at level four.**

| # | constant | governing definition (87:line) | last changed | state | where, and what decides it |
|---|---|---|---|---|---|
| P1 | the counts 𝔠^♮, 𝔠^D, 𝔠^(D,7), 𝔮_(jj′), 𝔤_N | eq:tl5-hfs-cn 5634; lem:tl5-hfd-words 7313 | ≤ 18 | **F** | The evaluator's cg and cg2. 𝔠^♮ is also in Ball arithmetic in k3b.py (for k₃ only). |
| P2 | the counts by kind 𝔠^(β), 𝔠^(o), 𝔠^(v), 𝔠^(δ), 𝔠^(𝔷) | eq:tl5-hfaleph-counts 11755 | 27 | **F** | levelM_dz.py's P27 block, with the assertion that they add up (read in the code). |
| P3 | 𝔨_A = 2k₁^μ + 2, 𝔨_B, 𝔰_P⁰, 𝔰_P′, 𝔓, 𝔓′ | 87:5767; lem:tl5-hfaleph-kinds | 27 | **N** | Need F5 and the letters. |
| P4 | 𝔎^ℵ, C_P′, 𝔎′, 𝔎, 𝔎^D_ϱ, 𝔎^D₀, 𝔑^M and C_P^v | eq:tl5-hfaleph-kd 11917 | 27 | **F** | The evaluator only. |

**Mixed products and the faces at level four.**

| # | constant | governing definition (87:line) | last changed | state | where, and what decides it |
|---|---|---|---|---|---|
| M1 | 𝔛^Λ_(1,t), 𝔛^Ω_(2,t) | eq:tl5-hflambda-factors 11519; lem:tl5-hfomega-mixed 11221 | 26 | **F** | The evaluator's grid faces. |
| M2 | 𝔜^Λ_(o,t), 𝔜′_(o,t), 𝔜″^u_(1,t), 𝔜^Ω_(2,t), and the choice of options | eq:tl5-hflambda-factors 11519; lem:tl5-hfomega-mixed 11221 | 26 / 25 | **F** | Options chosen on the grid's faces only (Placement). |
| M3 | S_M^ℵ, 𝔯_M^ℵ, ε_M^ℵ | def:tl5-hfaleph-constants 11904 | 27 | **F** | u-slices. |
| M4 | S_F^ℵ, 𝔯^ℵ, ε^ℵ (𝔞_o, 𝔞_i, C_∞, C_(∞,ϱ), C_(∞,0)) | def:tl5-hf-constants 4604; lem:tl5-hf4-linfty 4916; def:tl5-hfaleph-constants | 27 | **F** | u-slices; face.py's τ-faces exist for C_S tables only. |
| M5 | δ_w | lem:tl5-hfxi-data 10227 | S0 | budget | The data's own budget, through the split sp; not an evaluated constant. |

**The aggregate.**

| # | constant | governing definition (87:line) | last changed | state | where, and what decides it |
|---|---|---|---|---|---|
| A1 | η_ℵ, A_ℵ, B_ℵ, Y_ℵ, 𝔰_*^ℵ[𝔜], and the closing eq:tl5-hfaleph-closing4 | 11904–11934 | 27 | **F** | Scalar arithmetic once its inputs are bounds. |

**Appendix C's targets.**

| # | constant | governing definition | last changed | state | where, and what decides it |
|---|---|---|---|---|---|
| C1 | 𝒞_f = 2𝒮₀[𝒢^Φ_(j′)] | lem:tl5-hfphi-residual (b), 87:10509; P-APPC2 1225–1234 | Φ | **F** | P-RES2's v4w is lattice floats. The pins still use 7^(j′/2)√15ρ⁻¹ (levelM_dz.py 446, 1722–1723, 2584), which is not a bound. |
| C2 | 𝒢^ϱ_ij = max over \|J\| ≤ 3 of 𝒢^Φ_J(V) at μ = 1 | eq:appc-target (P-APPC2 1216); lem:tl5-hfphi-residual (c) | Φ | **F** | gres.py and P-RES2: lattice floats. |
| C3 | ε_cl = 0.1/(K_c(S_F + S_M)), ε_* = 𝔰₁(1 + √0.9)/(4K_aW), and f = sp·min(ε_cl, ε_*)/𝒞_f | S-RIG's chain; P-APPC2 1229–1253 | App C | **F** | The evaluator. |
| C4 | ϱ = min((1 − sp)ε̄/(c_r𝒞_ϱε + c_εMη₀), (r/2)/(R_ϱ + r_Mϱ), 𝔰₁/L_ϱ), its coefficients, and ϱ_t = ϱ/10 | S-RIG's chain; P-APPC2 1229–1253 | App C | **F** | The evaluator. |

### 1.2 K₃ (row T3): the evaluator's value against a proved bound

- **Which K₃ the evaluator uses (computed, read in the code).** levelM_dz.py 2168–2176 forms, at N = 4,
  k3n = 1.6 max_j(𝔠^♮_j(ν) + Σ_(j′<j) ν^((j−j′)/2) bl_(jj′) (𝔠^♮_(j′)(ν) + 1)) with C2.Nat(Lk, LR, s_b, ν), ν = μ^θ.
  - The letters are the growth model's (GM.to_fine of g0c/growth_*.npz).
  - K₃ is the maximum over grid nodes (2257–2258).
  - It sets 𝔰₁ = x/(0.625K₃ + x) at each grid level x, capped by min(s_b, c_*κ_m/2, capv) (2498–2507).
  - This is k₃^♮(ν) of 87:6031, the same quantity rig4l2/k3b.py encloses.
- **The values used, from the records' rule rows:**

| case | θ, s_b, μ | 𝔰₁ | x | K₃ used | L at the choice | ratio |
|---|---|---|---|---|---|---|
| (1, D_A) | 0.6875, 3·10⁻⁴, 10⁻⁵ | 1.16365·10⁻⁴ (set by x) | 0.2 | 2,749.65 | **≥ 3,801.29** | ×1.382 |
| (2, D_A) | 0.75, 10⁻⁴, 3·10⁻⁵ | 4.87235·10⁻⁵ | 0.25 | 8,209.20 | ≥ 5,644.80 (not the maximiser) | below |
| (1, D*) | 0.75, 10⁻³, 10⁻⁶ | 1.73554·10⁻⁴ (= capv) | 0.65 | 5,669.59 | **≥ 7,002.10** | ×1.235 |
| (2, D*), optimum | 0.875, 10⁻⁴, 3·10⁻⁶ | 5.01231·10⁻⁵ | 0.45 | 14,363.9 | ≥ 7,626.19 (not the maximiser) | below |
| (2, D*), the pins' row | 0.8125, 10⁻⁴, 3·10⁻⁶ | 4.92031·10⁻⁵ | 0.8 | 26,013.3 | ≥ 12,753.06 | below |

- **How L was obtained (computed, k3probe/probe.py).** k3b.k3 was evaluated in Ball arithmetic at RIG-LIE2's four
  final points, from the proved lower letters stored in finalpts.json, with COMB27's (s_b, θ, μ).
  - Each point is proved to lie in D^κ, and k₃ is nondecreasing in every letter, so each value is a proved lower bound
    of K₃ at that choice.
  - At RIG-LIE2's own constants the probe reproduces its L exactly: 3,791.25, 8,614.12, 6,944.90 and 12,753.06.
  - In (2, ·) the points were the maximisers at θ = 11/16 and 13/16, not at COMB27's θ, so they bound K₃ only from
    below there. A scan at COMB27's θ (WP-A) settles those two cases.
- **What it costs (computed, k3run/).** COMB27's evaluator was copied, with a two-line switch SCOPE_K3F that floors
  K₃, and run in ZSC at the case's fixed choice (G0V_TH, TH2, SB, SPL as COMB27's own chainR runs), the rule
  re-choosing x and 𝔰₁. Figures are log₁₀ of f/10 and ϱ/10.

| case | run | K₃ | x, 𝔰₁ | f/10 | ϱ/10 | Δf, Δϱ against C0 |
|---|---|---|---|---|---|---|
| (1, D_A) | C0 | 2,749.65 | 0.2, 1.1637·10⁻⁴ | −20.61018 | −20.46025 | — |
| (1, D_A) | KL | 3,801.29 | 0.3, 1.2626·10⁻⁴ | −20.61121 | −20.55470 | −0.0010, −0.0945 |
| (1, D_A) | K8 | 4,105.39 (1.08 L) | 0.3, 1.1691·10⁻⁴ | −20.61121 | −20.52128 | −0.0010, −0.0610 |
| (1, D*) | C0 | 5,669.59 | 0.65, 1.7355·10⁻⁴ | −27.68258 | −27.51394 | — |
| (1, D*) | KL | 7,002.10 | 0.75, 1.7135·10⁻⁴ | −27.68926 | −27.66120 | −0.0067, −0.1473 |
| (1, D*) | K8 | 7,562.27 (1.08 L) | 0.75, 1.5866·10⁻⁴ | −27.72268 | −27.66120 | −0.0401, −0.1473 |

- **One unexplained offset.** The fixed-choice control C0 is better than COMB27's full-rule record at the same choice,
  by 0.0073 / 0.0076 (1, D_A) and 0.0145 / 0.0145 (1, D*) in f / ϱ. Shown against the record:

| case | record (f/10, ϱ/10) | C0 (f/10, ϱ/10) |
|---|---|---|
| (1, D_A) | −20.61750, −20.46780 | −20.61018, −20.46025 |
| (1, D*) | −27.69710, −27.52847 | −27.68258, −27.51394 |

  Restricting a maximisation should not raise it, so some quantity in the evaluator depends on the lists of choices.
  It was not traced. Every Δ above is between runs at the same restriction.
- **Against the pins.** Applying the Δ to the record (the lower of the two baselines) gives:

| case | target | pin | figure with the Δ | holds? |
|---|---|---|---|---|
| (1, D_A) | f | −20.62 | −20.6185 | holds |
| (1, D_A) | ϱ_t | −20.47 | about −20.56 | **fails** |
| (1, D*) | f | −27.70 | −27.704 at L; −27.737 at 1.08 L | **fails** |
| (1, D*) | ϱ_t | −27.53 | about −27.68 | **fails** |

  On the C0 baseline, (1, D*)'s f at L would hold (−27.6893).
- **Why f barely moves at (1, D_A).** The closing binds there (COMB27 §3). The rule raises x from 0.2 to 0.3, which
  raises 𝔰₁, and the (1 − 𝔵^z)⁻¹ cost falls on the ϱ route. In D* 𝔰_* binds through 𝔨_rec, so once x stops at a grid
  level, f follows 𝔰₁. A finer grid of x levels near the needed value (0.7597 at (1, D*) with 𝔰₁ held at the cap)
  would cut that cost; the text allows any 𝔵^z in [0, 1).
- **The threshold.** At (1, D*), (8/cap − 8)/5 = 9,217 against K₃ ≥ 7,002: the cover must prove K₃ within ×1.32 of L
  in the hot region (RIG-LIE2 had ×1.33 at s_b = 3·10⁻⁴).

## 2. The port Π → ℵ

The S2 and S3 code is at index Π (round 24) wherever it is past the letter-free layer: cs.py, lf3.py, entry_pi*.py and
bnbW*.py. Every constant with index ℵ is at most the one with index Π that it replaces, but for most of them only for a
choice admissible in products (thm:tl5-hfaleph4's last sentence). Appendix C's choice is free, so Π bounds do not bound
S_M and 𝔯_M there.

**Where Π bounds are still valid upper bounds of the ℵ constants at any choice (deduced):**
- C_S^Ω ≤ C_S^Π: a minimum that includes the Π ways;
- 𝔨_dir^Λ ≤ 𝔨_dir;
- α^ℵ ≤ α;
- 𝔎^ℵ ≤ 𝔎^D;
- 𝔛^Λ ≤ 𝔛^Ω.

**Where they are not:** the option factors 𝔜 and the products S_M and 𝔯_M built from them.

So a Π build can serve as a fallback upper bound for everything except the mixed products. It then loses the rounds'
gains (§0).

### 2.1 What rounds 25–27 changed that the code does not implement

| # | round | item (text) | in the S2/S3 code | missing | size: agent / compute (estimated) |
|---|---|---|---|---|---|
| Π1 | 25 | C_S^(f,Ω), C_S^(h,Ω): third way (lem:tl5-hfomega-zero 11086) | cs.py ways 1–2 with 𝔨_γ; inputs λ̄_M, d_K², 𝔨_(γ∥), \|D̂T\|, 𝔨₀^j enclosed | the third way per cell, minimum over Θ_Ω's 8 values of θ, minimum with ways 1–2 | ½–1 day; 1–2 h per case (cs face tables, 30–60 min each, RIG-S3) |
| Π2 | 25 | transport pairs (c₀, c₁) (11143) | \|D̂∂_γ\| enclosed (D1) | closed forms per cell and per 𝔲 ∈ U_Ω | ¼ day; seconds |
| Π3 | 25 | 𝔩_D^Ω, 𝔩_J^Ω, 𝔩^(Ω,∂) (eq:tl5-hfomega-fam 11179) | nothing (the Π 𝔩 of RIG-S3 row L2 was never built) | the families, with 𝔵^ψ and α^ℵ | 1 day; minutes, after the letters |
| Π4 | 25 | options o = (𝔲, pair) on Borel sets; 𝔛^Ω_(2,t), 𝔜_(o,t), 𝔜′_(o,t), 𝔜^Ω_(2,t), S_M^Ω, 𝔯_M^Ω (lem:tl5-hfomega-mixed 11221) | face.py's τ-face tables (for C_S) | face integrals on τ-slabs with an option fixed per slab (§4 b, d) | 2–3 days; 3–15 core-hours per case (with Λ5 and ℵ3) |
| Λ1 | 26 | 𝔨_dir^Λ = max(λ_Λ, λ_M⁻¹𝔨_γ) with 𝔨_ℓ^Λ = R⁻²e^(2(P+Q))\|∂_γ^∥\|²𝔨_(E₁) + 𝔨̃_γ tr M⁻¹ (eq:tl5-hflambda-kdir 11442) | lf3.py's eq:tl5-hfpi-kdir; all inputs enclosed | the Gram form, monotone selftest | ≤ ½ day; minutes |
| Λ2 | 26 | 𝔨_dir^Λ in 𝔟_Π, Σ^Π, s_Π, so in every C₁ and C_(1,ϱ) (def:tl5-hflambda-constants 11593) | entry_pi.integrand_C1 with 𝔨_dir | swap the provider | hours; minutes per case |
| Λ3 | 26 | 𝔛^Λ_(1,t) = C_(E,3)𝔵₃^½[(𝔨₂′ + ϖ₁𝔨₀^j)^½]_t (eq:tl5-hflambda-factors 11519) | nothing | per slab; ϖ₁ needs Λ₁, Λ₂ | part of Π4 |
| Λ4 | 26 | 𝔜^Λ_(o,t) with 𝔨_dir^Λ | nothing | per slab and option | part of Π4 |
| ℵ1 | 27 | α_𝔄^(j,ν′,ℵ): ℳ^ℵ, a_C^ℵ ≤ \|C\|ℳ^ℵ (eq:tl5-hfaleph-alpha 11836) and its entry into every k₁ | nothing at any index | operator norms of v ↦ 𝔭²_(Z′)·ℛ^V v on the Euclidean family per cell (recovery map ℛ_p, 𝔭_K) | 2–3 days; in the jets pass (§5 WP-D) |
| ℵ2 | 27 | counts by kind and 𝔎^ℵ, C_P′, 𝔎′ (eq:tl5-hfaleph-counts 11755, eq:tl5-hfaleph-kd 11917) | k3b.py's Nat, c2 and c3 in Ball arithmetic (𝔠^♮ only) | the five kinds in Ball arithmetic (transcribe levelM_dz.py's P27 block, keep its add-up check as a selftest); 𝔎^ℵ is scalar | ½ day; seconds per cell |
| ℵ3 | 27 | the family bound (L, r, m′) for 𝔞_𝔄(B), 𝔞_𝔄(𝔚), 𝔞_𝔄(𝔙) (eq:tl5-hfaleph-family) | nothing | scalar bounds from ℵ1 | hours |

**Unchanged at ℵ and not built either:**
- the recursion of lem:tl5-hfxi-couplings (ℳ_(m,ϰ), ℱ_(m,ϰ), ℋ_m, ℳ′, ℱ′, ℋ′; R2 of RIG-S3);
- 𝔠^♮, 𝔠^D, 𝔠^(D,7), 𝔎^D_ϱ, 𝔎^D₀, 𝔑^M (float only);
- the rates' admissibility.

They are not ports, but they sit on the same path. υ_Λ = 9 − √79 acts at N ≥ 6 only and needs nothing at level four.

**Note on the evaluator.** "the third way minimum with the earlier way (SH_KEEP)" is taken by R-A-APPC3 n-3 to be the
text's minimum of three ways. A-APPC4 §5.7 left that unchecked, and it was not re-derived here. A proved Π1 settles it,
because it implements the text.

## 3. Dependency graph

Arrows read "is needed by". Rows on one line do not depend on each other.

```
L0 PROVED now: engine (tmk, ball, rhat), che chart, D^κ ball filter;
   G1–G5 (order-1/2 point functions, 𝔨_γ, λ̄_M, d_K², 𝔨_(γ∥)), T1–T2 (c_*, m₁, m₂), φ for PL rates (R3)
     │
L1 letter-free, buildable NOW (beside production)
   Λ1 𝔨_dir^Λ ─► Λ2 (𝔟_Π, Σ^Π, s_Π)
   Π1 C_S^Ω (third way; uses |D̂T|, d_K², λ̄_M, 𝔨_(γ∥)) ─► Z2 C_P⁰
   Π2 transport pairs;   ϰ₀ (G6, |D̂T| enclosure);   seed-1 order-2 table (G2)
   ℵ2 counts by kind in Ball (letters as inputs, code only)
   𝒢^Φ code + validation (C1, C2: letter-free but order-4/5 jets, like the letters)
   slab machinery for S_F, S_M, 𝔯, ε with options per slab (§4 b, d), run with stub letters
     │
L2 needs the LETTERS (the K₃ cover, order-5 jets on cells)
   K₃^Ξ, k₃^(ψ,Ξ), k₃^(ψ,Ξ)(ν) ─► 𝔰₁, 𝔵^z, 𝔵^ψ, 𝔵^ψ_q (T3, T4)
   ϖ₁, ϖ′ (F3);  the counts' values (P1, P2);  𝔛^Λ_(1,t) (Λ3)
     │
L3 needs the COUPLINGS (same jets: 𝔭_K, ℛ_p)
   ℳ^ℵ, a_C^ℵ ─► α^ℵ (ℵ1) ─► k₁'s (F5) ─► 𝔨_A, 𝔨_B, 𝔓 (P3); 𝔩^Ω and 𝔞_𝔄 families (Π3, ℵ3)
   ℳ_(m,ϰ), ℱ_(m,ϰ), ℋ_m ─► ℭ^Ξ ─► 𝔅_N ─► rates' admissibility (R2), with exact PL rates on τ (R1)
     │
L4 the constants and the aggregate
   C₁ family, C_(1,ϱ) (F7) ─► 𝔨_rec (F8) ─► entry, W (F9)
   𝔎^ℵ, C_P^v (P4);  S_F, S_M, 𝔯, ε, ε_M on τ-slabs (M1–M4)
   ─► η_ℵ, A_ℵ, B_ℵ, Y_ℵ, 𝔰_*^ℵ, closing, 𝔰_*^ℵ < 𝔰₁ (A1)
   ─► ε_cl, ε_*, f with 𝒞_f (C1, C3);  ϱ with its coefficients, η₀ (C4, T5)  ─► re-pin
     │
L5 needs the PRODUCTION'S ELEMENTS (S5)
   certificates B^(ab)_(ij,α) per element against f_ij = f e^(φ_ij/2), ϱ_ij = ϱ_t/(2𝒢^ϱ_ij); η₀ < 𝔰₁ on the data
```

- **Only L5 needs the production.**
- 𝒢^ϱ_ij needs the element domains U_ij, which the configuration fixes (sec:appc-parameters), not the production's
  values. So 𝒢^ϱ_ij belongs to L1/L2, not L5.
- The rates (R1/R2) feed φ, which enters W, S_F, S_M, ε and every element target. **The rates must be fixed before any
  aggregate is final.**

## 4. The four open points of the Placement

### (a) Grid points → cells; cover D^κ or the evaluated set

**Proposal: cover D^κ itself.**
- Use chart cells in (t, σ, x), as rig3c and rig5w do.
- Drop the cells the ball filter proves to miss D^κ: bnbfull's τ-bounds at the cell's corner, or bnbk3's `flags`.
- Keep straddling cells whole.

**Why D^κ and not the evaluated set** (deduced):
- The text takes every point function at points of D^κ and nothing else (DZ-FIX2 §1).
- The evaluated set u ≤ u* adds wedges near u* and v*, where the constants are largest. G0x's (2, D*) K₃ maximum,
  26,013, lay outside D^κ; the maximum inside was 17,629 (RIG-LIE2 §1.1).
- RIG-S1 measured D^κ with φ(τ) against the rectangle on G0w: +0.146, −0.017, +0.675 and +0.316 in f (with the LP
  re-solved on τ). Covering the superset would only cost.

**Per kind of constant:**

| kind | examples | proposal | cost driver |
|---|---|---|---|
| suprema over D^κ | W, K₃, 𝔨_rec's place in 𝔰_*, sup k₃^ψ | branch and bound: refine only cells whose upper bound is within a tolerance of the best proved lower bound | RIG-COND (b): Λ^R_0 at (1, D_A) to 0.19 % in 2,824 cells and 92 s; the other cases 0.18–0.99 % in at most 6,358 cells and 189 s. A uniformly tight cover would need 10⁷–10⁸ cells and is not needed. |
| integrals of face suprema | S_F, S_M, 𝔯, ε, ε_M | sums over τ-slabs, Σ_k \|I_k\| · sup over slab k (see (d)) | the slab count, and a B&B sup per slab |
| per-element suprema | 𝒢^ϱ_ij | cells aligned with the element grid of sec:appc-parameters | — |

**What carries over from the per-point gains.** Every point function with the per-point DZ inputs (dz1pt, ztpt, dz2,
zfr) takes its cell's upper enclosure: tier2g, order2 and lf3 already return (upper, lower) per cell. All of chapter
87's forms are nondecreasing in each enclosed ingredient (lf3's selftest). DZ-FIX2's per-point gain, +0.15 to +0.30
decades against the domain supremum, survives in proportion to the cells' resolution near each constant's maximiser.
One isotropic halving at K = 3 brought k₃ to within 2–8 % of the sampled maximum (RIG-LIE2 §0).

**Risk:**
- In D_A, f ∝ 1/(S_F + S_M) through ε_cl (COMB27 §3). A 5 % over-estimate of S_F + S_M costs 0.021 decades.
- In D*, f follows 𝔰₁/W, so 5 % on W costs the same.
- Either is beyond the pins' rounding margins, so the re-pin of §0 absorbs it.

### (b) Options fixed on Borel sets, and whether the least-𝔜^Λ rule lifts

**Proposal.**
- Partition [−10, u*] into the τ₁-intervals I_k of the slabs in (d), and fix one option o_k = (𝔲_k, pair_k) on each.
  A finite union of intervals is Borel, so the choice is measurable as lem:tl5-hfomega-mixed requires. The theorem
  holds for every choice (thm:tl5-hfaleph4), so no admissibility in products is needed or claimed.
- For each slab and each of the 195 options (97 weights × 2 pairs, and ∘), bound the slab's contributions to S_M (with
  𝔛^Λ·𝔜^Λ_(o)) and to 𝔯_M (with 𝔜′_(o), 𝔜″) from the same cell bounds. Take o_k = the option of least upper bound of
  the S_M contribution, ∘ winning ties and the least weight among equals, as levelM_dz.py 1906–1927 does on faces.

**The rule lifts as a rule:** it is a minimum over a finite set of upper bounds.

**Whether it keeps the targets depends on how fast the faces' optimum moves in t.**
- U_Ω's weights step by 10^(7/96) = ×1.183.
- On a slab with one option, the loss against the per-face optimum is at most the variation of 𝔜^Λ_(o,t) over I_k
  for the face-optimal options inside I_k.
- **Measure it before proving:** the evaluator's option loop can be forced to one option per interval of t (a float
  run, 3–5 minutes per case, WP-A), and the slab edges set where the face optimum changes.

**One caution (computed by A-APPC4 §1.6).** The option taken also enters the ϱ route through 𝔜′. At the diagnostic
level 𝔵^z = 0.05 it exceeds ∘ there by 10^0.21–0.27. With one option per slab, ϱ must be formed with the same o_k. So
the choice that minimises f's route can cost ϱ, as it does on the grid now.

### (c) What bounds the approximant's |D̂T| in a proof, and at what stage

**Where it enters (deduced, 87):**
- the third way of C_S^(f,Ω), as 4(1 − θ)⁻¹(d_K² + |D̂T|²)𝔨₀^j in 𝔨_(f,θ) (lem:tl5-hfomega-zero, 87:11092; the
  evaluator's DT2_ = 4|D̂T|², levelM_dz.py 370–387);
- ϰ₀ = (√5 + 1/2)|T|𝔤₀² + |D̂T| + (1/2)|div T| + (√5 + 1/2)𝔡|T| (87:4613), and so 𝔞_o, 𝔞_i, S_F, 𝔯 and ε.

Both are **bound terms, not choices**, so a proof needs an upper bound of |D̂T| at every point of each cell.

**Proposal: the per-cell upper enclosure of |D̂T|**, from the order-1 tables (rig5w tier2/tier2g, sup_s*_*_o1.npz).
- It is PROVED in all four cases (RIG-S3-A2 item 2), at every cell of the cover the tables use.
- It is letter-free: no letters and no production are needed.

**Stage:**
- WP-B, for C_S^Ω (Π1);
- WP-G, for ϰ₀ in the face integrals.

**Cost.** At all 26,640 grid points the program's |D̂T| lies inside its thin-box enclosure, boxes at most 2⁻²⁴ wide
(DZ-FIX2's run-time assertion). On cells the cost is the variation of |D̂T| over the cell, the same resolution
question as (a).

**Where a float |D̂T| may stay:** only where it defines a free choice. The weights 𝔲₀ and υ need continuity only, and
may be multilinear on cells (lem:tl5-hfxi-choices 10252). A value fixed at grid nodes and interpolated multilinearly is
such a function.

### (d) The faces as u-slices against the text's faces

**The text's integrals are over τ.** S_F is μ^(−N/2)(∫_(−10)^(u*) sup_(Σ₁(t,v*)) (𝔞_o C_∞ e^(φ/2)) dt
+ ∫_(1/2)^(v*) sup_(Σ₂(u*,t)) (𝔞_i C_∞ e^(φ/2)) dt) (87:4604ff), with Σ₁ the level sets of τ₁ = u + κ′(v − ½) and Σ₂
those of τ₂ = v + κ(u + 10). The evaluator integrates over u-slices. The shift is at most 0.03 in u (κ′ = 0.01,
v ≤ 7/2).

**Proposal: build every face integral on τ-slabs directly.** With slabs I_k in τ₁ (and J_l in τ₂),
∫ sup_(Σ₁(t)) F dt ≤ Σ_k |I_k| · max over the cells meeting slab k of the cell's upper bound of F.
- τ₁ and τ₂ are linear in (u, v), so a cell's τ-range, and so which slabs it meets, is exact.
- φ is monotone in τ₁ and τ₂, and phi.py already gives sup φ over a τ-box.
- face.py already builds τ-face tables for C_S.
- Nothing then rests on u-slices, and **there is no need to show that the u-slice integrals bound the text's.**

**Cost (estimated).**
- 100–500 slabs per case.
- Each slab's maximum is a B&B over the cells meeting it: 1–3 k cells at 0.035 s per order-2 cell (RIG-S3 §2).
- The options of (b) are evaluated on the same cell bounds at the cost of arithmetic.

**Risk, measured on neighbouring questions:**
- S-RIG E4 put the strip −2.0228 < u ≤ −2 at about 0.06 decades in D_A.
- RIG-S1's tilt1, D^κ with φ(τ) and the LP on τ, raised G0w's f in three cases and lowered (2, D_A) by 0.017.
- RIG-S1 also found that the rates must become functions of τ. G0w's node rates read at τ needed an 11.7 % margin at
  (1, D_A), about 0.5 decades. Re-solving the LP on τ gave λ_max 0.9995 and 0.998: admissible at the nodes with very
  little room, which is why WP-E's cell test is a risk.

## 5. Work packages

Costs are core-hours: (measured) where a run of the same code exists, otherwise (estimated). "Now" means it can run
beside production at nice 19. The machine has four cores; production's `rule` and the reference `solver_qd_fix` hold
about 3.3 of them (ps, read only). Evaluator-sized jobs ran here in 3–5 minutes wall.

| WP | inputs → output | cost | now? | risk to the targets (margins ϱ − f: 0.150 / 0.121 / 0.169 / 0.039 decades; pins 0.0012–0.0050 above their records) |
|---|---|---|---|---|
| **A** Float pre-flight | COMB27's evaluator, P-RES2's 𝒢^Φ, RIG-LIE2's points → the targets the proved route can reach, before any proving: (i) L scans of k₃ at COMB27's (μ, θ, s_b) in (2, ·), as RIG-LIE2 part1c; (ii) K₃ floored at L, 1.05 L and 1.10 L in all four cases, rule re-chosen; (iii) f re-formed with 𝒢^Φ_(j′) (v4w e; v4w g in seed 1); (iv) one option per t-interval, and τ-slabs (float); (v) a finer x grid near the needed 𝔵^z | (i) 0.5–2 (estimated, from finalpts.py: 304 s CPU for four full-mode points); (ii)–(v) about 0.1 per run (measured, 3–5 min), 20–40 runs: 2–4. Total 3–6 | yes | None (float). It measures the re-pin: §1.2 shows the K₃ part, (iii) the 0.43–0.62 decades of f. |
| **B** Letter-free ports | lf3, cs, order2, k3b → 𝔨_dir^Λ (Λ1), its use in 𝔟_Π, Σ^Π, s_Π (Λ2), C_S^Ω third way and C_P⁰ (Π1), the transport pairs (Π2), ϰ₀ with \|D̂T\| enclosed, counts by kind in Ball (ℵ2), seed 1's order-2 table (`supbb.py 1 S 2 16 8 8 0.05 2600`) | 4–10 (estimated: cs face tables 30–60 min per case, RIG-S3; order-2 table about 30 min, RIG-S3-A2) | yes | None to the targets: ports only tighten towards the evaluated values. A port may expose an evaluator-text difference, as DZ1/DZ2 did (RIG-S3-A2 item 3). |
| **C** 𝒢^Φ proved | lie5c's words in TMK, che, frame F^Φ → 𝒢^Φ_J(V) per element (\|J\| ≤ 3, μ = 1) for 𝒢^ϱ_ij; 𝒢^Φ_(j′)(μ) over D^κ for 𝒞_f | code and validation on a few cells: ≤ 1, now. The full run: 15–60 per seed standalone (estimated: words of length ≤ 4 on order-4/5 jets, about 20 s per cell, like the cover's full letters: RIG-LIE2's coarsest level, 4,080 cells in about 23 core-hours; float gres about 18 min per seed, some 65 chunks of 15–20 s), far less inside WP-D | code now; the run in WP-D | Decides f directly (f ∝ 1/𝒞_f): −0.43 to −0.62 against the pins' old form (P-RES2), of which seed 1's chart recovers 0.25 / 0.36 less any rise of B^Ξ. |
| **D** The jets pass, after production (author, 2026-12-05) | rig4l2's cover → per-cell bounds of the letters Λ_k, Λ^R_k, H_k, **stored**, so K₃, k₃^ψ and k₃^ψ(ν) can be formed at any (μ, θ, s_b) by k3b alone; on the same cells, ℳ^ℵ, a_C^ℵ (ℵ1) and the coupling norms ℳ_(m,ϰ), ℱ_(m,ϰ), ℋ_m, ℳ′, ℱ′, ℋ′ (R2), and WP-C's 𝒢^Φ | cover 26–130 per seed (RIG-LIE2, estimated); couplings and 𝒢^Φ add about 50–100 % (estimated). Total 40–260 per seed, 80–520 both: 10–65 h wall per seed on four free cores | no (decision: production, then the cover) | K₃ ≥ L costs, at L to 1.08 L (computed, §1.2): f −0.001 at (1, D_A) and −0.007 to −0.040 at (1, D*); ϱ −0.06 to −0.09 at (1, D_A) and −0.15 at (1, D*). (1, D*) needs K₃ within ×1.32 of L in the hot region or 𝔰₁ falls, one for one in f. α^ℵ: the ℵ round was worth +0.100 / +0.339 / +0.022 / +0.009. |
| **E** Rates | WP-D's couplings, phi.py, rigio.lp_rates_tilt → exact PL rates in (τ₁, τ₂) (Fractions); Ē_o, Ē_i lower bounds; 𝔅_N upper bounds; the PSD test per cell (interval Cholesky) or the allocation; refine failing cells | a few per seed, 2–10 for both (RIG-S3 item 7: "hours per seed", estimated) | after D | High if the cell test fails. Node λ_max is 0.9995 / 0.998 (RIG-S1); each 1 % of rate margin costs 0.031–0.059 decades (S-RIG). φ and φ_ij move with the rates. |
| **F** First order, recovery, W | B, D, E → 𝔩^Ω and the 𝔞_𝔄 families (Π3, ℵ3), the C₁ family and C_(1,ϱ) with 𝔨_dir^Λ (F7), 𝔨_rec (F8), entry and W by bnbW (F9) | 1–4 per case (estimated; bnbW demo runs 50–81 s, RIG-S3) | code now with stub letters; values after D | 𝔨_rec binds 𝔰_* in D* (0.283 / 0.335 over C₁) and is 0.011 / 0.009 behind the closing in D_A: a loss here moves f one for one in D*. |
| **G** Products, faces, options | B, D, F → 𝔨_A, 𝔨_B, 𝔓, 𝔎^ℵ, C_P^v (P3, P4); S_F, S_M, 𝔯, ε, ε_M on τ-slabs with options per slab (M1–M4) | 3–15 per case (estimated, §4 d) | machinery now with stub letters; values after D | S_F + S_M binds f in D_A (5 % costs 0.021 decades). Options per slab: to be measured in WP-A. |
| **H** Aggregate and re-pin | all of the above → η_ℵ, A_ℵ, B_ℵ, Y_ℵ, 𝔰_*^ℵ, the closing, 𝔰_*^ℵ < 𝔰₁, ε_cl, ε_*, f with 𝒞_f, ϱ with its coefficients, η₀; outward-rounded scalar arithmetic; the pins re-set as bound/10 rounded down | minutes | after G | — |
| **I** S5 | the production's elements → the certificates of eq:appc-certificate against f_ij and ϱ_ij; η₀ < 𝔰₁ | the production's own (about 31 h on four cores for (1, D_A), PROD-PREP, read) | after production | Certificate margins are large where known: (1, D_A) B₃ = 1.13·10⁻²³ against ϱ_t = 3.4·10⁻²¹ (read). |

**Total** (estimated): about 110–620 core-hours, of which the jets pass (D, with C inside it) is 80–520. Everything
else together is about 25–105: A 3–6, B 4–10, E 2–10, F 4–16 and G 12–60 over the four cases.

## 6. Recommended order, and what a builder could start today

1. **Today, beside production (nice 19, one job at a time):**
   - **WP-A, first (i)–(iii).** It fixes how far the pins will move: the K₃ scans for (2, ·), the K₃ sensitivity in all
     four cases, and f with 𝒢^Φ. That is three to six core-hours of evaluator runs on code that exists. k3run/ here is
     a working copy with the K₃ floor switch; the 𝒢^Φ re-forming needs a reader for P-RES2's 𝒞_f per case and μ.
   - **WP-B, in this order:**
     1. Λ1 (smallest; lf3 has every input);
     2. ℵ2 (counts by kind in Ball arithmetic, selftested by the evaluator's add-up assertion);
     3. Π1 with ϰ₀'s and C_S^Ω's |D̂T| from the enclosures;
     4. Π2;
     5. seed 1's order-2 table.
   - **WP-C's code,** validated against gres.py's floats on a few cells.
2. **Still beside production: the slab machinery of WP-G and WP-F's code with stub letters.** Validate them against the
   evaluator at the same choice and inputs (a leaf-by-leaf comparison, as COMB27 did for its module check). The proved
   route then reproduces the float figures when fed float inputs. That makes (a), (b) and (d) concrete before any
   letter is proved.
3. **After production segments 1–5 (decision of 2026-12-05): WP-D, the jets pass.** The cover, the couplings and 𝒢^Φ
   share one set of cells and jets. Store the letters per cell, so a later change of (μ, θ, s_b) costs only Ball
   arithmetic.
4. **Then WP-E (rates on τ, checked on cells), WP-F, WP-G with proved inputs, and WP-H.** The re-pin follows.
5. **Then WP-I (S5):** the certificates against the re-pinned element targets.

**Decisions for the coordinator to put to the author:**
- **D1. Prove the targets as they will be, not as printed.** The f pins will fall by roughly 0.43–0.62 decades from the
  𝒢^Φ re-forming alone, and the (1, ·) ϱ_t pins by about 0.06–0.15 from K₃. Re-pin once from WP-H, with the same rule
  (bound/10, rounded down). Or, if the author wants the certificates started before WP-H, re-pin provisionally from
  WP-A with an explicit margin (for example 0.05 decades) that WP-H must then prove.
- **D2. One jets pass rather than three.** This means letters, couplings and 𝒢^Φ together on the cover's cells. The
  cover is decided; adding the other two to it is cheaper than repeating the order-five jets.
- **D3. A fallback for D*.** Through Π-built bounds the D* targets lose only about the sum of rounds 25–27's gains there
  (0.117 + 0.009 + 0.022 at (1, D*) and 0.036 + 0.006 + 0.009 at (2, D*), not additive). If the ports slip, D* can be
  proved with B's Π code and the options at ∘. In D_A that costs 0.6–0.9 decades and is not a fallback.

## 7. Probes run here (S/scoper/)

| file | md5 (8 digits) | what |
|---|---|---|
| k3probe/probe.py | 5cd72364 | k3b.k3 at RIG-LIE2's final points with COMB27's constants |
| k3probe/probe_out.json | e687bd9b | its output (§1.2) |
| k3probe/k3b.py, ball.py, finalpts.json | e1793a79, 379625b6, bec349df | copies of rig4l2's, unchanged |
| k3run/levelM_dz.py | d6d3cd3b | COMB27's evaluator (38c26247) with the SCOPE_K3F floor at 2257–2259 |
| k3run/runR.sh, one.sh, rd.py | ef9361a9, 1d8b3e1e, 885328dd | runC.sh with G and PYTHONDONTWRITEBYTECODE changed; the fixed-choice runner; the reader |
| k3run/levelV_s1_4_-2.0_vq_dDK_{C0,KL,K8}.json | 5a12801f, d4308c36, 6ecf1a8d | (1, D_A): control, K₃ = L, K₃ = 1.08 L |
| k3run/levelV_s1_4_-1.1_vq_dDK_{C0,KL,K8}.json | 678313a2, e6763734, f122c2a0 | (1, D*): control, K₃ = L, K₃ = 1.08 L |
| k3run/runs.done, j_*.log | — | run log: six runs, peak RSS 1,055 / 1,845 MB, 2 min 41 s to 5 min 21 s each |

S/scoper/g0, g0c, …, g0k are symlinks to S/g0… so that the copy's relative paths resolve. Nothing was written through
them, and bytecode writing was off.

## 8. Caveats

1. **The (2, ·) K₃ rows are not settled.** The proved points are not the maximisers at COMB27's θ. WP-A (i) settles
   them in about an hour.
2. **The 0.0073–0.0145 offset** between the fixed-choice control and COMB27's record at the same choice was not
   traced (§1.2).
3. **The 𝒢^Φ figures** (0.43–0.62 decades) are P-RES2's, at its own choices; COMB27's μ and choices may move them by a
   few hundredths.
4. **Costs marked (estimated)** come from per-cell timings of neighbouring code (RIG-LIE2, RIG-S3, RIG-COND). The jets
   pass's range, ×6.5, is RIG-LIE2's own.
5. **Not re-derived:**
   - runC.sh's fixed settings;
   - whether SH_KEEP's minimum is the text's minimum of three ways (A-APPC4 §5.7);
   - the round gains quoted from P-GRD25–27 and COMB27.
6. **The inventory's counts depend on the grouping.** One row may hold several constants of one definition; every
   constant the theorem, the closing, 𝔰_*^ℵ < 𝔰₁, ϱ_t and f use is in some row.
