## 9. Run plan for when p1A is complete

**When.** After DONE.json and the four install steps in their order (cpl addq; WP-L4's install with its L4/CF records;
cpf2 addq with IMAX = 0; ax addq), and only with the run's owner agreeing that p1A may be read. For scale (computed
from the listing): p1A had written 33 of its 96 level-0 chunks at 20:26 UTC and 39 at 21:37 UTC, about 5 chunks an
hour with both workers running, so level 0 needs about 11–12 more hours (estimated); the K₃-driven levels 1–5 and the installs follow, and their length is
not known. The provider only reads; it takes no claim and writes nothing under the run. Every command below runs
through `S/wpprov/job.sh LOG TIMEOUT …` (autogroup 10, oom 800, nice 19, one thread, the free-memory check), one at a
time; the consumer runs whose outputs reach H (steps 5 and 6) run through `S/wpprov/drun.sh RUN NAME OUTPUT LOG
TIMEOUT …`, which records the store's digest before and after the run and the output's sha256 in
`out/NAME.digests.json`. `RUN=S/wpdp/runs/p1A`, `P=S/wpprov`, `H=S/rwph/code_fix/wph`.

**The rule the plan keeps (§8.3, R-T-87 item 15).** One H output set comes from one state of the store and one 𝔰₁.
𝔰₁^Ξ is fixed first, from the provider's K₃ (step 2b), and F, G and H all form their constants with it. Steps 5–8 read
the same store digest; if any digest moves between them (a chunk, level or record landed), the steps from 5 on are
repeated, and nothing from the earlier pass is mixed into the later one. Every certificate is held against one bound
set by `hbind.py check`, which refuses any other set or any other 𝔰₁. After an R2 refinement (step 4) the earlier set
is either kept and used whole, or 2b–8 are rerun, a new set is bound and every certificate is held again against it.

