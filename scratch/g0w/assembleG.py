import os, hashlib
parts = ['G0w_head.md', 'G0w_impl.md', 'G0w_checks.md', 'G0w_s0.md', 'G0w_s2.md', 'G0w_s6.md', 'G0w_s4.md', 'G0w_s1.md', 'G0w_s3.md', 'G0w_tail.md', 'G0w_files.md']
txt = ''.join(open(p).read().rstrip('\n') + '\n' for p in parts)
assert '@' not in txt.replace('@PENDING', ''), [l for l in txt.splitlines() if '@' in l][:3]
open('G0w.md', 'w').write(txt)
out = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/reports/G0w.md'
try:
    open(out, 'w').write(txt); print('wrote', out)
except Exception as e:
    print('could not write', out, e)
print('G0w.md', len(txt.splitlines()), 'lines, md5', hashlib.md5(txt.encode()).hexdigest()[:8])
