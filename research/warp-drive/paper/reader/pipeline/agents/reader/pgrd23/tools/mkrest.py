#!/usr/bin/env python3
"""Compose rest.md from rest_template.md, comp.md, scope.md and numbers.md; then reflow the Comparison."""
import subprocess, sys, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda f: open(os.path.join(D, f), encoding='utf-8').read().rstrip('\n')
t = rd('rest_template.md'); comp = rd('comp.md'); scope = rd('scope.md')
nums = rd('numbers.md') if os.path.exists(os.path.join(D, 'numbers.md')) else 'Placeholder.'
mains = rd('mains.txt') if os.path.exists(os.path.join(D, 'mains.txt')) else 'MAINS'
scope = scope.replace('@NUMBERS@', nums).replace('@MAINS@', mains)
comp = comp.replace('@SCOPE@', scope)
assert t.count('@COMPARISON@') == 1
out = t.replace('@COMPARISON@', comp) + '\n'
open(os.path.join(D, 'rest.md'), 'w', encoding='utf-8').write(out)
subprocess.run([sys.executable, os.path.join(D, 'tools', 'reflow.py'), os.path.join(D, 'rest.md')], check=True)
print('rest.md', len(open(os.path.join(D, 'rest.md'), encoding='utf-8').read().split('\n')))
