**Status: complete as text, untested; the fixed code it installs is untested in its final form (§12). Kept for a later resumption.**

**Conventions.** `RUN = S/wpdp/runs/p1A`. `E = S/wpgf/patch` (wpd.py 042da6c7 and its engine tree). `H =
S/rwph/code_fix/wph`. `P` = a fresh install of the provider: `cp -r S/wpprov2/prov_p1A2 P`, then copy every file of
`S/rwpprov2/code_fix/` over it at the same relative path, check each against `S/rwpprov2/code_fix.md5`, and regenerate
`P/code.md5` (R-WP-PROV2 is the reader of that install). `k` = the pass number, `O = $P/out/pass_k`. `C` = a frozen
copy of `S/rwpf1/code_fix/` (R-WP-F1's run procedure), its md5s checked. In `P`, `cons/wpf/wpfrun.py` is dd45c6a6
(903f8356 with ϖ′'s lower end clamped at 0, the coordinator's decision on R-WP-F1's m1) and `drun.sh` is 0cbb06e3, so
R-WP-F1's precondition 1 (code.md5 50e9f35f, wpfrun 903f8356, drun 8343db35) is replaced by this install check. Every
job one at a time, nice 19, `free -m` above 4,000 MB, through `job.sh` or `drun.sh`, and every drun and job.sh call,
R-WP-F1's included, as `WPPROV_HOME=$P $P/drun.sh …` and `WPPROV_HOME=$P $P/job.sh …` (both default to WP-PROV2's
directory, m17), and `WPF1_PROV=$P` on every R-WP-F1 command (wscan and ksharp default to `../prov_p1A` beside C; F1-a, F1-b and F1-c must import the same clamped wpfrun, or C7's bit-for-bit check against F1-a fails). WP-F2's s_η0 producer, which reads prov_p1A2, should read `$P` for the same reason. The provider takes no claim and writes nothing under RUN. Phases A and B are the owner's and run before
any provider step; the provider reads nothing of RUN before B is finished.

**Phase A: K3-DEC §7 steps 0–4 (the owner).**

| step | precondition | command | check | writes | undo |
|---|---|---|---|---|---|
| A0 | K3-DEC §7 step 0: `pgrep -af '[w]orker.sh .*p1A'` and `pgrep -af '[w]pd.py .*p1A'` empty | `prov/precheck.py $RUN --need '' --no-l4 --json S/…/precheck_A0.json` (outside `$P/out`) | READY: DONE.json `complete: true`, `hot: 0`; refine.log's last line = DONE without `complete`; no claim held; no process names RUN; plans match `.sha256`; DONE's level the last. If NOT READY on `complete`: the owner runs `wpd.py retol RUN thr --maxlev 7`, resumes the workers, and A0 again. A retol is allowed here and at A3, never once B has begun | the json | delete |
| A1 | A0 READY | K3-DEC §7 step 2, read only: K₃ = refine.log's `cases.1A.k3_upper`; `wpd.py k3at $RUN 1A --sb 3e-4 --mu 1e-5 --theta 11/16`, and 5/8, 3/4; 𝒢^ρ of the four elements from `RUN/gphi/el_*` | as K3-DEC §7 | K3-DEC's files | — |
| A2 | A1 | K3-DEC §7 step 3: price and decide (B recommended), with the H run | the decision recorded | K3-DEC's files | — |
| A3 | A2 chose a retol | K3-DEC §7 step 4: `wpd_run.sh stop`, A0; `wpd.py retol $RUN <tol> --maxlev <last + 4>`; `wpd_run.sh resume $RUN 2`; its stop rule as written there; then A0 | DONE `complete: true` before any addq | RUN (the owner's) | none: wpd has no removal |

**Phase B: the post-passes, K3-DEC §7 step 5 (the owner), then R-WP-CPF2 §D.**

| step | precondition | command | check | writes | undo |
|---|---|---|---|---|---|
| B1 | A finished; workers exited | cpl addq with `S/cplmod_p1A`, repeated until it reports 0 chunks; `cplcheck`; `wpd.py verify RUN` | 0 problems | sidecars `.cpl`, config `extras` | none |
| B2 | B1 | optional finish (K3-DEC §7 5.3) | — | — | — |
| B3 | B1–B2 | install wpd 042da6c7 (`selftest` 65/65); `wpd.py enable RUN --l4 0 --cf --cf-phic fast`; resume the workers until DONE; `wpd.py verify RUN` | 0 problems, L4 and C_f complete | L4, C_f records, config | none |
| B4 | B3; workers exited | cpf2 addq with `S/cpfmod2gf_p1A` (c097ac5a, detached) to 0; `cpfcheck2`; `verify` | 0 problems | `.cpf2` | none |
| B5 | B4 | ax addq with `S/axmod_p1A` (f99b6236) under `WPAX_CPF=cpf2` (and `WPAX_RUN`, `WPAX_NAME`) to 0; `axcheck_fix`; `axcheck`; `verify` | 0 problems | `.ax` | none |
| B6 | B5 | finish (K₃ needs no check) | — | — | — |
| B7 | B6 | the float budget check, R-WP-CPF2 §D: FLOAT ℱ_(0,0) near v = ½ on the final leaves with v < 0.6, on a copy, by `splitmeas.py`'s method (about 40 CPU-s a leaf) | below 0.199 % | the copy | delete the copy |

No retol from here on, and no addq while any provider step runs.

**Phase C: the provider, pass k (the coordinator).**

| step | precondition | command | check | writes | undo |
|---|---|---|---|---|---|
| C0 | install `P` as above | `cd $P && md5sum -c code.md5`; `prov/selftest.py` with `WPPROV_P1ASNAP` = a copy of p1A's complete level-0 chunks; `cons/wph/hbind.py selftest`; `cons/wph/h_conv.py selftest`; `prov/s1file.py selftest`; `prov/precheck.py selftest`; `prov/refine_named.py --selftest $E SCRATCH`; the drun test against `$P/drun.sh` (my `tools/drun_test_fix.sh`, repointed); `tools/test_patch6.py`; `prov/contract.py selftest` and `test_contract_sides.py` as WP-PROV2 §10 step 0; my `tools/test_clamp.py $P` and `tools/t_rowc.py $P`; all with `TMPDIR` and `RN_TMP` in a scratch directory (n6) | all pass: ⟨COUNTS⟩ | `$P/test`, SCRATCH, logs | delete |
| C1 | B finished; workers exited; no addq | `mkdir $O`; `prov/precheck.py $RUN --json $O/precheck.json` (defaults: cpl, cpf2, ax registered, L4 on) | READY, and no process names RUN. NOT READY is a stop for the owner, never a retol | `$O/precheck.json` | `rm -r $O` |
| C2 | C1 | `prov/storeprov.py check $RUN > $O/check.json`; `prov/rundigest.py $RUN --out $O/digest.json` | cover complete; census only `served` for let, cpl, cpf, ax, l4; `engines`: every chunk `gf` or (level 0) `v1-residue-free`, `engine_refusals` empty; gphi 4/4, cf 4/4; `incomplete` empty. D_k := the digest | both files | delete |
| C3 | C2 | for each of H's 7 rows: `prov/storeprov.py k3 $RUN 1e-05 θ 0.0003 > $O/k3_θ.json`; then `rundigest.py $RUN --out $O/digest_C3.json` | every K₃ finite; digest = D_k | the files | delete |
| C4 | C3 | K₃* = the largest served K₃ of the rows H may pick (all 7 unless A2 fixed one), row* its row; `prov/s1file.py make-h $O/s1.json --case 1 A --k3-source $O/k3_θ*.json --store-digest D_k -- 0.2 K₃* <row*'s s_flat> <row*'s c_K> <row*'s s_θ> 6`; `prov/s1file.py show $O/s1.json` | fixed make-h accepts (K₃* ≥ the file's); `.sha256`, id, H run reproduced; the file's store digest = D_k (by eye) | `s1.json`, `.sha256` | delete |
| C5 | C4 | **SLAB-G and the evaluator's wpp dump at 𝔰₁^Ξ** (not yet possible: SLAB-G must read the s1 file and write `k_s1` = 𝔰₁^Ξ exactly) | `k_s1` of both dumps = the s1 file's binary64 | their dumps | delete |
| C6 | C2 | E as R-WP-PROV step 3: `e_run.py 1A 1 --prov store --pure`, then hybrid, depth 2, into `$O/e_*.json` | pure: no refusal, no fall-back | `$O/e_*.json` | delete |
| C6a | C4, B finished (every ℵ letter served, so PURE runs) | R-WP-F1's F1-a (the scan and `sufix.py choose`), as written there, with `WPPROV_HOME=$P` on the drun call | as there: `choose` exits 0, SHA_u recorded; drun rc 0, not moved, D_k; the log prints the s1 of `$O/s1.json` (untested so far) | `$O/F1a/`, `$O/F1a.*.json`, log | as there |
| C7 | C4, C6a; D_k | `cd $P/cons/wpf; WPPROV_HOME=$P $P/drun.sh $RUN pass_k/F $O/F/wpfrun_s1_A.json pass_k_F.log 5400 env WPF_OUT=$O/F WPPROV_STORE=$RUN WPPROV_CASE=1A WPPROV_PURE=1 WPPROV_ACCT=$O/F/acct.json WPPROV_S1=$O/s1.json python3 $C/sufix_run.py $O/F1a/su_choice.json SHA_u $P/cons/wpf/wpfrun.py 1 A` (R-WP-F1's F1-b; before a choice exists, `python3 wpfrun.py 1 A`) | rc 0, not moved, before = D_k; `output_sha256` = sha256 of `wpfrun_s1_A.json`; `fell_back` empty; F prints the s1 of `$O/s1.json`; `su2` is the choice and log10 W equals F1-a's line at it bit for bit; F's log says `Sigma^Pi proved on 100.0%` (expected with the clamp; not yet shown on a store, m23) | `$O/F/`, `$O/F.*.json`, log | delete |
| C7a | C7 | R-WP-F1's F1-c (cells at the choice, `ksharp.py`, `cinf.py store`, cinf's selftest), with `WPPROV_HOME=$P` on drun and job.sh | as there: the cells' W = F's bit for bit; cinf exits 0 with the ksharp source; s_ρ finite; md5s of `cinf_k.npz`, `cinf_k.json` recorded | `$O/F1c/`, `$O/F1c.*.json`, logs | as there |
| C7b | C7; inputs in `$O/WL2/` | W-L2 as WP-PROV2 §10 step 5b, split in two jobs, `WPPROV_HOME=$P` | as there, and the build's sha256 equal to the build record's; a separate FLOAT figure, read by nothing downstream | `$O/WL2/` (with the 229 MB pkl) | delete the results and the pkl |
| C8 | C5, C7a | `cd $P/cons/wpp; WPPROV_HOME=$P $P/drun.sh $RUN pass_k/G $O/G.json pass_k_G.log 5400 env WPP_RW=0 WPP_OUT=$O/G.json WPPROV_STORE=$RUN WPPROV_CASE=1A WPPROV_PURE=1 WPPROV_S1=$O/s1.json python3 wpp_e2e.py <wpp dump at 𝔰₁^Ξ> <SLAB-G dump at 𝔰₁^Ξ> 50` | rc 0, not moved, D_k; `output_sha256` = sha256 of `G.json`; G prints the s1; both dumps' `k_s1` equal it | `$O/G.json`, `$O/G.*.json`, log | delete |
| C9 | C7, C8 | fixed h_conv, no base, no label: `cons/wph/h_conv.py $H/cases/1DA_form_cr1.json $O/h.json --store $RUN --scase 1A --s1 <s1 p/q> --F $O/F.digests.json --G $O/G.digests.json`; `h.py run $O/h.json $O/h_res.json` (without C9b) | no refusal (any provider refusal writes no case); every row's K₃ PROVED from the store; 𝒢^ρ for all four elements; `provider.args` recorded; hypotheses hold at the picked row | `h.json`, `h.prov.json`, `h_res.json` | delete |
| C9b | C9; G's rows from R-WP-G1 §5 G4–G5 (its `rowc.json` with store digest D_k and 𝔰₁^Ξ) | R-WP-G1 G6: `rowc.py hconv $O/h.json $GO/out_0/rowc.json $O/h_g.json --store $GO/store --s1 $O/s1.json`; `h.py run $O/h_g.json $O/h_res.json` | rc 0; the row at θ = 11/16 holds rowc's R_ρ and R₀ | `h_g.json`, `h_res.json` | delete both; `h.json` stays |
| C10 | C9 (or C9b) | fixed hbind: `cons/wph/hbind.py bind $O/h.json $O/h_res.json --out $O/hset.json --store $RUN --input F=$O/F.digests.json --input G=$O/G.digests.json --s1-used F=<s1> --s1-used G=<s1>`; after C9b `$O/h_g.json` in place of `h.json` and `--rowc $GO/out_0/rowc.json` added (the fixed hbind refuses `h_g.json` without it) | BOUND; `reconv` equal; with C9b the set's `rowc` names that file, D_k and 𝔰₁^Ξ (R-WP-G1's `bindcheck` may follow; it is then redundant); D_k; s1 = 𝔰₁^Ξ; `eps_sharp_is` eps_bar; the case file's `provider.args.case.sha256` = the sha256 of `$H/cases/1DA_form_cr1.json` (21f8fda0647eb3d0…, md5 0bcdf1aa): the hand parameters (x_z, s_flat, c_K, s_θ, μ, θ) are the case's, which the set binds only through that hash | `hset.json` | delete |
| C11 | C10 | `cons/wph/hbind.py check $O/hset.json CERT --store $RUN`, per certificate; `rundigest.py $RUN --out $O/digest_end.json` | HOLDS, no NOTE; digest = D_k | — | — |

**R-WP-F1's F1-d.** W reaches H from F's digests (C9). s_ρ (`$O/F1c/cinf_k.json`) and WP-F2's s_η0 have no route into H's
case file that anything binds: set by hand after h_conv they would be bound by nothing in WP-PROV2's hbind (M6's shape),
and the fixed hbind refuses such a file (its rows differ from h_conv's redone output). Until a route exists (an h_conv
input like `--F`, or an hbind input like `--rowc`, checking the file's sha256, D_k, 𝔰₁^Ξ, the cells' md5 and the row's
value), H runs on the case's own s_ρ and s_η0, and the set binds them through the hand case's sha256. The same holds one step back: rowc.py takes C_(∞,ρ) and C_(∞,0) from F1-c as typed numbers (`assemble --cinf-rho X:LABEL --cinf-0 X:LABEL`), so the fixed hbind binds rowc.json and the G output it read, but not `cinf_k.json`; R-WP-F1's "G's and H's outputs record SHA_u and the md5 of cinf_k.npz beside D_k" is done by nothing yet, and the coordinator should record both by hand at C9b until rowc reads cinf_k.json by path and hash.

**Step numbers.** WP-PROV2's §10 and R-WP-F1's procedure use WP-PROV2's numbers: I and 0 are C0; 1a is C1; 1 is C2; 2 is
C3; 2b is C4; 2c is C5; 3 is C6; F1-a is C6a; 5 (F1-b) is C7; F1-c is C7a; 5b is C7b; 6 is C8; 7 is C9 (and C9b); 8 is
C10; 9 is C11; 4 (refine-named) is outside the pass, below. WPPROV_CASE defaults to 1A in every consumer, which is p1A's
case, and every command here sets it.

If any digest differs from D_k anywhere in C3–C11, the pass is abandoned and redone from C1 as pass k+1. Until C5 is
possible, C1–C4, C6, C7 and C7b can run and C8–C11 wait (C9b too: G's rows need G runs on SLAB-G's slabs at 𝔰₁^Ξ, R-WP-G1 §5).

**Refine-named (WP-PROV2's step 4).** Only the owner, only after phase B and B7, never between K3-DEC §7 steps 1 and 5:
`prov/planner.py $RUN $P/plans/pass_k --box …`; `prov/refine_named.py $E $RUN --from-plan $P/plans/pass_k/Lnn.npz --live
--dry-run`, then without `--dry-run`; the workers to DONE (L4 jobs included, m7); every addq in registration order (cpl,
cpf2, ax with its `WPAX_*` variables) to 0 with its check; `verify`; then C1 as pass k+1. Undo: `--undo Lnn`, only
before any chunk of Lnn exists (and, with the fixed program, after a killed call).
