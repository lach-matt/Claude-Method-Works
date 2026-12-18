#!/usr/bin/env python3
"""RR26: build patches.json and validate it against the chapter as read (no file in the repository is written).

Checks: every old string occurs exactly once in the chapter as read and in the text as patched so far,
old strings do not overlap, every line of the patched text that a patch touches has at most 120 characters,
and no new text contains a forbidden word of the house style.
"""
import json
import sys

CH = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/39-s20-boost.md'
OUT = '/tmp/claude-0/s/973586964190/scratchpad/fullread/RR26/patches.json'
F = 'chapters/39-s20-boost.md'

P = [
    # RR26-M1: the tf gain of prop:iii-g4-5-1 is eps_Upsilon, not eps_ind
    ('RR26-M1', 'α_K ∈ (2, min(a_K, 2 + ε_ind, 5/2)), with ε_ind that of [[prop:iii-g4-5-1]], and let',
     'α_K ∈ (2, min(a_K, 2 + ε_Υ, 5/2)), with ε_Υ the gain at tf of [[prop:iii-g4-5-1]], and let'),
    ('RR26-M1', 'H^(∞,(5/2−ε,2+ε_ind−2ε,((0,0),α_K−2)))_b,',
     'H^(∞,(5/2−ε,2+ε_Υ−2ε,((0,0),α_K−2)))_b,'),
    ('RR26-M1', 'F_4^± ∈ H^(∞,2+ε_ind−2ε)_b(X)', 'F_4^± ∈ H^(∞,2+ε_Υ−2ε)_b(X)'),
    ('RR26-M1', 'α + 2 = ε_ind − 2ε ∈ (0, 1) (ε < ½ε_ind)', 'α + 2 = ε_Υ − 2ε ∈ (0, 1) (ε < ½ε_Υ)'),
    ('RR26-M1', 'û_4 ∈ H^(∞,ε_ind−2ε)_b(X)', 'û_4 ∈ H^(∞,ε_Υ−2ε)_b(X)'),
    ('RR26-M1', 'H^(∞,(5/2−ε,2+ε_ind−2ε,α_K−2))_b,', 'H^(∞,(5/2−ε,2+ε_Υ−2ε,α_K−2))_b,'),
    ('RR26-M1', 'β_tf := ε_ind − 2ε,', 'β_tf := ε_Υ − 2ε,'),
    ('RR26-M1', '(α_K − 2 < ε_ind − 2ε for ε small)', '(α_K − 2 < ε_Υ − 2ε for ε small)'),
    ('RR26-M1', 'H^(∞,(3/2−3ε,ε_ind−2ε,α_K−2))_b', 'H^(∞,(3/2−3ε,ε_Υ−2ε,α_K−2))_b'),
    ('RR26-M1', 'The range α_K − 2 < ε_ind is that of [Hin26].',
     'The range α_K − 2 < ε_Υ is set by\n'
     'the gain ε_Υ at tf of [[prop:iii-g4-5-1]]; in [Hin26] that gain is ε_ind, whence its range α_K − 2 < ε_ind.'),
    # RR26-m1: the first component of L~^-1(0, e) has zf-weight -eps (zf-index (0,0)), not 0
    ('RR26-m1', 'whose first component lies in H^(∞,(3/2−ε,1−ε,0))_b',
     'whose first component lies in H^(∞,(3/2−ε,1−ε,−ε))_b'),
    ('RR26-m1', 'zf-weight 0 and the tf-weight 2 − ε. ∎',
     'zf-weight −ε for every ε > 0 ([[lem:iii-i3-1-1]] (a), j = 0) and the tf-weight 2 − ε. ∎'),
    ('RR26-m1', 'puts its first component in H^(∞,(3/2−ε,1−ε,0))_b',
     'puts its first component in H^(∞,(3/2−ε,1−ε,−ε))_b'),
    ('RR26-m1', 'U_r ∈ H^(∞,(3/2−ε,2−2ε,1−ε))_b ⊂ H^(∞,(3/2−ε,2−2ε,1−2ε))_b',
     'U_r ∈ H^(∞,(3/2−ε,2−2ε,1−2ε))_b'),
    # RR26-n1: the constant of lem:s20-injective shares its letter with the frequency cut-off c
    ('RR26-n1', 'and c := (2C_f)⁻¹. Then', 'and c_f := (2C_f)⁻¹. Then'),
    ('RR26-n1', '≥ c|(ḃ, S)|,', '≥ c_f|(ḃ, S)|,'),
    ('RR26-n1', '≥ c|S|,', '≥ c_f|S|,'),
    ('RR26-n1', '|Ṡ| ≤ c⁻¹ sup_(𝒦_0)|h_b(Ṡ)|', '|Ṡ| ≤ c_f⁻¹ sup_(𝒦_0)|h_b(Ṡ)|'),
    # RR26-n2: the a_v1 parenthetical describes a case the preceding sentence has excluded
    ('RR26-n2', '(If at a rotating b an a_v1 term is\npresent, the bottom of its v1 tower is a_v1 h_(b,v1)',
     '(Were an a_v1 term\npresent, the bottom of its v1 tower would be a_v1 h_(b,v1)'),
    ('RR26-n2', 'so the bound holds at every b ∈ ℬ̄_*.)', 'so the bound would hold at every b ∈ ℬ̄_* as well.)'),
    # RR26-n3: the hypothesis l_I not in 3/2 + sigma_Upsilon of prop:iii-i1-2-1 is not listed
    ('RR26-n3', '3/2 < ℓ_I < min(a_I + 1/2, ℓ_I^max) by [[eq:iii-i2-5-1]]; ℓ_+ < min(ℓ_I, a_+ + min Re ℰ_+); '
                'and ℓ_+ lies below',
     '3/2 < ℓ_I < min(a_I + 1/2, ℓ_I^max) and ℓ_I ∉ 3/2 + σ_Υ by [[eq:iii-i2-5-1]];\n'
     'ℓ_+ < min(ℓ_I, a_+ + min Re ℰ_+); and ℓ_+ lies below'),
]

FORBIDDEN = ['repair', 'record', 'finding', 'verifier', 'docket', 'ledger', '.py', '.md', 'warp', 'seated']

text = open(CH, encoding='utf-8').read()
orig = text
spans = []
ok = True
for pid, old, new in P:
    n0 = orig.count(old)
    n1 = text.count(old)
    if n0 != 1 or n1 != 1:
        print('NOT UNIQUE', pid, repr(old), n0, n1)
        ok = False
        continue
    i = orig.index(old)
    for (a, b) in spans:
        if not (i + len(old) <= a or b <= i):
            print('OVERLAP', pid, repr(old))
            ok = False
    spans.append((i, i + len(old)))
    for w in FORBIDDEN:
        if w in new.lower() and w not in old.lower():
            print('FORBIDDEN WORD', pid, w)
            ok = False
    j = text.index(old)
    text = text[:j] + new + text[j + len(old):]
    # lengths of the lines the new text touches
    ls = text.rfind('\n', 0, j) + 1
    le = text.find('\n', j + len(new))
    for line in text[ls:le].split('\n'):
        if len(line) > 120:
            print('TOO LONG', pid, len(line), repr(line))
            ok = False

if not ok:
    sys.exit(1)
json.dump([{'id': pid, 'file': F, 'old': old, 'new': new} for pid, old, new in P],
          open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'{len(P)} patches valid; written to {OUT}')
print('remaining eps_ind in patched text at lines:',
      [k + 1 for k, l in enumerate(text.split("\n")) if 'ε_ind' in l])
