"""R-PHI-G: write PHI-G.fixed.md from the original report (md5 06200aa7) and the review's corrections.
Every replacement must match exactly once; each changed passage is marked [R-PHI-G].
usage: python3 mkfixed.py VALUES.json  (the measured numbers the trace and the wide test supplied)"""
import sys, json, hashlib, os
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = S + '/reader/reports/PHI-G.md'
OUT = S + '/rphig/PHI-G.fixed.md'
V = json.load(open(sys.argv[1]))
txt = open(SRC, encoding='utf-8').read()
assert hashlib.md5(txt.encode()).hexdigest() == "06200aa761802dd67825daf8eb8d5779"

R = []      # (old, new)
R.append(('# PHI-G report: production\'s ĝ as the background of the 𝒢^Φ code\n',
          '# PHI-G report: production\'s ĝ as the background of the 𝒢^Φ code\n\n'
          '**[R-PHI-G] Reader\'s fixed copy.** This is PHI-G\'s report with the corrections of the review R-PHI-G '
          '(`S/reader/reviews/R-PHI-G.md`) applied. Each changed passage is marked [R-PHI-G]; nothing else is changed. The '
          'original is `S/reader/reports/PHI-G.md` (md5 06200aa761802dd67825daf8eb8d5779). R-PHI-G derived ĝ independently and '
          'found §1 exact; re-ran tests (a), (b), (c) and (b)\'s negative control on the final module with identical output; '
          'tested the enclosures against an evaluator that shares nothing with prodbg or prodfl, on thin cells and on the '
          'production\'s own cover cells, with its negative control; re-checked segment 0\'s element file with its own reader; '
          'and found no enclosure that is not a bound. The module the recipe of §7 now runs is the reader\'s fixed copy '
          '`S/rphig/code_fix/prodbg.py` (md5 ' + V['fixmd5'] + '): it takes a NaN as +∞ in every maximum and says so, prints '
          '𝒢^ρ rounded up, and binds case.txt to the configuration through the hand-off digests.\n'))
R.append(('against both mpmath finite differences and an independent float evaluation: 4,000 comparisons, 0 outside.',
          'against both mpmath finite differences and a float evaluation by the definition\'s sum over all elements: 4,000 '
          'comparisons, 0 outside. [R-PHI-G] Both take the layout table and the integers from prodbg; an evaluator that '
          'shares nothing with prodbg (R-PHI-G\'s `myghat.py`) agrees on thin cells (800 values, 3,200 jet coefficients) and '
          'on the production\'s own cover cells (' + V['wide_short'] + '), 0 outside.'))
R.append(('agree with PHI-C\'s provisional background to 4–6 digits (float).',
          'agree with PHI-C\'s provisional background to 3.4–5.8 digits (float). [R-PHI-G] (was 4–6)'))
R.append(('  - Peak resident memory is 1.5–1.8 GB for batches of 8–12 cells.\n',
          '  - Peak resident memory is 1.5–1.8 GB for batches of 8–12 cells. [R-PHI-G] ' + V['mem_summary'] + '\n'))
R.append(('    - phic\'s own work takes 13–15 CPU-s.\n',
          '    - phic\'s own work takes 13–15 CPU-s. [R-PHI-G] ' + V['trace_summary'] + '\n'))
R.append(('  - It refuses to resume a checkpoint that another batch size, cover or case wrote. I found this hole and closed it while checking this report (§2.2).',
          '  - It refuses to resume a checkpoint that another batch size, cover or case wrote. I found this hole and closed it while checking this report (§2.2). [R-PHI-G] It also refuses another element, μ, k-range, K, nb or method (R-PHI-G tried nine mismatches on the API and one on the command line: every one refused).'))
R.append(('| `prodfl.py` | 736c426e01b4d5f13b41e485e6304c4e | float and mpmath evaluators of ĝ (tests only) |',
          '| `prodfl.py` | 736c426e01b4d5f13b41e485e6304c4e | float and mpmath evaluators of ĝ (tests only); [R-PHI-G] they take `LAYOUTS`, `VLAY` and `Case` from prodbg, so they do not check prodbg\'s transcription of the layout |'))
