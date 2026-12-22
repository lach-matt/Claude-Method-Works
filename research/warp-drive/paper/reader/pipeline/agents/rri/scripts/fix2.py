import json, re, sys
S = sys.argv[1]
b = json.load(open(S + '/rri/blocks.json'))
new = b[4]
reps = [
 ("θ ∈ {0, π}, or a constant 𝗋_mid < −½ for θ ∈ (0, π). It is > −½ at R_in and < −½ at R_out, so it is admissible for every h⁻¹ ≥ 0.",
  "θ ∈ {0, π}, which is > −½ at R_in and < −½ at R_out, or a constant 𝗋_mid < −½ for θ ∈ (0, π), where only the condition at R_out is asked ([[def:iv6-0-2]]); so it is admissible for every h⁻¹ ≥ 0."),
 ("by the proof of [[lem:iv4-1-6]], which does not use the value of γ_C.",
  "by the proof of [[lem:iv4-1-6]], whose part on (H1)–(H2) does not use the value of γ_C."),
 ("Let X := C_0 + 2.", "Let γ_* := C_0 + 2."),
 ("d_0 > X", "d_0 > γ_*"),
 ("[−X, X]", "[−γ_*, γ_*]"),
 ("(−X, X)", "(−γ_*, γ_*)"),
 ("which lies in ρ²Diff¹_b, map", "which lies in ρ²Diff¹_b ([[lem:s14-tf-inputs]] (i)), map"),
 ("G(0, γ) = 0, and the index of", "G(0, 1) = 0, and the index of"),
]
PROT = ["Ric(η) = 0", "h⁻¹ ≥ 0", "≥ −½", "≤ −½", "q = β", "q = 2 − γ", "{0, π}", "dim W_π", "dim π", "θ ∈ (0, π)", "λ ∈ [0, 1]", "d(π) ≥ d_0", "d(π) < d_0", "n_π(λ, γ)", "n_π(0, γ)", "G(λ, γ)", "Re ι = γ", "(1)–(2)", "[0, 1]", "(−γ_*, γ_*)", "[−γ_*, γ_*]", "G(0, ·)", "G(1, ·)"]
NB = '⁣'
def wrap_lines(text, w=114):
    for p in PROT: text = text.replace(p, p.replace(' ', NB))
    words = text.split(' ')
    out, cur = [], ''
    for wd in words:
        if not cur: cur = wd
        elif len((cur + ' ' + wd)) <= w: cur += ' ' + wd
        else: out.append(cur); cur = wd
    out.append(cur)
    return [l.replace(NB, ' ') for l in out]
paras = new.split('\n\n')
outp = []
for p in paras:
    lines = p.split('\n')
    joined = ' '.join(lines)
    j2 = joined
    for o, n in reps: j2 = j2.replace(o, n)
    if j2 == joined or p.startswith('    '):
        outp.append(p); continue
    # first line index whose text is affected: find char offset of first difference
    k = next(i for i in range(len(joined)) if i >= len(j2) or joined[i] != j2[i])
    # line containing offset k
    acc, li = 0, 0
    for li, l in enumerate(lines):
        if acc + len(l) >= k: break
        acc += len(l) + 1
    head = lines[:li]
    tail = j2[len(' '.join(head)) + (1 if head else 0):]
    outp.append('\n'.join(head + wrap_lines(tail)))
res = '\n\n'.join(outp)
bad = 0
for i, l in enumerate(res.split('\n')):
    l2 = re.sub(r'\[\[[^\]]*\]\]', 'Proposition 33.123', l)
    if len(l2) > 121 or re.match(r'(\+ |- |\* |> |#|=|\|)', l): print('BAD', i, len(l2), l); bad += 1
open(S + '/rri/new_fixed.txt', 'w', encoding='utf-8').write(res)
print(len(res.split('\n')), 'lines; bad', bad)
