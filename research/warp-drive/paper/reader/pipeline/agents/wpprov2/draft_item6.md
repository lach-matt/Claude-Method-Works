## 6. Item 6 (m11): W-L2's final W through the provider

**The run.** `tools/consumers2.sh WL2_p1A_build WL2_p1A`. It runs `cons/wl2/wdrun2.py` on W-L2's adopted final variant `ad_wpf`,
with the inputs copied into `out/pass_0/WL2_p1A/`: `var1_ad_wpf.json`, `sel_ad_wpf.npz`, `o2cov_s1_A_base.npz`,
`zeta0_t1e-06.npz` and `zeta1_ev_lJ.npz`. The settings:
- through `drun.sh` as `pass_0/WL2_p1A_build` and `pass_0/WL2_p1A`, each bound to the p1A copy's digest;
- `WPPROV_STORE` = the p1A copy, case 1A, hybrid (`WPPROV_PURE` unset);
- s1 from `s1_dump.json`;
- its own build: a store run never uses W-L2's stub build cache.

**Why it ran in two jobs.** All four cores are taken by p1A's workers (nice 5) and the reference rerun, so a nice-19 job
of mine gets 7–14 CPU-s a minute. W-L2's run costs about 842 CPU-s with the stub's cached build, and a fresh build adds
about 180–280 CPU-s. As one job that is close to or past the 100-minute limit. So `tools/patch6.py` gives wdrun2.py an
optional store-bound build cache (53350fa6 → 818db39d):
- With `WD_STORE_CACHE=1`, a store run's build is cached under the sha256 of everything it depends on: the store
  digest (the digest drun records), the incomplete count, the case, pure or hybrid, `WPPROV_EXPECT`, the s1 file's id
  and exact value, the build tag, and the md5s of `wpfrun.py`, `wdproved.py`, `wdrun2.py`, `storeprov.py` and
  `adapters.py`.
- `WD_PHASE=build` stops after the build.
- The result records `build_cache` (path, sha256, key and what it is the key of).

`tools/test_patch6.py`: 8/8 (`prov_p1A2/logs/test_patch6.log`).
- The key is the same for the same inputs, and the same for an identical copy of the store (the digest is of content,
  not of path).
- It changes with another s1, with pure instead of hybrid, with one chunk made incomplete in a scratch copy, with
  another build tag, and with changed code.
- `WD_PHASE=build` without the cache is refused (exit 3) before any build.

Without `WD_STORE_CACHE` nothing changes.

**Phase 1** (`pass_0/WL2_p1A_build`, 02:22–02:44Z): rc 0, store digest d37aefc588d0a019 before and after. The build is
cached as `build_s1_A_zeta0_t1e-06_yf1e-06_cvbase__prov_746d0fac99b42842.pkl` (228,782,496 bytes, sha256 592f937d…),
taking 177.7 CPU-s with VmHWM 805 MB.

**Phase 2** (`pass_0/WL2_p1A`, 02:44:32–03:39:15Z). It restored the build from the store-bound cache (the log prints
`build restored from …__prov_746d0fac99b42842.pkl (24921 cover cells)`), then ran W-L2's query, the five REF steps, the
points and nodes, and the deep query. At 376.8 CPU-s it wrote its partial record `out/pass_0/WL2_p1A/wdv_ad_wpf_part.json`
(md5 d5605782, sha256 f5ddba2e9a41eb1b…), and `wdv_ad_wpf_ref.json` beside it (md5 8a8c76cc).

I stopped it at 03:39:15Z, at 405 CPU-s, inside the final covq query. It was getting 7 CPU-s a minute (measured over one
minute at 03:37Z). The final query costs about 479 CPU-s by W-L2's own record, so it would have needed about 68 more
minutes, past the job's 5,900 s limit at 04:23Z, and the one job slot was needed for G. drun recorded rc 241 and NO OUTPUT,
with the store digest d37aefc588d0a019 before and after, so `moved: false` (`out/pass_0/WL2_p1A.digests.json`, md5
51071bcb). The process was mine: wdrun2.py under my own drun.sh.

**The figures, through the provider beside the stub.** Every value is FLOAT, the label wpfrun prints for a hybrid run
(the build log prints `status FLOAT`). The stub column is W-L2 run 1, which equals W-L2's adopted record bit for bit
(item 2). Both runs read the s1 file `s1_dump.json` and print `W-L2 s1 used: 8586222425339459/73786976294838206464`.

| W-L2 ad_wpf figure (log10 W) | stub | p1A copy, hybrid | provider − stub | stub − F stub | provider − F p1A |
|---|---|---|---|---|---|
| query | 11.435774 | 11.730099 | +0.294324 | −0.492724 | −0.591823 |
| REF 1 (cover 24950 / 24966) | 11.441876 | 11.722616 | +0.280740 | −0.486622 | −0.599305 |
| REF 2 (cover 25004 / 25021) | 11.431354 | 11.722058 | +0.290704 | −0.497144 | −0.599864 |
| REF 3 (cover 25177 / 25319) | 11.418455 | 11.715433 | +0.296978 | −0.510043 | −0.606489 |
| REF 4 (cover 25846 / 25977) | 11.412204 | 11.714308 | +0.302105 | −0.516294 | −0.607614 |
| REF 5 (cover 28923 / 27462) | 11.411552 | 11.714308 | +0.302756 | −0.516946 | −0.607614 |
| points (floor) | 11.412880 | 11.668607 | +0.255727 | −0.515618 | −0.653315 |
| points after REF (floor) | 11.358767 | 11.669844 | +0.311077 | −0.569731 | −0.652078 |
| nodes after REF (floor) | 11.328491 | 11.633350 | +0.304859 | −0.600007 | −0.688572 |
| deep (QTOL 0.0005, QMAX 30) | 11.406814 | 11.688213 | +0.281399 | −0.521683 | −0.633708 |
| final covq | 11.402180695328438 (adopted; not reproduced here) | not reached | — | — | — |

The full binary64s through the provider: query 11.73009857048117 (0x1.775cf7ad6255dp+3), deep 11.68821347544667
(0x1.7605d84436b7ep+3).

**Beside F's W.** F through the provider on the same copy, at the same s1 file, gives log10 W = 12.321921895471224
(FLOAT; item 2, bit for bit with F's adopted store run). So:
- F's W rises by 0.393 decades from stub to provider (11.928497971430534 → 12.321921895471224);
- W-L2's figures rise by 0.256 to 0.311 decades;
- W-L2's deep query through the provider stands 0.634 decades below F's W through the provider, against 0.522 decades on
  the stub.

All of that is computed, from FLOAT figures. "points" and "nodes" are W-L2's floors: by wdrun2's own definition no finer
query with this cover and these choices can take W below them, except that the points are a sample. Through the provider
the cover figure (deep 11.688213) sits 0.018 decades above the points floor after REF (11.669844).

**What this does not give.** W-L2's final W is its final covq query, and that was not reached here. I do not estimate
it: the covq query changes the order-2 setting, and with it the floor. Two things remain:
- a rerun of `WL2_p1A` with `WD_STORE_CACHE=1`, which restores the build from the cache in a few CPU-s and then needs
  about 377 CPU-s to the deep query and about 480 more for the final query, so about 860 CPU-s in all;
- at the rate a nice-19 job gets here, that does not fit one 100-minute job, so it needs a quieter machine or a split
  after the REF steps, which wdrun2 does not offer now.

The 229 MB cache was deleted after the run, with its sha256 592f937d… recorded. `WL2_p1A_build` rebuilds it in about 178
CPU-s, under the same key if nothing it depends on has changed.
