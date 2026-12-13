import sys, re
W = 120
OPS = {'=', '≤', '<', '≥', '>', '×', '+', '−', '∈', '⊂', ':=', '≠', '·', '∪', '∩'}
def glue(words):
    out = []
    i = 0
    while i < len(words):
        w = words[i]
        if w in OPS and out and i + 1 < len(words):
            out[-1] = out[-1] + '\x01' + w + '\x01' + words[i + 1]
            i += 2
            continue
        out.append(w); i += 1
    return out
def wrap(par):
    par = re.sub(r'([\[(][^\s\[\]()]{1,12},) ([^\s\[\]()]{1,12}[\])])', '\\1\x01\\2', par)
    words = glue(par.split())
    lines, cur = [], ''
    for w in words:
        if not cur:
            cur = w
        elif len(cur.replace('\x01',' ')) + 1 + len(w) <= W:
            cur += ' ' + w
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return [l.replace('\x01', ' ') for l in lines]
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
out = []
for block in s.split('\n\n'):
    if block.strip() == '':
        out.append(block); continue
    ls = block.split('\n')
    if any(l.startswith('    ') or l.startswith('- ') or l.startswith('  ') for l in ls):
        out.append(block); continue   # leave displays and lists alone
    out.append('\n'.join(wrap(block)))
s2 = '\n\n'.join(out)
open(p, 'w', encoding='utf-8').write(s2)
for i, l in enumerate(s2.split('\n'), 1):
    if re.match(r'^(\d+\. |[-*#+] |>)', l):
        print('WARN line start', i, l[:40])
