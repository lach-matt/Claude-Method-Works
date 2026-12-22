#!/usr/bin/env python3
"""R-WP-DN1: last edits to the draft review before it is written to S/reader/reviews/."""
import textwrap
R = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn1/'
fn = R + 'R-WP-DN1.draft.md'
s = open(fn).read()

def rep(old, new):
    global s
    assert s.count(old) == 1, old[:60]
    s = s.replace(old, new)

rep("""**CONFIRMED WITH THE FIXED COPY AND FIXED CODE.** Every figure in the report that I could check is right, and the (1, D_A)
run reproduces exactly. Two claims of proof are not proofs as written (M1, M2). In both the claim itself is true, and I
have supplied the missing check, so no figure changes. The fixed copy corrects those two sites, the labels of m1 to m6 and
the wording findings. The fixed code makes the selftest of M2 a proof and removes the exit-status hazard of m4.""",
"""**CONFIRMED WITH THE FIXED COPY AND FIXED CODE.** Every figure in the report that I could check is right, apart from the
two convergence figures, which are the last row's and understate the all-row maxima by a factor of 2 to 2.5 (m6), and
the (1, D_A) run reproduces exactly. Two claims of proof are not proofs as written (M1, M2). In both the claim itself is
true, and I have supplied the missing check, so no figure that matters changes. The fixed copy corrects those two sites,
the scope and labels of m1 to m6 and the wording findings. The fixed code makes the selftest of M2 a proof, removes the
exit-status hazard of m4, compares every row in the convergence script (m6) and fixes n5 and n6.""")

# reflow n11
i = s.index('- **n11** (l.117–118).')
j = s.index('\n\n## 2. The K̄₁ question')
para = ' '.join(l.strip() for l in s[i:j].split('\n'))
body = textwrap.fill(para, width=120, subsequent_indent='  ', break_long_words=False, break_on_hyphens=False)
s = s[:i] + body + s[j:]

rep("""   `dev_selftest` rerun: PASS, identical log. Seed-2 convergence: see m6.""",
"""   `dev_selftest` rerun: PASS, identical log. Convergence over all rows: m6. The line the construction does not impose,
   Ric(e₃, ∂_x), vanishes to the truncation level and catches a 10⁻³⁰ break in either transverse solve: n11.""")

rep("""10. **Facts.** Code and output md5s, 57 binding rows, 1,281 CPU-s in the logs (59 rusage lines), 76 MB on disk, the slice
    table (ratios 1.24, 1.00, 0.99, 1.40, 1.49), the cover factors 1.91 and 2.17, the 9·10⁴⁰ margin ratio, the pilot
    figures, the residual-jet tables and the decades in §5 all check. The cost table sums to 1,340.""",
"""10. **Facts.** Code and output md5s, 57 binding rows, 1,281 CPU-s in the logs (59 rusage lines), 76 MB on disk, the slice
    table (ratios 1.24, 1.00, 0.99, 1.40, 1.49), the cover factors 1.91 and 2.17, the 9·10⁴⁰ margin ratio, the pilot
    figures, the residual-jet tables and the decades in §5 all check. The cost table sums to 1,340. The exceptions are
    the two convergence figures (m6) and the node-cost range (n10).""")

rep("""- My tests: `S/rwpdn1/tests/symcheck.py` (M1), `ricci_e4.py` and `dev_e4.py` (n11), `conv_all.py` (m6), `selftests.sh`,
  `chain2.sh`, `e4runs.sh`. Reproduction copy: `S/rwpdn1/repro/` (WP-DN1's code with only paths changed). Logs in
  `S/rwpdn1/repro/out/` and `S/rwpdn1/out/`.""",
"""- My tests: `S/rwpdn1/tests/symcheck.py` (M1), `ricci_e4.py`, `dev_e4.py`, `e4runs.sh` and `e4ctrl2.sh` (n11),
  `conv_all.py`, `conv_s2_block.py` and `conv_bind.sh` (m6, n6), `selftests.sh`, `chain2.sh` (m4). The two breaks are
  in `S/rwpdn1/break1/` and `S/rwpdn1/break2/`, the bind test in `S/rwpdn1/bindtest/`, the reproduction copy (WP-DN1's
  code with only paths changed) in `S/rwpdn1/repro/`. Logs in `S/rwpdn1/repro/out/` and `S/rwpdn1/out/`.""")

rep("- CPU used by this review: <<CPU>>.",
    "- CPU used by this review: 193.6 CPU-s in 22 logged jobs, plus a few seconds of unlogged one-line checks, so under\n"
    "  0.06 CPU-h against the brief's 1.5. Disk: under 2 MB in `S/rwpdn1/`.")
assert '<<' not in s
open(fn, 'w').write(s)
print('ok', s.count('\n'))
