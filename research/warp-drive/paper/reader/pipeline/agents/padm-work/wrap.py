import re
def resolved(s):
    s = re.sub(r"\{#[a-z]+:[a-z0-9\-]+\}", "", s)
    s = re.sub(r"\[\[eq:[a-z0-9\-]+\]\]", "(49.999)", s)
    s = re.sub(r"\[\[ch:[a-z0-9\-]+\]\]", "Chapter 49", s)
    s = re.sub(r"\[\[sec:[a-z0-9\-]+\]\]", "Section 49.999", s)
    s = re.sub(r"\[\[[a-z]+:[a-z0-9\-]+\]\]", "Proposition 49.999", s)
    return s
BAD = re.compile(r"(\+ |- |\* |> |#|=|\|)")
OPS = {"=", ":=", "∈", "∉", "⊂", "⊃", "<", ">", "≤", "≥", "×", "→", "↦", "≠", "+", "−", "·", "∖", "∪", "∩", "≈",
       "|", "=:"}
def _depth_delta(w):
    w2 = re.sub(r"\[\[[^\]]*\]\]", "", w)
    return sum(1 for c in w2 if c in "([") - sum(1 for c in w2 if c in ")]")
def _chunks(words, maxchunk=60):
    n = len(words)
    glue = [False] * max(n - 1, 0)
    # operator glue
    for i in range(n - 1):
        if words[i + 1] in OPS or words[i] in OPS:
            glue[i] = True
        if re.match(r"[a-zA-Zγεδ_]{1,3}[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]", words[i + 1]) and re.search(r"[\d⁰¹²³⁴⁵⁶⁷⁸⁹]$", words[i]):
            glue[i] = True
        if re.fullmatch(r"\([a-z0-9]{1,4}\)(–\([a-z0-9]{1,4}\))?[,.;:)]*", words[i + 1]) and words[i].endswith("]]"):
            glue[i] = True
        if re.fullmatch(r"log[₀-₉]*", words[i]):
            glue[i] = True
        if re.match(r"(max|min|exp|log)", words[i + 1]) and re.search(r"[)\d]$", words[i]):
            glue[i] = True
    # short bracket groups
    depth = 0; start = None
    opens = []
    for i, w in enumerate(words):
        d = _depth_delta(w)
        if d > 0:
            for _ in range(d): opens.append(i)
        elif d < 0:
            for _ in range(-d):
                if opens:
                    j = opens.pop()
                    grp = " ".join(words[j:i + 1])
                    if len(grp) <= 45 and "[[" not in grp:
                        for k in range(j, i): glue[k] = True
    # build chunks; split chunks that are too long at every space
    chunks = []; cur = [words[0]] if words else []
    for i in range(1, n):
        if glue[i - 1]: cur.append(words[i])
        else: chunks.append(cur); cur = [words[i]]
    if cur: chunks.append(cur)
    out = []
    for c in chunks:
        s = " ".join(c)
        if len(s) > maxchunk: out.extend(c)
        else: out.append(s)
    return out
def wrap(text, first="", cont="", W=121):
    words = text.split()
    pieces = _chunks(words)
    lines = []; cur = first
    for w in pieces:
        cand = (cur + w) if cur in (first, cont) and not cur.strip(" -") else (cur + " " + w)
        if len(cand) <= W and len(resolved(cand)) <= W:
            cur = cand
        else:
            if BAD.match(w):
                head, _, last = cur.rpartition(" ")
                lines.append(head); cur = cont + last + " " + w
            else:
                lines.append(cur); cur = cont + w
    lines.append(cur)
    for i in range(1, len(lines)):
        if BAD.match(lines[i][len(cont):] if cont else lines[i]):
            raise ValueError("bad start: " + lines[i][:30])
        if len(lines[i]) > W or len(resolved(lines[i])) > W:
            raise ValueError("too long: " + lines[i][:30])
    return "\n".join(lines)
def rewrap_para(par):
    ls = par.split("\n")
    if ls[0].startswith("- "):
        return wrap(" ".join(l.strip() for l in ls)[2:], first="- ", cont="  ")
    if ls[0].startswith("  "):
        return wrap(" ".join(l.strip() for l in ls), first="  ", cont="  ")
    return wrap(" ".join(ls))
