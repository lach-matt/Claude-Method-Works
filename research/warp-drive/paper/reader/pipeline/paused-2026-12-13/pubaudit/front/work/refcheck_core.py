import re, sys, json, collections
P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
paper = open(P + "/PAPER.md", encoding="utf-8").read().split("\n")

bibkeys = set(re.findall(r"^- \[([^\]]+)\]", open(P + "/chapters/98-references.md", encoding="utf-8").read(), re.M))

KW = r"(Theorems?|Lemmas?|Propositions?|Corollar(?:y|ies)|Definitions?|Remarks?|Sections?|Chapters?|Parts?|Appendix|Appendices)"
NUM = r"(?:[0-9]+(?:\.[0-9]+)*|[A-Z](?:\.[0-9]+)*(?![A-Za-z])|[IVX]+(?![A-Za-z]))"
SEP = r"(?:\s*(?:,\s*and|,\s*or|,|and|or|–|to)\s*)"
REF = re.compile(r"\b" + KW + r"\s+(" + NUM + r"(?:" + SEP + r"(?:" + KW + r"\s+)?" + NUM + r")*)")
ITEM = re.compile(r"^\s*\((?:[a-h]|i{1,3}|iv|v|vi{0,3})\)(?:\s*(?:,|and|–|or)\s*\((?:[a-h]|i{1,3}|iv|v|vi{0,3})\))*")
bibrx = "|".join(re.escape(k) for k in sorted(bibkeys, key=len, reverse=True))
POSS = re.compile(r"(?:\btheir|\bhis|\bher|\bits|Hintz's|Hintz’s|\bthat paper's|\bthe paper's|\bthe cited)\s+$")

def kindnorm(w):
    w = w.lower()
    for k in ["theorem", "lemma", "proposition", "corollar", "definition", "remark", "section", "chapter", "part", "appendi"]:
        if w.startswith(k): return k
def external(text, s, e):
    before = text[max(0, s - 400):s]
    # inside an open bracket starting with a bib key
    depth = 0
    for j in range(len(before) - 1, -1, -1):
        c = before[j]
        if c == "]": depth += 1
        elif c == "[":
            if depth == 0:
                if re.match(r"\[(?:" + bibrx + r")[,;\]]", before[j:]): return "in-bracket"
                break
            depth -= 1
    b = text[max(0, s - 60):s]
    if re.search(r"\[(?:" + bibrx + r")\]\s*,?\s*(?:\(?pp?\.\s*[0-9–]+\)?,?\s*)?(?:their\s+)?$", b): return "after-key"
    if POSS.search(text[max(0, s - 40):s]): return "possessive"
    after = text[e:e + 40]
    if re.match(r"\s*(?:\([a-z0-9]+\)\s*)?(?:,\s*p\.\s*[0-9]+,?\s*)?(?:of|in)\s+\[(?:" + bibrx + r")", after): return "of-key"
    if re.match(r"\s*(?:\([^)]*\)\s*)?of\s+(?:the\s+)?(?:cited|that)\s+paper", after): return "of-paper"
    # quotation: odd number of straight double quotes before within paragraph
    if text[:s].count('"') % 2 == 1: return "quoted"
    if text.lstrip().startswith(">"): return "blockquote"
    return None

