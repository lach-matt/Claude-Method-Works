import re, sys, json, collections
P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
paper = open(P + "/PAPER.md", encoding="utf-8").read().split("\n")
srcmap = open(sys.argv[1]).read().split("\n")
bibkeys = set(re.findall(r"^- \[([^\]]+)\]", open(P + "/chapters/98-references.md", encoding="utf-8").read(), re.M))

# ---------- definitions ----------
results, sections, chapters, apps, parts, eqs = {}, {}, {}, {}, {}, {}
RES = re.compile(r"\*\*(Theorem|Lemma|Proposition|Corollary|Definition|Remark) ((?:[0-9]+|[A-Z])\.[0-9]+)\*\*")
for i, ln in enumerate(paper, 1):
    for m in RES.finditer(ln):
        results[m.group(2)] = (m.group(1), i)
    m = re.match(r"^#### ((?:[0-9]+|[A-Z])\.[0-9]+\.[0-9]+) ", ln)
    if m: sections[m.group(1)] = i
    m = re.match(r"^### ((?:[0-9]+|[A-Z])\.[0-9]+) ", ln)
    if m: sections[m.group(1)] = i
    m = re.match(r"^## ([0-9]+)\. ", ln)
    if m: chapters[m.group(1)] = i
    m = re.match(r"^## Appendix ([A-Z])\. ", ln)
    if m: apps[m.group(1)] = i
    m = re.match(r"^# Part ([IVX]+)\. ", ln)
    if m: parts[m.group(1)] = i
    m = re.search(r"\s\(((?:[0-9]+|[A-Z])\.[0-9]+)\)\s*$", ln)
    if m and ln.startswith("    "): eqs[m.group(1)] = i
end_of_doc = len(paper)

# result text blocks, for item checks
starts = sorted([v[1] for v in results.values()] + list(sections.values()) + list(chapters.values()) + list(apps.values()))
import bisect
def block(line):
    k = bisect.bisect_right(starts, line)
    end = starts[k] if k < len(starts) else end_of_doc
    return "\n".join(paper[line - 1:end - 1])

# ---------- paragraphs with line mapping ----------
paras = []  # (text, [line per char])
cur, cmap = [], []
for i, ln in enumerate(paper, 1):
    if ln.strip() == "" or ln.startswith("#"):
        if cur:
            paras.append(("".join(cur), cmap)); cur, cmap = [], []
        if ln.startswith("#"):
            paras.append((ln, [i] * len(ln)))
        continue
    t = ln + " "
    cur.append(t); cmap.extend([i] * len(t))
if cur: paras.append(("".join(cur), cmap))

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

DEFS = {"theorem": results, "lemma": results, "proposition": results, "corollar": results, "definition": results,
        "remark": results, "section": sections, "chapter": chapters, "part": parts, "appendi": apps}
KINDWORD = {"theorem": "Theorem", "lemma": "Lemma", "proposition": "Proposition", "corollar": "Corollary",
            "definition": "Definition", "remark": "Remark"}
internal, ext, bad = [], [], []
for text, cmap in paras:
    for m in REF.finditer(text):
        s, e = m.start(), m.end()
        line = cmap[s]
        # split the list into (kind, num) tokens
        toks = []
        kind = kindnorm(m.group(1))
        FORM = {"section": r"(?:[0-9]+|[A-Z])\.[0-9]+(?:\.[0-9]+)?", "chapter": r"[0-9]+", "part": r"[IVX]+",
                "appendi": r"[A-Z]"}
        first = True
        for t in re.finditer(KW + r"|" + NUM, m.group(2)):
            w = t.group(0)
            if re.fullmatch(KW, w): kind = kindnorm(w); continue
            form = FORM.get(kind, r"(?:[0-9]+|[A-Z])\.[0-9]+")
            if not re.fullmatch(form, w):
                if first: toks.append((kind, "FORM:" + w))
                break
            toks.append((kind, w)); first = False
        why = external(text, s, e)
        rec = dict(line=line, src=srcmap[line - 1], text=m.group(0), ctx=text[max(0, s - 70):e + 50].replace("\n", " "))
        if why:
            rec["why"] = why; ext.append(rec); continue
        rec["toks"] = toks
        problems = []
        for k, num in toks:
            d = DEFS[k]
            if num.startswith("FORM:"): problems.append("form %s %s" % (k, num[5:]))
            elif num not in d: problems.append("missing %s %s" % (k, num))
            elif d is results and KINDWORD[k] != results[num][0]:
                problems.append("kind %s %s is %s" % (k, num, results[num][0]))
        # items after the (last) reference
        im = ITEM.match(text[e:e + 40])
        if im and toks and DEFS[toks[-1][0]] is results and toks[-1][1] in results and not problems:
            blk = block(results[toks[-1][1]][1])
            for it in re.findall(r"\(([a-z]+)\)", im.group(0)):
                if "(" + it + ")" not in blk: problems.append("item (%s) not in %s %s" % (it, toks[-1][0], toks[-1][1]))
        rec["problems"] = problems
        internal.append(rec)
        if problems: bad.append(rec)

# doubled kind words
dbl = []
for i, ln in enumerate(paper, 1):
    for m in re.finditer(r"\b(Theorem|Lemma|Proposition|Corollary|Definition|Remark|Section|Chapter|Appendix|Part)s?\s+(Theorem|Lemma|Proposition|Corollary|Definition|Remark|Section|Chapter|Appendix|Part)\s+[0-9A-Z]", ln):
        dbl.append((i, srcmap[i - 1], ln.strip()[:160]))
ntok = sum(len(r["toks"]) for r in internal)
print("definitions: results %d sections %d chapters %d appendices %d parts %d eqs %d" % (len(results), len(sections), len(chapters), len(apps), len(parts), len(eqs)))
print("internal reference phrases %d, internal tokens %d, external %d, problems %d, doubled %d" % (len(internal), ntok, len(ext), len(bad), len(dbl)))
json.dump(dict(internal=internal, ext=ext, bad=bad, dbl=dbl), open(sys.argv[2], "w"), ensure_ascii=False, indent=0)
