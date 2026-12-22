P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-U71-small.md"
s = open(P, encoding="utf-8").read()
FORB = ("+ ", "- ", "* ", "> ", "#", "=", "|")
OPS = {"+", "−", "≤", "=", "<", ">", "≥", "·", "×", "→"}
def wrap(text, width=120):
    words = text.split(" ")
    out, cur = [], []
    def L(ws): return len(" ".join(ws))
    for w in words:
        if not cur or L(cur + [w]) <= width:
            cur.append(w)
        else:
            carry = []
            while cur and (cur[-1] in OPS or (carry[0] if carry else w) in OPS):
                carry.insert(0, cur.pop())
            out.append(" ".join(cur)); cur = carry + [w]
            assert L(cur) <= width
    out.append(" ".join(cur))
    for x in out[1:]:
        assert not x.startswith(FORB), x
    return "\n".join(out)
NOBREAK = ["(0, p⃗_b, 0)", "(0, 0, 0)", "(0, p⃗_b)", "(0, 0)", "(2, 3)", "(h, p⃗, q)", "2 + R_base", "2R_base + 2", "2R_base + 16"]
def rewrap_para(first, last):
    global s
    assert s.count(first) == 1, first
    i = s.index(first); j = s.index(last, i) + len(last)
    t = " ".join(s[i:j].split("\n"))
    for nb in NOBREAK: t = t.replace(nb, nb.replace(" ", "\x00"))
    w = wrap(t)
    s = s[:i] + w.replace("\x00", " ") + s[j:]
def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)
def save():
    open(P, "w", encoding="utf-8").write(s)
