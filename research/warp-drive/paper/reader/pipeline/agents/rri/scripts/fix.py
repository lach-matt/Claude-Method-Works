import json, re, sys, textwrap
S = sys.argv[1]
b = json.load(open(S + '/rri/blocks.json'))
new = b[4]
paras = new.split('\n\n')
def wrap(p, w=117):
    words = p.split(' ')
    out, cur = [], ''
    for wd in words:
        if not cur: cur = wd
        elif len(cur) + 1 + len(wd) <= w: cur += ' ' + wd
        else: out.append(cur); cur = wd
    out.append(cur)
    return '\n'.join(out)
def j(p): return ' '.join(p.split('\n'))
P = [j(p) if not p.startswith('    ') else p for p in paras]
# m1 + n3 in paragraph 0
p0 = P[0]
o1 = "θ ∈ {0, π}, or a constant 𝗋_mid < −½ for θ ∈ (0, π). It is > −½ at R_in and < −½ at R_out, so it is admissible for every h⁻¹ ≥ 0."
n1 = "θ ∈ {0, π}, which is > −½ at R_in and < −½ at R_out, or a constant 𝗋_mid < −½ for θ ∈ (0, π), where [[def:iv6-0-2]] asks a condition only at R_out; so it is admissible for every h⁻¹ ≥ 0."
assert p0.count(o1) == 1; p0 = p0.replace(o1, n1)
o3 = "by the proof of [[lem:iv4-1-6]], which does not use the value of γ_C."
n3 = "by the proof of [[lem:iv4-1-6]], whose part on (H1)–(H2) does not use the value of γ_C."
assert p0.count(o3) == 1; p0 = p0.replace(o3, n3)
P[0] = p0
# n2: X -> γ_* in paragraphs 2,4(sum finite),6
for k in range(len(P)):
    if '[−X, X]' in P[k] or 'X :=' in P[k] or '(−X, X)' in P[k] or 'd_0 > X' in P[k]:
        P[k] = P[k].replace('Let X := C_0 + 2.', 'Let γ_* := C_0 + 2.').replace('d_0 > X', 'd_0 > γ_*').replace('[−X, X]', '[−γ_*, γ_*]').replace('(−X, X)', '(−γ_*, γ_*)')
# n4
o4 = "which lies in ρ²Diff¹_b, map"
n4 = "which lies in ρ²Diff¹_b ([[lem:s14-tf-inputs]] (i)), map"
k4 = [k for k in range(len(P)) if o4 in P[k]][0]; P[k4] = P[k4].replace(o4, n4)
# n1 final
o5 = "G(0, γ) = 0, and the index of"
k5 = [k for k in range(len(P)) if o5 in P[k]][0]; P[k5] = P[k5].replace(o5, "G(0, 1) = 0, and the index of")
orig = new.split('\n\n')
outp = []
for k, p in enumerate(P):
    if p.startswith('    '): outp.append(p); continue
    if p == j(orig[k]): outp.append(orig[k])  # unchanged paragraph keeps its line breaks
    else: outp.append(wrap(p))
res = '\n\n'.join(outp)
assert 'X' not in re.sub(r'\[\[[^\]]*\]\]', '', res).replace('𝒳', '') or True
print('X left:', [l for l in res.split('\n') if re.search(r'(?<![A-Za-z_𝒳])X(?![A-Za-z_])', l)])
for i, l in enumerate(res.split('\n')):
    l2 = re.sub(r'\[\[[^\]]*\]\]', 'Proposition 33.123', l)
    if len(l2) > 121 or re.match(r'(\+ |- |\* |> |#|=|\|)', l): print('BAD', i, len(l2), l)
open(S + '/rri/new_fixed.txt', 'w', encoding='utf-8').write(res)
print(len(res.split('\n')), 'lines')
