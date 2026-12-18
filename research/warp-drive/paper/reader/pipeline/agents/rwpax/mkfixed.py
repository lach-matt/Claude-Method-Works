#!/usr/bin/env python3
"""R-WP-AX: make WP-AX.fixed.md from the repository's WP-AX.md (ea7b691c). Every change is marked [R-WP-AX]."""
import hashlib, sys
SRC = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/notes/reports/WP-AX.md'
DST = sys.argv[1]
t = open(SRC, encoding='utf-8').read()
assert hashlib.md5(t.encode()).hexdigest() == 'ea7b691cc910bfc06d53f8e0b5cc787c'
M = '[R-WP-AX]'
R = []


def rep(a, b):
    R.append((a, b))


# header
rep("proved about), computed (exact or interval arithmetic run here), FLOAT (floating point, not a bound), estimated.\n",
    "proved about), computed (exact or interval arithmetic run here), FLOAT (floating point, not a bound), estimated.\n\n"
    "%s This is R-WP-AX's fixed copy of the report as committed (ea7b691c). Every change is marked %s; the review is\n"
    "S/reader/reviews/R-WP-AX.md, and R = S/rwpax below.\n" % (M, M))
# §0
rep("fixed by WP-Z, cplmod 2d86d7dd; WP-CPF, cpfmod 58dc59e4, under review).",
    "fixed by WP-Z, cplmod 2d86d7dd; WP-CPF, cpfmod 58dc59e4, confirmed by R-WP-CPF %s; or WP-CPF2's cpfmod2 fb70b41c,\n"
    "if R-WP-CPF2 confirms it, read by R/code_fix/axmod.py 65a3c9af %s)." % (M, M))
rep("  the stub, and at a node at v = 3.5 the true 𝒜^Ξ_30 is 7.5 times it. WPF's stub ℱ′_1, ℱ′_2 fall below the true values\n  there.\n",
    "  the stub, and at a node at v = 3.5 the true 𝒜^Ξ_30 is 7.5 times it. WPF's stub ℱ′_1, ℱ′_2 fall below the true values\n"
    "  there. %s These are four nodes, one per case; the largest ratio on the v = ½ row was not measured.\n" % M)
rep("""- **(1, D_A) at level 0**, where K₃ probably leaves the W region, moves W by 0.0075 (WPF's W cell) to 0.027 (W-L2's rc7
  cell's factors) decades: inside the margin, not below the pin step. **One more level** (half-width 2⁻⁵) at the cells
  that decide W gives 0.0001: met.
""", """- **(1, D_A) at level 0**, where K₃ probably leaves the W region, moves W by 0.0075 (WPF's W cell) to 0.027 (W-L2's rc7
  cell's factors) decades: inside the margin, not below the pin step. **One more level** (half-width 2⁻⁵) at the cells
  that decide W gives 0.0001: met.
  %s Those factors are taken at the one or two cmpax nodes in each cell. Over every evaluator node in the W cell the
  level-0 factors move W by 0.016, and the largest level-0 factors across x at the W cell's (t, σ) by 0.106 decades,
  half the margin (grade 3 still holds). One more level gives 0.0008 with the largest level-1 factors across x, a factor
  of 2 below the pin step; that is a sample, not a bound (§4.1, §4.3).
""" % M)
rep("""Refining one level-0 cell one level costs about 416–472 CPU-s (letters, coupling, ℱ and `ax` addqs; estimated): a few
dozen W-deciding cells are affordable, all 2,880 (330–380 CPU-hours) are not.
""", """Refining one level-0 cell one level costs about 1,490–1,530 CPU-s at the p1A settings (letters, coupling, ℱ at
`WPCPF_MMAX=3`, and `ax` addqs; estimated), 610–650 with cpfmod2 %s (the 416–472 first given here used cpfmod at
`WPCPF_MMAX=2` and batch 8): a few dozen W-deciding cells are affordable, all 2,880 (about 1,200 CPU-hours) %s are not.
""" % (M, M))
rep("checker `axcheck.py` 68140042, selftest",
    "checker `axcheck.py` 68140042 (%s it checks nothing but binding, meet and isotony at a cell with any +∞ input; use\n"
    "R/code_fix/axcheck.py d551c32c), selftest" % M)
