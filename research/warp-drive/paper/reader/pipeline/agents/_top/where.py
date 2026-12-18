import sys
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad')
from items import *
BAD = ('+ ', '- ', '* ', '> ', '#', '=', '|')
def pos(ch, s):
    c = ('\n' + ch).count('\n' + s + '\n'); i = ch.find(s); return c, ch[:i].count('\n') + 1
for n, stem, o, nw in ITEMS:
    ch = open(f'chapters/{stem}.md', encoding='utf-8').read()
    old, new = L(*o), L(*nw)
    cn, ln = pos(ch, new)
    co = ('\n' + ch).count('\n' + old + '\n')
    k = new.count('\n') + 1
    print(f'item {n}: chapters/{stem}.md:{ln}-{ln+k-1}  new count {cn}  old remaining {co}')
    for x in new.split('\n')[1:]:
        if x.startswith(BAD): print('   WRAPSTART', x[:50])
ch = open('chapters/71-explicit-constants.md', encoding='utf-8').read()
sec = L(1, 316)
c, ln = pos(ch, sec)
lines = ch.split('\n')
print(f'item 1: chapters/71-explicit-constants.md:{ln}-{ln+315}  count {c}; before: {lines[ln-3]!r} / {lines[ln-2]!r}; after: {lines[ln+315]!r} / {lines[ln+316][:60]!r}')
for i, x in enumerate(sec.split('\n')):
    if x.startswith(BAD) and i > 0 and sec.split('\n')[i-1].strip(): print('   WRAPSTART sec', i + 1, x[:50])
for lab in ['sec:uc-data-order', 'lem:uc-data-losses', 'prop:uc-data-order', 'eq:uc-data-order', 'eq:uc-kstar-own', 'rem:uc-data-order-limits']:
    hits = [i + 1 for i, x in enumerate(lines) if '{#' + lab + '}' in x]
    print('  ', lab, hits)