R.append(('| `code/phic.py` | 22124672fdf976e7f4e34412b41f5f84 | phic, unchanged, copied from S/rphic/code_fix/ |\n',
          '| `code/phic.py` | 22124672fdf976e7f4e34412b41f5f84 | phic, unchanged, copied from S/rphic/code_fix/ |\n'
          '| [R-PHI-G] `S/rphig/code_fix/prodbg.py` | ' + V['fixmd5full'] + ' | the reader\'s fixed module: the aggregation, the print and the command line\'s binding of case.txt (§2.2, §7); everything else is a55e57a0 line for line |\n'))
R.append(('  - An element counts as complete only when its finished batches cover every cell of the cover.\n',
          '  - An element counts as complete only when its finished batches cover every cell of the cover.\n'
          '  - [R-PHI-G] The element\'s numbers are maxima over batches and over k. a55e57a0 took two of them with Python\'s `max` '
          '(lines 932–933), which drops a NaN that is not its first operand, so a cell whose bound came out NaN at k ≥ 1, or in '
          'a later batch\'s 𝒢^Φ_w, would have left a finite 𝒢^ρ that is not a bound. The fixed module maps NaN to +∞ before '
          'every maximum, reports such an element as `NO BOUND`, and refuses to aggregate a checkpoint with no finished batch. '
          'phic\'s own `gphi_element` (phic.py 1173, 1181) has the same pattern; it is not on this module\'s path.\n'))
R.append(('  - Passing fl_down(h) covers the h side.\n'
          '  - a enters with a relative error of 0.1875 U (computed exactly: |fl(1/500) − 1/500| = 0.1875 U · 1/500). phic covers it, if at all, with its (1 + 64U) factor, which phic does not argue.\n',
          '  - Passing fl_down(h) covers the h side together with phic\'s (1 + 64U) factor: phic forms fl(1/h_down), which can '
          'round below 1/h by half a unit. [R-PHI-G]\n'
          '  - a enters with a relative error of 0.1875 U (computed exactly: |fl(1/500) − 1/500| = 0.1875 U · 1/500). [R-PHI-G] '
          'Its relative effect on ξ⁽ᵏ⁾ (k ≤ 3) is at most 6a²/((u + 1)² + a²) ≤ 2.4 × 10⁻³ times that, below 10⁻³ U (on (1, D_A), where |u + 1| ≥ 1, below 10⁻⁵ U). With fl(1/h) and fl(1/h′) raised to at '
          'most the third power and at most three float additions of positive terms, n_sup\'s float parts come to about 12 U '
          'relative at k ≤ 3, inside the (1 + 64U) that phic applies (phic.py 403). (was: "phic covers it, if at all")\n'))
R.append(('- **b2.** Against prodfl\'s float jets, which use the definition\'s sum over all elements and not prodbg\'s overlap form: 2,000 comparisons, 0 outside, worst ratio 0.005.',
          '- **b2.** Against prodfl\'s float jets, which use the definition\'s sum over all elements and not prodbg\'s overlap form: 2,000 comparisons, 0 outside, worst ratio 0.005.\n'
          '- **[R-PHI-G] b3.** prodfl takes the layout table, the v-layout and the parsed integers from prodbg (prodfl.py 23, '
          '29–32, 55–64, 169–174), so b1, b2 and a2\'s full ĝ do not check prodbg\'s transcription of c, d, c′, d′ or the boxes. '
          'R-PHI-G\'s `myghat.py` (own parser, own layout typed from def:appc-layouts, the seed in lem:tl5-seed\'s original form, '
          'mpmath at 90 digits) does: 800 values at 160 points and 3,200 jet coefficients at 32 points on thin cells, 0 outside, '
          'worst ratio 0.186 (`t_mine.py`); on the production\'s own cover cells at PHI-C\'s widths, ' + V['wide_long'] + ' '
          '(`t_wide.py`). Without the blend, the thin-cell test fails at every strip point and the cover-cell test at 22 of its 28 strip and corner cells, none of its interior ones.'))
