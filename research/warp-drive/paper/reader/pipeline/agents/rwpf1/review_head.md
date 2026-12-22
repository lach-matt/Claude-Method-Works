# R-WP-F1: review of WP-F1 (the scale s_u of 𝔲₁, the row constants s_ρ and s_η0, case (1, D_A))

Reader R-WP-F1, 2026-12-13 (times UTC, from `date -u`), branch ccr-af9edcf6-9a60sz, HEAD 6eaba9e9 at the start and
⟨HEAD⟩ at the end (other agents' commits; no file I read changed). Report under review: `notes/reports/WP-F1.md` (md5
b25e79c6a405a25d6a06cc522c557f3e, 426 lines), with WP-F1's code and outputs in `S/wpf1/`, WP-PROV2's provider copy and
plan in `S/wpprov2/`, the frozen provider `S/prov_p1A/`, COMB27's evaluator and `chapters/87-ten-l5.md` (md5
102eaeba528380ac7603eeddbef2c08b; line numbers are of that file). S =
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. No repository file was
edited and nothing was committed. All my work is in `S/rwpf1/`; `S/wpf1/` and every other agent's directory were only
read. Nothing was written under `S/wpdp/`, no claim or STOP file was touched, and no provider, worker or consumer ran
against `S/wpdp/runs/p1A`. One thing the coordinator should know: to build my store copies I read p1A's level-0 chunks
0–69 and three gphi files once with `cp`, and their .sha256 files with `cut` and `ls` (the copies date from 04:44Z). Nothing was written there,
and the copies are byte-identical to WP-F1's (`diff -r` against `S/wpf1/store/p1A_b` and `p1Acopy46`), so I could have
copied WP-F1's copies instead; every run of mine read the copies in `S/rwpf1/store/`.

## Verdict

**NOT CONFIRMED as delivered. CONFIRMED WITH THE FIXED COPY (`S/rwpf1/WP-F1.fixed.md`) AND THE FIXED CODE
(`S/rwpf1/code_fix/`).**

What holds. The choice of s_u meets the text: a positive constant, or the seam form, is positive and continuous on D̄
and fixed before the constants are evaluated, which is all lem:tl5-hfxi-choices and lem:tl5-hfpi-c1 ask; the least W
over finitely many fixed constants is a valid bound. sufix's enclosures are sound, its outward rounding holds when held
against exact rationals, the Lipschitz constant is 0.9375 as stated, and the negative control is caught. Every figure I
reran reproduces to the last digit: log10 W at s_u = 0.125 and 4 on the 70 chunks (12.692572821115485 and
13.309424442335565), the 46-chunk reproduction of 12.471567741961694 with provider code.md5 1eed1752, and s_ρ =
2.9179994230798504 × 10¹⁰ from WP-F1's own cells. The query cells cover D^κ, so the sup is over the right set. The PON
t-level 0.3162 is the evaluator's lookup, not a picked value. C_(0,0), C_(0,0)^h and C_(1,0)(ν) have no producer, as the
report says. The costs and counts in the report agree with the logs.

What does not. Two findings are graded M. **M1**: C_((∞,ϱ),ν) takes k₁ with K_rec^r where the text keeps 𝔨_♯K_rec
(87:8790, 8802–8803, 8558–8559, 6865), a dropped factor of 1.47–1.57 per cell; on WP-F1's own cells s_ρ is low by a factor
of 1.26–1.45 in all seven cells files (p70 at the choice: 3.916 × 10¹⁰, not 2.918 × 10¹⁰), and K_rec^r and k₁ are
labelled PROVED as inputs of a different constant. On cells refined by the corrected constant (Job C,
run as the fixed F1-c under WP-PROV2's drun on my copies) s_ρ is 3.586 × 10¹⁰, 8.7 times the stub. **M2**: the run procedure's F1-b and F1-c do not
run as written against WP-PROV2's `drun.sh` and patched `wpfrun.py` (NAME refused, OUTPUT exists, no WPF_OUT, no working
directory, cinf refuses every s1 file `make-h` writes), and its undo misses writes outside the pass directory. Beside
them, ten m findings, among them **m1**: the Σ^Π share (22 % on 70 chunks against 70 % on 46) is an artefact: it is
exactly the share of cover cells where ϖ′ fell back to the stub, because on store-served cells the provider meets ϖ′'s
lower end −1.5 × 10⁻³²³ and takes a NaN square root, so Σ^Π fails closed there; the report's explanation (more of ℵ's
letters served) is wrong, since the ℵ letters are never served on either store. With the lower end clamped at 0 (valid, ϖ′ ≥ 0)
Σ^Π holds on every cover cell of both stores. No bound is wrong by it, but s_u can only be chosen on the complete store,
under WPPROV_PURE=1, after the frozen provider's owner decides on that clamp. Four n findings are wording.

The fixed copy corrects every statement, gives the corrected s_ρ values and replaces §7 with the procedure given below.
The fixed code carries each fix with a test that fails on a break of the code it names; the affected selftests and runs
were repeated with it (the sufix, cinf and hook selftests; ksharp.py and cinf.py on all seven of WP-F1's cells files;
the fixed F1-c and F1-b end to end under WP-PROV2's drun on my copies).
