"""python3 relines.py FILE: rewrite 87:N and 87:N–M (line numbers at 28489450) to the numbering at 56924576 (+54 for old
lines in (1266, 3971], +173 after 3971, measured line by line)."""
import re, sys
def m(n):
    n = int(n)
    return n + 173 if n > 3971 else (n + 54 if n > 1266 else n)
s = open(sys.argv[1]).read()
s = re.sub(r'87:(\d+)(?:–(\d+))?', lambda g: '87:%d' % m(g.group(1)) + ('–%d' % m(g.group(2)) if g.group(2) else ''), s)
open(sys.argv[1], 'w').write(s)
