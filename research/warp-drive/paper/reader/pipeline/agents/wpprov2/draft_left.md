## 12. What is left

1. **SLAB-G's dump at 𝔰₁^Ξ.** G forms nothing with s1. SLAB-G chooses s1 inside its own run (`S/slabg/ev/levelM_sg.py`,
   `_p23it`, lines 2527–2539: `S_S1M · min(s0/2, c*·κ/2, capv)`), and the dump G reads records it as `k_s1`, equal to
   the evaluator's. So G at a new s1 needs SLAB-G changed to take s1 from the file and then run, and the evaluator dump made
   at that s1. Neither is built here, because it is SLAB-G's code and not the provider's. Until then step 2c is
   complete for F, for W-L2 up to its final query (item 4), and for G at the dump's s1; at another s1, G's answer is a refusal: G exits 3 and names the dump it needs (§2). This is also why
   step 6 needs `sg/<SLAB-G's dump at s1^Ξ>`.
2. **𝔰₁^Ξ itself.** The H-route file here (`s1_h_demo.json`, 2.30939 × 10⁻⁸) uses WP-PROV's K₃ over the 29 chunks the
   p1A copy holds. That is a lower bound on the full store's K₃, so this file is a demonstration that the figures move
   and are labelled; it is not 𝔰₁^Ξ. The real file is made at step 2b, from step 2's K₃ on the complete store.
3. **The plan has not run on p1A.** p1A is live, and the brief forbids running anything against it. Every step was run
   on the p1A copy or on the pilot instead, as §2–§9 say.
4. **Consumer runs not made.** W-L2's final covq figure, twice, and G on the stub:
   - Through the provider (item 6): `tools/consumers2.sh WL2_p1A_build WL2_p1A` with its steps pointed at a new pass
     directory (drun refuses `pass_0/WL2_p1A` now, by design), about 178 + 860 CPU-s. Or a split after the REF steps,
     which wdrun2 does not offer.
   - On the stub through the s1 file (item 2): `tools/consumers2.sh WL2`, about 870 CPU-s, expected to give
     11.402180695328438 bit for bit as every earlier figure of that run did.
   - G on the stub: `tools/consumers2.sh G_stub`, about 640 CPU-s (adopted SF_o 14.560788566205085). G on the p1A copy
     already reproduces bit for bit through the s1 file.
5. **refine-named's end-to-end run past its own level.** On the pilot, refine-named wrote level 1 and set DONE.json
   aside (§9). These steps remain, in order, every one on the pilot (`W = S/wpprov2`):
   - `bash $W/tools/postpass.sh $W/pilot/pq work`, repeated until wpd's REFINE writes a new DONE.json. wpd's own
     workers compute the 4 chunks, about 2,100 CPU-s in all (estimated). The worker's timeout of 5,400 s loses at most
     the chunk in hand.
   - `postpass.sh … cpl`, `… cpf2`, `… ax`: the frozen modules' addq on level 1, each to 0 chunks, each checked. There
     are no L4 jobs at level 1.
   - `postpass.sh … checks` (wpd verify, progress);
   - `python3 $W/prov_p1A2/prov/storeprov.py check $W/pilot/pq --expect tB2`: the provider's tiling check on the
     refined store;
   - `prov/precheck.py $W/pilot/pq`: READY with levels [0, 1];
   - `prov/contract.py $W/eng $W/pilot/pq --json …`: the contraction of a level-1 child made by refine-named and wpd.
     That is also the first real test of contract's cpl and cpf2 columns: they are tested here only on synthetic
     sidecars (§8), and the point column on the pilot costs about 226 CPU-s per call (estimated from rwpd_s1).
6. **The looser engine reading.** The engine rule accepts v1 (1477e3e6) only on residue-free, unsuperseded level-0
   chunks. If the owner prefers WP-GF §1.3 alone ("every finite v1 value is a valid, looser bound"), that is one entry
   in `ENGINE`. On p1A as it stands both readings serve the same 24 chunks.
7. **R5's post-passes stay with the owner.** refine-named prints them; it does not run them on a live store.
