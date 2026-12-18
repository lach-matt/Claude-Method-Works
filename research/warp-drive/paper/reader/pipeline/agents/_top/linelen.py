import re, sys
W = {"thm":"Theorem","lem":"Lemma","prop":"Proposition","cor":"Corollary","def":"Definition","rem":"Remark",
     "ch":"Chapter","sec":"Section","app":"Appendix","part":"Part"}
rx = re.compile(r"\[\[([a-z]+):([a-z0-9_\-]+)\]\]")
def res(m):
    k = m.group(1)
    if k == "eq": return "(99.999)"
    return W.get(k, k) + " 99.999"
for f in sys.argv[1:]:
    for i, ln in enumerate(open(f, encoding="utf-8"), 1):
        ln = ln.rstrip("\n")
        r = rx.sub(res, ln)
        r = re.sub(r"\{#[a-z]+:[a-z0-9\-]+\}", "(99.999)", r)
        if len(r) > 121:
            print(f, i, len(r))