R.append(('- t_c ran on the module before the memory changes of §2.3 and was not rerun. Those changes leave the enclosures unchanged wherever t_a, t_b and t_lazy look (§2.3).',
          '- [R-PHI-G] t_c rerun on the final module (a55e57a0) gives the same ratios to four decimals (phic 62.1 and 69.3 CPU-s, 0.84 GB).'))
R.append(('(difference below 2 × 10⁻¹¹⁹)',
          '(an exact tie: that node\'s ξ is m₂ + h₂ = −3421/500 = ξ_e; [R-PHI-G] was "difference below 2 × 10⁻¹¹⁹")'))
R.append(('The real file therefore holds the provisional background to 4–6 digits',
          'The real file therefore holds the provisional background to 3.4–5.8 digits [R-PHI-G] (was 4–6)'))
R.append(('- **phic\'s own stages.** They cost 13–15 CPU-s per cell. PHI-C measured 7–9 per cell plus 25 per batch-side, about 10–12 per cell at 8 cells. I did not trace the difference. It may be load: these jobs ran at about 0.2 of a core against PHI-C\'s 0.55.',
          '- **phic\'s own stages.** They cost 13–15 CPU-s per cell. PHI-C measured 7–9 per cell plus 25 per batch-side, about 10–12 per cell at 8 cells. [R-PHI-G] ' + V['trace_long'] + ' (was: "I did not trace the difference. It may be load")'))
R.append(('in row B, three neighbour calls took 58.7 s.', 'in the table\'s second row, three neighbour calls took 58.7 s. [R-PHI-G] (was "row B")'))
R.append(('Their peak is estimated at 2.0–2.3 GB at batch 12 and was not measured. Use `--batch 8` there.',
          'Their peak is estimated at 2.0–2.3 GB at batch 12 and was not measured. Use `--batch 8` there. [R-PHI-G] ' + V['mem_long']))
R.append(('OUT=$S/prodprep/run_s1A/out; cd $S/phig && [ "$(free -m | awk \'/Mem:/{print $7}\')" -gt 4000 ] && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 timeout 5900 nice -n 19 python3 prodbg.py grho --dir $OUT --cfg $S/phig/s1A.cfg --layout 1A --out $S/phig/grho_s1A >> $S/phig/grho_s1A.log 2>&1',
          'OUT=$S/prodprep/run_s1A/out; cd $S/rphig/code_fix && [ "$(free -m | awk \'/Mem:/{print $7}\')" -gt 4000 ] && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 timeout 5900 nice -n 19 python3 prodbg.py grho --dir $OUT --cfg $S/rphig/code_fix/s1A.cfg --layout 1A --out $S/rphig/grho_s1A >> $S/rphig/grho_s1A.log 2>&1'))
R.append(('- Everything is written under `S/phig/grho_s1A/` and `S/phig/grho_s1A.log`.\n- `S/phig/s1A.cfg` is my copy',
          '- Everything is written under `S/rphig/grho_s1A/` and `S/rphig/grho_s1A.log`. [R-PHI-G] (was `S/phig/…`; the recipe runs the reader\'s fixed module in `S/rphig/code_fix/`, never with `python3 -O`, which would remove the case checks that are `assert`s; and a checkpoint is not to be resumed across a change of `prodbg.py` or `code/phic.py`, whose versions it does not record)\n- `S/rphig/code_fix/s1A.cfg` [R-PHI-G] (a copy of `S/phig/s1A.cfg`) is my copy'))
