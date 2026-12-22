#!/usr/bin/env python3
"""Compose P-GRD22.md from chapter.md and rest.md, with the crosswalk rows at the label lines."""
import re
ch = open('chapter.md', encoding='utf-8').read().rstrip('\n').split('\n')
notes = {
 'sec:tl5-hfpsi': ('section', 'new; at the end of ch:ten-l5, after rem:tl5-hfj-what; the nonlinear terms N\'_C of the recovery bounded at the orders of their factors: every factor that is not a second derivative carrying all the letters left by the background gains mu^(1/2) against mu^(-(|C|+1)/2); x^psi <= x^z in the numerators of the nonlinear parts of l_D(W), l_J(W) (all forms) and l(V); the same orders in the bounds at a point: (1 - x^psi)^-1 (option b, N >= 6) and (1 - x^psi_q)^-1 (N = 4) in front of their maxima'),
 'lem:tl5-hfpsi-count': ('Lemma', 'the exceptional monomials (a factor D^2 Psi_K, |K| = n - b) are monomials of H_1 D^2 h and H_2 D^2 h with b >= 1 and the other factors letterless; their part of c^nat_n(nu\') is c^(H)_n(nu\'), the others\' c^nat_n(nu\') - c^(H)_n(nu\'); c^(H)_n(nu\') <= nu\'^(1/2) c^(H)_n'),
 'eq:tl5-hfpsi-count': ('display', 'bbar^nat_g(k) = sum_a k!/a! g_1^(r+1) prod Lambda_(a_i); c^(H)_n = S^3_n lam lam - 1 + s_flat (S^4_n bbar_g lam lam - g_0)'),
 'lem:tl5-hfpsi-nl': ('Lemma', 'if |D^2 Psi_C\'| <= mu^(-(|C\'|+1)/2) X + omega^((|C|-|C\'|)/2) P for |C\'| < |C| (omega = 1, mu, nu by the step), then (1 - s_1^v)^-1 |N\'_C| <= x^psi mu^(-(|C|+1)/2)(2 J_g + X) + x^z P; x^psi <= x^z'),
 'eq:tl5-hfpsi-x': ('display', 'c^psi_n = mu^(1/2) c^nat_n(mu) + (1 - mu^(1/2)) c^(H)_n(mu); k_3^psi = (8/5) max(c^psi + sum mu^((|C|-|J|)/2) |Q_CJ| (c^psi + 1)); x^psi = s_1^v sup (5/8)(1 - s_1^v)^-1 k_3^psi'),
 'eq:tl5-hfpsi-nl': ('display', 'new'),
 'lem:tl5-hfpsi-point': ('Lemma', 'the bounds at a point: in the step on second derivatives at low levels the nonlinear terms are at most x^psi s_g^(m)(p) (option b, and s_P at level four), and in the argument with t of lem:tl5-hfq-theta at most t x^psi_q (a E + r R); the factors (1 - x^z)^-1 in front of the maxima become (1 - x^psi)^-1 and (1 - x^psi_q)^-1; x^psi <= x^psi_q <= x^z'),
 'def:tl5-hfpsi-constants': ('Definition', 'constants with index psi: those with index j formed with l_D^psi(W), l_J^psi(W) (x^psi in the numerators of the nonlinear parts, the denominators 1 - x^z kept) and l^psi(V), in all their forms (k_1^(D,r), k_1^r; 43^(1/2) k_Gamma/K_rec, 43^(1/2) k_Gamma^u/K_#^u; the norms of their maps); the factors (1 - x^psi_q)^-1 at N = 4 and (1 - x^psi)^-1 at N >= 6 with option (b) in front of the maxima of the bounds at a point; eta_psi, A_psi, B_psi, Y_psi, s_*^psi'),
 'eq:tl5-hfpsi-constants': ('display', 'new'),
 'thm:tl5-hfpsi4': ('Theorem', 'N = 4: thm:tl5-hfj4 (route s) with the constants with index psi; Y_sigma <= Y_psi; each constant at most its index-j counterpart, equal with x^z in place of x^psi; the hypotheses of thm:tl5-hfj4 imply these'),
 'eq:tl5-hfpsi-closing4': ('display', 'closing condition at N = 4: 4 eta_psi^(-3/2)(delta_w + eta_psi^(-1/2)(eps^psi + eps_M^psi))(S_F^psi + S_M^psi) < 1'),
 'thm:tl5-hfpsi': ('Theorem', 'N >= 6: thm:tl5-hfj (either route, either option; the factors with option b) with the constants with index psi; Y_sigma <= Y_psi; each constant at most its index-j counterpart; the hypotheses of thm:tl5-hfj imply these'),
 'eq:tl5-hfpsi-closing': ('display', 'closing condition at N >= 6: 4 eta_psi^(-3/2)(delta_w + eta_psi^(-1/2) eps^psi) S_F^psi < 1'),
 'rem:tl5-hfpsi-what': ('Remark', 'what changes'),
}
found = []
for i, l in enumerate(ch, 1):
    for m in re.finditer(r'\{#([a-z]+:[a-z0-9-]+)\}', l):
        found.append((m.group(1), i))
assert [k for k, _ in found] == list(notes), [k for k, _ in found]
rows = []
for lab, ln in found:
    kind, note = notes[lab]
    r = '    %s\tpaper/reader/proofs/P-GRD22.md@PENDING:%d\tP-GRD22, %s\t%s' % (lab, ln, kind, note)
    assert all(ord(c) < 128 for c in r), lab
    rows.append(r)
rest = open('rest.md', encoding='utf-8').read()
PTR = open('ptr.txt', encoding='utf-8').read().strip('\n')
rest = rest.replace('@PTR@', PTR).replace('@PTRLEN@', str(len(PTR)))
assert rest.count('@ROWS@') == 1
rest = rest.replace('@ROWS@', '\n'.join(rows))
out = '\n'.join(ch) + '\n\n' + rest.rstrip('\n') + '\n'
open('P-GRD22.md', 'w', encoding='utf-8').write(out)
L = out.split('\n')
for lab, ln in found:
    assert '{#' + lab + '}' in L[ln - 1], lab
print('labels', len(found), 'lines', len(L) - 1, [ln for _, ln in found])
