# SCOPE-R notes (started 2026-12-06)
Task: plan to make App C targets proved after round 27. Report -> S/reader/reports/SCOPE-R.md
## Progress log
- 05:0x start; fresh scoper dir.
- ch87 md5 6a21e38a (12,022 lines). Labels: sec:tl5-hfxi 9897; lem-hfxi-thresholds 9918; -couplings 10030; -residual 10121;
  -rates 10193; -data 10227; -choices 10252; -theta 10281; sec:hfphi 10469 (lem-hfphi-residual 10509); sec:hfpi 10617
  (thm-hfpi4 10929); sec:hfomega 11022 (lem-omega-mixed 11221, def-omega-constants 11297, thm-omega4 11314);
  sec:hflambda 11413 (lem-lambda-mixed 11512, def 11593, thm 11609, rem-what 11674); sec:hfaleph 11716
  (lem-aleph-kinds ~11738, lem-aleph-level ~11823, def-aleph 11904, thm-aleph4 11929, closing4 11934, rem-what 11994).
- App C (P-APPC2 md5 443c510e): targets table 1238-1242: (1,DA) rho_t 10^-20.47 f 10^-20.62; (2,D*) -24.66/-24.70;
  (1,D*) -27.53/-27.70; (2,DA) -19.41/-19.53. Placement 1348-1407 lists the open points.
  COMB27 data per case (1DA,2D*,1D*,2DA): theta .6875/.8125/.75/.75; vt1 .005613/.001289/.004297/.001871;
  vt2 .03/.03/.1/.01; s_b 3e-4/1e-4/1e-3/1e-4; split .99/.95/.95/.99; xz .2/.8/.65/.25; mu 1e-5/3e-6/1e-6/3e-5.
