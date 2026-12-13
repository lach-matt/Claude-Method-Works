#!/usr/bin/env python3
"""Compose rest.md from rest_placement.md, comp_src.md, scope.md, numbers.md; then reflow the Comparison."""
import subprocess, sys, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda f: open(os.path.join(D, f), encoding='utf-8').read().rstrip('\n')
pl = rd('rest_placement.md'); comp = rd('comp_src.md'); scope = rd('scope.md')
nums = rd('numbers.md') if os.path.exists(os.path.join(D, 'numbers.md')) else '3. Placeholder.'
subs = {}
if os.path.exists(os.path.join(D, 'subs.txt')):
    for l in rd('subs.txt').split('\n'):
        if '\t' in l:
            k, v = l.split('\t', 1); subs[k] = v
scope = scope.replace('@NUMBERS@', nums)
for k, v in subs.items():
    scope = scope.replace(k, v)
comp = comp.replace('@SCOPE@', scope)
out = pl + '\n\n' + comp + '\n\n### Crosswalk rows\n\n@ROWS@\n'
assert '@' not in out.replace('@ROWS@', '').replace('@PTR@', '').replace('@PTRLEN@', '').replace('@PENDING', ''), [w for w in out.split() if '@' in w][:5]
open(os.path.join(D, 'rest.md'), 'w', encoding='utf-8').write(out)
subprocess.run([sys.executable, os.path.join(D, 'tools', 'reflow.py'), os.path.join(D, 'rest.md')], check=True)
print('rest.md', len(open(os.path.join(D, 'rest.md'), encoding='utf-8').read().split('\n')))
