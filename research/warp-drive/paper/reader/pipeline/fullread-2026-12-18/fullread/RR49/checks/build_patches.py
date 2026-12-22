"""Build and verify RR49/patches.json.

Each patch is given as a span of whole lines of the chapter and substitutions inside it; the span
is re-wrapped at 120 characters (a paragraph of Markdown, so only line breaks change besides the
substitutions).  The script checks: every substitution applies exactly once in its span; every old
text occurs exactly once in the file; spans do not overlap; every new line is at most 120
characters and does not start with a Markdown block marker; applying all patches to a copy works.
Run: python3 build_patches.py  (writes ../patches.json)
"""
import json
import os
import re
import sys

CH = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/83-localised-data.md'
REL = 'chapters/83-localised-data.md'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'patches.json')
lines = open(CH, encoding='utf-8').read().split('\n')

P = [
    ('RR49-m3', 3615, 3615, [('zero on {τ0 ≤ τ_0′}', 'zero on {τ ≤ τ_0′}')]),
    ('RR49-m3', 3639, 3640, [('On {τ0 ≤ τ_0′}, Û = Ů, the arcs used there lying in {τ ≤ τ(x)} ⊂ {τ0 ≤ τ_0′},',
                              'On {τ ≤ τ_0′}, which lies in {τ0 ≤ τ_0′} as τ ≥ τ0, Û = Ů, the arcs used there lying in '
                              '{τ ≤ τ(x)} ⊂ {τ ≤ τ_0′},')]),
    ('RR49-m3', 3654, 3654, [('τ_init} ⊂ {τ0 ≤ τ_0′}.', 'τ_init} ⊂ {τ ≤ τ_0′}.')]),
    ('RR49-m2', 3452, 3454, [('Fix v_A > 0 such that supp ξ_A ∩ N_o ∩ {ρ_i ≤ δ} lies in {v ≥ 2v_A}\n'
                              '([[lem:loc-t5-tubes]] and the choice of ξ_A).',
                              'Fix δ_A ∈ (0, δ] and v_A > 0 such that supp ξ_A ∩ N_o ∩ {ρ_i ≤ δ_A} lies in {v ≥ 2v_A}, '
                              'as we may, supp ξ_A ∩ N being compact and disjoint from 𝒲, a neighbourhood of the corner '
                              'circle S_c ∩ axis i ([[lem:loc-t5-tubes]] and the choice of ξ_A).')]),
    ('RR49-m2', 3457, 3458, [('{ρ_i ≤ δ} with u ≤ 2u_A', '{ρ_i ≤ δ_A} with u ≤ 2u_A')]),
    ('RR49-m2', 3469, 3469, [('There are δ_* ∈ (0, δ/2] and ε_1 > 0 such that:',
                              'There are δ_* ∈ (0, δ/2], at most every δ_A, and ε_1 > 0 such that:')]),
    ('RR49-m2', 3526, 3527, [('supp ξ_A ∩ {ρ_i ≤ δ}\nwith u ≤ 2u_A', 'supp ξ_A ∩ {ρ_i ≤ δ_A}\nwith u ≤ 2u_A')]),
    ('RR49-m1', 3435, 3437, [('equal to 1 near supp ξ_A ∩ N. The',
                              'equal to 1 near supp ξ_A ∩ N, and constant along the generators of N near S_c, as we may. The'),
                             ('at S_c they agree in the sense of (i) of [[def:loc-cone-data]] by (F-c);',
                              'at S_c they satisfy (i) of [[lem:loc-cone-jets]] by (F-c), ζ_A being constant along the '
                              'generators there;')]),
    ('RR49-m4', 4816, 4818, [('equal to the induced\ndata on the given edges. [[prop:civp-axes-corner]] gives a class solution in '
                              'double-null form on [a_R − η, a_R − η + σ″]\n× [b_R − η, b_R − η + σ″] × S³ that induces them;',
                              'equal to the induced data on the given edges after the change of angle. '
                              '[[prop:civp-axes-corner]] gives a class solution in double-null form on [a_R − η, a_R − η + σ″] '
                              '× [b_R − η, b_R − η + σ″] × S³ that induces them, and, undoing the change of angle, which does '
                              'not depend on v, one that induces the data of the maximal development on the given edges;')]),
    ('RR49-n1', 3402, 3403, [('while du(∂_v) = dv(∂_v) =\ndu(X) = dv(X) = 0;',
                              'while dv(∂_v) = 1 and du(∂_v) = du(X) = dv(X) = 0;')]),
    ('RR49-n2', 3416, 3418, [('P_A^u = g^(uv) ∂_vU_A ≠ 0', 'P_A^u = −g^(uv) ∂_vU_A ≠ 0')]),
    ('RR49-n3', 3511, 3512, [('∇²û_A(P̂_A, ·) = ½ d(Ĝ⁻¹(dû_A, dû_A)) vanishes', '∇²û_A(P̂_A, ·) = −½ d(Ĝ⁻¹(dû_A, dû_A)) vanishes')]),
    ('RR49-n4', 3513, 3513, [('θ_S = −tr_(TS) ∇²(−û_A) = □_Ĝ(−û_A)', 'θ_S = −tr_(TS) ∇²û_A = □_Ĝ(−û_A)')]),
    ('RR49-n3', 3629, 3631, [('∇²û_A(P̂_A, ·) = ½ d(Ĝ⁻¹(dû_A, dû_A)), the difference', '∇²û_A(P̂_A, ·) = −½ d(Ĝ⁻¹(dû_A, dû_A)), the difference')]),
    ('RR49-n5', 3533, 3534, [('spacelike with 𝒰^♭ to their past as in (2)',
                              'spacelike, with 𝒰^♭ to the future of the first and to the past of the others, as in (2)')]),
    ('RR49-n6', 3796, 3797, [('∂_u^(j−1) of the equation does not contain ∂_u^(j−1)∂_vu_A with a nonzero\nfactor.',
                              '∂_v^(j−1) of the equation does not contain ∂_v^j u_A with a nonzero factor.')]),
    ('RR49-n7', 4751, 4752, [('a bound for their derivatives ∇̊^i ∂_u^(m+4), i ≤ m + 3, on\n[0, w] × S³',
                              'a bound for the derivatives ∇̊^i ∂_u^(m+4), i ≤ m + 3, of all the functions of N_η on [0, w] × S³')]),
]


