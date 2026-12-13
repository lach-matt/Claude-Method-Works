"""Parse P-D0's Placement texts (old/new fenced blocks) and apply them to a copy of chapter 71 by matching."""
import re, sys
REPO = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
def parse(path=REPO + '/proofs/P-D0.md'):
    t = open(path, encoding='utf-8').read()
    sec = t.split('## 6. Placement', 1)[1].split('## 7. Crosswalk', 1)[0]
    items = re.split(r'\n### (T\d+)\. ', sec)
    out = []
    for i in range(1, len(items), 2):
        tid, body = items[i], items[i + 1]
        title = body.split('\n', 1)[0]
        old = re.search(r'```old\n(.*?)\n```', body, re.S).group(1)
        new = re.search(r'```new\n(.*?)\n```', body, re.S).group(1)
        out.append((tid, title, old, new))
    return out
def apply(text, entries):
    for tid, title, old, new in entries:
        n = text.count(old)
        if n != 1:
            raise SystemExit('%s occurs %d times' % (tid, n))
        # whole lines
        i = text.index(old)
        assert (i == 0 or text[i - 1] == '\n') and text[i + len(old)] == '\n', tid
        text = text.replace(old, new)
    return text
if __name__ == '__main__':
    E = parse()
    print(len(E), [e[0] for e in E])
    t = open(REPO + '/chapters/71-explicit-constants.md', encoding='utf-8').read()
    for tid, title, old, new in E:
        print(tid, t.count(old), title)