rep("""level 0: a few CPU-s, 1.9–2.5 MB); its inputs cost 12.7–14.8 (`cpl`) and 21.7–23.3 (`cpf`) CPU-s per cell. On the long
run it goes **after the coupling addq and WP-CPF's ℱ addq (with `WPCPF_MMAX=2`), before WP-L4's install**, in the same
window after DONE.json (§8). What is left: §9.""",
    """level 0: a few CPU-s, 1.9–2.5 MB); its inputs cost 12.7–14.8 (`cpl`) and 21.7–23.3 (`cpf` at `WPCPF_MMAX=2`, batch 8;
155.4 at p1A's `WPCPF_MMAX=3`, `WPCPF_BATCH=1` %s) CPU-s per cell. On the long run it goes %s **after the ℱ addq, which
R-WP-CPF moved to after WP-L4's install and after its L4/CF workers have exited (with `WPCPF_MMAX=3`), and before
step 7's finish** (§8). What is left: §9.""" % (M, M))
# §2
rep("cpfmod's `FD_m` and `FY_m` (WP-CPF, md5 58dc59e4, under R-WP-CPF's review).",
    "cpfmod's `FD_m` and `FY_m` (WP-CPF, md5 58dc59e4, confirmed by R-WP-CPF %s)." % M)
rep("For N = 4 it reads ℳ′_(0,1,2), ℱ′_(0,1,2), ℋ′_(0,1) (ℋ′_2 is written, not used):",
    "For N = 4 it reads ℳ′_(0,1,2), ℱ′_(0,1,2), ℋ′_(0,1) (ℋ′_2 is written, and enters only as ℋ′_2·𝒜^Ξ_00 with\n"
    "𝒜^Ξ_00 = 0, which the module forms and writes +∞ when ℋ′_2 = +∞; outward, and R/code_fix/axmod.py drops the term %s):" % M)
# §4.1
rep("`wpfrun.py` (e7192353 → **e04060403ed4ce890e2dd30b9deb053e**)",
    "`wpfrun.py` (e7192353 → **5b97339299926caccc74139d6a2b3d3b** %s)" % M)
rep("| (1, D_A) | the W cell's level-1 enclosure: ℳ^ℵ × 1.20; 𝒜^Ξ_30 × 1.26 | +0.000115 | unchanged |\n",
    "| (1, D_A) | the W cell's level-1 enclosure: ℳ^ℵ × 1.20; 𝒜^Ξ_30 × 1.26 | +0.000115 | unchanged |\n"
    "| (1, D_A) | %s the W cell's level-0 enclosure, maximum over its 12 nodes: ℳ^ℵ × 1.734; × 1.97, 9.47, 1.97, 54.6, 9.38, 1.96 | +0.016147 | unchanged |\n"
    "| (1, D_A) | %s the largest level-0 factors across x at the W cell's (t, σ) (x = −0.9375, 24 nodes): ℳ^ℵ × 2.872; × 7.86, 64.9, 7.90, 495.7, 64.6, 7.94 | +0.106233 | unchanged |\n"
    "| (1, D_A) | %s the largest level-1 factors across x at the W cell's (t, σ), floored at 1: ℳ^ℵ × 1.544; 𝒜^Ξ_20 × 4.11, _30 × 26.8, _31 × 4.10 | +0.000820 | unchanged |\n" % (M, M, M))
rep("""W-L2's rc7 cell was run as well. The (1, D*) level-0 factors (ℳ^ℵ × 2.66, 𝒜^Ξ_30 × 30,470, 𝒜^Ξ_20 × 1,448) were not run:
(2, D*)'s, smaller, already move W by a quarter of a decade.
""", """W-L2's rc7 cell was run as well. The (1, D*) level-0 factors (ℳ^ℵ × 2.66, 𝒜^Ξ_30 × 30,470, 𝒜^Ξ_20 × 1,448) were not run:
(2, D*)'s, smaller, already move W by a quarter of a decade.

%s The three rows marked above were run by R-WP-AX on the same tree with the factors taken as the maximum over every
evaluator node inside the store cells named (R/prec/xfac.py, xfac2.py; R/wpfx/out). They are 2 to 14 times the rises of
the one-node factors, so the factors above are single-node values and not upper estimates for the cell. With the W cell
at the level-1 factors and every other node at the largest level-0 factors, W rises by +0.106233 again, to every digit:
WPF's W chart cell reads an 18-node block (2 in t, 3 in σ, 3 in x) reaching six level-0 store cells, and in this factor
model the nodes outside the W cell decide. Once WPF reads `ax` per cell (§9 item 6) the factor model is only a proxy.
""" % M)
# §4.2
rep("- **The stub's shortfalls cost little**: 128 times the stub on the v = ½ row moves nothing, and Route A's own point",
    "- **The stub's shortfalls cost little**: 128 times the stub on the v = ½ row moves nothing (at that multiple; the\n"
    "  row's own largest ratio was not measured %s), and Route A's own point" % M)
