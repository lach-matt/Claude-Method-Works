"""R-WP-CPF2: the fixed copy of WP-CPF2.md: the report unchanged, with reader notes inserted after given lines of the
original (numbered as in md5 ad0d60e3). usage: mkfixed.py REPORT OUT"""
import sys, hashlib
src, out = sys.argv[1], sys.argv[2]
b = open(src, 'rb').read()
assert hashlib.md5(b).hexdigest() == 'ad0d60e3bc3327a07bbaf398d31cc463'
L = b.decode('utf-8').split('\n')
N = lambda s: '> **[R-WP-CPF2: ' + s + ']**'
M7 = ('(m7) measured on the cells tried, not a consequence of the proof. At an axis cell of tB2\'s ĝ at m ≤ 3 '
      '(t ∈ [0, 0.03125], σ ∈ [−1, −0.96875], x ∈ [0.96875, 1]) the new route is looser than the frozen one by '
      '2.3 × 10⁻⁹ on FD_2, 7.3 × 10⁻¹¹ on FD_3 and 1.4 × 10⁻¹¹ on F_2_0 (R-WP-CPF2 §2.1, res/symprod_m3.json). Each '
      'new upper end is an enclosure by its own proof (Claims R, P-L, P-B); the differences are measurements')
ins = {
 1: ['', N('fixed copy, 2026-12-12, of WP-CPF2.md md5 ad0d60e3. The text is unchanged; reader notes are inserted as '
          'quoted blocks like this one. Review: S/reader/reviews/R-WP-CPF2.md (verdict CONFIRMED WITH THE FIXED COPY '
          'AND THE FIXED CODE). Fixed code: S/rcpf2/code_fix, cpfmod2.py c097ac5a65143d1109d0bce12a11d4bf, cpfcheck2.py '
          '0d7786e5fb4df67c029e2f54ba0efb3d, cpfself2.py a1efe38bd4f28e416c46fba9828d0520 (code_fix.md5 6a4eabc7). On a '
          'p1A whose wpd.py is WP-GF\'s 15288c29 or 042da6c7 the frozen fb70b41c refuses at import (m1); the fixed code '
          'is the one to freeze. Line numbers in these notes and in the review are the original\'s')],
 29: [N(M7)],
 45: [N('(m5) "the production background" here and below is the production code path (prodbg) on tB2\'s ĝ, '
        'PHI-G\'s small case of (1, D_A), not p1A\'s ĝ. p1A has level 0 only; its leaves near v = ½ are unknown until '
        'its refinement (driven by K3, not by this budget) ends. See R-WP-CPF2 §3 D for the check after the pass')],
 66: [N('(m4) a requirement on WPE\'s provider, which does not exist yet (WPE.md 98e9ef30 §6 l.673–719, §8): it must '
        'read only leaves, or treat +∞ on an interior cell as no information. wpd.py\'s k3at is wpd.py\'s own reader')],
 71: [N('(n7) measured with parents that were not split. A parent computed earlier as a split leaf (a level added '
        'after the pass) lowered 7 of 96 child m = 0 values, to a ratio of 0.886 (R-WP-CPF2 n7)')],
 89: [N('(n1) the "untouched copy" was made from the nchunk-edited fixture (L01 md5 5e744615). On the original '
        '(S/wpcpf/pilot/s1x, L01 82a50b60) verify fails earlier, KeyError \'nchunk\' at wpd.py l.897. Both failures '
        'are the fixture\'s stub level-1 chunk; the conclusion stands')],
 244: [N(M7)],
 294: [N(M7)],
 309: [N('(m5, m7) "production background": tB2\'s ĝ through prodbg. "Equal to 1.9 × 10⁻¹⁵": on the two cells of '
         '§3.2; not general (m7)')],
 339: [N('(n3) cpfmod2 never calls cover at run time; the selftest runs it on random leaves. At run time the module '
         'rests on the proof, and edges asserts the two ends (cpfsplit.py l.55)')],
 359: [N('(m5) on tB2\'s ĝ through prodbg, not p1A\'s; the leaves are tB2b\'s with p1A\'s level-0 half-widths. '
         'R-WP-CPF2 reproduced every figure of the table below (res/splitrep.json)')],
 617: [N('(n2) cpfmod2\'s reader (cpfmod2.py l.171–181) reads \'chunk\', not \'nchunk\', and cpfmod2 runs on the '
         'original fixture (addq rc 0, cpfcheck2 0). The readers of nchunk are wpd.py\'s cmd_refine (l.729) and '
         'cmd_verify (l.897). The edit was not needed for the module')],
 642: [N('(m3, m2) symA/symB and route check Claim R for words of length ≤ 2 only (cpfself2.py l.76–95, mm = 1); a '
         'wrong sign on one length-3 or length-4 word passes 21 of 21. The fixed cpfself2.py a1efe38b adds t_sym4 '
         '(k ≤ 4, flip controls caught at 0.157 and 0.939) and a refuse case for a runner not named wpd.py: 22 of 22, '
         '263 CPU-s. No test runs cpfcheck2 (n5)')],
 674: [N('(n1) see the note at l.89: the copy was not untouched')],
 678: [N('(n2) see the note at l.617')],
 700: [N(M7)],
 724: [N('(m5, m7) see the notes at l.45 and l.29')],
 778: [N('(n8) the 36 CPU-h is 2,880 level-0 cells × 45.49 CPU-s measured on tB2\'s ĝ: estimated. p1A\'s own '
         'per-cell CPU and memory are unmeasured. Moving the pass earlier delays the L4/CF workers by its wall time: '
         '1.5 days on an idle core, 6 to 10 days at 15–25 % of one')],
 790: [N('(m1) true for 1477e3e6 and c0bb1c5a only. WP-GF\'s wpd.py 15288c29 and 042da6c7 are refused at import '
         '(cpfmod2.py l.36, l.122–127; nothing is written). Also (m2) a wpd.py copy under another file name is not '
         'checked at all, and cpfcheck2 accepts its cpf_wpd −1. The fixed cpfmod2 c097ac5a accepts all four, identifies '
         'the runner whatever its name, and the fixed cpfcheck2 checks cpf_wpd and gf_md5. (m6) WP-AX\'s axmod 995444fe '
         'accepts only cpfmod 58dc59e4 (axmod.py l.51–56) and reads NAME from WPAX_CPF: it refuses cpf2 until extended')],
 820: ['#   [R-WP-CPF2 (m1): under WP-GF this reads 042da6c7 (15288c29 before the L4 install), which fb70b41c refuses;'
       ' use the fixed freeze and the command lines of R-WP-CPF2 section 3]'],
 839: [N('(n9) on p1A without WP-GF\'s fix the blend-strip cells fail deterministically; a rerun under the same '
         'wpd.py gives +∞ again, and the remedy is the GF wpd.py. (n6) Step A\'s find over code/ fails if a run without '
         'PYTHONDONTWRITEBYTECODE left __pycache__ there; the selftest\'s temporary stores and addq.log are written '
         'in D')],
 849: [N('(n4) WPE §6 is at WPE.md l.673–719 (md5 98e9ef30; l.629 in 874bdc05), not l.611–627. (m4) "the largest '
         'value over the store\'s cells that meet them" includes interior cells unless the provider restricts itself '
         'to leaves: that restriction is a requirement on the provider, which is not built')],
 909: [N('(m4) "WPE reads only leaves": see the notes at l.66 and l.849')],
}
out_lines = []
for i, line in enumerate(L, 1):
    out_lines.append(line)
    if i in ins:
        out_lines += ([''] if i != 820 else []) + ins[i] + ([''] if i != 820 else [])
out_lines += ['', N('end of the fixed copy. The fixed code\'s md5s replace §11\'s for cpfmod2.py, cpfcheck2.py and '
                    'cpfself2.py when the coordinator freezes S/rcpf2/code_fix; every other md5 of §11 stands')]
open(out, 'w').write('\n'.join(out_lines))
print('lines', len(L), '->', len(out_lines), 'notes', len(ins) + 1)
