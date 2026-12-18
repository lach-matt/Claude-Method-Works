"""Reflow prose paragraphs of a markdown chapter fragment to <= 121 chars; displays (4-space indent) untouched."""
import sys, re
W = 121
def bad(word):
    return word[:1] in '|=#>' or word in ('+', '*', '-')
def wrap(words):
    lines, cur = [], []
    for w in words:
        if cur and len(' '.join(cur + [w])) > W:
            nxt = [w]
            while bad(nxt[0]) and len(cur) > 1:
                nxt.insert(0, cur.pop())
            lines.append(cur); cur = nxt
        else:
            cur.append(w)
    if cur: lines.append(cur)
    for l in lines:
        if len(' '.join(l)) > W: raise SystemExit('overlong: ' + ' '.join(l))
    return [' '.join(l) for l in lines]
def main(path, start_marker=None, stop_marker=None):
    txt = open(path, encoding='utf-8').read().split('\n')
    out, para = [], []
    active = start_marker is None
    def flush():
        if para:
            out.extend(wrap(' '.join(para).split()))
            para.clear()
    for ln in txt:
        if stop_marker and ln.startswith(stop_marker):
            flush(); active = False
        if not active or not ln.strip() or ln.startswith('    ') or ln.startswith('###'):
            flush(); out.append(ln); continue
        para.append(ln)
    flush()
    open(path, 'w', encoding='utf-8').write('\n'.join(out))
if __name__ == '__main__':
    main(sys.argv[1], None, sys.argv[2] if len(sys.argv) > 2 else None)
