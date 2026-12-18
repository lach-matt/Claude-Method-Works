import re
body = open('body_appendix.md', encoding='utf-8').read().split('\n')
place = open('placement.md', encoding='utf-8').read().rstrip('\n')
orig = open('/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-APPC.md', encoding='utf-8').read()
old_labels = set(m.group(0)[2:-1] for m in re.finditer(r'\{#[a-z]+:[a-z0-9\-]+\}', orig))
KIND = {'app': 'appendix', 'sec': 'section', 'eq': 'display', 'def': 'Definition', 'lem': 'Lemma', 'rem': 'Remark',
        'prop': 'Proposition', 'thm': 'Theorem', 'cor': 'Corollary'}
CHANGED = {
 'app:approximant': 'Appendix C revised: the approximant defined by a rule, no printed tables (author 2026-11-27); S-RULE',
 'eq:appc-regions': 'D_A and D*; cases (1, D_A), (2, D*), (1, D*)',
 'sec:appc-definition': 'retitled "The approximant"',
 'def:appc-layout': 'inner nine tenths except at u = -10 and v = 1/2 (layout B)',
 'def:appc-layouts': 'layout B: first boxes begin at xi = -1821/200 and v = 1/2',
 'def:appc-approximant': 'integers given by the rule of sec:appc-rule',
 'lem:appc-approximant': 'unchanged in substance',
 'rem:appc-contact': 'rule stated for kappa = 4',
 'eq:appc-sums': 'moved to sec:appc-digest: the exact block checks',
 'sec:appc-exact': 'retitled (no printed coefficients)',
 'sec:appc-outcomes': 'targets rho_t and f per case (G0h rule targets / 10); outcomes pending',
 'eq:appc-certificate': 'unchanged; certificate numbers stated rounded upward',
}
NEW = {
 'sec:appc-rule': 'new; S-RULE 3.1-3.8',
 'sec:appc-arith': 'new', 'def:appc-arith': 'B = 320 fixed point, floor rounding, exact dot products, order conventions',
 'eq:appc-arith': 'the operations of the rule',
 'sec:appc-functions': 'new', 'def:appc-functions': 'exp, sin, cos, log, pi, c(j,n), sinh, cosh, constants a, xi0, lambda',
 'sec:appc-nodes': 'new', 'def:appc-nodes': 'Lobatto, Radau, angular nodes; Q, D, W, V, QQ, D1, D2, DCT matrices',
 'eq:appc-matrices': 'integration and differentiation matrices as floors of exact rationals',
 'sec:appc-rule-seed': 'new', 'def:appc-rule-seed': 'seed at a point: bisection and Newton on G(R) = H',
 'eq:appc-rule-seed': 'seed values R_s, its derivatives, Omega_s^2, d_vW_s, u_xi',
 'sec:appc-grid': 'new', 'def:appc-grid': 'cells, breakpoints, segments, nodes, eps powers',
 'sec:appc-rule-data': 'new', 'def:appc-rule-data': 'cone data in G-form; Raychaudhuri sweeps for G_R',
 'eq:appc-rule-cone': 'G_m, G_n, m_3, n_3, shear sigma_6', 'eq:appc-rule-ray': 'one Raychaudhuri sweep',
 'sec:appc-cells': 'new', 'def:appc-cell': 'boundary term, jets, right-hand side, map, edges',
 'eq:appc-rule-d': 'the D-quantities', 'eq:appc-rhs': 'the right-hand side as a sequence of 236 definitions',
 'eq:appc-rule-int': 'Goursat integration (row 0 with W, V; rows >= 1 with Q, QQ)',
 'rem:appc-rhs-origin': 'the sequence is the axis-regular evolution system (pending identity); not used',
 'sec:appc-iteration': 'new', 'def:appc-iteration': 'defect correction: outer defect steps in B = 320, inner linearised sweeps in binary64', 'def:appc-short': 'binary64 arithmetic: rounding to nearest even, ordered sums', 'eq:appc-short': 'the operations of the short arithmetic',
 'sec:appc-segments': 'new', 'def:appc-resample': 'Chebyshev resampling in x between segments',
 'def:appc-handoff': 'hand-off state of a segment and its canonical string', 'rem:appc-segments': 'why segments',
 'sec:appc-rule-output': 'new', 'def:appc-element-values': 'element nodes, cell of a node, interpolation, DCT, z',
 'eq:appc-rule-z': 'coefficients and the integers z',
 'sec:appc-parameters': 'new; parameters provisional (pending)',
 'sec:appc-rule-properties': 'new', 'rem:appc-rule-defined': 'where the rule is defined',
 'rem:appc-rule': 'order-free, integer-only; zero data give zero', 'rem:appc-picard': 'plain Picard as an alternative rule',
 'sec:appc-digest': 'new; replaces sec:appc-format', 'def:appc-canonical': 'canonical ASCII string of a block and a case',
 'def:appc-digest': 'SHA-256 digests; block sums', 'rem:appc-digest': 'what the digest and the sums check',
 'sec:appc-spot': 'new; replaces sec:appc-specimen: constants entered, per-case slots pending',
}
rows = []
for i, ln in enumerate(body, 1):
    for m in re.finditer(r'\{#([a-z]+):([a-z0-9\-]+)\}', ln):
        lab = m.group(1) + ':' + m.group(2)
        kind = KIND[m.group(1)]
        if lab in NEW: note = NEW[lab]
        elif lab in CHANGED: note = CHANGED[lab]
        elif lab in old_labels: note = 'kept from P-APPC'
        else: note = 'new'
        rows.append('    %s\tpaper/reader/proofs/P-APPC2.md@PENDING:%d\tP-APPC2, %s\t%s' % (lab, i, kind, note))
cw = '''### Crosswalk rows

Rows for the crosswalk of the appendix, in its four columns, separated by tabs, in order. They replace the rows of the
draft; the draft's rows for sec:appc-format, eq:appc-linecheck, lem:appc-checks and sec:appc-specimen are dropped.

''' + '\n'.join(rows)
dropped = old_labels - set(r.split('\t')[0].strip() for r in rows)
print('labels', len(rows), 'dropped from P-APPC:', sorted(dropped))
open('P-APPC2.md', 'w', encoding='utf-8').write('\n'.join(body).rstrip('\n') + '\n\n' + place + '\n\n' + cw + '\n')
