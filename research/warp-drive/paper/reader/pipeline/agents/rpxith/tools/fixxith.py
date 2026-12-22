#!/usr/bin/env python3
"""Apply the reader's fixes n1-n3 to P-XITH (reader's own script).

usage: fixxith.py IN.md OUT.md [MERGED_MD5_PREFIX]
Each fix names a line range of the writer's file, checks that its old text occurs exactly once in that range,
substitutes, and re-wraps the range at 120 code points.  Chapter-text ranges must keep their line counts.
With MERGED_MD5_PREFIX, Placement item 8's md5 of the merged chapter is replaced by it.
"""
import sys

FORBIDDEN = ('+ ', '- ', '* ', '> ', '#', '=', '|')
WIDTH = 120


def wrap(text, width=WIDTH):
    words = text.split(' ')
    lines, cur = [], ''
    for w in words:
        cand = w if not cur else cur + ' ' + w
        if len(cand) <= width:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    # never start a wrapped line with a forbidden marker: pull the previous word down
    for k in range(1, len(lines)):
        while lines[k].startswith(FORBIDDEN):
            head, _, last = lines[k - 1].rpartition(' ')
            lines[k - 1], lines[k] = head, last + ' ' + lines[k]
            assert len(lines[k]) <= width, lines[k]
    return lines


def fix(L, a, b, old, new, keep_count):
    block = L[a - 1:b]
    text = ' '.join(block)
    assert text.count(old) == 1, (a, b, old[:60], text.count(old))
    text = text.replace(old, new)
    out = wrap(text)
    if keep_count:
        assert len(out) == len(block), (a, b, len(block), len(out))
    for ln in out:
        assert len(ln) <= WIDTH, (a, len(ln), ln)
    L[a - 1:b] = out
    return len(out) - len(block)


src, dst = sys.argv[1:3]
md5p = sys.argv[3] if len(sys.argv) > 3 else None
L = open(src, encoding='utf-8').read().split('\n')
assert L[0].startswith('**Lemma {#lem:tl5-hfxi-theta}**')

# Apply from the bottom up so that earlier line numbers stay valid.
# n1 (notes, P:294-300): the factor 32k/(8 + 5k) exceeds 1 only for k > 8/27.
fix(L, 294, 300,
    'larger by the factor 32k₃^Ξ/(8 + 5k₃^Ξ), which tends to 6.4 for large k₃^Ξ;',
    'larger by the factor 32k₃^Ξ/(8 + 5k₃^Ξ) when k₃^Ξ > 8/27, which tends to 6.4 for large k₃^Ξ (for k₃^Ξ ≤ 8/27 '
    'both are at least 27/32 > 𝔰_♭ and neither binds);', keep_count=False)

# Placement item 8 (P:264-267): md5 of the merged chapter, if given.
if md5p:
    fix(L, 264, 267, '(the chapter 10,466 lines, md5 4f166a4b)',
        '(the chapter 10,466 lines, md5 %s)' % md5p, keep_count=True)

# n3 (Placement item 5, P:246-251): the positions assume item 4.
fix(L, 246, 251,
    'the remark at 87:10444–10466.',
    'the remark at 87:10444–10466. These positions and the count are with item 4; without it the chapter has 10,465 '
    'lines and each position is one less.', keep_count=False)

# n2 (chapter text, P:66-68): the order of the two absorption numbers at a free threshold.
fix(L, 66, 68,
    'by that of (b); as 𝔵^ψ ≤ 𝔵^ψ_q ≤ 𝔵^(ψ,Ξ)_q by [[lem:tl5-hfpsi-point]], (1 − 𝔵^ψ)⁻¹ ≤ (1 − 𝔵^(ψ,Ξ)_q)⁻¹.',
    'by that of (b); here 𝔵^ψ ≤ 𝔵^ψ_q ≤ 𝔵^(ψ,Ξ)_q, the first inequality by the proof of [[lem:tl5-hfpsi-point]], '
    'which uses only k₃^ψ ≤ k₃^ψ(ν) at every point, so (1 − 𝔵^ψ)⁻¹ ≤ (1 − 𝔵^(ψ,Ξ)_q)⁻¹.', keep_count=True)

assert L[161].endswith('∎') and L[162] == '', (L[161][-20:], L[162])
open(dst, 'w', encoding='utf-8').write('\n'.join(L))
print('lines', len(L) - (1 if L[-1] == '' else 0))