# §4.3
rep("| (1, D_A) | +0.0075 (W cell), +0.027 (W-L2's rc7 cell's factors) | **level 1**: +0.00012 | met at level 0, using 3.5–12.5 % of the margin |",
    "| (1, D_A) | +0.0075 (W cell), +0.027 (W-L2's rc7 cell's factors); %s +0.016 (W cell, all its nodes), +0.106 (largest across x) | **level 1**: +0.00012; %s +0.0008 with the largest level-1 factors across x (a sample) | met at level 0, using 3.5–12.5 %% of the margin; %s up to half of it with the largest factors across x |" % (M, M, M))
rep("""  W** brings it to 0.0001 decades, below the pin step. Nothing more is needed: from level 2 on, the off-diagonal
  enclosures lie below the stub (0.23 of it) and only ℳ^ℵ's own excess over the stub remains (1.07–1.13).
""", """  W** brings it to 0.0001 decades, below the pin step. Nothing more is needed: from level 2 on, the off-diagonal
  enclosures lie below the stub (0.23 of it) and only ℳ^ℵ's own excess over the stub remains (1.07–1.13).
  %s With the largest level-1 factors across x the rise is 0.0008, a factor of 2 below the pin step, and the cells
  that decide W are more than the W cell (§4.1); W on the store's own `ax` (§9 item 6) settles it.
""" % M)
rep("""(the cells whose stub-based bound lies within the allowed rise of W); this package cannot count them, because WPF's
per-cell output does not carry the e^(φ/2) weight. Refining all 2,880 of p1A's level-0 cells once would cost about
330–380 CPU-hours, which this machine cannot afford beside the long run; refining a few dozen W-deciding cells costs a
few CPU-hours and is affordable.""", """(the cells whose stub-based bound lies within the allowed rise of W); this package cannot count them, because WPF's
per-cell output does not carry the e^(φ/2) weight. Refining all 2,880 of p1A's level-0 cells once would cost about
330–380 CPU-hours, which this machine cannot afford beside the long run; refining a few dozen W-deciding cells costs a
few CPU-hours and is affordable.

%s These costs use WP-CPF's addq at `WPCPF_MMAX=2` and batch 8. At p1A's settings (`WPCPF_MMAX=3`, `WPCPF_FINE=3`,
`WPCPF_BATCH=1`) it costs 155.4 CPU-s a cell (R-WP-CPF; 191.6 on tB2 here, VmHWM 0.88 GB), so a refined cell costs
186–191 CPU-s, one level-0 cell refined to level 1 about 1,490–1,530 CPU-s, refined to level 3 everywhere inside it
30–31 CPU-hours, a single chain 1.2–1.3 CPU-hours, and all 2,880 level-0 cells once about 1,200 CPU-hours. With cpfmod2
(45.5 CPU-s a leaf, WP-CPF2) a level-0 cell refined one level costs about 610–650 CPU-s. The letters figure is p1A's
median for healthy chunks (20.5 CPU-s a cell over 35 chunks); its 9 chunks with failed cells ran 57–178 CPU-s a cell, and
an estimate for named cells should carry that tail. A few dozen cells is a few to a dozen CPU-hours.""" % M)
# §5
rep("**Refusals, all before any write** (at import, which wpd.py does before it rewrites config.json):",
    "**Refusals, all before any write** (at import, which wpd.py does before it rewrites config.json; %s this holds for\n"
    "the import-time refusals listed here, not for the per-chunk ones of the next paragraph):" % M)
rep("""background, the parent chunk's current sha256) before it intersects; otherwise it stops (exit 1) and writes nothing for
that chunk. The memory guard stops the process with exit 86 above `WPAX_MEMCAP_MB`.""",
    """background, the parent chunk's current sha256) before it intersects; otherwise it stops (exit 1) and writes nothing for
that chunk. %s By then addq has registered NAME in config.json and written the earlier chunks: nothing written is wrong,
but verify reports `ax` missing on every chunk not yet done, and finish refuses, until a pass completes. Find the cause
and rerun the same line; never remove the registration by hand. The memory guard stops the process with exit 86 above
`WPAX_MEMCAP_MB`.""" % M)
rep("added in `_accepted()` and nowhere else.",
    "added in `_accepted()` and nowhere else. %s For WP-CPF2's cpfmod2 that is done in R/code_fix/axmod.py\n"
    "(65a3c9afbe92d85800230cae5af4cf8c, which accepts fb70b41c)." % M)
