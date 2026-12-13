import re, sys
p = sys.argv[1]
L = open(p, encoding='utf-8').read().split('\n')
REF = re.compile(r"\[\[(thm|lem|prop|cor|def|rem|eq|ch|sec|app|part):([a-z0-9][a-z0-9_\-]*)\]\]")
W = {"thm": "Theorem 83.123", "lem": "Lemma 83.123", "prop": "Proposition 83.123", "cor": "Corollary 83.123",
     "def": "Definition 83.123", "rem": "Remark 83.123", "eq": "(83.123)", "ch": "Chapter 83", "sec": "Section 83.12.4",
     "app": "Appendix A", "part": "Part III"}
DEF = re.compile(r"\{#(thm|lem|prop|cor|def|rem|eq|sec):([^}]*)\}")
bad = 0
for i, ln in enumerate(L, 1):
    r = REF.sub(lambda m: W[m.group(1)], ln)
    r = DEF.sub(lambda m: "", r) if not ln.startswith('**') else re.sub(r"\{#[a-z]+:[a-z0-9\-]+\}", "83.123", r)
    if len(ln) > 121 or len(r) > 121:
        print("LEN", i, len(ln), len(r), ln[:70]); bad += 1
    prev = L[i-2] if i > 1 else ""
    if prev.strip() and re.match(r"^(\+ |- |\* |> |#|=|\|)", ln) and not re.match(r"^#{1,6} ", ln) and not prev.startswith('#'):
        print("WRAP", i, ln[:70]); bad += 1
    if "\\" in ln:
        print("BS", i); bad += 1
    for m in DEF.finditer(ln):
        if m.group(2) != m.group(2).lower(): print("CASE", i)
print("proofs", len(re.findall(r"^\s*\*?\*?Proof\b", "\n".join(L), re.M)), "qed", "\n".join(L).count("∎"))
print("bad", bad)
