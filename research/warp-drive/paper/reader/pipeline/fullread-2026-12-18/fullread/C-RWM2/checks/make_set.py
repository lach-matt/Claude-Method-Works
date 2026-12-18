"""C-RWM2: build the combined set from R-RWM2's final set (11) and its optional list (2), with this reader's changes.

Changed texts (ids kept, old texts unchanged):
  RWM2-c         U_2 is the U' of the proof of the constraints lemma, and that U' is now U with each Theta_A replaced by
                 div_g P_A everywhere (patch CRWM2-uprime), so U_2 is smooth on a neighbourhood of R' as the uniqueness
                 lemma assumes; replaced only on T_A^sharp, Theta_A could jump across the boundary of T_A^sharp near the
                 axes, where Delta_A is not known to vanish.  Also: K_A^0 is said to lie in the interior of K_A' (the
                 past faces lie in the edges of Q1, where the supports are the given ones); "how deep K_A lies" ->
                 "how deep K_A^0 lies" (the extended K_A need not lie in K_A'); "where its kappa_A equal 1" -> "where
                 kappa_A = 1".
  RRWM2-d        U_2 as in (c), named the same way.
  RRWM2-nonneg-b the curves that carry a nonzero density are named as curves of P_A, for which u_in, u_out do not
                 decrease; the transport curves where xi_A < 1 need not be g-causal but carry zero density.
Added, last:
  CRWM2-uprime   constraints proof: U' := U with each Theta_A replaced by div_g P_A, which is box_g(-u_A) on T_A^sharp.
  CRWM2-nonneg-c theorem proof (a): Psi = (u_out, u_in, omega'), so Q1 x S^3 in its coordinates lies where the
                 constraints lemma now gives q_A >= 0.
  CRWM2-cut      prop:loc-t5-cut (a): U solves the system on T (not "a class solution on T", whose densities may be
                 negative beyond the edges of Q1); its densities are nonnegative on D', by the past curves of the P_A,
                 which stay in D' until D' cap N, where the data are the given ones. The lemma's former "q_A >= 0 on
                 Q1" was what this step leaned on.
  CRWM2-exist    lem:loc-t5-existence: the curves of P_A avoid W because supp xi_A does, not by lem:loc-t5-tubes, whose
                 statement is about fields future causal for g_e and P_A is future null for g.

Each edit is an exact replacement in the unwrapped text; the paragraph piece is then refilled greedily to 120 columns,
never starting a continuation line with a character the house rules forbid there (R-RWM2's fill).
Run: python3 make_set.py   (writes ../patches.final.json)"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
S = '/tmp/claude-0/s/973586964190/scratchpad'
SET = os.path.join(S, 'fullread/R-RWM2/patches.final.json')
OPT = os.path.join(S, 'fullread/R-RWM2/optional-nonneg.json')
BASE0 = os.path.join(HERE, 'base0')
BAD = re.compile(r'^(\||=|-|\+|\*|>|−|\d+\.)')
W = 120
F83 = '83-localised-data.md'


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
    i = 1
    while i < len(lines):
        if BAD.match(lines[i]):
            prev = lines[i - 1].split(' ')
            if len(prev) < 2:
                raise SystemExit('cannot refill around ' + lines[i][:20])
            lines[i - 1] = ' '.join(prev[:-1]); lines[i] = prev[-1] + ' ' + lines[i]
            if len(lines[i]) > W:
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


def edit(text, pairs, pid):
    flat = text.replace('\n', ' ')
    for a, b in pairs:
        n = flat.count(a)
        if n != 1:
            raise SystemExit(f'{pid}: {a[:60]!r} occurs {n} times')
        flat = flat.replace(a, b)
    return fill(flat)


C_EDITS = [
    ('U_2 the state U with each Θ_A replaced by div_g P_A on 𝒯_A^♯ (the U′ of the proof of '
     '[[lem:loc-t5-constraints]]), and, for each further family, 𝒦_A^0 := 𝒦_A ∩ R′, the part of 𝒦_A in the past '
     'faces, 𝒦_A″ :=',
     'U_2 the U′ of the proof of [[lem:loc-t5-constraints]], the state U with each Θ_A replaced by div_g P_A, and, for '
     'each further family, 𝒦_A^0 := 𝒦_A ∩ R′, the part of 𝒦_A in the past faces, which lies in the interior of 𝒦_A′ '
     'as these faces lie in the edges of Q1, 𝒦_A″ :='),
    ('it has Θ_A = div_g P_A wherever its phase of A is defined, as the lemma assumes, while that proof gives this '
     'for U only where its κ_A equal 1;',
     'it has Θ_A = div_g P_A, which the lemma assumes wherever its phase of A is defined and that proof gives for U '
     'only where κ_A = 1;'),
    ('η and δ_3 may depend on how deep 𝒦_A lies in 𝒦_A′,',
     'η and δ_3 may depend on how deep 𝒦_A^0 lies in 𝒦_A′,'),
]
D_EDITS = [
    ('U_2 the state U with each Θ_A replaced by div_g P_A on 𝒯_A^♯, as in (c),',
     'U_2 the U′ of the proof of [[lem:loc-t5-constraints]], as in (c),'),
]
NB_EDITS = [
    ('a curve that reaches a point where u_in ≤ v_1 and u_out ≤ u_1 starts on N ∩ Q1,',
     'a curve on which q_A does not vanish is one of P_A, and if it reaches a point where u_in ≤ v_1 and u_out ≤ u_1 '
     'it starts on N ∩ Q1,'),
]

# added patches: (id, old (whole lines of the text at their turn), edits on the unwrapped old)
ADDED = [
    ('CRWM2-uprime',
     'family put κ_A := 1. *The gauge and the expansions.* Let U′ be U with each Θ_A replaced by div_g P_A = □_g(−u_A) '
     'on\n𝒯_A^♯. For an eikonal u_A the level sets of u_A in a slice of t_A, near an axis, are leaves of U′, by',
     [('replaced by div_g P_A = □_g(−u_A) on 𝒯_A^♯.', 'replaced by div_g P_A, which is □_g(−u_A) on 𝒯_A^♯.')]),
    ('CRWM2-nonneg-c',
     'the densities being nonnegative on Q1 by [[lem:loc-t5-constraints]].',
     [('[[lem:loc-t5-constraints]].',
       '[[lem:loc-t5-constraints]], as Ψ = (u_out, u_in, ω′).')]),
    ('CRWM2-cut',
     'and ξ_A, ψ_A, t_A built from it, and take δ_♮ ≤ w/4. [[thm:loc-t5]] and its proof give U, a class solution on '
     '𝒯 ⊃\nD′, and Ψ; D′ ∩ N ⊂ N ∖ N_c, where the data are the given ones. (b) The jets on N at a point outside N_c '
     'depend only on',
     [('give U, a class solution on 𝒯 ⊃ D′, and Ψ; D′ ∩ N ⊂ N ∖ N_c, where the data are the given ones.',
       'give U, a solution of [[eq:class-system]] on 𝒯 ⊃ D′, and Ψ; D′ ∩ N ⊂ N ∖ N_c, where the data are the given '
       'ones. Its densities are nonnegative on D′: they keep their sign along the curves of the P_A that carry them '
       '(the proof of [[lem:loc-t5-constraints]]), and such a curve, followed backwards from a point of D′, decreases '
       'λ, dλ being future timelike for g, so it stays in D′ until it meets D′ ∩ N, where the densities are the given '
       'ones.')]),
    ('CRWM2-exist',
     '𝒦_A^♯ ⊃ 𝒦_A′ stay in the neighbourhood of 𝒯̊_A on which ξ_A = 1, by continuous dependence on the field, and they '
     'avoid 𝒲\nby [[lem:loc-t5-tubes]]. ∎',
     [('and they avoid 𝒲 by [[lem:loc-t5-tubes]]. ∎', 'and so avoid 𝒲, as supp ξ_A does. ∎')]),
]


def main():
    P = json.load(open(SET, encoding='utf-8')) + json.load(open(OPT, encoding='utf-8'))
    ids = [p['id'] for p in P]
    assert len(P) == 13, len(P)
    for p in P:
        if p['id'] == 'RWM2-c':
            p['new'] = edit(p['new'], C_EDITS, p['id'])
        elif p['id'] == 'RRWM2-d':
            p['new'] = edit(p['new'], D_EDITS, p['id'])
        elif p['id'] == 'RRWM2-nonneg-b':
            p['new'] = edit(p['new'], NB_EDITS, p['id'])
    assert [p['id'] for p in P] == ids
    for pid, old, eds in ADDED:
        P.append({'id': pid, 'file': F83, 'old': old, 'new': edit(old, eds, pid)})
    # every old of an added patch must be whole lines of the text at its turn
    t = open(os.path.join(BASE0, F83), encoding='utf-8').read()
    for p in P:
        i = t.find(p['old'])
        assert i >= 0 and t.count(p['old']) == 1, p['id']
        if p['id'].startswith('CRWM2'):
            j = i + len(p['old'])
            assert (i == 0 or t[i - 1] == '\n') and t[j] == '\n', p['id'] + ': not whole lines'
        t = t.replace(p['old'], p['new'])
    json.dump(P, open(os.path.join(ROOT, 'patches.final.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'wrote {len(P)} patches:', ' '.join(p['id'] for p in P))


if __name__ == '__main__':
    main()
