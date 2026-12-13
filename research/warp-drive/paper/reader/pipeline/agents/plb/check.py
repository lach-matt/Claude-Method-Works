import re, os, sys, subprocess
R = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
P = os.path.join(R, "proofs/P-LB.md")
text = open(P, encoding="utf-8").read()
lines = text.split("\n")

# 1. raw lengths
for i, ln in enumerate(lines, 1):
    if len(ln) > 121:
        print("RAW LONG", i, len(ln))

# 2. worst-case resolution
KIND = {"thm": "Theorem", "lem": "Lemma", "prop": "Proposition", "cor": "Corollary", "def": "Definition",
        "rem": "Remark", "eq": None, "ch": "Chapter", "sec": "Section", "app": "Appendix", "part": "Part"}
def worst(m):
    k = m.group(1)
    if k == "eq": return "(99.999)"
    if k == "sec": return "Section 99.99.99"
    if k == "ch": return "Chapter 99"
    if k == "part": return "Part VIII"
    if k == "app": return "Appendix B"
    return KIND[k] + " 99.999"
REF = re.compile(r"\[\[(thm|lem|prop|cor|def|rem|eq|ch|sec|app|part):([a-z0-9\-]+)\]\]")
DEF = re.compile(r"\{#(thm|lem|prop|cor|def|rem|eq|ch|sec|app|part):([a-z0-9\-]+)\}")
def resolve_defs(ln):
    # definitions: **Theorem {#thm:x}** -> **Theorem 99.999**; {#eq:x} -> (99.999); headings drop label
    ln = re.sub(r"\*\*(Theorem|Lemma|Proposition|Corollary|Definition|Remark) \{#[a-z]+:[a-z0-9\-]+\}\*\*",
                lambda m: "**%s 99.999**" % m.group(1), ln)
    ln = re.sub(r"\{#eq:[a-z0-9\-]+\}", "(99.999)", ln)
    ln = re.sub(r"\s*\{#(sec|ch):[a-z0-9\-]+\}", "", ln)
    return ln
for i, ln in enumerate(lines, 1):
    r = REF.sub(worst, resolve_defs(ln))
    if len(r) > 121:
        print("RESOLVED LONG", i, len(r), r[:60])

# 3. label existence
defs = set()
for f in os.listdir(os.path.join(R, "chapters")):
    if f.endswith(".md"):
        t = open(os.path.join(R, "chapters", f), encoding="utf-8").read()
        for m in DEF.finditer(t):
            defs.add(m.group(1) + ":" + m.group(2))
mine = set(m.group(1) + ":" + m.group(2) for m in DEF.finditer(text))
clash = mine & defs
print("my labels:", len(mine), "clash with chapters:", clash)
missing = set()
for m in REF.finditer(text):
    k = m.group(1) + ":" + m.group(2)
    if k not in defs and k not in mine:
        missing.add(k)
print("missing refs:", missing)
# also bare label keys mentioned in placement (e.g. 'sec:ec-lb-proved,' list) fine

# 4. backslash, backtick
for i, ln in enumerate(lines, 1):
    if "\\" in ln: print("BACKSLASH", i)
    if "`" in ln: print("BACKTICK", i)

# 5. wrapped-line starts (task's stricter list)
WS = re.compile(r"^(\+ |- |\* |> |#|=|\|)")
for i, ln in enumerate(lines, 1):
    prev = lines[i-2] if i > 1 else ""
    if prev.strip() and WS.match(ln) and not re.match(r"^#{1,6} \S", ln):
        # list items following a list item or intro line ending with ':' are list starts
        print("WRAP-START?", i, repr(ln[:50]), "| prev:", repr(prev[-30:]))

# 6. lint on the proof part and on the 'New' blocks
cut = text.index("### Placement")
proof = text[:cut]
open("/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/plb/proofpart.md","w").write(proof)
# new blocks
newblocks = []
parts = re.split(r"\n(?=\*\d+\. )", text[cut:])
for p in parts:
    m = re.search(r"\nNew[^\n]*:\n\n(.*?)(\n\n|\Z)", p, re.S)
    if m: newblocks.append(m.group(1))
open("/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/plb/newblocks.md","w").write("\n\n".join(newblocks) + "\n")
print("new blocks:", len(newblocks))
