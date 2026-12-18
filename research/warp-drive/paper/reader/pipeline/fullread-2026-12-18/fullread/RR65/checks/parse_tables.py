"""Parse the tables of sec:cone-tables (96-tables.md lines 4209-4868) into exact rationals.

Usage: python3 parse_tables.py [path to 96-tables.md]
Prints format checks; importable: load() returns a dict with the tables.
"""
import re, sys
from fractions import Fraction

DEFAULT = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md"
MINUS = "\u2212"


def dec(s):
    """Exact rational of a printed decimal d.ddde±kk (minus may be U+2212)."""
    s = s.replace(MINUS, "-")
    m = re.fullmatch(r"(-?)(\d+)\.(\d+)e([+-])(\d+)", s)
    if not m:
        m2 = re.fullmatch(r"(-?)(\d+)\.(\d+)", s)
        if not m2:
            raise ValueError(s)
        sign, ip, fp = m2.groups()
        v = Fraction(int(ip + fp), 10 ** len(fp))
        return -v if sign else v
    sign, ip, fp, es, ex = m.groups()
    v = Fraction(int(ip + fp), 10 ** len(fp))
    e = int(ex) * (1 if es == "+" else -1)
    v = v * Fraction(10) ** e
    return -v if sign else v


def sigdigits(s):
    s = s.replace(MINUS, "-").lstrip("-")
    mant = s.split("e")[0]
    return len(mant.replace(".", "").lstrip("0"))


def load(path=DEFAULT, lo=4209, hi=4868):
    lines = open(path, encoding="utf-8").read().split("\n")
    seg = lines[lo - 1:hi]
    out = {"lines": seg, "lo": lo}
    # coefficient tables
    tabs = {}
    cur = None
    for k, L in enumerate(seg):
        n = lo + k
        if "{#sec:cone-table-c1}" in L:
            cur = "c1"; tabs[cur] = {}; continue
        if "{#sec:cone-table-c2}" in L:
            cur = "c2"; tabs[cur] = {}; continue
        if "{#sec:cone-table-jumps}" in L:
            cur = None; continue
        if cur:
            m = re.match(r"^\s{4}\(\s*(\d+),\s*(\d+)\)\s+(.*)$", L)
            if m:
                i, j = int(m.group(1)), int(m.group(2))
                toks = m.group(3).split()
                tabs[cur][(i, j)] = (n, toks)
    out["raw"] = tabs
    return out


def coeffs(tabs, key):
    C = {}
    for (i, j0), (n, toks) in tabs[key].items():
        for d, tk in enumerate(toks):
            C[(i, j0 + d)] = dec(tk)
    return C


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT
    T = load(path)
    for key, N in (("c1", 40), ("c2", 64)):
        raw = T["raw"][key]
        labels = sorted(raw)
        want = [(i, j) for i in range(N + 1) for j in (0, 6, 12, 18, 24)]
        print(key, "rows", len(raw), "expected", len(want), "labels match:", labels == sorted(want))
        bad = []
        for (i, j), (n, toks) in raw.items():
            exp = 5 if j == 24 else 6
            if len(toks) != exp:
                bad.append((n, "count", len(toks)))
            for tk in toks:
                if sigdigits(tk) != 10:
                    bad.append((n, "sig", tk))
                if "-" in tk:
                    bad.append((n, "hyphen-minus", tk))
        C = coeffs(T["raw"], key)
        print(key, "entries", len(C), "expected", (N + 1) * 29, "format problems:", bad[:10], len(bad))
        # any exact zeros / leading zeros
        z = [k for k, v in C.items() if v == 0]
        print(key, "zero entries", z)
        # row order in file
        ns = [raw[k][0] for k in sorted(raw)]
        print(key, "file order monotone:", ns == sorted(ns))
