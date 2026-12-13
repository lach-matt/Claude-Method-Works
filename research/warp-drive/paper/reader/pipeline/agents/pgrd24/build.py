"""build.py: P-GRD24.md = sec.md + placement.md + comparison (comp1.md, comp2.md) + crosswalk rows with the line numbers of
the labels in the file itself; checks line lengths and wrapped-line starts."""
import re, hashlib
D = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pgrd24/'
F = 'paper/reader/proofs/P-GRD24.md@PENDING:'
DESC = [
 ('sec:tl5-hfpi', 'section', "new; at the end of ch:ten-l5, after rem:tl5-hfxi-what (after sec:tl5-hftheta and sec:tl5-hfxi); the first-order step through the column D^2 Psi_(JB)(dg, .) of the second derivative along the curves, in place of |dg| |D^2 Psi_(JB)|: the columns of T and the rotations are derivatives along dg, column E_1 combines (1,0) and (0,0) into the derivative of L_T Psi along dg~ = e4 + k' e3, only the couplings, residual, nonlinear terms and H keep the whole gradient, with dg^1 in place of |dg|; the leading terms enter through a third energy with k_dir; the step takes the smaller bracket point by point; k_1 -> k_gamma (Cauchy-Schwarz with the weights of the density) in every zeroth-order constant"),
 ('lem:tl5-hfpi-transport', 'Lemma', "eq:tl5-hfe-face for rank r with (u + 2r|D dg| + 2r l_gamma)|L^J A|^2 + u^-1 |D_dg L^J A|^2; at most the form of lem:tl5-hfj-forms (a); r = 2 is lem:tl5-hfj-forms (b)"),
 ('eq:tl5-hfpi-dir', 'display', "k_gamma = 1 + k'/c + k'^2 b^2 e^(2 zeta)/((c + k') Omega^2), k~_gamma = 1 + k'/c, k_(E1) = (1/c + 1/k')/(4 Omega^2), k_par = 1/((c + k') Omega^2)"),
 ('lem:tl5-hfpi-dir', 'Lemma', "(a) dg = dg^0 E_0 + dg^1 E_1 + dg^par, dg^0 = Omega (c - k')/sqrt c, dg^1 = Omega (c + k')/sqrt c, |dg^par| = k' |b| e^zeta; dg~ = e4 + k' e3 = dg^1 E_0 + dg^0 E_1; (b) |D_dg Psi|^2 <= k_gamma P_1 (attained), |D_dg~ Psi|^2 <= k~_gamma P_1, |D_(alpha E_1 + l) Psi|^2 <= (alpha^2 k_(E1) + |l|^2 k_par) P_1; (c) k_1/3 <= k_gamma <= k_1, and every statement with k_1 holds with k_gamma"),
 ('lem:tl5-hfpi-column', 'Lemma', "(a) the column of dg of the recovery: D^2 Psi(dg, E_0) = |T|^-1 y_T(dg), D^2 Psi(dg, f_j) = sum c^ab_j y_K(dg), D^2 Psi(dg, E_1) = |T|^-1 y_T(dg~) + sum y_K(v_ab) + C_(dg 1) Psi + dg^1 (f - 2 R Psi - H.D^2 Psi), sum |v_ab|^2 <= k_v; (b) |D^2 Psi(dg, .)| <= |X_gamma u| + k_X (sum z_Z^2)^(1/2) + |dg| r_sharp |Psi| + dg^1 (|f| + |H| |D^2 Psi|); (c) |X_gamma (D Phi_Z)|^2 <= k_dir sum P_1[Phi_Z]"),
 ('eq:tl5-hfpi-kdir', 'display', "k_dir = (k_T + k_R + ((k_T - k_R)^2 + 4 |T|^-2 k~_gamma k_l)^(1/2))/2, k_T = |T|^-2 (k_gamma + k~_gamma), k_R = lambda_M^-1 k_gamma + k_l, k_l = lambda_M^-1 |dg^par|^2 k_(E1) + k~_gamma tr M^-1"),
 ('eq:tl5-hfpi-column', 'display', "D^2 Psi(dg, E_0), D^2 Psi(dg, f_j), D^2 Psi(dg, E_1) through y_Z = D L_Z Psi - w_Z, dg~, v_ab and dg^1 (f - 2 R Psi - H.D^2 Psi)"),
 ('lem:tl5-hfpi-words', 'Lemma', "for a family W of n words of length b: (sum o_J^2 |D^2 Psi_(JB)(dg, .)|^2)^(1/2) <= D_gamma(W) + l_D^Pi D_g + l_J^Pi J_g + dg^1 (43n)^(1/2) T(y) mu^((b+3)/2) P_rho, D_gamma(W)^2 <= k_dir (1 - k k') eps_g; x^Pi = x^psi + s_1 (1 - x^psi)"),
 ('eq:tl5-hfpi-l', 'display', "l_D^Pi = dg^1 (43n)^(1/2) x^Pi k_1^(D,r)/(1 - x^psi); l_J^Pi = mu^(1/2)(k_X z' + |dg| r_sharp) + dg^1 a_A(W) + dg^1 (43n)^(1/2)(x^Pi (k_1^r - k_1^(D,r)) + 2 x^psi)/(1 - x^psi); D_gamma(W) = (sum o_J^2 |X_gamma (D Psi_(ZJB))|^2)^(1/2)"),
 ('lem:tl5-hfpi-c1', 'Lemma', "the first-order step with the bracket min(b_o, b_Pi), b_o = |dg|^2 (l_D k_2'^(1/2) + l_J' (k_2^j)^(1/2))^2, b_Pi = (k_dir^(1/2) + l_D^Pi k_2'^(1/2) + (l_J^Pi + |dg| (2 w')^(1/2)) (k_2^j)^(1/2))^2; C_(1,rho)^Pi with s_Pi = dg^1 where b_Pi <= b_o for every family; (a) abstract step with three energies; (b) the bounds of D Psi_B(p), the families and eq:tl5-hfr-fam with C_1^Pi; (c) each at most its index-Theta counterpart"),
 ('eq:tl5-hfpi-c1', 'display', "C_1^Pi[l_D, l_J; l_D^d, l_J^d]^2 = C_(E,0)^2 w_0^6 sup v_0^6 R^-3 ((u_1^a + 6 l_gamma)(mu^(1/2) k_2'^(1/2) + w'^(1/2) (k_2^j)^(1/2))^2 + u_1^-1 min(b_o, b_Pi))"),
 ('def:tl5-hfpi-constants', 'Definition', "constants with index Pi: those with index Theta formed with C_1^Pi(W), C_1^Pi, C_1^(Gamma,Pi), C_(1,rho)^Pi, C_1^(u,Pi)(Gamma B), C_1^(u,Pi) and with k_gamma in place of k_1 (C_S^j, C_S^(f,j), C_S^(h,j)); eta_Pi, A_Pi, B_Pi, Y_Pi, s_*^Pi"),
 ('eq:tl5-hfpi-constants', 'display', 'new'),
 ('thm:tl5-hfpi4', 'Theorem', "N = 4: thm:tl5-hftheta4 (route s) with the constants with index Pi; Y_sigma <= Y_Pi; each constant at most its index-Theta counterpart, equal with k_1 for k_gamma and b_o for the minimum; the hypotheses of thm:tl5-hftheta4 imply these"),
 ('eq:tl5-hfpi-closing4', 'display', "closing condition at N = 4: 4 eta_Pi^(-3/2)(delta_w + eta_Pi^(-1/2)(eps^Pi + eps_M^Pi))(S_F^Pi + S_M^Pi) < 1"),
 ('thm:tl5-hfpi', 'Theorem', "N >= 6: thm:tl5-hftheta (either route, either option) with the constants with index Pi; Y_sigma <= Y_Pi; each constant at most its index-Theta counterpart; the hypotheses of thm:tl5-hftheta imply these"),
 ('eq:tl5-hfpi-closing', 'display', "closing condition at N >= 6: 4 eta_Pi^(-3/2)(delta_w + eta_Pi^(-1/2) eps^Pi) S_F^Pi < 1"),
 ('rem:tl5-hfpi-what', 'Remark', 'what changes; lem:tl5-hfxi-theta holds for thm:tl5-hfpi4 and thm:tl5-hfpi with index Pi, x^Pi formed with x^(psi,Xi), and in its (c) s_Pi replaced by an s that lem:tl5-hfpi-c1 (a) allows for each s_1'),
]
body = open(D + 'sec.md').read().rstrip('\n') + '\n\n' + open(D + 'placement.md').read().rstrip('\n') + '\n\n'
for c in ('comp1.md', 'comp2.md'):
    try:
        body += open(D + c).read().rstrip('\n') + '\n\n'
    except FileNotFoundError:
        pass
