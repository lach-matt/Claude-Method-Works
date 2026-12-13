import re, sys
S = sys.argv[1]
R = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/'
ch83 = S + '/chapters/83-localised-data.md'
c = open(ch83, encoding='utf-8').read()
civp = open(R + 'P-CIVP.md', encoding='utf-8').read()
civp2 = open(R + 'P-CIVP2.md', encoding='utf-8').read()
shell = open(R + 'P-SHELL.md', encoding='utf-8').read()
def once(text, old, new, what):
    n = text.count(old)
    assert n == 1, (what, n)
    return text.replace(old, new)
# Tier 1 Block A: from lem:loc-cone-in through rem:loc-cone-scope
a0 = civp.index('**Lemma {#lem:loc-cone-in}**'); a1 = civp.index('### Block B.')
blockA = civp[a0:a1].rstrip('\n')
b0 = a1; b1 = civp.index('### Placement')
blockB = civp[b0:b1].rstrip('\n').replace('### Block B. The development of the cone data', '### The development of the cone data', 1)
anchor = "background's by uniqueness. ∎\n"
c = once(c, anchor, anchor + '\n' + blockA + '\n', 'block A')
t2 = civp2[:civp2.index('### Placement')].rstrip('\n')
mine = shell[:shell.index('### Placement')].rstrip('\n')
kid = '### The static Killing field and the charge {#sec:loc-kid}'
c = once(c, kid, blockB + '\n\n' + t2 + '\n\n' + mine + '\n\n' + kid, 'blocks B, T2, shells')
# my item 2, 3, 4
def items(src):
    # parse "Old:\n\n<old>\n\nNew:\n\n<new>\n\n" pairs from the placement of src
    pl = src[src.index('### Placement'):]
    pl = pl[:pl.index('### Crosswalk rows')] if '### Crosswalk rows' in pl else pl
    return pl
pl = items(shell)
def pairs(pl):
    out = []
    for m in re.finditer(r'Old:\n\n(.*?)\n\nNew:\n\n(.*?)\n\n(?=\*\d+\.|\Z)', pl + '\n\n', re.S):
        out.append((m.group(1), m.group(2)))
    return out
P = pairs(pl)
print('pairs found:', len(P))
for i, (o, n) in enumerate(P):
    print('pair', i, repr(o[:60]))
open(ch83, 'w', encoding='utf-8').write(c)
targets = {0: ch83, 1: ch83, 2: ch83, 3: S + '/chapters/90-scope.md', 4: S + '/chapters/98-references.md'}
for i, (o, n) in enumerate(P):
    f = targets[i]
    t = open(f, encoding='utf-8').read()
    t = once(t, o, n, 'pair %d' % i)
    open(f, 'w', encoding='utf-8').write(t)
# Tier 2 appendix entries (item 7 of P-CIVP2): insert before thm:std-ctg-neighbourhood
p2 = civp2[civp2.index('### Placement'):]
e0 = p2.index('**Theorem {#thm:std-cctw-existence}**'); e1 = p2.index('*8. The references')
entries = p2[e0:e1].rstrip('\n')
f95 = S + '/chapters/95-standard-results.md'
t = open(f95, encoding='utf-8').read()
k = t.index('**Theorem {#thm:std-ctg-neighbourhood}**')
t = t[:k] + entries + '\n\n' + t[k:]
open(f95, 'w', encoding='utf-8').write(t)
# crosswalk rows
rows = shell[shell.index('### Crosswalk rows'):].split('\n')
rows = [r for r in rows if r.count('\t') == 3]
cw = S + '/crosswalk/83-localised-data.tsv'
open(cw, 'a', encoding='utf-8').write('\n'.join(rows) + '\n')
print('rows', len(rows))
