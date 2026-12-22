import re, sys
W = 121
BAD = re.compile(r'^(\||=|#|>|\+ |- |\* )')
LAB = re.compile(r'\s*(\{#eq:[a-z0-9-]+\})\s*$')
def wrap(words):
    lines, cur = [], []
    def L(ws): return len(' '.join(ws))
    for w in words:
        if cur and L(cur + [w]) > W:
            nxt = [w]
            while BAD.match(' '.join(nxt) + ' ') and len(cur) > 1:
                nxt.insert(0, cur.pop())
            lines.append(' '.join(cur)); cur = nxt
            while L(cur) > W and len(cur) > 1:  # rare: moved words overflow
                lines.append(cur.pop(0))
        else:
            cur.append(w)
    if cur: lines.append(' '.join(cur))
    return lines
def reflow(text, report):
    out, para = [], []
    def flush():
        if para:
            words = ' '.join(para).split()
            out.extend(wrap(words)); para.clear()
    for ln in text.split('\n'):
        if not ln.strip():
            flush(); out.append(''); continue
        if ln.startswith('    '):
            flush()
            m = LAB.search(ln)
            if m:
                content = ln[:m.start()].rstrip(); lab = m.group(1)
                gap = max(2, W - len(content) - len(lab))
                ln = content + ' ' * gap + lab
            ln = ln.rstrip()
            if len(ln) > W: report.append(ln)
            out.append(ln); continue
        if ln.startswith('#'):
            flush(); out.append(ln); continue
        para.append(ln.strip())
    flush()
    return '\n'.join(out)
if __name__ == '__main__':
    p = sys.argv[1]
    s = open(p, encoding='utf-8').read()
    i = s.index('### Placement')
    rep = []
    new = reflow(s[:i].rstrip('\n'), rep) + '\n\n' + s[i:]
    open(p, 'w', encoding='utf-8').write(new)
    for r in rep: print(len(r), r)
