import re, sys, os
fixed, tree = sys.argv[1], sys.argv[2]
t = open(fixed, encoding='utf-8').read()
def blocks_after(s, start, n):
    out = []; pos = start
    for _ in range(n):
        i = s.index('```text\n', pos) + len('```text\n'); e = s.index('\n```', i)
        out.append(s[i:e]); pos = e + 4
    return out
files = {'chapters/87-ten-l5.md': '87-ten-l5.md', 'chapters/01-introduction.md': '01-introduction.md',
         'chapters/00-front.md': '00-front.md', 'chapters/03-theorems.md': '03-theorems.md',
         'chapters/90-scope.md': '90-scope.md', 'proofs/P-APPC2.md': '97-approximant.md'}
edits = {}
for m in re.finditer(r'^### 2\.(\d+)\. (\S+), lines (\d+)–(\d+)', t, re.M):
    num, path, a, b = m.group(1), m.group(2), int(m.group(3)), int(m.group(4))
    old, new = blocks_after(t, m.end(), 2)
    edits.setdefault(files[path], []).append((a, b, old, new, num))
# insertion after 87:3615
i = t.index('Inserted text (')
ins = blocks_after(t, i, 1)[0]
edits['87-ten-l5.md'].append((3616, 3615, None, ins, 'ins'))
for fn, es in edits.items():
    p = os.path.join(tree, 'chapters', fn)
    L = open(p, encoding='utf-8').read().split('\n')
    for a, b, old, new, num in sorted(es, key=lambda x: -x[0]):
        if old is None:
            assert L[3614].endswith('linear in that amplification.'), L[3614]
            L[3615:3615] = [''] + new.split('\n')
            print(fn, 'insertion after 3615:', len(new.split('\n')), 'lines'); continue
        cur = '\n'.join(L[a-1:b])
        if cur != old: raise SystemExit('MISMATCH %s site 2.%s lines %d-%d' % (fn, num, a, b))
        L[a-1:b] = new.split('\n')
        print(fn, 'site 2.%s lines %d-%d ok (%d -> %d lines)' % (num, a, b, b-a+1, len(new.split('\n'))))
    open(p, 'w', encoding='utf-8').write('\n'.join(L))
