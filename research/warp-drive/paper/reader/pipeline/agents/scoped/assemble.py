"""Assemble SCOPE-D.md from its parts, with the placeholders filled from subs.json."""
import json, os
parts = ['SCOPE-D_head.md', 'SCOPE-D_math.md', 'SCOPE-D_s2.md', 'SCOPE-D_draft3.md', 'SCOPE-D_files.md']
s = '\n'.join(open(p).read().rstrip('\n') + '\n' for p in parts)
s = s.replace('@SUMMARY_TAIL@\n', open('SCOPE-D_tail.md').read())
for k, v in json.load(open('subs.json')).items():
    s = s.replace('@%s@' % k, v)
import re, textwrap
out = []
for l in s.split('\n'):
    if len(l) > 120 and not l.lstrip().startswith('|') and not l.startswith('#'):
        m = re.match(r'(\s*)(- |\d+\. )?', l); sub = ' ' * (len(m.group(1)) + len(m.group(2) or ''))
        out += textwrap.wrap(l, width=120, subsequent_indent=sub, break_long_words=False, break_on_hyphens=False)
    else:
        out.append(l)
s = '\n'.join(out)
left = [w for w in s.split('@') if w.isupper() and len(w) > 3]
open('SCOPE-D.md.tmp', 'w').write(s); os.replace('SCOPE-D.md.tmp', 'SCOPE-D.md')
print('lines', s.count('\n'), 'placeholders left', left)
