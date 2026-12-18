import re, sys
WRAP_START = re.compile(r"^(\+ |\* |> |#|=|\||- )")
W = 121
def wrap(words):
    lines, cur = [], []
    i = 0
    while i < len(words):
        w = words[i]
        cand = (" ".join(cur + [w]))
        if cur and len(cand) > W:
            # break before w; avoid starting next line with a marker
            j = len(cur)
            while j > 1 and WRAP_START.match(" ".join(cur[j-1:j] + [w]) if False else (cur[j-1] if j < len(cur) else w) + " "):
                j -= 1
            # simpler: if w starts a marker, move words from cur to next line
            nxt = []
            while cur and WRAP_START.match((" ".join([w] if not nxt else nxt + [w])) + " "):
                nxt = [cur.pop()] + nxt
                if WRAP_START.match(" ".join(nxt + [w]) + " ") is None:
                    break
            lines.append(" ".join(cur))
            cur = nxt + [w]
        else:
            cur.append(w)
        i += 1
    if cur:
        lines.append(" ".join(cur))
    return lines
def process(path, stop_marker=None):
    L = open(path).read().split("\n")
    out, para = [], []
    def flush():
        if not para:
            return
        bad = any(len(l) > W for l in para) or any(WRAP_START.match(l) for l in para[1:])
        if bad and not para[0].startswith("    "):
            words = " ".join(para).split()
            out.extend(wrap(words))
        else:
            out.extend(para)
        para.clear()
    stop = False
    for l in L:
        if stop_marker and l.startswith(stop_marker):
            stop = True
        if stop:
            flush(); out.append(l); continue
        if not l.strip() or l.startswith("    ") or l.startswith("#"):
            flush(); out.append(l)
        else:
            para.append(l)
    flush()
    open(path, "w").write("\n".join(out))
process(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