- aleph changes vs Lambda (rem-aleph-what): (i) alpha_A^(j,nu',aleph) (a_C^aleph <= |C| M^aleph, Euclidean) in k1's;
  (ii) K^aleph replaces K^D at N=4 (counts by kinds c^(beta),c^(o),c^(v),c^(delta),c^(z); C_P' = max(C_P0,C1), K').
  Unchanged: recursion of lem-hfxi-couplings, counts c^nat, c^D, c^(D,7), K^D_rho, K^D_0, N^M products, zeroth-order
  consts, recovery except via k1, thresholds, weights, forms, rates.
- COMB27 choice (case: theta, vt1, vt2, s_b, mu, split, x, s1): (1DA) .6875 .005613 .03 3e-4 1e-5 .99 .2 1.164e-4;
  (2DA) .75 .001871 .01 1e-4 3e-5 .99 .25 4.872e-5; (1D*) .75 .004297 .1 1e-3 1e-6 .95 .65 1.736e-4;
  (2D*) .875 .001289 .03 1e-4 3e-6 .9 .45 5.012e-5 (pins' row theta .8125 x .8).
- RIG-LIE2 proved K3 >= L: 3791.25 (1DA), 8614.12 (2DA), 6944.90 (1D*), 12753.06 (2D*); G0x floats 2741.6/13536/5620/26013.
  CHECK (suspected finding): x = (5/8) s1 K3/(1-s1) -> K3 admitted by COMB27's (x,s1): 1DA 0.2/(.625*1.164e-4)=2749 < L 3791;
  2DA 0.25/(.625*4.872e-5)=8210 < L 8614; 1D* 0.65/(.625*1.736e-4)=5991 < L 6945; 2D* 0.45/(.625*5.012e-5)=14366 > L 12753 ok.
  => need to see which K3 COMB27's levelM uses (growth-model letters?).
- CONFIRMED: COMB27's levelM_dz.py takes K3 = k3n.max() on grid nodes from growth-model letters (GM.to_fine of
  g0c/growth_*.npz; cg/cg2), s1 = x/(0.625 K3 + x) (P23FREE, ZON) capped by min(sb/2?, c*kap/2, capv). So in (1DA) s1 is
  set by x-level not cap (cap ∝ vt2 = .03). RIG-LIE2's L were at G0x's choices (mu,theta,s_b of G0x) -> k3 depends on
  nu=mu^theta and s_b; need L re-evaluated at COMB27's (mu, theta, s_b). Risk: proved K3 > float K3 in (1,DA),(1,D*)
  (L/float 1.38, 1.24 at G0x choice) -> s1 down or x up -> f down by up to ~0.13 dec (DA, closing within .011 of s_*).
- Pin margins (computed/10 vs pin): rho/f (1DA) .0022/.0025; (2DA) .0019/.0012; (1D*) .0015/.0029; (2D* pins row) .0038/.0050.
  => any proved loss > few 1e-3 dec forces re-pin; rho-f gaps .150/.039/.169/.121 (A-APPC4 order 1DA,2D*,1D*,2DA?) check order.

## [resume after compaction] P-GRD27 read (§1, §2 head)
- ℵ: lem-kinds (counts 𝔠^(β),(o),(v),(δ),(𝔷); 𝔰_P′ = 𝔰_P without μ²|D̂²h|; 𝔓′ = max(𝔨_A𝔰_P⁰, 𝔨_B𝔰_P′)); lem-level (ℳ^ℵ, a_C^ℵ ≤ |C|ℳ^ℵ, α_𝔄^(j,ν′,ℵ); family (L,r,m′) for 𝔞_𝔄(B),(𝔚),(𝔙)); def: C_P′ = max(C_P⁰,C₁), 𝔎′ = max(C_P⁰𝔨_A, C_P′𝔨_B), 𝔎^ℵ replaces 𝔎^D at N=4, 𝔎^D_ϱ,𝔎^D₀ kept.
- α_𝔄 enters k₁^(j,μ), k₁^(j,ν′) (87:5641–5643, 6615) → 𝔨_A = 2k₁^μ+2 (87:5767); k₁^z (6618–6619), k₁^p (6822), k₁^r (8501).
- Gains (round 27 over 26): N=4 +0.100/+0.339/+0.022/+0.009 (s1DA/s2DA/s1D*/s2D*).
- rem-what: α^ℵ and counts by kind involve none of 𝔰₁, 𝔵^z, 𝔵^ψ, 𝔵^ψ_q; C_P′ takes no absorption factor.

## K3 probe (06:xx)
- A-APPC4 1.7: COMB27 still forms f with 7^(j'/2)√15ρ⁻¹ (levelM_dz 446, 1722–1723, 2584) — the 𝒢^Φ re-forming is NOT in the pins.
- A-APPC4 §5: open = 𝔜′ half of admissibility untested in ZSC (not needed: choice free); (2,DA) inherits (1,DA) counts; element targets vs rates.
- COMB27 §3: DA closing binds, 𝔰_* 0.011/0.009 away (via 𝔨_rec, lead over C_P⁰ 0.105/0.144); D* 𝔰_* via 𝔨_rec binds (0.283/0.335 over C₁), closing 0.716/1.000 away.
- COMB27 evaluator's K3 at N=4 = max over grid nodes of k₃^♮(ν) = 1.6 max_j(c^♮_j(ν) + Σ ν^((j−j')/2) bl (c^♮_j'+1)) with growth-model letters (C2.Nat(Lk, LR, sb, ν)) — depends on (μ, θ, s_b).
- Records carry 'k3' used: (1DA) 2749.65; (2DA) 8209.20; (1D*) 5669.59; (2D*) opt θ.875 14363.9; (2D*) pins' row θ.8125 26013.3.
  Rows: (1DA) s1 1.16365e-4 = x-set (x .2, xa .2); (1D*) s1 = capv 1.73554e-4, xa .6151 → x .65; (2DA) s1 4.87235e-5 x .25; (2D*) s1 5.0123e-5 x .45.
- PROBE k3probe/probe.py (k3b Ball over RIG-LIE2's finalpts low letters; reproduces L exactly at RIG-LIE2's consts):
  at COMB27's consts: (1DA sb3e-4 θ11/16) K3 ≥ 3801.29 [used 2749.65: ×1.382 VIOLATED]; (2DA θ.75) ≥ 5644.80 at the L point [used 8209.2, not shown violated];
  (1D* sb1e-3) ≥ 7002.10 [used 5669.59: ×1.235 VIOLATED]; (2D* θ.875) ≥ 7626.19 [used 14363.9 ok]; (2D* θ.8125) ≥ 12753.06 [used 26013.3 ok].
  Needed x at fixed s1: (1DA) ≥ 0.2765 (grid → 0.3); (1D*) ≥ 0.7597 (→ 0.8). Or s1 down ×0.723 (1DA).
- Next: k3run/ = copy of levelM_dz.py with SCOPE_K3F floor (2 lines), symlinks scoper/g0*→S/g0*; one.sh runs a fixed-choice ZSC (~3–5 min, ≤1.85 GB).
- control C0 (1DA fixed choice): f/10 -20.61018 rho/10 -20.46025 vs record -20.61750/-20.46780 (restricted run 0.0073 better; idx12 -0.0219 vs -0.0111; unexplained, compare deltas within restricted runs)
- KL (1DA, K3F 3801.29): f/10 -20.61121 (Δ -0.0010 vs C0), rho/10 -20.55470 (Δ -0.0945); rule moves x .2→.3, s1 1.1637e-4→1.2626e-4; idx12 -0.0528. => f pin holds (record-0.001 = -20.6185 ≥ -20.62), ϱ_t pin -20.47 FAILS (≈ -20.56).
- control C0 (1D* fixed): f/10 -27.68258 rho/10 -27.51394 vs record -27.69710/-27.52847 (restricted 0.0145 better)
- KL (1D*, K3F 7002.10): f/10 -27.68926 (Δ -0.0067 vs C0), rho/10 -27.66120 (Δ -0.1473); x .65→.75, s1 1.7355e-4(cap)→1.7135e-4. Record+Δ: f -27.7038 (< pin -27.70 by .004), rho -27.676 (< pin -27.53). Restricted abs: f -27.6893 (holds), rho -27.661 (fails).
- K8 (1D*, K3F 7562.27 = 1.08L): f/10 -27.72268 (Δ -0.0401 vs C0), rho/10 -27.66120; x .75, s1 1.5866e-4.
- K8 (1DA, 4105.39=1.08L): f/10 -20.61121 (same as KL), rho/10 -20.52128; x .3, s1 1.1691e-4.
- Round gains in f (s1DA/s2DA/s1D*/s2D*): Ω (r25, free choice) +0.384/+0.304/+0.117/+0.036; Λ (r26, adm. in products) +0.152/+0.234/+0.009/+0.006; ℵ (r27) +0.100/+0.339/+0.022/+0.009. COMB27 2x2: patch +0.40/+0.23/+0.30/+0.20, levers(26–27) +0.12/+0.44/+0.03/+0.02.
- P-RES2 𝒞_f log10: old 3.747/3.740/4.277/4.239 → v4w e 4.256/4.168/4.893/4.712 (Δ +0.509/+0.428/+0.616/+0.473; order 1DA,2DA,1D*,2D*); v4w g (seed1) 4.002 / 4.535. App C 1250–1253 & Placement 1405 say f still old form → re-form pending → every f pin falls ~0.43–0.62 (est).
- RIG-S1 tilt1 (D^κ, φ(τ), LP on τ) on G0w: +0.146/−0.017/+0.675/+0.316; node rates at τ need 11.7% margin (≈0.5 dec) unless LP re-solved on τ (λ_max 0.9995 / 0.998). Face constants' past faces still u-columns (shift ≤0.03 in u).
- Code checks: rig5w/lf3.py = round-24 𝔨_dir (eq:tl5-hfpi-kdir), + r25 inputs λ̄_M, d_K², 𝔨_(γ∥) PROVED; cs.py = Π two-way C_S (no θ third way); rig4l2/k3b.py = k₃^♮(ν) Ball at N=4 (same quantity as COMB27's K3).
- S_F def (87:4604ff): μ^(−N/2)(∫_{−10}^{u*} sup_{Σ₁(t,v*)}(𝔞_o C_∞ e^{φ/2})dt + ∫_{1/2}^{v*} sup_{Σ₂(u*,t)}(𝔞_i C_∞ e^{φ/2})dt) → slab form.
- Machine: 4 cores; rule (nice 5, ~1.65 core) + solver_qd_fix (nice 5, ~1.6 core); my COMB27-type probes ran 3–5 min wall.
- 06:0x: starting report draft.
- 06:2x: drafting SCOPE-R.md (sections 0–8). DT2_ = 4|D̂T|² enters C_S^(f,Ω) third way 𝔨_(f,θ) (87:11086ff) as a bound term → enclosure needed (G1, per cell).
- 06:5x: SCOPE-R.md written (557 lines, md5 3b66c0ee7ef53a3eee52b2854543a0a5). Checked before hand-back: every chapter line number against
  the chapter (fixed lem:tl5-hf-linfty 4479, lem:tl5-hfv-rec 6366, 𝔨_(f,θ) 87:11092); every md5 in §7 re-measured;
  RIG-COND gaps 0.18–0.99 %; the |D̂T| sentence now cites DZ-FIX2's in-enclosure assertion (no 4.8e-6 figure was ever
  measured); totals re-added (110–620 core-hours, non-D 25–105). Next: SubagentHandback.