R.append(('- It checks every element file\'s and hand-off\'s header digest against the configuration, and every digest of case.txt: block sha256s, nonzero counts, S1, S2, S0, the four z\'s and the case sha.',
          '- It checks every element file\'s and hand-off\'s header digest against the configuration, and every digest of case.txt: block sha256s, nonzero counts, S1, S2, S0, the four z\'s and the case sha. [R-PHI-G] case.txt and digests.txt carry no parameter digest, so this alone binds case.txt to the configuration only by its sitting in the same directory, and not at all when --dir holds no element file or hand-off. The fixed module refuses such a --dir and requires digests.txt\'s hand-off sha256s to be the header digests of the hand-offs in --dir; `rule assemble` checked those hand-offs against the configuration before writing case.txt.'))
R.append(('- Re-issue the same line until `grho_s1A.log` holds a line `element (i,j): G^rho = … over N of N cells` for (1,1), (1,2), (2,1) and (2,2). A line marked `PILOT, PARTIAL` is not an element\'s number.',
          '- Re-issue the same line until `grho_s1A.log` holds a line `element (i,j): G^rho <= … (rounded up; float …) over N of N cells` for (1,1), (1,2), (2,1) and (2,2). A line marked `PILOT, PARTIAL` is not an element\'s number. [R-PHI-G] Enter the rounded-up number: a55e57a0 printed `G^rho = %.6g`, rounded to nearest, which can lie below the bound (8.267321140779895 printed as 8.26732). A line marked `NO BOUND` means a cell\'s bound came out NaN or ∞: that element has no number until the cell is found and rerun.'))
R.append(('that is 130–165 hours of wall time, or 80–100 issues of the line.',
          'that is 130–165 hours of wall time, or 88–112 issues of the line. [R-PHI-G] (was 80–100: the timeout ends a run inside a batch, which is lost; at this share a 12-cell batch takes about 20 minutes of wall time, so each 98-minute issue loses about 10 on average)'))
R.append(('  - an independent float jet evaluation;\n',
          '  - a float jet evaluation by the definition\'s sum over all elements (it shares prodbg\'s layout table and parser) [R-PHI-G];\n'
          '  - [R-PHI-G] an evaluator that shares nothing with prodbg, by R-PHI-G (`myghat.py`), on thin cells and on the production\'s own cover cells;\n'))
R.append(('- That the checkpoint guard refuses a resume with another batch size, and resumes the same run (§3).',
          '- That the checkpoint guard refuses a resume with another batch size, and resumes the same run (§3). [R-PHI-G] R-PHI-G tried the case, the cover, the element, μ, kmax, K, nb, method and the batch size on the API, and the element on the command line: every one refused.'))
R.append(('- **The excess in phic\'s own stages** at production size (13–15 against 10–12 CPU-s per cell) was not traced.',
          '- [R-PHI-G] **The excess in phic\'s own stages** at production size (13–15 against 10–12 CPU-s per cell): traced by R-PHI-G. ' + V['trace_short']))
R.append(('   - trace phic\'s own excess.\n', '   - trace phic\'s own excess. [R-PHI-G] Done by R-PHI-G: it is not production\'s ĝ (§5).\n'))
R.append(('and about 120 at the corner.', 'and about 120 at the corner. [R-PHI-G] Measured by R-PHI-G on the recipe\'s corner batch (12 cells over two boxes, synthetic amplitudes × 10⁻⁶): background 252.8 CPU-s, phic\'s own 126.0; even if all of the 252.8 were surcharge, the element\'s average would rise by 0.2 CPU-s per cell, so 18–23 stands.'))
R.append(('pick the cover from that. PHI-C\'s F3/F4 were measured on the provisional background.',
          'pick the cover from that. PHI-C\'s F3/F4 were measured on the provisional background. ' + V['pilot']))

for old, new in R:
    n = txt.count(old)
    assert n == 1, (n, old[:80])
    txt = txt.replace(old, new)
open(OUT, 'w', encoding='utf-8').write(txt)
print(OUT, hashlib.md5(txt.encode()).hexdigest(), len(txt.splitlines()), 'lines,', len(R), 'replacements')
