"""Paragraph helpers: wrap avoiding forbidden line starts and ugly breaks; minimal-change reflow."""
REL = {"=", ":=", "∈", "⊂", "≤", "≥", "<", ">", "×", "+", "−", "→", "↦", "∩", "∪", "≠", "⊃", "↪", "≈", "∼",
       "⋯", "·", "∘", "⟺", "±", "∓", "≡", "⊔", "∖", "-", "*", "|", "=:", "∋", "∉", "⟹", "∃"}
CITE_HEADS = ("[Hin26d,", "[Hin26a,", "[Hin23d,", "[Hin26c,", "[Hin26,", "([Hin26d,", "([Hin26a,", "([Hin23d,",
              "(([Hin26d,", "(Hin26d,")


import re
NUMWORDS = {"Lemma", "Lemmas", "Definition", "Definitions", "Proposition", "Propositions", "Theorem", "Theorems",
            "Remark", "Remarks", "footnote", "p.", "pp.", "Section", "Example", "Corollary"}
ITEM = re.compile(r"^\(([a-z]|[ivx]+|[0-9]+)\)[.,;:)]*$")


def glue(prev, nxt):
    """True if the space between prev and nxt must not be a line break."""
    if nxt in REL or prev in REL:
        return True
    if nxt.startswith(("|", "#", "=")):
        return True
    if prev.endswith(CITE_HEADS) or prev in CITE_HEADS:
        return True
    if prev in NUMWORDS and nxt[:1].isdigit():
        return True
    if ITEM.match(nxt):
        return True
    if len(prev) <= 6 and sum(prev.count(c) for c in "([{⟨") > sum(prev.count(c) for c in ")]}⟩"):
        return True
    return False


def depth(ws):
    t = " ".join(ws)
    return sum(t.count(c) for c in "([{⟨") - sum(t.count(c) for c in ")]}⟩")


def chunks(words):
    out = []
    for w in words:
        if out and (glue(out[-1][-1], w) or out[-1][-1] in ("supp", "cl", "ess")
                    or (depth(out[-1]) > 0 and len(" ".join(out[-1])) <= 25)):
            out[-1].append(w)
        else:
            out.append([w])
    return out


def wrap_words(words, width=120):
    ch = chunks(words)
    lines, cur = [], []
    for c in ch:
        s = " ".join(c)
        if not cur:
            cur = c[:]
            continue
        if len(" ".join(cur)) + 1 + len(s) <= width:
            cur.extend(c)
        else:
            lines.append(cur)
            cur = c[:]
    if cur:
        lines.append(cur)
    # split any over-long line at plain spaces, avoiding bad starts
    final = []
    for ln in lines:
        while len(" ".join(ln)) > width:
            k = len(ln) - 1
            while k > 1 and (len(" ".join(ln[:k])) > width or bad(ln[k])):
                k -= 1
            final.append(ln[:k])
            ln = ln[k:]
        final.append(ln)
    return final


BAD_EXACT = {"+", "-", "*", ">"}


def bad(word):
    return word in BAD_EXACT or word.startswith(("#", "=", "|"))


def wrap(text, width=120):
    words = [w for w in text.split(" ") if w]
    return [" ".join(l) for l in wrap_words(words, width)]


def reflow(old_lines, new_text, width=120):
    """Keep old lines up to the first change, reflow from there, re-sync with old line ends when possible."""
    old_words_by_line = [[w for w in l.split(" ") if w] for l in old_lines]
    old_words = [w for l in old_words_by_line for w in l]
    new_words = [w for w in new_text.split(" ") if w]
    # first differing word index
    i = 0
    while i < min(len(old_words), len(new_words)) and old_words[i] == new_words[i]:
        i += 1
    # line containing word i
    ends, acc = [], 0
    for l in old_words_by_line:
        acc += len(l)
        ends.append(acc)
    keep = 0
    while keep < len(ends) and ends[keep] <= i:
        keep += 1
    # keep lines 0..keep-1 (they end before the change); but a kept line followed by a changed one is fine
    out = list(old_lines[:keep])
    start = ends[keep - 1] if keep else 0
    rest = new_words[start:]
    flow = wrap_words(rest, width)
    # resync
    pos = start
    old_tail_ends = {}
    for k, e in enumerate(ends):
        old_tail_ends[len(old_words) - e] = k  # remaining word count after line k
    for ln in flow:
        out.append(" ".join(ln))
        pos += len(ln)
        remaining = len(new_words) - pos
        if remaining in old_tail_ends and remaining > 0:
            k = old_tail_ends[remaining]
            if new_words[pos:] == old_words[ends[k]:]:
                out.extend(old_lines[k + 1:])
                return out
    return out


def check_lines(lines, width=121):
    probs = []
    for n, ln in enumerate(lines, 1):
        if len(ln) > width:
            probs.append((n, "long %d" % len(ln), ln))
        for b in ("+ ", "- ", "* ", "> "):
            if ln.startswith(b):
                probs.append((n, "start %r" % b, ln))
        if ln.startswith(("#", "=", "|")) and not ln.startswith("####"):
            probs.append((n, "start", ln))
        if "\\" in ln:
            probs.append((n, "backslash", ln))
    return probs
