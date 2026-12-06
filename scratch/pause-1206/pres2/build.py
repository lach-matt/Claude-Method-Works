"""P-RES2: assemble the proof file from sec.md, place.md, comp_head.md, levers.md, meas.md and the crosswalk rows."""
import re, hashlib
sec = open('sec.md').read().rstrip('\n') + '\n'
parts = [sec, open('place.md').read().rstrip('\n') + '\n', open('comp_head.md').read().rstrip('\n') + '\n',
         '\n' + open('levers.md').read().strip('\n') + '\n', '\n' + open('meas.md').read().strip('\n') + '\n']
body = ''.join(parts)
lines = body.split('\n')
def at(label):
    for i, l in enumerate(lines):
        if '{#' + label + '}' in l:
            return i + 1
    raise SystemExit('no ' + label)
P = 'paper/reader/proofs/P-RES2.md@PENDING:%d'
rows = [
 ('sec:tl5-hfphi', 'section', 'new; at the end of ch:ten-l5, after rem:tl5-hfxi-what; the residual of lem:tl5-hfxi-residual bounded in the k-orthonormal frame F^Phi = (E_+, E_-, e_x, e_1, e_2) built from its own frame: components, terms of one (q, alpha) added before |.|, chart factors at the point, one supremum, the words of one length added at the point'),
 ('lem:tl5-hfphi-frame', 'Lemma', 'F^Phi is k-orthonormal; l = (|T|/sqrt2) E_+, n = (sqrt2/|T|) E_-; rho^2 |Ric|^2 = 4|T|^-4 f_ll^2 + 2 f_ln^2 + |T|^4 f_nn^2/4 + w (4|T|^-2 f_lx^2 + |T|^2 f_nx^2) + f_xx^2 + f_11^2 + f_22^2'),
 ('eq:tl5-hfphi-identity', 'display', 'new'),
 ('lem:tl5-hfphi-residual', 'Lemma', '(a) mu^(k/2) |L^J Ric| <= G^Phi_J(V) B^Xi with G^Phi_J := sup (sum_MN (Y^Phi_MN)^2)^(1/2), Y^Phi_MN = sum_q sum_alpha z_(q,alpha) c^(q,alpha)_MN; G^Phi_J <= G_J; G^Phi_() in closed form; (b) (b)-(d) of lem:tl5-hfxi-residual with G^Phi_J and G^Phi_(j\') := sup (sum_(|J|=j\') sum_MN (Y^Phi_MN)^2)^(1/2) <= (sum G^Phi_J^2)^(1/2) <= G_(j\'); (c) B^Xi_l <= rhobar/(2 max_(|J|<=N-1) G^Phi_J(V_l)) (mu = 1) gives rho <= rhobar on D^kappa'),
 ('eq:tl5-hfphi-residual', 'display', 'new'),
 ('rem:tl5-hfphi-what', 'Remark', 'what changes: five steps (components, grouping over U, one point and one supremum, the words at one point, factor 1 for alpha_3 = 0); the J = () factors belong to the norm; the chart scales may be chosen after the certificates; the triangle inequality remains across q and alpha'),
]
cw = ['', '### Crosswalk rows', '']
for lab, kind, desc in rows:
    cw.append('    %s\t%s\tP-RES2, %s\t%s' % (lab, P % at(lab), kind, desc))
out = body.rstrip('\n') + '\n' + '\n'.join(cw) + '\n'
open('P-RES2.md', 'w').write(out)
print('P-RES2.md: %d lines, md5 %s' % (out.count('\n'), hashlib.md5(out.encode()).hexdigest()))
for lab, *_ in rows:
    print('  %-24s line %d' % (lab, at(lab)))
