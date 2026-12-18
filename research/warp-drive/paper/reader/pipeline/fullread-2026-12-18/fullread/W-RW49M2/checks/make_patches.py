"""W-RW49M2: write patches.json for RW49-m2 (route 2) and the two findings met on the way (F3, n1).

Every old string is cut out of the base (BASE/83-localised-data.md, built by merge/run.sh) by an anchor and a line
count, so it is copied exactly; the new strings are written here. Asserts, for each patch, that the old string occurs
exactly once in the base, that no new or changed line exceeds 120 characters, that no wrapped line starts with |, =, -,
+, *, > or "N." (a number and a full stop), and that the new text names no file, program or code.

Run: python3 make_patches.py BASE OUT.json
"""
import json
import re
import sys

BAD_START = re.compile(r'^\s*([|=\-+*>]|\d+\.(\s|$))')
CODEY = re.compile(r'`|\b[\w-]+\.(py|json|md|tsv|sh|txt|out)\b|(?i:\bprograms?\b|\bcode\b|\bscripts?\b|\bcomputations?\b|'
                   r'\bcomputer\b|\bnumerically\b|\bsympy\b)')
FILE = '83-localised-data.md'


def cut(text, anchor, nlines, start_at_anchor=True):
    """the substring from `anchor` (or the start of its line) through the end of the nlines-th line"""
    assert text.count(anchor) == 1, (anchor, text.count(anchor))
    i = text.index(anchor)
    if not start_at_anchor:
        i = text.rfind('\n', 0, i) + 1
    j = i
    for _ in range(nlines):
        j = text.index('\n', j) + 1
    return text[i:j - 1]


def patches(text):
    P = []

    # 1. The setting's dependence list (route 2).
    old = cut(text, 'conditions depend only on k, u_1, v_1, δ_1, the background, the background phases', 2)
    new = old.replace('sets 𝒦_A′ of [[thm:loc-t5]] and the numbers',
                      'sets 𝒦_A′ and the number δ_𝒦 of [[thm:loc-t5]] and the numbers')
    P.append(('W-RW49M2-1', old, new))

    # 2. F3: the set K_A^sharp contains a neighbourhood of K_A' (needed by the weights of lem:loc-t5-constraints).
    old = cut(text, 'neighbourhood of 𝒦_A in N satisfying (F-a) and (F-b). Fix δ_2, η_2 > 0', 4)
    new = ('neighbourhood of 𝒦_A in N satisfying (F-a) and (F-b). Fix δ_2, η_2 > 0 and let 𝒦_A^♯ be the union of the set\n'
           'of the points of N at distance at most η_2 from 𝒦_A′ and, near each axis i at which A crosses an edge, of the caps\n'
           '{ρ_i ≤ 3δ_2} of the sections {ů_A = c} of that edge, the background\'s A-sections, that meet the η_2-neighbourhood\n'
           'of 𝒦_A′ ∩ {ρ_i ≤ 3δ_2} in the edge; for δ_2 and η_2 small it is compact, G-invariant and satisfies (F-a) and (F-b),\n'
           'lying near 𝒦_A′, which is compact and satisfies them, the crossing sets being open. Let 𝒯̊_A be the union of the\n'
           'integral curves of P̊_A in F ∩')
    P.append(('W-RW49M2-2', old, new))

    # 3. lem:loc-t5-jets (a): l_A from delta_K, the extended supports in the interior of K_A' with a margin.
    old = cut(text, 'Borel sums of q_A beyond v_1 and u_1 being multiplied by β_A(v − v_1)', 4)
    new = ('Borel sums of q_A beyond v_1 and u_1 being multiplied by β_A(v − v_1), respectively β_A(u − u_1), with β_A smooth, equal\n'
           'to 1 near 0 and to 0 beyond the length ℓ_A := min(δ_1, δ_𝒦/2), δ_𝒦 of [[thm:loc-t5]]. The extended supports lie within\n'
           'ℓ_A of 𝒦_A, so at distance at least δ_𝒦/2 from N ∖ 𝒦_A′ and in the interior of 𝒦_A′; so they satisfy (F-a) and\n'
           '(F-b), as 𝒦_A′ does, and are again denoted 𝒦_A. The extended data are of size at most Cε in C^(m_0).')
    P.append(('W-RW49M2-3', old, new))

    # 4. Its proof.
    old = cut(text, 'vanish; the crossing sets are open and contain the compact set 𝒦_A ∩ {v = v_1}', 2)
    new = ('vanish; so, β_A vanishing beyond ℓ_A, the extended support lies within ℓ_A ≤ δ_𝒦/2 of 𝒦_A. The points of N ∖\n'
           '𝒦_A′ are at distance more than δ_𝒦 from 𝒦_A, hence more than δ_𝒦/2 from the extended support, which therefore lies\n'
           'in the interior of 𝒦_A′; so (F-a) and (F-b) hold for it as for 𝒦_A′. (b) In the double-null form')
    P.append(('W-RW49M2-4', old, new))

    # 5. n1: the supports of the data lie in the intersection, not the union, of the two half-spaces.
    old = cut(text, 'the far cuts, as we may, 𝒯̊_A lying in [0, l_u) × [0, l_v) and the supports of the data', 1)
    new = old.replace('{u ≤ u_1 + ℓ_A} ∪ {v ≤ v_1 +', '{u ≤ u_1 + ℓ_A} ∩ {v ≤ v_1 +')
    P.append(('W-RW49M2-5', old, new))

    # 6. F3, at its use: K_A'' lies with a neighbourhood in K_A^sharp.
    old = cut(text, '𝒦_A′ lies within Cε of the background\'s section through it, which passes within Cε of x;', 2)
    new = ('𝒦_A′ lies within Cε of the background\'s section through it, which passes within Cε of x; so for ε small 𝒦_A″ lies, with\n'
           'a neighbourhood, in 𝒦_A^♯, which contains the points of N within η_2 of 𝒦_A′. 𝒦_A″ is cap-closed: with a point y\n'
           'with ρ_i(y) ≤ 2δ_2 it contains the cap {ρ_i ≤ 2δ_2} of the')
    P.append(('W-RW49M2-6', old, new))

    # 7. thm:loc-t5: the number delta_K in the hypotheses.
    old = cut(text, '([[def:loc-t5-family]]) satisfying (F-a), (F-b) and (F-c); fix for each A', 2)
    new = ('([[def:loc-t5-family]]) satisfying (F-a), (F-b) and (F-c); fix for each A a compact G-invariant neighbourhood 𝒦_A′ of\n'
           '𝒦_A in N satisfying (F-a) and (F-b), and fix δ_𝒦 > 0 such that, for every A, 𝒦_A′ contains the points of N at\n'
           'distance at most δ_𝒦 from 𝒦_A. Let ε be the largest size in C^(m_1) of the cone data and of the U_A − ů_A and q_A.')
    P.append(('W-RW49M2-7', old, new))

    # 8. thm:loc-t5: the dependence clause.
    old = cut(text, 'u_1, v_1, δ_1, the background, the ů_A and the 𝒦_A′, such that for ε ≤ ε_0:', 1)
    new = old.replace('the ů_A and the 𝒦_A′, such that', 'the ů_A, the 𝒦_A′ and δ_𝒦, such that')
    P.append(('W-RW49M2-8', old, new))

    # 9. Proof of thm:loc-t5 (c): eta and delta_2, and the smallness of eps and eps_2 there, from delta_K.
    old = cut(text, '𝒦_A″ in the interior of 𝒦_A′, on which U and the state of g̃ agree with all derivatives.', 1)
    new = ('𝒦_A″ in the interior of 𝒦_A′, on which U and the state of g̃ agree with all derivatives. 𝒦_A″ lies within η + Cδ_2\n'
           'of the G-invariant set 𝒦_A, whose points are at distance at least δ_𝒦/2 from N ∖ 𝒦_A′ ([[lem:loc-t5-jets]] (a));\n'
           'so η and δ_2, and with them the smallness conditions on ε and ε_2 here, depend only on δ_𝒦, the 𝒦_A′, the ů_A and\n'
           'the background. The phases of A of U_1 and of U')
    P.append(('W-RW49M2-9', old, new))

    # 10. Proof of prop:loc-t5-cut (a): one delta_K for every cut-off.
    old = cut(text, 'agree with the old ones on N ∖ N_c. Take 𝒦_A′ for A ∈ 𝒢', 2)
    new = ('agree with the old ones on N ∖ N_c. Take 𝒦_A′ for A ∈ 𝒢 a neighbourhood of supp q_A ∖ int N_0, the same for every χ_c,\n'
           'and ξ_A, ψ_A, t_A built from it, and take δ_𝒦 so small that 𝒦_A′ contains, for A ∈ 𝒢, the points of N at distance at\n'
           'most δ_𝒦 from supp q_A ∖ int N_0, which contains supp(χ_c q_A); so 𝒦_A′ and δ_𝒦 serve every χ_c. Take δ_♮ ≤ w/4.\n'
           '[[thm:loc-t5]] and its proof give U, a class solution on 𝒯 ⊃')
    P.append(('W-RW49M2-10', old, new))
    return P


