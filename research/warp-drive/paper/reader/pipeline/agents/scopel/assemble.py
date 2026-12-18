"""SCOPE-L: join the draft parts into the report and list what is still open."""
import re, sys
parts = ['draft_head.md', 'draft_sum.md', 'draft_s11.md', 'draft_s12.md', 'draft_s13.md', 'draft_s2.md', 'draft_s2b.md',
         'draft_s34.md', 'draft_s5.md', 'draft_s6.md']
out = '\n'.join(open(p).read().rstrip() + '\n' for p in parts)
open(sys.argv[1] if len(sys.argv) > 1 else 'SCOPE-L.draft.md', 'w').write(out)
print('lines', out.count('\n'), 'placeholders', sorted(set(re.findall(r'\{\{[A-Za-z0-9_]+\}\}', out))))
