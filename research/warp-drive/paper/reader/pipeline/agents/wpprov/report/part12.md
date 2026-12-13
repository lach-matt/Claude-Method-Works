## Files

All under `S/wpprov/` (S = `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`).
Nothing was written into the repository, under `S/wpdp/` or in any other agent's directory. md5s were taken at 21:37 UTC.

**The provider (`prov/`)**

| file | md5 | what it is |
|---|---|---|
| `prov/storeprov.py` | d14ad2d7 | the provider: leaves only, refusals, bindings against the accepted set and the case digest, labels kept (§4) |
| `prov/adapters.py` | 9f31d490 | the consumer adapters, upper ends as [0, U] and lower ends as [L, ∞]; `WPPROV_VARPI_POINT=1` is a measurement switch, off by default (§4, §5.4); the previous version is kept as `adapters.py.pre_vpoint` (fd5b796c) |
| `prov/selftest.py` | 22f5b9a0 | the selftest with negative controls, 61 checks (§6); its test stores are in `test/` |
| `prov/planner.py` | 961fcfd1 | the refinement planner, named leaves only (§7.5) |
| `prov/k3part.py` | 47c0cad6 | K₃ per leaf and row at element (1,1) (§7.4) |
| `prov/rundigest.py` | 70f56960 | the store digest over complete readable files (§8.4) |

**Consumer connections (`cons/`)**

| file | md5 | what it is |
|---|---|---|
| `cons/wpe/e_run.py` | 965de621 | E's rate test with the provider switch |
| `cons/wpf/wpfrun.py` | 708dc04b | WPF's W with the provider switch |
| `cons/wpf/fpass.py` | f8120ff3 | F pass-through check against a fresh store read |
| `cons/wpf/fcmp.py` | f47d51b9 | F cell-array comparison |
| `cons/wpf/fwcells.py` | 157a1908 | the F cells that decide W |
| `cons/wpp/wpp_e2e.py` | 2255cebf | WPP plus SLAB-G's S_F with the provider switch |
| `cons/wl2/wdrun2.py`, `wdself4.py`, `wpfrun.py` | 4cd24773, 6cabefb4, 37f736d7 | W-L2's final W, R-W-L2's fixed copies |
| `cons/wph/h_conv.py` | 0707b3a1 | converts the provider's output into H's case file; refuses a moved store; `--s1 EXACT` (§8.4) |
| `cons/wph/hbind.py` | 318d04ce | binds one H output set to one provider run and one 𝔰₁, and checks certificates against it; 23-check selftest (§8.4) |
| `cons/wph/hdemo.sh` | ebde22ed | the H end-to-end and binding demo (§5.5) |
| `cons/wph/mono.py` | cf0e37b6 | the monotonicity measurement (§8.2) |

**Job wrappers**

| file | md5 | what it is |
|---|---|---|
| `job.sh` | 3c49c957 | autogroup 10, oom 800, nice 19, one thread, free-memory check, timeout |
| `drun.sh` | ab5ad9c2 | `job.sh` with the store digest before and after, and the output's sha256 |
| `cpurun.py` | 608b9f9f | CPU-time and VmHWM accounting |
| `eref.sh`, `grun.sh` | 3faca3a0, 151c655b | the E refusal demos and the G runs |

**Outputs (`out/`, `plan_dry/`, `logs/`)**

| file | md5 | what it holds |
|---|---|---|
| `out/hset_stub.json` | 68337fdc | H output set at the stub, set_id c6ac3d88…, store none |
| `out/hset_p1A.json` | d9c3d4f3 | H output set on p1Acopy, set_id 5e3cd323…, store d37aefc5… |
| `out/h_1DA_p1A_res.json` | aca7a1d3 | H's result on p1Acopy (hybrid, FLOAT where the stub serves) |
| `out/h_1DA_orig.json`, `out/h_1DA_conv0_res.json` | 20fbec1c (both) | H's adopted result and its reproduction through the provider at the stub |
| `out/cert_at_stub.json`, `out/cert_at_p1A.json`, `out/cert_stub_reheld.json` | | the certificates used in the binding demo |
| `out/F.digests.json`, `out/Fpt.digests.json` | 1a6336d8, 44436f70 | store digests before and after the F runs |
| `out/G.digests.json` | ada37d7b | the same for G, reconstructed from file times and marked so |
| `out/wpf_store_p1A_acct.json`, `out/wpf_store_p1A_pt_acct.json` | 40f510a8, 9dd3c2fd | F's served and refused counts, store and point-ϖ′ runs |
| `out/wpf_stub/`, `out/wpf_store_tB2b/`, `out/wpf_store_p1A/`, `out/wpf_store_p1A_pt/` | | F's outputs per run |
| `out/e_*.json`, `out/e_*_lam.npz` | | E's stub, store and refusal runs |
| `out/k3part.json` | 25a8cc6c | K₃ per leaf and row (§7.4) |
| `plan_dry/` | | the planner's dry-run output (§7.5) |
| `logs/g_store_p1A.log`, `logs/g_none_tamper.log` | d56c1c57, df32aff3 | G on p1Acopy and G's partition baseline (G writes its figures to its log) |
| `logs/hdemo.log` | 4bee2c1e | the H demo (final run) |
| `logs/selftest7.log`, `logs/hbind_self3.log` | | the last provider and hbind selftests |

**Inputs copied in, read only:** `p1Acopy/` (complete p1A chunks whose sha256 matched, with the run's config and
levels; latest file 19:40:53 UTC, chunk c00028) and `pilot/tB2b/` (the pilot store). `vendor/` holds read-only copies
of `ball.py` and `k3b.py`.

**Notes:** `NOTES.md`, kept throughout with times from `date -u`.
