import os, sys, re
P = os.path.dirname(os.path.abspath(__file__)) + "/"
os.chdir(P); sys.path.insert(0, P)
from wrap import wrap, resolved
s = open("texts.py", encoding="utf-8").read()
def over(p): return any(len(l) > 121 or len(resolved(l)) > 121 for l in p.split("\n"))
def fixbody(body):
    pars = body.split("\n\n"); out = []; n = 0
    for p in pars:
        if over(p):
            n += 1
            f = " ".join(x.strip() for x in p.split("\n"))
            p = wrap(f, first="  ", cont="  ") if p.startswith("  ") else wrap(f)
        out.append(p)
    return "\n\n".join(out), n
tot = 0
for m in list(re.finditer(r'"""(.*?)"""', s, re.S))[::-1]:
    body, n = fixbody(m.group(1))
    if n: s = s[:m.start(1)] + body + s[m.end(1):]; tot += n
open("texts.py", "w", encoding="utf-8").write(s)
print("rewrapped paragraphs:", tot)
