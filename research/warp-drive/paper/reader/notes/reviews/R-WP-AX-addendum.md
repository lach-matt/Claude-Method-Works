# R-WP-AX addendum: ax with R-WP-CPF2's fixed cpfmod2 (c097ac5a)

Reader: R-WP-AX. Written 2026-12-12 17:29 UTC (date -u). Asked for by the coordinator at 17:23 UTC.

The review is S/reader/reviews/R-WP-AX.md (md5 26c0139bc7a23c67ee0735d9e4e09195); this addendum adds one module and
changes one line of its §2 command block. Paths are as there: S =
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad, and R = S/rwpax.

**Why.** p1A will run R-WP-CPF2's fixed cpfmod2 under NAME cpf2, frozen as S/cpfmod2gf_p1A, with code/cpfmod2.py at md5
c097ac5a65143d1109d0bce12a11d4bf. R/code_fix/axmod.py (65a3c9af) accepts cpfmod 58dc59e4 and WP-CPF2's fb70b41c only,
so it refuses that sidecar at import, and the builder's 995444fe refuses it too (both tested below). I diffed c097ac5a
against fb70b41c: the only changes are that it now accepts WP-GF's two wpd.py (15288c29, 042da6c7) and that it finds the
running wpd.py differently. Its keys and values are unchanged (`FD_m`, `FY_m`, `cpf_mmax`, interior +∞ at m ≥ 1 under
IMAX = 0). So what the review says of cpfmod2 holds for c097ac5a too:
- the interior +∞ makes `Fp_1`, `Fp_2`, 𝒜^Ξ_20, _30 and _31 +∞ there;
- a child's Q equals its raw value for those entries;
- WPF reads leaves only;
- the fixed checker is needed (M1).

**The module.** R/code_fix/axmod_c097.py, md5 **f99b623619acc2a2b02d8f0e7ea0701b**. It is a copy of 65a3c9af with
c097ac5a65143d1109d0bce12a11d4bf added to `_accepted()['cpf']` under a three-line comment, and nothing else changed
(`diff` shows only those lines). 65a3c9af is left as it was. axmem.py (5c565352) must sit beside it, as before.

**The test** (computed; R/mytest_c097.sh e1697fdc, log R/logs/c097.log). Every job ran through R/job.sh under the
brief's rules.

The store was a fresh copy of S/wpcpf/pilot/tB2b: production ĝ, 2 cells in one chunk, already carrying WP-CPF's cpfm0
and cpf3 extras. Everything ran under wpd.py 042da6c7, which is S/wpgf/patch/wpd_l4_gf.py byte for byte. My copy sits
in R/mods/wpdgf4 with WP-GF's gf/ directory beside it (gffix.py 1e5294a6, gphi_gf.py f8d9d1b1, the md5s 042da6c7 pins)
and the same 17 code/ files as S/wpdp/code. The cpf2 code was my copy of S/cpfmod2gf_p1A, with all 74 md5s of its
code.md5 intact before the run.

| step | result |
|---|---|
| verify, before | 0 problems |
| cpf2 addq: cpfmod2 c097ac5a, `WPCPF_MMAX=3 WPCPF_IMAX=0 WPCPF_SPLIT=10.2,7.35,0,16,0.6,11 WPCPF_MEMCAP_MB=2400` | 1 chunk, 81.1 CPU-s (40.5 a leaf), VmHWM 361 MB; second pass 0 chunks |
| cpfcheck2 RUN cpf2 c097ac5a… 3 0 SPLIT | 0 problems (2 leaves, wpd 042da6c7, gf_md5 1e5294a6) |
| cpl addq: cplmod 2d86d7dd from S/cplmod_p1A (my copy), `both` | 1 chunk, 31.2 CPU-s, VmHWM 203 MB |
| cplcheck | 0 problems |
| verify | 0 problems |
| ax addq: axmod_c097, `WPAX_NAME=ax WPAX_CPL=cpl WPAX_CPF=cpf2` | 1 chunk, 0.1 CPU-s, VmHWM 52 MB |
| the builder's axcheck (68140042) RUN ax f99b6236… cpl cpf2 | 0 problems |
| the fixed axcheck (d551c32c), same arguments | 0 problems |
| verify | 0 problems |
| ax addq again (resume) | 0 chunks written |

Every sidecar's meta carries gf_md5 1e5294a6cd539fb42718318bf71e1f88; ax ignores it, as the review says. The module md5s
in the meta are cpf2 c097ac5a, cpl 2d86d7dd and ax f99b6236. On the two cells, Maleph is 0.183 and 0.160, 𝒜^Ξ_30 is
22,963 and 17,326, and `Fp_2` is 22,693 and 17,142: all finite, as leaves should be.

**The import-time refusals are unchanged.** `_prescan` and `_bound_input` are the same code; only the accepted set has
one more member. Tested on copies of the store with cpl and cpf2 written and ax not yet registered. Each case gave rc 1
with the message below, and every file was byte-identical before and after (md5 of every file):

| case | message |
|---|---|
| the builder's axmod 995444fe, cpf2 written by c097ac5a | the store has no cpf extra cpf2 of an accepted md5 (c097ac5a…) |
| axmod 65a3c9af, the same store | the same |
| axmod_c097, config.json registering cpf2 under another md5 (c097…4be, one hex digit changed) | the store has no cpf extra cpf2 of an accepted md5 (c097…4be) |
| axmod_c097, config.json c097ac5a but the sidecar's meta naming another module (0d7786e5, sha256 renewed) | cpf sidecar … is not bound to this chunk and an accepted module (module md5 0d7786e5… not accepted; …) |
| axmod_c097 with `WPAX_CPF=cpl` (a cplmod 2d86d7dd sidecar offered as ℱ) | the store has no cpf extra cpl of an accepted md5 (2d86d7dd…) |
| control: axmod_c097 on an identical copy with the accepted cpf2 | rc 0, 1 chunk written |

**What changes on p1A.** The order in the review's §2 stands: ax after the cpf2 addq, cpfcheck2 and verify, and before
the finish (as S/cpfmod2gf_p1A/README.txt also has it). In block A, take this module and set the ℱ name:

```
cp $S/rwpax/code_fix/axmod_c097.py $S/axmod_p1A/axmod.py      # in place of the builder's 995444fe or 65a3c9af
#   md5sum $S/axmod_p1A/axmod.py  ->  f99b623619acc2a2b02d8f0e7ea0701b (axmem.py 5c565352 beside it)
CPF=cpf2
```

Everything else in blocks B and C is unchanged, with AXMD5 = f99b623619acc2a2b02d8f0e7ea0701b in both checker lines. This
module also accepts cpfmod 58dc59e4 (and fb70b41c), so it is the one to freeze whichever ℱ module p1A ends up with. Fix
the choice before the first ax pass: once `ax` is registered, wpd.py refuses another module md5 for it.

Cost of this addendum: about 113 CPU-s (cpf2 81.4, cpl 31.5, the rest under 2), largest VmHWM 361 MB. R now holds
33 MB. Nothing ran on p1A or wrote into S/axmod_p1A, S/wpdp, S/cpfmod2gf_p1A or the repository.
