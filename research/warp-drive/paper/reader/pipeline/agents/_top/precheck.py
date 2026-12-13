import sys
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad')
from items import *
for n, stem, o, nw in ITEMS:
    old, new = L(*o), L(*nw)
    ch = open(f'chapters/{stem}.md', encoding='utf-8').read()
    c = ch.count(old)
    # line of first occurrence
    line = ch[:ch.find(old)].count('\n') + 1 if c else None
    # also check whole-line match
    cl = ('\n' + ch).count('\n' + old + '\n')
    print(n, stem, 'count', c, 'wholeline', cl, 'at line', line, '| new already present:', ch.count(new))
    print('   OLD first:', old.split('\n')[0][:80])
    print('   NEW last :', new.split('\n')[-1][:80])
