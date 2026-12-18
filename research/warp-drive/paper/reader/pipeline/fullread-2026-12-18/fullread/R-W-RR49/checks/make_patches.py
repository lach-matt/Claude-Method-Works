"""R-W-RR49: build patches.final.json from W-RR49/patches.json.

W-RR49-1 and W-RR49-3 are kept as written. W-RR49-2 gains "and v >= 0" in the first clause and "and u >= 0" in the
second of its description of what the sum holds. RW49-m1 is new: it acts on the text that RR49-m2 writes (so it is
applied after RR49/patches.final.json), and replaces m2's condition on supp xi_A cap N_o by one on the points of
supp xi_A with u <= 0. Paragraphs that change are re-wrapped greedily at 120 characters; the re-wrap is checked to
change only line breaks (the words, in order, are compared), and no wrapped line may start with |, =, -, +, *, > or
"N.".

Run: python3 make_patches.py      (writes ../patches.final.json)
"""
import json
import re
import sys

S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
BAD_START = re.compile(r'^\s*([|=\-+*>]|\d+\.(\s|$))')


def wrap(text, width=120):
    words = text.split()
    lines, cur = [], ''
    for w in words:
        if not cur:
            cur = w
        elif len(cur) + 1 + len(w) <= width:
            cur += ' ' + w
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    # avoid a wrapped line that Markdown would misread: pull one more word down
    for k in range(1, len(lines)):
        if BAD_START.match(lines[k]):
            prev = lines[k - 1].split(' ')
            lines[k - 1] = ' '.join(prev[:-1])
            lines[k] = prev[-1] + ' ' + lines[k]
    out = '\n'.join(lines)
    assert out.split() == words
    assert all(len(l) <= width for l in out.split('\n')), [len(l) for l in out.split('\n')]
    assert not any(BAD_START.match(l) for l in out.split('\n')[1:])
    return out


def main():
    ps = json.load(open(f'{S}/W-RR49/patches.json', encoding='utf-8'))
    out = []
    for p in ps:
        p = dict(p)
        if p['id'] == 'W-RR49-2':
            flat = ' '.join(p['new'].split())
            a = ('holds only the jets at the point (0, v, ω) of N if |u| < 2η_A, at the point (u, 0, ω) of N if '
                 '|v| < 2η_A, and at (0, 0, ω) if |u|, |v| < 2η_A;')
            b = ('holds only the jets at the point (0, v, ω) of N if |u| < 2η_A and v ≥ 0, at the point (u, 0, ω) '
                 'of N if |v| < 2η_A and u ≥ 0, and at (0, 0, ω) if |u|, |v| < 2η_A;')
            assert flat.count(a) == 1, 'W-RR49-2 clause not found'
            p['new'] = wrap(flat.replace(a, b))
        out.append(p)
    # RW49-m1: on RR49-m2's text, as it stands after RR49/patches.final.json and W-RR49
    old = ('v = V_A(c, ω) of smooth G-invariant functions. Fix r_A ∈ (0, δ] and v_A > 0 such that supp ξ_A ∩ N_o ∩ '
           '{ρ_i ≤ r_A} lies\nin {v ≥ 2v_A}, as we may, supp ξ_A ∩ N being compact and disjoint from 𝒲, a '
           'neighbourhood of the corner circle S_c ∩\naxis i ([[lem:loc-t5-tubes]] and the choice of ξ_A). Then g_A '
           ':= T_o(v) − T_o(V_A(U_A(v, ω), ω_i)), ω_i a point of S³ in\naxis i, on which nothing depends by '
           'invariance, is a smooth G-invariant function on N_o ∩ {v ≥ v_A} near the axis-i')
    new_flat = ('v = V_A(c, ω) of smooth G-invariant functions. Fix r_A ∈ (0, δ] and v_A > 0 such that the points '
                'of supp ξ_A with u ≤ 0 and ρ_i ≤ r_A lie in {v ≥ 2v_A}, as we may, supp ξ_A being compact and, '
                'chosen near enough to 𝒯̊_A ∪ B_A, meeting axis i ∩ {u ≤ 0} only where v > 0, as 𝒯̊_A ∪ B_A does '
                'by (F-a) for 𝒦_A^♯. Then g_A := T_o(v) − T_o(V_A(U_A(v, ω), ω_i)), ω_i a point of S³ in axis i, '
                'on which nothing depends by invariance, is a smooth G-invariant function on N_o ∩ {v ≥ v_A} near '
                'the axis-i')
    out.append({'id': 'RW49-m1', 'file': 'research/warp-drive/paper/reader/chapters/83-localised-data.md',
                'old': old, 'new': wrap(new_flat)})
    # keep the file field as the writer's patches give it
    out[-1]['file'] = ps[0]['file']
    json.dump(out, open(f'{S}/R-W-RR49/patches.final.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in out:
        print('=====', p['id'])
        print(p['new'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
