"""Reflow helper: wrap a paragraph into exactly n lines of at most W characters, no line starting with a marker."""
BAD = ("+ ", "- ", "* ", "> ", "#", "=", "|")
def ok_start(s):
    return not s.startswith(BAD)
def wrap(text, n, W=120):
    w = text.split(" ")
    assert all(w), "double space in text"
    m = len(w)
    # cost[i][k]: best cost to set words i.. into k lines
    import functools, sys
    sys.setrecursionlimit(10000)
    INF = float("inf")
    @functools.lru_cache(None)
    def best(i, k):
        if i == m:
            return (0.0, ()) if k == 0 else (INF, ())
        if k == 0:
            return (INF, ())
        res = (INF, ())
        ln = -1
        for j in range(i, m):
            ln += 1 + len(w[j])
            if ln > W:
                break
            line = " ".join(w[i:j + 1])
            if not ok_start(line):
                continue
            c, rest = best(j + 1, k - 1)
            if c == INF:
                continue
            slack = 0 if j + 1 == m else (W - ln) ** 2
            if c + slack < res[0]:
                res = (c + slack, (j + 1,) + rest)
        return res
    c, cuts = best(0, n)
    if c == INF:
        raise SystemExit("no wrap into %d lines" % n)
    out, i = [], 0
    for j in cuts:
        out.append(" ".join(w[i:j])); i = j
    return out