| step | command | check that must hold | cost (CPU-s) |
|---|---|---|---|
| 0 | `cd $P/prov; python3 selftest.py`; `python3 $P/cons/wph/hbind.py selftest` | 61 checks, 0 failed; 23 checks, 0 failed (§5.5) | 2; 1 |
| 1 | `python3 $P/prov/storeprov.py check $RUN`; `python3 $P/prov/rundigest.py $RUN --out $P/out/p1A.digest.json` | `cover: complete`; census: `let`, `cpl`, `cpf`, `ax`, `l4` served at every kept leaf, with no `missing-leaf`, `md5`, `binding` or `interior`; gphi served for all four elements; CF served for all four (else 𝒞_f stays FLOAT); the digest's `incomplete` list empty | 0.25 per 2,880 leaves (§10); the digest reads every file once |
| 2 | `python3 $P/prov/storeprov.py k3 $RUN 1e-05 θ s_b` for each H row | finite; the value at (10⁻⁵, 11/16, 10⁻⁴) equals the maximum of the stored `k3_1A` over the leaves (bit for bit, as in the selftest) | ≈ 2·10⁻⁴ per leaf per row (§10) |
| 2b | `python3 $H/h.py s1 0.2 <K₃ of step 2> 0.0003 0.001875 0.00022499683598199398 6` for the row to be used (x^z, s_flat, c_*κ_m/2, 𝔰_θ^Ξ of the case file) | an exact 𝔰₁^Ξ; recorded in the notes; every later step uses this number | < 1 |
| 3 | `cd $P/cons/wpe; WPPROV_STORE=$RUN WPPROV_CASE=1A python3 e_run.py 1A 1 --prov store --pure --out $P/out/e_p1A_pure.json`, then the same without `--pure` and at depth 2 | pure: no refusal; `passthrough_all_same` true; λ printed with the label PROVED for the store's inputs and FLOAT for the rates. Expect λ > 1 at level 0 (§7): the cells that fail are the R2 loop's input | 12–25 per run |
| 4 | R2 loop for E, F's ϖ′ and G (§7): `python3 $P/prov/planner.py $RUN OUTDIR --box …` on the failing E cells and the cells that decide W and S_F, as a dry run; then the owner's `wpd.py refine-named`, the workers, and every addq on the new level; then steps 1–3 again | the planner's plan is accepted by the provider's tiling check; after the new level, step 1 again, with a new digest | ≈ 1,500 per refined leaf per level with every addq, 630 with cpf2 only; total not known (§7) |
| 5 | `cd $P/cons/wpf; $P/drun.sh $RUN F $P/out/wpf_p1A_acct.json wpf_p1A.log 5400 env WPPROV_STORE=$RUN WPPROV_PURE=1 WPPROV_ACCT=$P/out/wpf_p1A_acct.json python3 wpfrun.py 1 A` with F's leaf 𝔰₁ set to 𝔰₁^Ξ (save `out/` first); W-L2's final: `cd $P/cons/wl2; WPPROV_STORE=$RUN WPPROV_PURE=1 python3 wdrun2.py VARIANTS.json` with W-L2's final variants per leaf and rate set | no refusal; the account's `fell_back` empty; `fpass.py` on the account 100 %; F's printed 𝔰₁ is 𝔰₁^Ξ; `out/F.digests.json` has `moved: false` and step 1's digest | F ≈ 200; W-L2 ≈ 630–850 per leaf and rate set |
| 6 | `cd $P/cons/wpp; $P/drun.sh $RUN G $P/out/g_p1A.log g_p1A.log 5400 env WPPROV_STORE=$RUN WPPROV_PURE=1 WPP_RW=1 python3 wpp_e2e.py ev/… sg/<SLAB-G's dump at 𝔰₁^Ξ> 50` | no refusal; `passthrough_all_same` true; S_F and r_w printed; `out/G.digests.json` has `moved: false` and step 1's digest | ≈ 450–1,000, plus SLAB-G's dump at the new 𝔰₁ (SLAB-G's cost) |
| 7 | `python3 $P/cons/wph/h_conv.py $H/cases/1DA_form_cr1.json $P/out/h_1DA_p1A.json --store $RUN --s1 <𝔰₁^Ξ> --W <F's log₁₀W> --SF <G's log₁₀S_F>` then `python3 $H/h.py run $P/out/h_1DA_p1A.json $P/out/h_1DA_p1A_res.json` | h_conv not `REFUSED store-moved`; its digest equals step 1's; K₃ served for every row; 𝒢^ρ served for all four elements; `hypotheses_at_targets` all hold at the picked row; the margin formed with log₁₀(2𝒢^ρ_21) instead of 2.187 + 0.27 | < 30 |
| 8 | `python3 $P/cons/wph/hbind.py bind $P/out/h_1DA_p1A.json $P/out/h_1DA_p1A_res.json --store $RUN --input F=$P/out/F.digests.json --input G=$P/out/G.digests.json --s1-used F=<𝔰₁^Ξ> --s1-used G=<𝔰₁^Ξ> --out $P/out/hset_1DA_p1A.json` | `BOUND`; the set's store digest is step 1's; its 𝔰₁ is 𝔰₁^Ξ | ≈ 1 |
| 9 | for each certificate: `python3 $P/cons/wph/hbind.py check $P/out/hset_1DA_p1A.json CERT.json --store $RUN` | `HOLDS`, with no `NOTE` (else the store moved after binding: keep this set whole, or rerun 2b–8 and hold every certificate again) | < 1 each |

Notes:
- W and S_F must be handed to H in H's normalisation (WPH §2.6, F6); `h_conv.py` rounds both up two binary64 steps
  when it exponentiates them.
- A certificate file names the set it is held against (`set_id`), the 𝔰₁ it was formed with, and its four values ϱ,
  f, η₀ and δ_w as exact decimals or fractions. A certificate formed before a set existed is not held until it names
  one.
- F and G do not yet print their 𝔰₁ exactly; `--s1-used` is entered from the value they were given. Having each print
  it exactly would let the binding read it (What is left).
- The labels stay FLOAT at the end while the rates and the row constants of §1.2 are FLOAT; the store's inputs are
  PROVED inside that.
- If any step refuses, the refusal names the file, cell or element; nothing is to be read around it.
