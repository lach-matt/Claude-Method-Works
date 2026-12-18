import json, re, os
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
F = '83-localised-data.md'
m1_old = "every mode is gauge, that is when δ is gauge. ∎"
m1_new = ("every mode is gauge, that is when δ is gauge: on each sphere R = const the h_(R·) part and the (D̂D̂ − (1/3)γ̂Δ̂)\n"
          "parts of h|_(S³) and k|_(S³) have potentials ([[lem:loc-harmonics]] (a)), smooth by the bounds of [[lem:gd-1-2]] (d)\n"
          "with ∂_R and the rotations applied, zero on every sphere on which δ is zero, and with harmonic components, up to\n"
          "powers of R, the b, e and z of the modes. So the fields X and ψ_g n of [[lem:loc-scalar-reduction]] (a), summed over\n"
          "the modes, are smooth; minus their sum, added to the generator of (d), generates δ, vanishes beyond supp δ and is a\n"
          "constant multiple of N_s n = ξ on its inner side. ∎")
r1_old = "in the stated interval by [[thm:bg-margins]] (a). ∎"
r1_new = ("in the stated interval by [[thm:bg-margins]] (a). Elsewhere on Σ_τ0, f > 0: on the rest of region III, as R > 1.861 >\n"
          "√μ3; at the points with R_u2 < R < R_*, which lie in the packet (proof of [[prop:bg-slice]]), by [[prop:bg-rays]]; and\n"
          "for R ≥ R_*, in region I, as μ ≤ 3.6059 < R_*² ([[lem:margins-region-one]] (a), (c)). ∎")
ps = [{"id": "RR51-m1", "file": F, "old": m1_old, "new": m1_new},
      {"id": "RR51-r2-1", "file": F, "old": r1_old, "new": r1_new}]
t = open(os.path.join(P, F), encoding='utf-8').read()
labels = set()
for fn in os.listdir(P):
    labels |= set(re.findall(r'\{#([^}\s]+)\}', open(os.path.join(P, fn), encoding='utf-8').read()))
for p in ps:
    n = t.count(p['old'])
    i = t.index(p['old']); a = t.rfind('\n', 0, i) + 1; j = i + len(p['old']); b = t.find('\n', j)
    seg = t[a:i] + p['new'] + t[j:b]
    lens = [len(l) for l in seg.split('\n')]
    refs = re.findall(r'\[\[([^\]]+)\]\]', p['new'])
    bad = [r for r in refs if r not in labels]
    names = re.findall(r'\b\w+\.(py|md|json|tsv)\b|`', p['new'])
    print(p['id'], 'occ', n, 'line', t.count('\n', 0, i) + 1, 'max len', max(lens), lens, 'refs', refs, 'unresolved', bad, 'names', names)
out = '/tmp/claude-0/s/973586964190/scratchpad/fullread/R2-AC/work/patches.final.draft.json'
json.dump(ps, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