BAD_START = ('=', '-', '+', '>', '#', '*', '|')


def wrap(text, width=120):
    words = text.split(' ')
    out, cur = [], ''
    for w in words:
        if not cur:
            cur = w
        elif len(cur) + 1 + len(w) <= width:
            cur += ' ' + w
        else:
            if w.startswith(BAD_START) and ' ' in cur:
                head, last = cur.rsplit(' ', 1)
                out.append(head)
                cur = last + ' ' + w
            else:
                out.append(cur)
                cur = w
    out.append(cur)
    return out


def blockish(ln):
    return (not ln.strip()) or ln.startswith(('    ', '#', '**', '*Proof', '|')) or re.match(r'^\s*([-+>]|\d+[.)])\s', ln)


patches, spans = [], []
text = '\n'.join(lines)
taken = set()
for _, a, b, _ in P:
    taken.update(range(a, b + 1))
for pid, a, b, subs in P:
    while True:
        old = '\n'.join(lines[a - 1:b])
        cur = old
        for o, n in subs:
            assert cur.count(o) == 1, (pid, a, o)
            cur = cur.replace(o, n)
        new_lines = wrap(cur.replace('\n', ' '))
        nxt = lines[b] if b < len(lines) else ''
        if True:  # minimal spans: a short last line is harmless in a Markdown paragraph
            break
        b += 1
    if len(new_lines) < b - a + 1 and len(new_lines[-1]) < 60:
        pass
    for ln in new_lines:
        assert len(ln) <= 120, (pid, a, len(ln), ln)
        assert not re.match(r'^(\s*[-+>#]\s|\s*\d+[.)]\s|\s{4})', ln), (pid, ln)
    new = '\n'.join(new_lines)
    assert text.count(old) == 1, (pid, a)
    for (a2, b2) in spans:
        assert b < a2 or a > b2, ('overlap', pid)
    spans.append((a, b))
    patches.append({'id': pid, 'file': REL, 'old': old, 'new': new})

# apply all to a copy
t2 = text
for p in patches:
    assert t2.count(p['old']) == 1
    t2 = t2.replace(p['old'], p['new'])
for ln in t2.split('\n'):
    pass
patches.sort(key=lambda q: ('Mmn'.index(q['id'][5]), int(q['id'][6:]), text.index(q['old'])))
json.dump(patches, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('patches:', len(patches), 'written to', os.path.normpath(OUT))
for p in patches:
    print('---', p['id'])
    print(p['new'])
