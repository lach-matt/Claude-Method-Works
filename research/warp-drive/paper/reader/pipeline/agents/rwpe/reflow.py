import sys, textwrap
p = sys.argv[1]; L = open(p, encoding='utf-8').read().split('\n')
targets = [int(x) for x in sys.argv[2:]]
for ln in sorted(targets, reverse=True):
    i = ln - 1; a = i; b = i
    while a > 0 and L[a-1].strip() and not L[a-1].startswith(('#', '-', '|')): a -= 1
    while b + 1 < len(L) and L[b+1].strip() and not L[b+1].startswith(('#', '-', '|')): b += 1
    txt = ' '.join(x.strip() for x in L[a:b+1])
    L[a:b+1] = textwrap.wrap(txt, 120, break_long_words=False, break_on_hyphens=False)
open(p, 'w', encoding='utf-8').write('\n'.join(L))
