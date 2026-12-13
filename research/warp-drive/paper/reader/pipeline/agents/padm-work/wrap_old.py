import re
def resolved(s):
    s = re.sub(r"\{#[a-z]+:[a-z0-9\-]+\}", "", s)
    s = re.sub(r"\[\[eq:[a-z0-9\-]+\]\]", "(49.999)", s)
    s = re.sub(r"\[\[ch:[a-z0-9\-]+\]\]", "Chapter 49", s)
    s = re.sub(r"\[\[sec:[a-z0-9\-]+\]\]", "Section 49.999", s)
    s = re.sub(r"\[\[[a-z]+:[a-z0-9\-]+\]\]", "Proposition 49.999", s)
    return s
BAD = re.compile(r"(\+ |- |\* |> |#|=|\|)")
def wrap(text, first="", cont="", W=121):
    NB = "\u2060"
    text = re.sub(r"(\d) × (\d)", lambda m: m.group(1) + NB + "×" + NB + m.group(2), text)
    words = [w.replace(NB, " ") if False else w for w in text.split()]
    lines = []; cur = first
    for w in words:
        cand = (cur + " " + w) if cur.strip() else (cur + w)
        if len(cand) <= W and len(resolved(cand)) <= W:
            cur = cand
        else:
            if w in ("+", "-", "*", ">") or w[0] in "#=|":
                head, _, last = cur.rpartition(" ")
                lines.append(head); cur = cont + last + " " + w
            else:
                lines.append(cur); cur = cont + w
    lines.append(cur)
    lines = [l.replace(NB + "×" + NB, " × ") for l in lines]
    # avoid bad starts by moving a word back
    for i in range(1, len(lines)):
        if BAD.match(lines[i].lstrip() if cont else lines[i]):
            raise ValueError("bad start: " + lines[i][:30])
    return "\n".join(lines)
def rewrap_para(par):
    # par: a paragraph (lines); keep bullet indentation
    ls = par.split("\n")
    if ls[0].startswith("- "):
        return wrap(" ".join(l.strip() for l in ls)[2:], first="- ", cont="  ")
    if ls[0].startswith("  "):
        return wrap(" ".join(l.strip() for l in ls), first="  ", cont="  ")
    return wrap(" ".join(ls))
