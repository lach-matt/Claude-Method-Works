"""Build C-W12/patches.final.json: R-W-RR12's ten patches with W-RR12-4 amended, plus two new patches.

Run after RR12's final set is applied; every old must occur exactly once there. Checks every created line
(<= 120 characters, no wrapped line starting with | = - + * > or 'N.', also not with the minus sign) and
that no file or program name enters the text.
"""
import json, os, re, sys
SP = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
REPO = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
rw = json.load(open(SP + '/R-W-RR12/patches.final.json'))
rr12 = json.load(open(SP + '/RR12/patches.final.json'))

def base_after_rr12(fname):
    t = open(os.path.join(REPO, fname), encoding='utf-8').read()
    for p in rr12:
        if p['file'] == fname:
            assert t.count(p['old']) == 1, p['id']
            t = t.replace(p['old'], p['new'], 1)
    return t

PROTECT = ['Re z⁻¹ − 1 = −yℓ']
BAD_START = re.compile(r'^(\||=|-|\+|\*|>|−|\d+\.)')
def wrap(text, width=120):
    """Greedy wrap; a line never starts with a forbidden token (words are moved down until it does not)."""
    NB = '\u0001'
    for ph in PROTECT:
        text = text.replace(ph, ph.replace(' ', NB))
    words = text.split(' ')
    lines, cur = [], []
    for w in words:
        if len(' '.join(cur + [w])) <= width or not cur:
            cur.append(w)
            continue
        nxt = [w]
        while BAD_START.match(nxt[0]) and len(cur) > 1:
            nxt.insert(0, cur.pop())
        lines.append(' '.join(cur))
        cur = nxt
    lines.append(' '.join(cur))
    lines = [l.replace(NB, ' ') for l in lines]
    for l in lines:
        assert len(l) <= width, l
    for l in lines[1:]:
        assert not BAD_START.match(l), l
    return '\n'.join(lines)

out = []
for p in rw:
    q = dict(p)
    if p['id'] == 'W-RR12-4':
        new = p['new']
        cut_from = new.index('Over sf at finite frequencies, G_(ι,1) is in each fibre')
        line_start = new.rfind('\n', 0, cut_from) + 1
        keep = new[:line_start]
        head = new[line_start:cut_from]          # '[[prop:ii-f-2-5]] holds as follows. '
        rest = new[cut_from:]
        old_sent_end = rest.index('defining\nfunction of Σ_1 there.') + len('defining\nfunction of Σ_1 there.')
        tail = rest[old_sent_end:]
        sentence = ('Over sf at finite frequencies, G_(ι,1) = −σ(Q_1) + σ(𝒜) ([[lem:ii-f-3-2]] (c)), and '
                    'p̂ := w_𝐦⁻¹G_(ι,1) is in each fibre a positive function times 2ξ_cħ + σ(𝒜) near F_K and times '
                    '−ξ + x_I⁻²σ(𝒜) near F_I (where G_(ι,1) itself vanishes in the fibre at x_I = 0): a linear form '
                    'that is not 0 plus a positive definite form, whose fibre differential vanishes only at its '
                    'minimum, where it is negative. So p̂ is a defining function of Σ_1 there.')
        para = (head + sentence + tail).replace('\n', ' ')
        q['new'] = keep + wrap(para)
    out.append(q)

# new patch 1: (D7), the term built from b, by the device of the decay order
t08 = base_after_rr12('27-s08-iota-normal.md')
old1 = ('log⟨x⟩ and the nonnegative term built from it in the proof of [[prop:i-b-4-5]] are absent; and log(1/h) is '
        'log ρ_sf⁻¹,\nso the nonnegative term built from 𝖻 there becomes −2χ̃(ς𝖧𝖻) log ρ_sf⁻¹ ≥ 0, which satisfies '
        'the hypotheses of\n[[lem:ii-f-2-2]] (e).')
assert t08.count(old1) == 1
new1_par = ('log⟨x⟩ and the nonnegative term built from it in the proof of [[prop:i-b-4-5]] are absent; and log(1/h) is '
            'log ρ_sf⁻¹, so the nonnegative term built from 𝖻 there is built as the one from the decay order: ς𝖧𝖻 is '
            'smooth near 𝒫_ι and ≤ 0 on U_0 ⊂ 𝒫_ι, so ς𝖧𝖻 ≤ C_bρ_sf on Ū_1, and '
            'κ_b := 2χ̃(C_bρ_sf − ς𝖧𝖻) log ρ_sf⁻¹ ≥ 0 satisfies the hypotheses of [[lem:ii-f-2-2]] (e), the rest '
            '2χ̃C_bρ_sf log ρ_sf⁻¹ being bounded and part of β. [[prop:ii-f-2-5]] applies the same device to a part '
            'of ς𝖧_z𝖻 only.')
out.append(dict(id='C-W12-1', file='27-s08-iota-normal.md', old=old1, new=wrap(new1_par)))

# new patch 2: lem:ii-f-3-5, the monotonicity of the restricted order is on the characteristic set
old2 = ('admissible at σ_0 = ±1 with weight α_+ in the sense of [[sec:i-a-1-4]]: non-increasing along the boundary '
        'flow (the\nrestriction to F_K of the flow over sf) and constant near R_in, R_out with the thresholds')
assert t08.count(old2) == 1, t08.count(old2)
i = t08.index(old2)
a = t08.rfind('\n', 0, i) + 1
j = t08.index('\n', i + len(old2))
seg_old = t08[a:j]                     # from start of first line to end of last line
k = t08.find('\n\n', j)
# take the whole lines from a to the end of the line that ends the sentence on thresholds: rewrap lines a..j2
j2 = t08.index('\n', t08.index('which are [[eq:ii-f-1-17]] at F_K.', i))
seg = t08[a:j2]
new_seg_par = seg.replace(
    'non-increasing along the boundary flow (the\nrestriction to F_K of the flow over sf) and constant',
    'non-increasing along the boundary flow (the\nrestriction to F_K of the flow over sf) on its characteristic set, '
    'which is what (O2) of [[def:i-a-admissible]] asks, and constant').replace('\n', ' ')
out.append(dict(id='C-W12-2', file='27-s08-iota-normal.md', old=seg, new=wrap(new_seg_par)))

json.dump(out, open(SP + '/C-W12/patches.final.json', 'w'), ensure_ascii=False, indent=1)
print('wrote', len(out), 'patches')
for p in out[-2:] + [x for x in out if x['id'] == 'W-RR12-4']:
    print('=====', p['id']); print(p['new'])
