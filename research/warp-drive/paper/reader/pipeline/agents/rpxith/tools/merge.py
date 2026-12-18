#!/usr/bin/env python3
"""Merge P-XITH's Placement into a scratch copy of chapter 87 (reader's own script).

usage: merge.py PROOF CHAPTER_IN CHAPTER_OUT [--no-item4]
Reads the lemma (P:1-162) and the old/new texts of items 2-4 from the proof file by
their line ranges, checks that each old text occurs exactly once in the chapter, and
applies items 1-4.
"""
import sys

proof, chin, chout = sys.argv[1:4]
no4 = '--no-item4' in sys.argv
P = open(proof, encoding='utf-8').read().split('\n')
C = open(chin, encoding='utf-8').read().split('\n')


def rng(a, b):  # 1-based inclusive
    return P[a - 1:b]


lemma = rng(1, 162)
assert lemma[0].startswith('**Lemma {#lem:tl5-hfxi-theta}**'), lemma[0]
assert lemma[-1].endswith('∎'), lemma[-1]
assert P[162] == '', repr(P[162])
old2, new2 = rng(181, 193), rng(199, 216)
old3, new3 = rng(221, 221), rng(225, 230)
old4, new4 = rng(236, 236), rng(240, 241)
for blk in (old2, new2, old3, new3, old4, new4):
    assert blk and all(blk), blk


def find_once(C, block):
    hits = [i for i in range(len(C) - len(block) + 1) if C[i:i + len(block)] == block]
    assert len(hits) == 1, (block[0][:60], hits)
    return hits[0]


# item 1: anchor positions in the original chapter
i_choices_end = find_once(C, ['in every interval that contains these. ∎'])
assert C[i_choices_end + 1] == ''
assert C[i_choices_end + 2].startswith('**Remark {#rem:tl5-hfxi-what}**')
i2 = find_once(C, old2)
i3 = find_once(C, old3)
i4 = find_once(C, old4)
print('item 2 old at 87:%d-%d' % (i2 + 1, i2 + len(old2)))
print('item 3 old at 87:%d' % (i3 + 1))
print('item 4 old at 87:%d' % (i4 + 1))
print('choices ends at 87:%d' % (i_choices_end + 1))
# apply from the bottom up so earlier indices stay valid
assert i4 < i2 < i_choices_end < i3
D = list(C)
D[i3:i3 + 1] = new3
D[i_choices_end + 2:i_choices_end + 2] = lemma + ['']
D[i2:i2 + len(old2)] = new2
if not no4:
    D[i4:i4 + 1] = new4
open(chout, 'w', encoding='utf-8').write('\n'.join(D))
print('lines', len(D) - (1 if D[-1] == '' else 0))
