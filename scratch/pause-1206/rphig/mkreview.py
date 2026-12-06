"""R-PHI-G: assemble the review from its parts; refuse if a placeholder is left"""
import os, subprocess, sys, hashlib
R = os.path.dirname(os.path.abspath(__file__)); S = os.path.dirname(R)
rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read().strip('\n')
draft = rd('R-PHI-G.draft.md')
head = draft.split('## Verdict')[0].rstrip('\n')
s125 = rd('sec125.md'); s12, s5 = s125.split('## 5.'); s5 = '## 5.' + s5
sec7 = subprocess.run([sys.executable, os.path.join(R, 'mksec7.py')], capture_output=True, text=True, check=True).stdout.strip('\n')
parts = [head, '## Verdict\n\n' + rd('verdict.txt'), '## Findings\n\n' + rd('sec_findings.txt'), s12.strip('\n'), rd('sec3.md'),
         rd('sec4.md'), s5.strip('\n'), rd('sec6.md'), sec7]
txt = '\n\n'.join(parts) + '\n'
assert '⟦' not in txt, [l for l in txt.splitlines() if '⟦' in l][:5]
for out in (os.path.join(S, 'reader', 'reviews', 'R-PHI-G.md'), os.path.join(R, 'R-PHI-G.review.copy.md')):
    open(out, 'w', encoding='utf-8').write(txt)
    print(out, hashlib.md5(txt.encode()).hexdigest(), len(txt.splitlines()), 'lines')
