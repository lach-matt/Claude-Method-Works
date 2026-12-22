"""merge2.py TREE MINE POINTER: at HEAD dc40126f, append POINTER as the last line of rem:tl5-hfxi-what (the last line of
chapter 87) and MINE after it with one blank line, as the Placement says."""
import sys, hashlib
tree, mine, pointer = sys.argv[1], sys.argv[2], sys.argv[3]
ch = tree + '/chapters/87-ten-l5.md'
s = open(ch).read()
assert hashlib.md5(s.encode()).hexdigest().startswith('bc1425dd'), 'chapter 87 is not that of dc40126f'
s = s.rstrip('\n') + '\n' + pointer + '\n\n' + open(mine).read().rstrip('\n') + '\n'
open(ch, 'w').write(s)
L = s.rstrip('\n').split('\n')
print('lines', len(L), 'md5', hashlib.md5(s.encode()).hexdigest(), 'section starts', [i + 1 for i, l in enumerate(L) if '{#sec:tl5-hfpi}' in l])