rep("""    WPAX_RUN=<store> WPAX_NAME=ax [WPAX_CPL=cpl] [WPAX_CPF=cpf] python3 <store's wpd.py> addq <store> ax
    S/wpax/code/axmod.py A python3 S/wpax/code/axcheck.py <store> ax 995444fe66510aab0f526104f014d42d cpl cpf python3
    <store's wpd.py> verify <store>
""", """    WPAX_RUN=<store> WPAX_NAME=ax [WPAX_CPL=cpl] [WPAX_CPF=cpf] python3 <store's wpd.py> addq <store> ax S/wpax/code/axmod.py A
    python3 S/wpax/code/axcheck.py <store> ax 995444fe66510aab0f526104f014d42d cpl cpf
    python3 <store's wpd.py> verify <store>

%s Line breaks restored (three commands). Run R/code_fix/axcheck.py with the same arguments beside or in place of the
second line.
""" % M)
rep("exactly, isotony and finiteness. It exits 1 on any problem.",
    "exactly, isotony and finiteness. It exits 1 on any problem. %s The outward and finiteness checks are gated on all\n"
    "twelve inputs of the cell being finite (axcheck.py l.84). At a cell with any +∞ input (every cell where cplmod or\n"
    "cpfmod failed, which they write as +∞, and with cpfmod2 at `WPCPF_IMAX=0` every interior cell) it checks binding, the\n"
    "meet and isotony only, so a lowered finite value there, carried into the children's Q, passes it (measured on a copy\n"
    "of s1x). R/code_fix/axcheck.py (d551c32c7fd8b585565c04981f3aa7d2) checks every quantity on its own inputs; use it." % M)
# §6
rep("| cpf, `WPCPF_MMAX=2` (WP-CPF §6) | 23.3 CPU-s; VmHWM 1.46 GB at batch 8 | about 18.6 CPU-h | about 39–97 CPU-h |\n",
    "| cpf, `WPCPF_MMAX=2` (WP-CPF §6) | 23.3 CPU-s; VmHWM 1.46 GB at batch 8 | about 18.6 CPU-h | about 39–97 CPU-h |\n"
    "| %s cpf at p1A's settings, `WPCPF_MMAX=3 WPCPF_FINE=3 WPCPF_BATCH=1` (R-WP-CPF) | 155.4 CPU-s (191.6 on tB2 here); VmHWM 0.88 GB | about 124 CPU-h | about 260–650 CPU-h |\n" % M)
# §7
rep("""The eleven refusals of §5 are the selftest's refusal claims on the real store interface; each left the store's files
byte-identical (md5 of every file before and after).
""", """The eleven refusals of §5 are the selftest's refusal claims on the real store interface; each left the store's files
byte-identical (md5 of every file before and after).

%s Neither `rec` nor `outward` looks at `Hp` or `Maleph`: a module writing 0.99·ℋ or ℳ_0/√7 passes both, and `store`
checks a fixture written earlier, so only a checker run on a store the module wrote catches them. Adding `Hp_m` ≥ `H_m`
and `Maleph` ≥ `M_0` to `outward`'s comparisons would close it.
""" % M)

