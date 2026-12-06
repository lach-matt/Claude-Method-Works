"""R-PHI-G: section 7 (files with md5s) of the review"""
import hashlib, os
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = S + '/rphig'
rows = [
 ('code_fix/prodbg.py', 'the fixed module: prodbg a55e57a0 with the aggregation (NaN as +∞, `finite`, a message for an empty checkpoint), the rounded-up print and the binding of case.txt (m1–m3, n6); generated from a55e57a0 by `stage/mkpatch.py`'),
 ('stage/mkpatch.py', 'writes the fixed module from a55e57a0 (every replacement asserted to match once)'),
 ('code_fix/myghat.py', 'ĝ by the text alone: own parser, own layout table, own partition, the seed in its original form, mpmath at 90 digits; values and finite-difference jets'),
 ('code_fix/t_mine.py', 'test (i): thin cells against myghat, values and jets; `mutant` = no blend'),
 ('code_fix/t_wide.py', 'test (w): the production\'s own cover cells against myghat; `mutant` = no blend'),
 ('code_fix/t_elem_mine.py', 'segment 0\'s element file with my own reader (mmap, read only)'),
 ('code_fix/t_elem_diag.py', 't_elem_mine with the absolute sizes printed in part 4'),
 ('code_fix/t_ck_mine.py', 'the checkpoint guard and aggregation on hand-written checkpoints (cases 1–8)'),
 ('code_fix/t_cli_mine.sh', 'the command line\'s binding of case.txt (tB2, an altered hand-off digest, a bare directory)'),
 ('code_fix/t_cli_print.py', 'the printed line of a complete element through the command line (cases 1 and 6)'),
 ('code_fix/job_ck.sh', 'runs the four above for one module'),
 ('code_fix/t_trace.py', 'the paired trace of phic\'s stages (AB) and the worst batch: on t_prof\'s synthetic blocks (C, refused by phic), on tB2\'s own (Creal) and on the synthetic blocks with amplitudes × 10⁻⁶ (Csmall)'),
 ('code_fix/t_pilot_kinds.py', 'which cells the recipe\'s pilot (`--batches 2`) reaches in each element'),
 ('mkfixed.py', 'writes PHI-G.fixed.md from the original (every replacement asserted to match once)'),
]
logs = ['t_a_r.log', 't_b_r.log', 't_b_mutant_r.log', 't_c_r.log', 't_mine.log', 't_mine_mutant.log', 't_wide.log', 't_wide_mutant.log',
        't_elem_mine.log', 't_elem_diag.log', 'job_ck_orig.log', 'job_ck_fix.log', 't_cli_print.log', 't_trace_AB.log', 't_trace_C.log', 't_trace_Creal.log', 't_trace_Csmall.log', 't_pilot_kinds.log']
out = ['## 7. Files', '', 'All under `S/rphig/` (S as above). `code_fix/` is a copy of `S/phig/` with my own run of tB2 in `code_fix/tB2/`; `orig/` holds a55e57a0 for the before-and-after runs; `build/` my build of `rule`.', '',
       '| file | md5 | what it is |', '|---|---|---|']
for p, what in rows:
    out.append('| `%s` | %s | %s |' % (p, hashlib.md5(open(os.path.join(R, p), 'rb').read()).hexdigest(), what))
out += ['', 'Logs, in `code_fix/`: ' + ', '.join('`%s`' % l for l in logs if os.path.exists(os.path.join(R, 'code_fix', l))) + '. The running notes are `S/rphig/NOTES.md`.']
print('\n'.join(out))
