## 11. What is left

1. **p1A itself.** 39 of 96 level-0 chunks were written at 21:37 UTC (33 at 20:26); then the K₃-driven levels 1–5, the gphi records
   of elements (1,2), (2,1), (2,2), and the four installs (cpl addq; WP-L4's install with its L4 and CF records; cpf2
   addq with IMAX = 0; ax addq). Nothing in §5 is a figure for the paper until §9 is run on the complete store.
2. **The refinement loop and its cost.** E, F's ϖ′ and G's letters all need leaves finer than level 0 under the cells
   that decide them (§7). The planner names them and prices them, but how many levels each needs is not known, because
   no level-1 letters exist yet to show how fast the enclosures tighten. The first measurement is one planner level on
   a few dozen named leaves, which costs about 1,500 CPU-s each with every addq.
3. **wpd.py's `refine-named`.** The live refinement must go through wpd.py's own `write_level` as a subcommand
   (`refine-named RUN LEV LIST`, run by the run's owner after DONE.json), with DONE.json set aside so that wpd's own
   K₃ rule does not refine every hot leaf again (§7.5, R6). It is a change to wpd.py and is not mine to make.
4. **𝔰₁ from the provider's K₃.** The case files' 𝔰₁ is set by K₃ = 2,750; p1A's K₃ will be larger (its refinement
   threshold is 21,332.03), so 𝔰₁^Ξ will be smaller, by up to about 7.8 times, and F's W, G's S_F (SLAB-G's dump at that
   𝔰₁) and H all have to be formed at it (§9, step 2b). F and G should print the 𝔰₁ they used exactly, so that
   `hbind.py` can read it instead of being told it.
5. **The 𝒮₀ step.** 𝒞_f = 2𝒮₀[𝒢^Φ] needs SLAB-G's 𝒮₀ norm applied to the CF records; it is not built, so 𝒞_f stays
   FLOAT however complete the store is.
6. **The row constants G and F do not form.** r_Mρ, r_M0, C_ρε, c_εM, s_ρ, s_η0 have no producer; R_ρ and R₀ are formed
   by G on FLOAT inputs; the map from the store's k₃^ψ to R₂₂, R₂₂Q is not built (§1.2).
7. **ϖ′'s lower end.** F reads it for Σ^Π membership; the store gives 0. Measured on the p1A copy it does not change W.
   If it ever does, either a rigorous point evaluation of the norms inside each chart cell or a ruling that ϖ′ is the
   constant formed from the bounds U would give a positive lower end (§1.2).
8. **The gphi engine's md5.** The provider checks a gphi record's checksum, background and finiteness, but not the md5
   of the engine that wrote it (WP-GF's `gphi_gf`); the CF records' phic md5 is checked.
9. **W-L2's final W** was not run here. My copy carries R-W-L2's fixed `wdrun2.py` (4cd24773) and `wdself4.py` beside
   the patched `wpfrun.py`, connected the same way as F.
10. **φ_ij** is not wired into H's case files, so `h_conv.py` writes it as STUB and the element targets f_ij carry that
    label.
11. **Certificates.** `hbind.py check` defines what a certificate must state (the set's id, its 𝔰₁, and ϱ, f, η₀, δ_w).
    The producers of the certificates (WP-I's B3 among them) have to adopt that format, or one has to be agreed.
12. **The record.** WPH §2.1's sentence (line 235) should be corrected as R-T-87 proposes (§8.5). That is for the
    record's keepers.
13. **The hybrid's baseline.** A hybrid figure is the stub read on the store's partition where the store does not
    serve; for E that alone moved λ by 0.95 % (§5.3). Hybrid figures are comparisons, never the adopted figures.