# §8, rewritten
i8 = t.index('## 8. Where the addq goes on the long run')
i9 = t.index('## 9. What is left')
S8 = """## 8. Where the addq goes on the long run

%s This section is rewritten. The builder placed `ax` before WP-L4's install with cpfmod at `WPCPF_MMAX=2`; R-WP-CPF
has since moved the ℱ addq, and `ax` follows it.

**After the ℱ addq, which now follows WP-L4's L4/CF workers; before step 7's finish.** `ax` reads, for every complete
chunk, the `cpl` and the ℱ sidecars of that chunk and refuses at import, before addq rewrites config.json, unless both
are registered with an accepted md5 and every complete chunk carries both, bound. R-WP-CPF runs the ℱ addq (cpfmod
58dc59e4 at `WPCPF_MMAX=3 WPCPF_FINE=3 WPCPF_BATCH=1`, because WPE needs m = 0..3) after WP-L4's install and after its
L4/CF workers have exited; WP-CPF2's cpfmod2, if R-WP-CPF2 confirms it, goes to the same place. So the order is:
1. at DONE.json, no worker running: the coupling addq (cplmod 2d86d7dd), cplcheck, verify;
2. optionally finish;
3. WP-L4's install, enable and resume (its L4/CF workers, 39–61 h);
4. when they have exited: the ℱ addq repeated to 0 chunks, cpfcheck, verify;
5. `ax`: one pass of a few CPU-seconds, repeated until 0 chunks, then the checker and verify;
6. step 7's finish.
`ax` binds to the chunk bytes and to both input sidecars, so it comes after every pass that writes them, and alone
(addq, enable and retol each rewrite config.json).

Two conditions are particular to it:
- **The ℱ addq must have run with `WPCPF_MMAX` ≥ 2** (3 on p1A, which `ax` accepts; tested on tB2 here). ℱ′_1 and ℱ′_2
  enter four of the six 𝒜^Ξ_(ij′) WPF reads; with `WPCPF_MMAX=0` `ax` refuses ("cpf_mmax < 2").
- **Choose the module before the first pass.** cpfmod 58dc59e4 is confirmed and accepted by axmod 995444fe. If cpfmod2
  replaces it (name `cpf2`), use R/code_fix/axmod.py (65a3c9af, which accepts fb70b41c) with `WPAX_CPF=cpf2`. wpd.py's
  addq refuses to write `ax` with a module of another md5 once `ax` is registered.

**Under WP-GF's wpd.py** (15288c29 for v1, 042da6c7 for WP-L4's): nothing changes. axmod pins only axmem.py and checks
neither the engine nor wpd.py; it binds to the chunk's sha256, the background and the input module md5s, and ignores the
new `gf_md5` meta key. Tested on fresh copies of tB2 (production, under both) and s2 (under 042da6c7): one chunk each,
`gf_md5` written, both checkers and verify 0 problems, resume 0 chunks.

The command lines (R-WP-L4's and R-WP-CPF's variables; each under the brief's job conventions):

```
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
P=$S/wpdp; RUN=$P/runs/p1A
# A. once: the frozen module directory, kept for the life of the store
mkdir -p $S/axmod_p1A
cp $S/wpax/code/axmod.py $S/wpax/code/axmem.py $S/wpax/code/axcheck.py $S/axmod_p1A/
cp $S/rwpax/code_fix/axcheck.py $S/axmod_p1A/axcheck_fix.py
#   with cpfmod2 instead of cpfmod:  cp $S/rwpax/code_fix/axmod.py $S/axmod_p1A/axmod.py
A=$S/axmod_p1A
md5sum $A/axmod.py $A/axmem.py $A/axcheck.py $A/axcheck_fix.py
#   995444fe66510aab0f526104f014d42d (65a3c9afbe92d85800230cae5af4cf8c with cpfmod2)  5c565352f0acfdf3010c01c14e66f4e5
#   6814004274b6fd303ea334a0c1147e90  d551c32c7fd8b585565c04981f3aa7d2
AXMD5=$(md5sum < $A/axmod.py | cut -d' ' -f1)
CPF=cpf                                        # cpf2 if cpfmod2 replaced cpfmod
# B. after the ℱ addq block (R-WP-CPF's block B, or WP-CPF2's): 0 chunks written, cpfcheck rc 0, verify 0 problems
bash $P/run/wpd_run.sh status $RUN             # no worker running
test -f $RUN/DONE.json || exit 1
md5sum $P/wpd.py                               # c0bb1c5a... (042da6c7... with WP-GF's fix); ax accepts either
free -m | awk '/^Mem:/ {exit !($7 > 4000)}' || exit 1
WPAX_RUN=$RUN WPAX_NAME=ax WPAX_CPL=cpl WPAX_CPF=$CPF WPAX_MEMCAP_MB=2400 \\
  timeout 3600 nice -n 19 python3 $P/wpd.py addq $RUN ax $A/axmod.py A >> $A/addq.log 2>&1
#   repeat until the log ends "extra ax: 0 chunks written"
python3 $A/axcheck_fix.py $RUN ax $AXMD5 cpl $CPF    # rc 0, "0 problems"
python3 $A/axcheck.py $RUN ax $AXMD5 cpl $CPF        # the builder's; rc 0 as well
python3 $P/wpd.py verify $RUN                  # "verify: 0 problems"
# C. then R-WP-L4 step 7's finish
bash $P/run/wpd_run.sh finish $RUN
```

Never run it at the same time as another addq, enable or retol. A refusal at import leaves the store untouched; a refusal
after registration (§5) leaves `ax` registered and some chunks without it: find the cause and rerun the same line.

If the store is later refined beyond K₃ (§4.3), the three addqs run again in the same order, `cpl`, ℱ, `ax`, after
the new chunks are complete and the workers have stopped. Each writes only the chunks it lacks, and `ax` intersects each
new child with its parent's `ax`, bound to the parent's sidecar (P-AX7). wpd.py has no command that refines named cells
(`refine` splits hot leaves by the K₃ rule, `retol` changes that rule everywhere), so a targeted refinement of the
W-deciding cells needs a small planner that writes the next level's plan for named leaves.

""" % M
t = t[:i8] + S8 + t[i9:]

