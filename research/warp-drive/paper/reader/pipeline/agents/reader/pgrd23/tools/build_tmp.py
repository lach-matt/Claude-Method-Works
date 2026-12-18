#!/usr/bin/env python3
"""Compose P-GRD20.md from chapter.md and rest.md, with the crosswalk rows at the label lines."""
import re
ch = open('chapter.md', encoding='utf-8').read().rstrip('\n').split('\n')
notes = {
 'sec:tl5-hfj': ('section', 'new; at the end of ch:ten-l5, after rem:tl5-hfa-what; the forms of the leaves along the curves (alpha, beta, rho functions of v, the cost 2r l_g in the coefficient of |B|^2, a weight along the curves); the parts with |Psi|^2 of both densities: on the faces Sigma_1 the whole part 2 O^2 (zb + k\' z)|Psi|^2 of e_o + k\' e_i, k_0^j = 1/(2 O^2 (zb + k\' z)), k_2^j = max(k_0^j, k_2\'); in the bulk the conversion of the terms with J_g through 2 O^2 J_g^2 <= max(1/c, n/zb) e_o + max(1, (1 - n)/z) e_i, with new factors f_2^(o,j), f_2^(i,j) of e_o and e_i where both are at most f_2^o, f_2^i; in S_F and r'),
 'lem:tl5-hfj-forms': ('Lemma', 'h_0 = alpha(v)^2 du^2 + beta(v)^2 dv^2 + rho(v)^2 g_0 along the curves, alpha, beta, rho C^1; (a) eq:tl5-hfe-face with v_0, w_0 of the form of each leaf and (u + 2r|Ddg| + 2r l_g)|L^J A|^2 + u^-1 |dg|^2 |D L^J A|^2, l_g = max(0, -alpha\'/alpha, -beta\'/beta, -rho\'/rho); (b) eq:tl5-hfa-face with u + 4|Ddg| + 4 l_g; constant forms give lem:tl5-hfa-face (a), (b)'),
 'lem:tl5-hfj-face': ('Lemma', '(a) lem:tl5-hfa-face (c) with k_0^j = 1/(2 O^2 (zb + k\' z)) and k_2^j = max(k_0^j, k_2\'); (b) with two families of forms per face (first order, zeroth order): C_1^j, C_(1,rho)^j with the v_0, w_0 of the first family, u_1^a + 6 l_g and k_2^j; C_S^j, C_S^(f,j), C_S^(h,j) with the second family, u_0^a + 4 l_g, k_0^j, k_2^j; the parts with eta_0 with the families; lem:tl5-hfa-c1 (a), (b) and lem:tl5-hfa-zero hold with them; at constant forms each is at most its counterpart with index a'),
 'lem:tl5-hfj-conv': ('Lemma', 'for a continuous n in [0, 1], A_o = max(1/c, n/zb), A_i = max(1, (1 - n)/z): 2 O^2 J_g^2 <= A_o e_o + A_i e_i; f^o = sqrt2 O A_o (1/A_o + c/A_i)^(1/2), f^i = sqrt2 O A_i (1/A_o + c/A_i)^(1/2); f_2^(o,j), f_2^(i,j) = f^o, f^i where both are at most f_2^o, f_2^i of lem:tl5-hfv-conv, else those; 2 O^2 J_g (sqrt e_o + sqrt c sqrt e_i) <= f_2^(o,j) e_o + f_2^(i,j) e_i'),
 'eq:tl5-hfj-conv': ('display', 'new'),
 'def:tl5-hfj-constants': ('Definition', 'constants with index j: the constants with index a with C_1^j(W), C_1^j, C_1^(Gamma,j), C_(1,rho)^j, C_1^(u,j)(GammaB), C_1^(u,j), C_S^j, C_S^(f,j), C_S^(h,j) in place of those with index a and f_2^(o,j), f_2^(i,j) in place of f_2^o, f_2^i in a_(o,s), b_(o,s), a_(i,s), b_(i,s); the parts with eta_0 with the families; k_rec^j, k_rec^(rho,j), k_rec^(0,j), M_j^(m), C_P^(0,j), S_F^j, r^j, eps^j; eta_j, A_j, B_j, Y_j, s_*^j'),
 'eq:tl5-hfj-constants': ('display', 'new'),
 'thm:tl5-hfj4': ('Theorem', 'N = 4: thm:tl5-hfa4 (route s) with the constants with index j; Y_sigma <= Y_j; with forms constant along the curves and the same upsilon, u_0, u_1 its hypotheses are implied by those of thm:tl5-hfa4, for every n'),
 'eq:tl5-hfj-closing4': ('display', 'closing condition at N = 4: 4 eta_j^(-3/2)(delta_w + eta_j^(-1/2)(eps^j + eps_M^j))(S_F^j + S_M^j) < 1'),
 'thm:tl5-hfj': ('Theorem', 'N >= 6: thm:tl5-hfa (either route) with the constants with index j; Y_sigma <= Y_j; with forms constant along the curves and the same upsilon, u_0, u_1 its hypotheses are implied by those of thm:tl5-hfa, for every n'),
 'eq:tl5-hfj-closing': ('display', 'closing condition at N >= 6: 4 eta_j^(-3/2)(delta_w + eta_j^(-1/2) eps^j) S_F^j < 1'),
 'rem:tl5-hfj-what': ('Remark', 'what changes'),
}
found = []
for i, l in enumerate(ch, 1):
    for m in re.finditer(r'\{#([a-z]+:[a-z0-9-]+)\}', l):
        found.append((m.group(1), i))
assert [k for k, _ in found] == list(notes), [k for k, _ in found]
rows = []
for lab, ln in found:
    kind, note = notes[lab]
    r = '    %s\tpaper/reader/proofs/P-GRD20.md@PENDING:%d\tP-GRD20, %s\t%s' % (lab, ln, kind, note)
    assert all(ord(c) < 128 for c in r), lab
    rows.append(r)
rest = open('rest_tmp.md', encoding='utf-8').read()
PTR = open('ptr.txt', encoding='utf-8').read().strip('\n')
rest = rest.replace('@PTR@', PTR).replace('@PTRLEN@', str(len(PTR)))
assert rest.count('@ROWS@') == 1
rest = rest.replace('@ROWS@', '\n'.join(rows))
out = '\n'.join(ch) + '\n\n' + rest.rstrip('\n') + '\n'
open('P-GRD20.md', 'w', encoding='utf-8').write(out)
L = out.split('\n')
for lab, ln in found:
    assert '{#' + lab + '}' in L[ln - 1], lab
print('labels', len(found), 'lines', len(L) - 1, [ln for _, ln in found])
