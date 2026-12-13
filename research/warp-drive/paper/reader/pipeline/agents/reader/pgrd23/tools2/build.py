#!/usr/bin/env python3
"""Compose P-GRD23.md from chapter.md and rest.md, with the crosswalk rows at the label lines."""
import re, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(D)
ch = open('chapter.md', encoding='utf-8').read().rstrip('\n').split('\n')
notes = {
 'sec:tl5-hftheta': ('section', "new; at the end of ch:ten-l5, after rem:tl5-hfpsi-what; the least factors (c^2 + k'^2)/(2 c k') and (1 + k^2 c^2)/(2 k c) of the flux of the quasilinear term, cap s_(theta,Theta) >= (2 sqrt2 + 1) s_(theta,v); a free s_1 <= min(s_flat, c_* k_m/2, s_(theta,Theta)) with x^z < 1 in place of s_1^v (the threshold 1/(2 sup k_3) and the factor 1/2 of s_0/2 dropped); x^psi in the parts with D_g and J_g of the bounds of the second derivatives"),
 'lem:tl5-hftheta-quasi': ('Lemma', "(a) 2 Omega^2 |dtau_1(b)| <= theta_1 |H| (e_o + k' e_i) and 2 Omega^2 |dtau_2(b)| <= theta_2 |H| (e_i + k e_o), attained at a point; (b) (2 sqrt2 + 1) theta_i <= the factor of lem:tl5-hf-quasilinear (b); (c) the cap s_(theta,Theta) >= (2 sqrt2 + 1) s_(theta,v), and lem:tl5-hfv-close with it"),
 'eq:tl5-hftheta-factors': ('display', "theta_1 = (c^2 + k'^2)/(2 c k'), theta_2 = (1 + k^2 c^2)/(2 k c)"),
 'eq:tl5-hftheta-identity': ('display', "(l+^2 + l-^2)^2 P(y)^2 - 8 l+^2 l-^2 (|y~|^2 |y|^2 + (y~.y)^2) = (l+ - l-)^2 (l+ + l-)^4 |y'|^4 + 4 |y'|^2 Q_1 + 4 (l+ y+ - l- y-)^2 Q_0, with Q_0, Q_1 positive semidefinite binary forms"),
 'lem:tl5-hftheta-small': ('Lemma', "the lemmas of sec:tl5-hfz to sec:tl5-hfpsi hold under s <= s_1 for every s_1 <= s_flat with x^z < 1: the hypothesis enters only through s <= s_flat, |H| <= 1/8, s <= 1, |H| <= h < 1 in the recoveries and x^z < 1 in the absorptions; x <= 1/4 serves only the comparisons"),
 'lem:tl5-hftheta-rec': ('Lemma', "the bound of the second derivatives by induction on |C| with lem:tl5-hfpsi-nl as the step: x^psi in place of x^z in its parts with D_g and J_g, X^Theta = (k_1^D D_g + (k_1^(j,mu,p) - k_1^D + 2 x^psi) J_g)/(1 - x^psi), the part with rho keeping k_2^z rho/(1 - x^z); also with k_1^(D,r), k_1^r"),
 'eq:tl5-hftheta-rec': ('display', 'X^Theta = (k_1^D D_g + (k_1^(j,mu,p) - k_1^D + 2 x^psi) J_g)/(1 - x^psi)'),
 'def:tl5-hftheta-constants': ('Definition', "constants with index Theta: those with index psi formed with s_1 in place of s_1^v (k_sharp and the numbers formed from h, the factors (1 - s_1)^-1, x^z, x^psi, x^psi_q, the term with rho of eps), and x^psi for x^z in the parts with D_g and J_g of the bounds of the second derivatives (k_A, lambda_t^mu, lambda_t^(mu,2), the denominators of l_D^psi, l_J^psi, l^psi in all forms); eta_Theta, A_Theta, B_Theta, Y_Theta, s_*^Theta"),
 'eq:tl5-hftheta-s1': ('display', "0 < s_1 <= min(s_flat, c_* k_m/2, s_(theta,Theta)), s_1 sup (5/8)(1 - s_1)^-1 k_3 < 1 (that is x^z < 1)"),
 'eq:tl5-hftheta-constants': ('display', 'new'),
 'thm:tl5-hftheta4': ('Theorem', "N = 4: thm:tl5-hfpsi4 (route s) with s_1 as in eq:tl5-hftheta-s1 and the constants with index Theta; Y_sigma <= Y_Theta; s_1^v satisfies eq:tl5-hftheta-s1 and then each constant is at most its index-psi counterpart, so the hypotheses of thm:tl5-hfpsi4 imply these"),
 'eq:tl5-hftheta-closing4': ('display', 'closing condition at N = 4: 4 eta_Theta^(-3/2)(delta_w + eta_Theta^(-1/2)(eps^Theta + eps_M^Theta))(S_F^Theta + S_M^Theta) < 1'),
 'thm:tl5-hftheta': ('Theorem', "N >= 6: thm:tl5-hfpsi (either route, either option) with s_1 as in eq:tl5-hftheta-s1 and the constants with index Theta; Y_sigma <= Y_Theta; with s_1 = s_1^v each constant is at most its index-psi counterpart, so the hypotheses of thm:tl5-hfpsi imply these"),
 'eq:tl5-hftheta-closing': ('display', 'closing condition at N >= 6: 4 eta_Theta^(-3/2)(delta_w + eta_Theta^(-1/2) eps^Theta) S_F^Theta < 1'),
 'rem:tl5-hftheta-what': ('Remark', 'what changes'),
}
found = []
for i, l in enumerate(ch, 1):
    for m in re.finditer(r'\{#([a-z]+:[a-z0-9-]+)\}', l):
        found.append((m.group(1), i))
assert [k for k, _ in found] == list(notes), [k for k, _ in found]
rows = []
for lab, ln in found:
    kind, note = notes[lab]
    r = '    %s\tpaper/reader/proofs/P-GRD23.md@PENDING:%d\tP-GRD23, %s\t%s' % (lab, ln, kind, note)
    assert all(ord(c) < 128 for c in r), lab
    rows.append(r)
rest = open('rest.md', encoding='utf-8').read()
PTR = open('ptr.txt', encoding='utf-8').read().strip('\n')
rest = rest.replace('@PTR@', PTR).replace('@PTRLEN@', str(len(PTR)))
assert rest.count('@ROWS@') == 1
rest = rest.replace('@ROWS@', '\n'.join(rows))
out = '\n'.join(ch) + '\n\n' + rest.rstrip('\n') + '\n'
open('P-GRD23.md', 'w', encoding='utf-8').write(out)
L = out.split('\n')
for lab, ln in found:
    assert '{#' + lab + '}' in L[ln - 1], lab
print('labels', len(found), 'lines', len(L) - 1, [ln for _, ln in found])
