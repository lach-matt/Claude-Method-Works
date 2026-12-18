#!/usr/bin/env python3
"""Reader's fixes for P-GRD27 (R-P-GRD27). Usage: fix27.py PROOF OUT

Each change is an exact replacement inside the tail of a paragraph of the chapter text, from a stated line to the
paragraph's last line (the line after it is blank), asserted to occur once; that tail is rewrapped greedily at 120
characters, the lines before it being kept byte for byte, and no wrapped line may start with a forbidden string. The
tails are chosen so that each keeps its number of lines, so no label line moves and the crosswalk rows stand. Changes
are applied from the bottom up, so the numbers are those of the original file. The md5 of the merged chapter in
Placement item 3 is then replaced by the one measured on the merged fixed copy (passed as a third argument)."""
import sys, re
src, out = sys.argv[1], sys.argv[2]
md5new = sys.argv[3] if len(sys.argv) > 3 else None
L = open(src, encoding="utf-8").read().split("\n")
W = 120
BAD = re.compile(r"^(\+ |- |\* |> |#|=|\|)")


GLUE = ("N ≥ 6", "(1 − 𝔰₁^v)⁻¹")   # kept on one line


def wrap(text):
    for g in GLUE:
        text = text.replace(g, g.replace(" ", "\u00a0"))
    words = text.split(" ")
    assert all(words), "double space"
    lines = [[words[0]]]
    for w in words[1:]:
        cur = lines[-1]
        if len(" ".join(cur)) + 1 + len(w) > W:
            if BAD.match(w + " ") or w == "−":
                # a line may not start with a forbidden string, nor with a bare minus sign: the word before it moves down too
                lines.append([cur.pop(), w])
            else:
                lines.append([w])
        else:
            cur.append(w)
    lines = [" ".join(l).replace("\u00a0", " ") for l in lines]
    for l in lines:
        assert not BAD.match(l), l
        assert len(l) <= W, (len(l), l)
    return lines


def change(start, end, pairs):
    assert L[end] == "", (end + 1, L[end][:30])
    seg = L[start - 1:end]
    for s in seg:
        assert s and not s.startswith(" "), s[:30]
    text = " ".join(seg)
    for old, new in pairs:
        assert text.count(old) == 1, (start, old[:50], text.count(old))
        text = text.replace(old, new)
    new_lines = wrap(text)
    assert len(new_lines) == len(seg), (start, end, len(seg), len(new_lines))
    L[start - 1:end] = new_lines
    print("lines %d-%d rewrapped, %d lines" % (start, end, len(new_lines)))


# m2: rem:tl5-hfaleph-what lists K^D_rho and K^D_0 as unchanged; they keep their forms, with the constants with
# index aleph in them (K^D_0 changes through k_A, and at N >= 6 both through C_(P,rho) and C_(P,0)) (P:298-307)
change(298, 307, [
    ("the counts 𝔠^♮_n, 𝔠^D_n and 𝔠^(D,7)_n, 𝔎^D_ϱ, 𝔎^D₀, the products",
     "the counts 𝔠^♮_n, 𝔠^D_n and 𝔠^(D,7)_n, the forms of 𝔎^D_ϱ and 𝔎^D₀, whose constants are those with index ℵ, the "
     "products"),
])
# m1: the part with eta_0 of s_P^0 is C_(P,0)^0 eta_0, which K_0 takes with k_A (P:240-247)
change(240, 247, [
    ("𝔰_P⁰ ≤ C_P⁰ e^(φ/2) Y_s plus a part with η₀ at most C_(P,0) η₀, and",
     "𝔰_P⁰ ≤ C_P⁰ e^(φ/2) Y_s + C_(P,0)⁰ η₀, as in the proof of [[thm:tl5-hff]], and"),
    ("being at most those of 𝔰_P; so 𝔓′ ≤",
     "being at most those of 𝔰_P; so, as 𝔎₀ = max(C_(P,0)⁰ 𝔨_A, C_(P,0) 𝔨_B) and 𝔨_B ≥ 1, 𝔓′ ≤"),
])
# n1: a slip of grammar in the proof of lem:tl5-hfaleph-level (c) (P:181-187)
change(181, 187, [
    ("and then K′ = JB′ with B is B′ with a letter put", "and then K′ = JB′, where B is B′ with a letter put"),
])
# m1 adds the citation of thm:tl5-hff: Placement item 5's list of labels (P:370-380)
change(370, 380, [
    ("thm:tl5-hfpi4, thm:tl5-hf4 and thm:tl5-hf, 38 labels with those of item 4",
     "thm:tl5-hfpi4, thm:tl5-hf4, thm:tl5-hf and thm:tl5-hff, 39 labels with those of item 4"),
])
if md5new:
    i = next(k for k, l in enumerate(L) if "(merged chapter md5 60f400d7)" in l)
    L[i] = L[i].replace("(merged chapter md5 60f400d7)", "(merged chapter md5 %s)" % md5new[:8])
    print("item 3 md5 ->", md5new[:8], "at line", i + 1)
open(out, "w", encoding="utf-8").write("\n".join(L))
