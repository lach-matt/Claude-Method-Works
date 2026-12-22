"""R-RWM2: build this reader's set from R-W-RW49M2's final set (route 1', statement of thm:loc-t5 kept).

Changes: the new text of two patches the set already has (ids kept), and one patch added, last:
  RWM2-c        (c) applies the uniqueness lemma with U_2 the state U with each Theta_A replaced by div_g P_A on the
                set of the proof of the constraints lemma (its U'), not U itself: the lemma assumes Theta_2 = div P_2
                wherever the phase of U_2 is defined, which U has only where kappa_A = 1, and asking that of U on the
                curves of P_1^A from K_A^+ would make epsilon depend on the depth of K_A^+ in K_A'.  Conclusion read
                back to U.
  RWM2-lem-boot wording: the compactness of K_A^0 and the crossing of P_1^A at K_A'' named where the neighbourhood of
                T_A^0 is used.
  RRWM2-d       (d) states the hypothesis the changed lemma asks, that the further densities of U vanish on the past
                faces of R', in place of a sentence that derived their vanishing on R' from u or v not decreasing along
                the curves of P_A of g, a step not given for g other than g_e; the lemma now concludes that vanishing.
                U_2 as in (c).
The optional patch for the pre-existing nonnegativity clause of the constraints lemma is written to a separate list,
../optional-nonneg.json, and is not part of the set.

Each edit is an exact replacement in the unwrapped new text; the paragraph is then refilled greedily to 120 columns,
never starting a line with a character the house rules forbid there.
Run: python3 make_set.py   (writes ../patches.final.json and ../optional-nonneg.json)"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
S = '/tmp/claude-0/s/973586964190/scratchpad'
PRIOR = os.path.join(S, 'fullread/R-W-RW49M2/patches.final.json')
BASE0 = os.path.join(HERE, 'base0')
BAD = re.compile(r'^(\||=|-|\+|\*|>|−|\d+\.)')
W = 120


def fill(text):
    words = text.split(' ')
    lines, cur = [], ''
    for w in words:
        if not cur:
            cur = w
        elif len(cur) + 1 + len(w) <= W:
            cur += ' ' + w
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    # never start a continuation line with a forbidden character: carry the last word of the previous line down
    i = 1
    while i < len(lines):
        if BAD.match(lines[i]):
            prev = lines[i - 1].split(' ')
            if len(prev) < 2:
                raise SystemExit('cannot refill around ' + lines[i][:20])
            lines[i - 1] = ' '.join(prev[:-1]); lines[i] = prev[-1] + ' ' + lines[i]
            if len(lines[i]) > W:  # push the overflow on
                ws = lines[i].split(' '); tail = []
                while len(' '.join(ws)) > W:
                    tail.insert(0, ws.pop())
                lines[i] = ' '.join(ws)
                if i + 1 < len(lines):
                    lines[i + 1] = ' '.join(tail) + ' ' + lines[i + 1]
                else:
                    lines.append(' '.join(tail))
                i = max(1, i - 1); continue
        i += 1
    for l in lines:
        assert len(l) <= W, l
    return '\n'.join(lines)


def edit(new, pairs, pid):
    flat = new.replace('\n', ' ')
    for a, b in pairs:
        n = flat.count(a)
        if n != 1:
            raise SystemExit(f'{pid}: {a[:50]!r} occurs {n} times')
        flat = flat.replace(a, b)
    return fill(flat)


C_EDITS = [
    ('U_2 := U, and, for each further family, 𝒦_A^0 :=',
     'U_2 the state U with each Θ_A replaced by div_g P_A on 𝒯_A^♯ (the U′ of the proof of [[lem:loc-t5-constraints]]), '
     'and, for each further family, 𝒦_A^0 :='),
    ('on which U and the state of g̃ agree with all derivatives. For ε and ε_2 small,',
     'on which U and the state of g̃ agree with all derivatives. U_2 has the metric, phases and densities of U, so '
     'solves [[eq:class-system]] as U does; it has Θ_A = div_g P_A wherever its phase of A is defined, as the lemma '
     'assumes, while that proof gives this for U only where its κ_A equal 1; and it agrees with U, with all '
     'derivatives, on N near '
     '𝒦_A^♯ ⊃ 𝒦_A^+, where Θ_A − div_g P_A vanishes with all its derivatives. For ε and ε_2 small,'),
    ('So U = U_1 on R′, with the densities, and step (4)',
     'So U_2 = U_1 on R′, with the densities, U having the metric, phases and densities of U_2, and step (4)'),
]
BOOT_EDITS = [
    ('which lies with a neighbourhood in R′ in 𝒯_A, where κ_A = 1, as 𝒦_A^0 lies in the interior of 𝒦_A″ relative to '
     'the faces;',
     'which lies with a neighbourhood in R′ in 𝒯_A, where κ_A = 1, as the compact set 𝒦_A^0 lies in the interior of 𝒦_A″ '
     'relative to the faces, where P_1^A crosses them;'),
]

D_OLD = ('and Û = Ů there except in the phases of the further families. The further densities of U vanish on [0, u′] × '
         '[0, v′] ×\nS³, the curves from 𝒦_A entering F at points with v ≥ v_K or u ≥ u_K and keeping that inequality.\n'
         '[[lem:loc-t5-uniqueness]], with U_1 := Ů in the coordinates (u, v, ω), which solves [[eq:class-system]] in the '
         'gauge\nrelative to g_e = Ĝ there, R′ := [0, u′] × [0, v′] × S³, U_2 := U and 𝒦_A″ := ∅, gives U = Ů there, and Ψ '
         'is the\nidentity there by the last statement of [[lem:loc-axis-gauge]]. ∎')
D_NEW = ('and Û = Ů there except in the phases of the further families. The further densities of U vanish on the past faces '
         'of R′ := [0, u′] × [0, v′] × S³, as the data do there. [[lem:loc-t5-uniqueness]], with U_1 := Ů in the '
         'coordinates (u, v, ω), which solves [[eq:class-system]] in the gauge relative to g_e = Ĝ there, U_2 the state U '
         'with each Θ_A replaced by div_g P_A on 𝒯_A^♯, as in (c), and 𝒦_A″ := ∅, gives U = Ů there, the further '
         'densities of U vanishing on R′, and Ψ is the identity there by the last statement of [[lem:loc-axis-gauge]]. ∎')

NONNEG = [
    {'id': 'RRWM2-nonneg-a', 'file': '83-localised-data.md',
     'old': 'du_A, in the gauge D(g) = 0 relative to Ĝ, and with q_A ≥ 0 on Q1 for every family.',
     'new': 'du_A, in the gauge D(g) = 0 relative to Ĝ, and with q_A ≥ 0 for every family where u_in ≤ v_1 and u_out ≤ '
            'u_1.'},
    {'id': 'RRWM2-nonneg-b', 'file': '83-localised-data.md',
     'old': 'along each curve keeps the sign of its value on N; a curve that reaches Q1 starts on N ∩ Q1, where the '
            'densities are\nnonnegative, u and v not decreasing along it. ∎',
     'new': None},
]


def main():
    P = json.load(open(PRIOR, encoding='utf-8'))
    ids = [p['id'] for p in P]
    for p in P:
        if p['id'] == 'RWM2-c':
            p['new'] = edit(p['new'], C_EDITS, p['id'])
        elif p['id'] == 'RWM2-lem-boot':
            p['new'] = edit(p['new'], BOOT_EDITS, p['id'])
    assert [p['id'] for p in P] == ids
    # (d): state the hypothesis the changed lemma asks (the further densities vanish on the past faces) in place of a
    # sentence whose step, u or v not decreasing along the curves of P_A of g, is not given; the lemma now concludes
    # the vanishing on R′ itself.  U_2 as in (c).
    P.append({'id': 'RRWM2-d', 'file': '83-localised-data.md', 'old': D_OLD, 'new': fill(D_NEW)})
    # the old texts of the two edited patches must start a line of their input; the rest of their last line is kept
    t = open(os.path.join(BASE0, '83-localised-data.md'), encoding='utf-8').read()
    for p in P:
        i = t.find(p['old'])
        assert i >= 0 and t.count(p['old']) == 1, p['id']
        if p['id'] in ('RWM2-c', 'RWM2-lem-boot', 'RRWM2-d'):
            j = i + len(p['old'])
            assert i == 0 or t[i - 1] == '\n', p['id'] + ': does not start a line'
            rest = t[j:t.find('\n', j)]  # text after the old one on its last line
            if rest:  # take the rest of that line into the patch, unchanged, so the refill can place it
                p['old'] += rest
                p['new'] = fill((p['new'] + rest).replace('\n', ' '))
                assert t.count(p['old']) == 1, p['id']
        t = t.replace(p['old'], p['new'])
    json.dump(P, open(os.path.join(ROOT, 'patches.final.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # optional list: the statement line is a whole line; the proof's last two lines are refilled as a paragraph tail
    head = 'along each curve keeps the sign of its value on N; '
    tail = ('a curve that reaches a point where u_in ≤ v_1 and u_out ≤ u_1 starts on N ∩ Q1, where the densities are '
            'nonnegative, u_in and u_out, equal there to v and u, not decreasing along it, as du_in(P_A) = −g(P_in, P_A) '
            'and du_out(P_A) = −g(P_out, P_A) are nonnegative. ∎')
    i = t.find(NONNEG[1]['old'])
    k = t.rfind('\n', 0, i)
    line_start = t[k + 1:i]  # text of the line before the old text begins
    NONNEG[1]['new'] = fill(line_start + head + tail)[len(line_start):]
    json.dump(NONNEG, open(os.path.join(ROOT, 'optional-nonneg.json'), 'w', encoding='utf-8'), ensure_ascii=False,
              indent=1)
    print('wrote', len(P), 'patches to patches.final.json and', len(NONNEG), 'to optional-nonneg.json')


if __name__ == '__main__':
    main()
