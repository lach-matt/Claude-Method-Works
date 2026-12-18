"""Build C-NS04/patches.final.json from R-W-NS04's set: R-W-NS04-3's new amended (C-NS04-2), C-NS04-1 added.
Checks: new lines <= 120 code points, no wrapped line starting with a forbidden mark, old unique in the
repository chapter. Writes only under the C-NS04 directory."""
import json, re, sys
S = '/tmp/claude-0/s/973586964190/scratchpad'
R = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
src = json.load(open(S + '/fullread/R-W-NS04/patches.final.json'))
out = []
for p in src:
    p = dict(p)
    if p['id'] == 'R-W-NS04-3':
        assert p['old'] == ('with ±𝖧𝗌 ≤ 0 on ∂Σ^± over it. Admissible order functions are slab\n'
                            'orders on the r-slabs inside Ω_*, by [[prop:ii-c-5-1]] (2); so are constants.')
        p['new'] = ('with ±𝖧𝗌 ≤ 0 on ∂Σ^± over it and near its initial\n'
                    'faces, across which the backward curves of [[lem:ii-e-5-3]] leave it. Admissible order functions are slab orders on\n'
                    'the r-slabs, by [[prop:ii-c-5-1]] (2) over Ω_* and by *The order on the extension region* in [[sec:ii-e-3-2]] over\n'
                    '{t_* ≥ 1/2} outside Ω_*; so are constants.')
    out.append(p)
    if p['id'] == 'R-W-NS04-1':
        old1 = ('(the last paragraph of the\n'
                'proof of [[prop:ii-a1-5-3]]). By [[lem:ii-a1-5-1]] (c) that curve stays close to γ_(α_i), and the sets on which its\n'
                'b_0^((j)) are elliptic contain fixed neighbourhoods of γ_(α_i)([0, t′_(α_i)]); a B_(α_i) microsupported in these serves')
        new1 = ('(the paragraph on the\n'
                'uniformity in the proof of [[prop:ii-a1-5-3]], and under the second form of (B) the last paragraph of that proof). By\n'
                '[[lem:ii-a1-5-1]] (c) that curve stays close to γ_(α_i), and the sets on which its b_0^((j)) are elliptic contain fixed\n'
                'neighbourhoods of γ_(α_i)([0, t′_(α_i)]); a B_(α_i) microsupported in these serves')
        out.append({'id': 'C-NS04-1', 'file': '23-s04-compactified.md', 'old': old1, 'new': new1})
bad = 0
FORBID = re.compile(r'^(\||=|-|\+|\*|>|\d+\.)')
for p in out:
    t = open(f"{R}/{p['file']}", encoding='utf-8').read()
    n = t.count(p['old'])
    # the line the old starts on, with its prefix, so the first new line is measured whole
    i = t.find(p['old']); pre = t[t.rfind('\n', 0, i) + 1:i] if i >= 0 else ''
    j = i + len(p['old']); post = t[j:t.find('\n', j)] if i >= 0 else ''
    lines = (pre + p['new'] + post).split('\n')
    longl = [len(l) for l in lines if len(l) > 120]
    starts = [b[:12] for a, b in zip(lines, lines[1:]) if a.strip() and not a.startswith('    ') and FORBID.match(b)]
    flag = 'OK' if (n == 1 and not longl and not starts) else 'BAD'
    bad += flag == 'BAD'
    print(f"{flag}\t{p['id']}\t{p['file']}\tocc_repo={n}\tmaxlen={max(len(l) for l in lines)}\tlong={longl}\tforbidden_starts={starts}")
json.dump(out, open(S + '/fullread/C-NS04/patches.final.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('patches', len(out), 'bad', bad)
sys.exit(1 if bad else 0)
