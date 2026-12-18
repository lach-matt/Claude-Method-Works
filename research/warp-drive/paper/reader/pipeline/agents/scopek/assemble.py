"""SCOPE-K: assemble the report from the drafts and fills.json; print any placeholder left."""
import json, re, sys
G = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopek/'
parts = ['draft_head.md', 'draft_sum.md', 'draft_s1.md', 'draft_s13.md', 'draft_s14.md', 'draft_s2.md', 'draft_s3.md', 'draft_s4.md', 'draft_s5.md', 'draft_s6.md']
F = json.load(open(G + 'fills.json'))
txt = '\n'.join(open(G + p).read().rstrip('\n') + '\n' for p in parts)
for k, v in F.items():
    txt = txt.replace('[[%s]]' % k, v)
left = sorted(set(re.findall(r'\[\[([A-Za-z0-9]+)\]\]', txt)))
open(G + 'SCOPE-K.md', 'w').write(txt)
print('lines', txt.count('\n'), 'left', left)
