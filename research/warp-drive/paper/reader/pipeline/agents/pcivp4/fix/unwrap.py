import sys
src = open(sys.argv[1], encoding='utf-8').read().split('\n')
stop = next(i for i, l in enumerate(src) if l.startswith('### Placement'))
out, para = [], []
def flush():
    if para: out.append(' '.join(para)); para.clear()
for l in src[:stop]:
    if not l.strip() or l.startswith('    ') or l.startswith('#'):
        flush(); out.append(l)
    else:
        para.append(l.strip())
flush()
open(sys.argv[2], 'w', encoding='utf-8').write('\n'.join(out) + '\n')
open(sys.argv[3], 'w', encoding='utf-8').write('\n'.join(src[stop:]))