L = body.split('\n')
where = {}
for i, l in enumerate(L, 1):
    for m in re.finditer(r'\{#([a-z]+:[a-z0-9\-]+)\}', l):
        where[m.group(1)] = i
assert set(where) == set(k for k, _, _ in DESC), (set(where) ^ set(k for k, _, _ in DESC))
rows = ['    %s\t%s%d\tP-GRD24, %s\t%s' % (k, F, where[k], kind, d) for k, kind, d in sorted(DESC, key=lambda t: where[t[0]])]
assert [r.split('\t')[0].strip() for r in rows] == sorted(where, key=lambda k: where[k]), 'not in chapter order'
out = body + '### Crosswalk rows\n\n' + '\n'.join(rows) + '\n'
for d in (out,):
    for r in rows:
        assert all(ord(ch) < 128 for ch in r), r[:60]
open(D + 'P-GRD24.md', 'w').write(out)
ls = out.split('\n')
bad = re.compile(r'^(\+ |- |\* |> |#|=|\|)')
for i, l in enumerate(ls, 1):
    if l.startswith('    ') and '\t' in l:
        continue
    if len(l) > 121: print('LONG', i, len(l))
    if i > 1 and ls[i - 2].strip() and bad.match(l) and not l.startswith('###') and not ls[i - 2].startswith('###') \
            and not l.startswith('- ') :
        print('BADSTART', i, l[:30])
print('P-GRD24.md', len(ls) - 1, 'lines', hashlib.md5(out.encode()).hexdigest())
