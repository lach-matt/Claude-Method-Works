s = open('mkfile.py', encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)
rep(""" 'are those of chapter 71 at HEAD edafc288 and serve only to find the place. Order of the texts below: by the narrative',
 '(T1–T4), then the choice (T5–T13).', '']
order = ['T1','T2','T3','T4','T5','T13','T6','T7','T8','T9','T10','T11','T12']""",
""" 'are those of chapter 71 at HEAD 99e16794 (P-TR merged) and serve only to find the place. Order of the texts below:',
 'the section sec:is in the chapter\\'s order (T1, T2, T14, T15, T3, T4), then the choice (T5, T13, T6–T12), then sec:tr',
 '(T16). T14–T16 answer the review (m1, m3).', '']
order = ['T1','T2','T14','T15','T3','T4','T5','T13','T6','T7','T8','T9','T10','T11','T12','T16']""")
# old-file lines for the crosswalk sources
rep("""def find(pat):
    for i, ln in enumerate(lines, 1):
        if pat in ln: return i
    raise SystemExit(pat)""",
"""def find(pat, L=None):
    for i, ln in enumerate(L if L is not None else lines, 1):
        if pat in ln: return i
    raise SystemExit(pat)
import subprocess
OLD = subprocess.run(['git', '-C', '/home/user/Claude-Method-Works', 'show',
    'ace76b95:research/warp-drive/paper/reader/proofs/P-D0.md'], capture_output=True, check=True).stdout.decode('utf-8')
assert hashlib.md5(OLD.encode()).hexdigest() == '5f41b63ff6507be43e6c87b5f286c008'
OLDL = OLD.split('\\n')""")
rep("""  'new; every citation of prop:iii-f3-2-2 (1)–(2), eq:iii-f3-2-2, eq:iii-f3-4-2 listed; only (i) 𝒢, (ii) ℰ_col, (iii) weights'),""",
"""  'new; every citation of prop:iii-f3-2-2 (1)–(2), eq:iii-f3-2-2, eq:iii-f3-4-2 listed, lem:iii-i7-4-1 among them (P-D0 '
  'review); only (i) 𝒢, (ii) ℰ_col, (iii) weights'),""")
rep("""      'note) are separated by tabs. The source lines are those of this file.', '']
for lab, pat, name, note in rows:
    txt = '%s | paper/reader/proofs/P-D0.md:%d | %s | %s' % (lab, find(pat), name, note)""",
"""      'note) are separated by tabs. Insert them after the row of thm:is-d0, in this order. The source lines are those',
      'of this file at ace76b95, the version the review read. In this revision the same labels are at lines %s;',
      'the texts of rem:is-cb-open and lem:is-flat-uses differ from ace76b95 by n2, n3 and m2. If the merge cites the',
      'commit that carries this revision, take these lines instead.', '']
newlines = []
for lab, pat, name, note in rows:
    newlines.append('%d' % find(pat))
    txt = '%s | paper/reader/proofs/P-D0.md@ace76b95:%d | %s | %s' % (lab, find(pat, OLDL), name, note)""")
rep(""" 'sec:is-smaller (T2), rem:is-summary (T4), rem:uc-offset-d0 (T5).', '',""",
""" 'sec:is-smaller (T2), rem:is-summary (T4), rem:uc-offset-d0 (T5), eq:uc-choice ("P-D0 T6: ε_K = 9.99·10⁻¹⁴, ε_+ =',
 '9.995·10⁻¹⁴"), eq:uc-deltas ("P-D0 T7: Δβ_0 = 9.97002999·10⁻¹⁴"), thm:is-d0 ("P-D0 review: title qualified; last',
 'sentence of (c) points to thm:is-flat-serves"; T14, T15), thm:tr-transfer ("P-D0 review: (iii) with the index sets',
 'as constructed"; T16).', '',""")
rep(""" '- Every old text was read from the chapter at the stated lines and asserted equal before replacement; the four lines',
 '  of cor:is-flat that T3 retypes (y = 1.4901 … *The elements of Z₃.*) were asserted equal to the chapter.',
 '- A scratch copy of the reader directory with T1–T13 applied: lint --chapters 0 hits; assemble --check: 4937 labels,',
 '  0 problems; assemble (in the scratch copy) then lint --paper: 0 hits, so no line exceeds 121 characters after the',
 '  labels resolve. Every new line has at most 121 characters, and no wrapped line starts with a Markdown marker.',""",
""" '- Every old text was read from chapter 71 at HEAD 99e16794 at the stated lines and asserted equal before',
 '  replacement; the four lines of cor:is-flat that T3 retypes (y = 1.4901 … *The elements of Z₃.*) were asserted equal',
 '  to the chapter, and n1 was asserted to occur once in T3\\'s verbatim tail.',
 '- A scratch copy of the reader directory at HEAD with T1–T16 applied: lint --chapters 62 files, %s labels, 0 hits;',
 '  assemble --check: %s labels, 0 problems; assemble (in the scratch copy) then lint --paper: 0 hits, and no line of',
 '  the assembled paper exceeds 121 characters. Every new line has at most 121 characters, and no wrapped line starts',
 '  with a Markdown marker.',
 '- The same scratch copy with the nine rows of section 7 inserted after thm:is-d0 in the crosswalk of chapter 71:',
 '  every label of chapter 71 has exactly one row, the rows are in the chapter\\'s order, and each has four fields.',""")
rep("""full = text.rstrip('\\n') + '\\n\\n' + '\\n'.join(cw)""",
"""cw = [x.replace('lines %s;', 'lines ' + ', '.join(newlines) + ';') if 'lines %s;' in x else x for x in cw]
NLAB = open('nlabels.txt').read().strip()
cw = [x.replace('%s labels', NLAB + ' labels') for x in cw]
full = text.rstrip('\\n') + '\\n\\n' + '\\n'.join(cw)""")
open('mkfile.py', 'w', encoding='utf-8').write(s)
