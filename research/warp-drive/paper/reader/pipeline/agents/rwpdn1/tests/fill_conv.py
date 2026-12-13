#!/usr/bin/env python3
"""R-WP-DN1: fill <<CONV>> and <<MD5>> in the draft, and fix the convergence sentence in the fixed copy."""
R = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn1/'

conv = """What is wrong: both figures are the last row's. `conv_s2.sh` compares `rows[-1]` only, and the seed-1 figure is
  R's difference at v = 7/2. Over every stored row and every key (`S/rwpdn1/tests/conv_all.py` on WP-DN1's pickles, log
  `S/rwpdn1/out/conv_all.log`): at seed 1, N = 40, h = 0.05 against N = 56 and against h = 0.025, the largest difference
  is 7.2·10⁻⁶⁴ (Z at v = 1.50; R 3.3·10⁻⁶⁴ at v = 7/2); at seed 2, N = 40 against N = 56, it is 9.3·10⁻⁶⁰ (Z at v = 1.95;
  Rv 8.4·10⁻⁶⁰ at v = 2.15; R 5.4·10⁻⁶⁰ at v = 7/2), over 61 rows each. The flux variable q = R⁵e^(−2W−2(P+Q))∂_v s
  differs by 3.5·10⁻⁶⁰ and 7.9·10⁻⁵⁶, but |q| reaches 413 and 118, so that is about 10⁻⁶¹ in ∂_v s. The two seed-1
  refinements give the same differences to two digits, so the error belongs to the N = 40, h = 0.05 run. The stated
  figures understate the maxima by a factor of 2 to 2.5, and the maxima sit in the middle of the interval, not at its
  end. Nothing downstream moves (ε₁ ≈ 5.8·10⁻⁴⁵).
- Fix: state the all-row maxima and compare every row. Done in the fixed copy, and `code_fix/conv_s2.sh` compares every
  row and adds Z; its comparison block, run on WP-DN1's two seed-2 pickles, prints the seed-2 figures above
  (`S/rwpdn1/out/conv_s2_fixed_block.log`)."""

md5 = """eight files changed, eight unchanged.
  `b6.py` f98193ed7d88f63e2bd1c58a42cae92b (was 4b32b991), `bind.py` 86552016488bc4cdb29bf05c6a3582d0 (was 1e17c781),
  `conv_s2.sh` 817e583518f451623143ce4d944274e4 (was be6619b1), `ghat.py` 36fcd8d7dea100618a61d23ecd5f1388 (was 80665ff3),
  `job.sh` 52236ed3b19810e812a41c2983148546 (was d846b939), `run_case.sh` 92fa1e781bd97960c6e8092466e60969 (was 97d049d0),
  `run_dev.py` 8d6eb697b5c61257cdbc0bc8f5051b70 (was 5908bfa9), `slice_dev.sh` 203220ddca4221bf073e34a61e57f27b
  (was cd74bdeb). The full list is `S/rwpdn1/code_fix.md5` (md5 cef827062e67b60107eeea80fefceb6a). Tests rerun on the
  fixed files: the b6 and ghat selftests (PASS), `run_case.sh` on a missing case (exit 1, nothing written but its log),
  `bind.py` in a copy (19 outputs bound; the middle node prints as 2.2756924315085648e-77), and the comparison block of
  `conv_s2.sh` (above). `b6.py`'s main path is unchanged, so `b6_s1A.json` does not move."""

fn = R + 'R-WP-DN1.draft.md'
s = open(fn).read()
assert s.count('- <<CONV>>') == 1 and s.count('<<MD5>>') == 1
s = s.replace('- <<CONV>>', '- ' + conv).replace('<<MD5>>', md5)
open(fn, 'w').write(s)

fn = R + 'WP-DN1.fixed.md'
s = open(fn).read()
old = ("- Convergence at x = 0.3 (seed 1): N = 40, h = 0.05 against N = 56 and against h = 0.025 agree to 3·10⁻⁶⁴. At seed 2,\n"
       "  N = 40 against N = 56 agree to 5·10⁻⁶⁰.")
new = ("- Convergence at x = 0.3 (seed 1): N = 40, h = 0.05 against N = 56 and against h = 0.025 agree to 7.2·10⁻⁶⁴ over all\n"
       "  61 rows (the largest in Z at v = 1.50; R agrees to 3.3·10⁻⁶⁴ at v = 7/2). At seed 2, N = 40 against N = 56 agree to\n"
       "  9.3·10⁻⁶⁰ over all 61 rows (Z at v = 1.95; R 5.4·10⁻⁶⁰ at v = 7/2). [R-WP-DN1] The figures first given here, 3·10⁻⁶⁴ and\n"
       "  5·10⁻⁶⁰, were the last row's; the all-row maxima are from `S/rwpdn1/tests/conv_all.py`. The flux variable\n"
       "  q = R⁵e^(−2W−2(P+Q))∂_v s, of size up to 413, differs by 3.5·10⁻⁶⁰ and 7.9·10⁻⁵⁶, about 10⁻⁶¹ in ∂_v s.")
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "| `code/conv_s2.sh` | B4 | The seed-2 convergence runs (N = 40 against N = 56). |"
new2 = ("| `code/conv_s2.sh` | B4 | The seed-2 convergence runs (N = 40 against N = 56). [R-WP-DN1] It compared the last row "
        "only; `S/rwpdn1/code_fix/conv_s2.sh` compares every row. |")
assert s.count(old2) == 1
s = s.replace(old2, new2)
open(fn, 'w').write(s)
print('ok')