# §9
rep("""   R-WP-Z) and cpfmod's `FD_m`, `FY_m` (58dc59e4, WP-CPF, under R-WP-CPF's review now). If that review changes cpfmod,
   its new md5 goes into `_accepted()` (one line; axmod's md5 changes with it) and the selftest and axtest are rerun;
   nothing else changes, because `ax` reuses none of WP-CPF's code.""",
    """   R-WP-Z) and cpfmod's `FD_m`, `FY_m` (58dc59e4, WP-CPF, confirmed by R-WP-CPF %s). If cpfmod2 replaces it, its md5
   goes into `_accepted()` (one line; axmod's md5 changes with it): R/code_fix/axmod.py 65a3c9af %s. Nothing else
   changes, because `ax` reuses none of WP-CPF's code.""" % (M, M))
rep("""   not at all when 128 is applied on the v = ½ row (§4). Any W quoted on the stub carries that.""",
    """   not at all when 128 is applied on the v = ½ row (§4). Any W quoted on the stub carries that. %s The v = ½ figures
   are four nodes; that the row does not decide W at 128 is not a bound on the stub elsewhere on it.""" % M)
rep("""   `ax` values over the whole domain, which needs the long run's `cpl` and `cpf` on every cell, after the long run. A
   reader of W can then replace the stub's three inputs by `Maleph`, `A_i_j′` and |C|·`Maleph` through WPF's provider
   interface.""",
    """   `ax` values over the whole domain, which needs the long run's `cpl` and `cpf` on every cell, after the long run. A
   reader of W can then replace the stub's three inputs by `Maleph`, `A_i_j′` and |C|·`Maleph` through WPF's provider
   interface. %s Concretely, a provider per chart cell: the store leaves whose closed box meets the chart cell, their
   `Q` arrays (not `_raw`), the maximum over them of `Maleph` and of each `A_i_j′`, and a_C^ℵ := |C|·ℳ^ℵ; status PROVED
   given the md5s in the sidecars' meta. Interior cells are not read (under cpfmod2 at `WPCPF_IMAX=0` they carry +∞ in
   𝒜^Ξ_20, _30, _31).""" % M)
rep("""   level made by the store itself would let verify cover the refinement path too.
""", """   level made by the store itself would let verify cover the refinement path too. %s Confirmed: a pristine copy of the
   fixture stops verify the same way before any extra is added.
8. %s **The checker.** Replace axcheck.py 68140042 by R/code_fix/axcheck.py d551c32c on p1A (§5), or run both.
9. %s **The selftest.** Add `Hp_m` ≥ `H_m` and `Maleph` ≥ `M_0` to `outward` (§7).
""" % (M, M, M))
# §10
rep("| `code/axmod.py` | 995444fe66510aab0f526104f014d42d | the addq module, function `A` (§5) |\n",
    "| `code/axmod.py` | 995444fe66510aab0f526104f014d42d | the addq module, function `A` (§5) |\n"
    "| %s `S/rwpax/code_fix/axmod.py` | 65a3c9afbe92d85800230cae5af4cf8c | the module accepting cpfmod2 fb70b41c, without the ℋ′_m·𝒜^Ξ_00 term |\n"
    "| %s `S/rwpax/code_fix/axcheck.py` | d551c32c7fd8b585565c04981f3aa7d2 | the checker, every quantity checked on its own inputs |\n" % (M, M))

for a, b in R:
    n = t.count(a)
    if n != 1:
        raise SystemExit('replacement not unique (%d): %r' % (n, a[:80]))
    t = t.replace(a, b)
open(DST, 'w', encoding='utf-8').write(t)
print(len(R), 'replacements;', t.count(M), 'marks;', hashlib.md5(t.encode()).hexdigest())
