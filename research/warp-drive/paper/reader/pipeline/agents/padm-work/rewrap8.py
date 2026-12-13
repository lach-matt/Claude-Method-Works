import os, sys, re
P = os.path.dirname(os.path.abspath(__file__)) + "/"
os.chdir(P); sys.path.insert(0, P)
from wrap import wrap
s = open("texts.py", encoding="utf-8").read()
def rw_par(p):
    ls = p.split("\n")
    if all(l.startswith("- ") or l.startswith("  ") for l in ls) and ls[0].startswith("- "):
        # a bullet list: rewrap each bullet
        bul = []; cur = None
        for l in ls:
            if l.startswith("- "):
                if cur is not None: bul.append(cur)
                cur = l[2:]
            else: cur += " " + l.strip()
        bul.append(cur)
        return "\n".join(wrap(" ".join(b.split()), first="- ", cont="  ") for b in bul)
    if ls[0].startswith("  "):
        return wrap(" ".join(" ".join(ls).split()), first="  ", cont="  ")
    if p.lstrip().startswith("    ") or "{#eq:" in p:
        return p
    return wrap(" ".join(" ".join(ls).split()))
def rw(text):
    return "\n\n".join(rw_par(p) for p in text.split("\n\n"))
def block(name, only_prefix=None):
    global s
    m = re.search(r'^%s = """(.*?)"""' % name, s, re.S | re.M)
    pars = m.group(1).split("\n\n")
    new = []
    for p in pars:
        if only_prefix is None or p.startswith(only_prefix): new.append(rw_par(p))
        else: new.append(p)
    s = s[:m.start(1)] + "\n\n".join(new) + s[m.end(1):]
block("DEF_BLOCK"); block("A1_ROW"); block("REM_EC"); block("THM_BLOCK", "*The damping.*")
KEYS = ["46a", "71o", "71p", "71q", "71d", "71e", "71f", "71g", "71h", "71i", "71r", "71s", "71c", "63a", "03k",
        "00a", "01a", "03a", "35e", "90c"]
for k in KEYS:
    i = s.index('("%s",' % k)
    a = s.index('"""', i) + 3; b = s.index('"""', a)
    body = s[a:b]
    if k == "00a":
        new = rw(body)
        assert new.endswith("timelike"), new[-40:]
    else:
        new = rw(body)
    s = s[:a] + new + s[b:]
open("texts.py", "w", encoding="utf-8").write(s)
print("rewrapped")