def check(text, pid, old, new):
    probs = []
    n = text.count(old)
    if n != 1:
        probs.append(f'old occurs {n} times')
        return probs
    i = text.index(old)
    a = text.rfind('\n', 0, i) + 1
    j = i + len(old)
    b = text.find('\n', j)
    b = len(text) if b < 0 else b
    seg = text[a:i] + new + text[j:b]
    old_lines = set(text[a:b].split('\n'))
    for k, line in enumerate(seg.split('\n')):
        if line in old_lines:
            continue
        if len(line) > 120:
            probs.append(f'line of {len(line)} characters: {line[:50]}...')
        if k > 0 and BAD_START.match(line):
            probs.append(f'wrapped line starts badly: {line[:50]}...')
    if CODEY.search(new) and not CODEY.search(old):
        probs.append('file, program or code in the new text')
    if old == new:
        probs.append('no change')
    return probs


if __name__ == '__main__':
    base, out = sys.argv[1], sys.argv[2]
    text = open(f'{base}/{FILE}', encoding='utf-8').read()
    P = patches(text)
    bad = 0
    for pid, old, new in P:
        probs = check(text, pid, old, new)
        print(f'{pid:12} occ={text.count(old)} {"OK" if not probs else "BAD: " + "; ".join(probs)}')
        bad += bool(probs)
    # the patches must not overlap one another
    spans = sorted((text.index(o), text.index(o) + len(o), pid) for pid, o, _ in P)
    for (a1, b1, p1), (a2, b2, p2) in zip(spans, spans[1:]):
        if a2 < b1:
            print(f'OVERLAP {p1} {p2}')
            bad += 1
    json.dump([{'id': pid, 'file': FILE, 'old': o, 'new': n} for pid, o, n in P], open(out, 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print(f'{len(P)} patches written to the output, {bad} bad')
    sys.exit(1 if bad else 0)
