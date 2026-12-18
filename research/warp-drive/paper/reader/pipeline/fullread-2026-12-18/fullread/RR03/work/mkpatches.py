import json, sys
CH = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/10-bondi.md'
FILE = 'chapters/10-bondi.md'
src = open(CH, encoding='utf-8').read()
P = []
def add(pid, old, new):
    P.append({'id': pid, 'file': FILE, 'old': old, 'new': new})

add('RR03-m1',
    'ν = Σ_{k=4}^{J−2} ς^k ν_k + E_((J−1)/2),',
    'ν = Σ_{k=4}^{J} ς^k ν_k + E_((J+1)/2),')
add('RR03-m1',
    '    ρ = Σ_{k=4}^{J−2} ς^k ρ_k + E_((J−1)/2),                                                       {#eq:bondi-shifts}',
    '    ρ = Σ_{k=4}^{J} ς^k ρ_k + E_((J+1)/2),                                                         {#eq:bondi-shifts}')
add('RR03-m1',
    'g_λ⁻¹(dů, dϑ) = r^(−2) ∂_ϑ ů + E_4 is in E_3. So ν expands as in [[eq:bondi-shifts]], the ς^(k+2) coefficient of the\n'
    'equation being −k ν_k plus known terms. In terms of the coefficients, −2 ε(dϑ) = 2 Σ_k E_k ς^(k+2) + O(ς⁸),',
    'g_λ⁻¹(dů, dϑ) = r^(−2) ∂_ϑ ů + E_4 is in E_3. Both are expanded to order ς^(J+2) with remainders in E_((J+3)/2),\n'
    'since u is expanded to order ς^J and ů to order ς^(J−2). So ν expands as in [[eq:bondi-shifts]], to order ς^J with\n'
    'remainder E_((J+1)/2), the ς^(k+2) coefficient of the equation being −k ν_k plus known terms. In terms of the\n'
    'coefficients, −2 ε(dϑ) = 2 Σ_k E_k ς^(k+2) + O(ς⁸),')
add('RR03-m1',
    'sphere plus the Jacobian of the angular shift. The remainder of ρ is algebraic in those of (i)–(ii) and of u.',
    'sphere plus the Jacobian of the angular shift. The remainder of ρ is algebraic in those of ν and u, which are in\n'
    'E_((J+1)/2), and in that of ů multiplied by O(ς³); so ρ expands to order ς^J with remainder E_((J+1)/2).')
add('RR03-m1',
    'ς = ς_B (1 + ρ)^(1/2) by four. The expansion to order ς_B^(J−2) with remainders o(ς_B^(J−2)) follows, and the\n'
    'r_B-gains',
    'ς = ς_B (1 + ρ)^(1/2) by four. The expansion to order ς_B^(J−2) with remainders o(ς_B^(J−2)) follows; for W it uses\n'
    'the expansion of ρ to order ς^J, since g^{r_B r_B} contains the dv-part r ∂_v ρ of dr_B paired with g_λ^{rv} = 1 + E_2.\n'
    'The r_B-gains')
add('RR03-n1',
    'The case m = 1 needs no hypothesis: ℓu_4 is in E_3, hence',
    'The case m = 1 needs no hypothesis: ℓu_4 is in E_(7/2), hence')
add('RR03-n2',
    '5π²/108 = 0.45693…, since',
    '5π²/108 = 0.456926…, since')
add('RR03-n2',
    'against 5π²/108 = 0.45693…, within',
    'against 5π²/108 = 0.456926…, within')

ok = True
out = src
for p in P:
    n = src.count(p['old'])
    if n != 1:
        ok = False; print('NOT UNIQUE/ABSENT', p['id'], n, repr(p['old'][:60]))
    out = out.replace(p['old'], p['new'], 1)
# line lengths of every line touched by a new text
for p in P:
    i = out.index(p['new'])
    a = out.rfind('\n', 0, i) + 1
    b = out.find('\n', i + len(p['new']))
    for ln in out[a:b].split('\n'):
        if len(ln) > 120:
            ok = False; print('LONG', p['id'], len(ln), ln)
json.dump(P, open('/tmp/claude-0/s/973586964190/scratchpad/fullread/RR03/patches.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
open('/tmp/claude-0/s/973586964190/scratchpad/fullread/RR03/work/10-bondi.patched.md', 'w', encoding='utf-8').write(out)
print('patches', len(P), 'OK' if ok else 'PROBLEM')
