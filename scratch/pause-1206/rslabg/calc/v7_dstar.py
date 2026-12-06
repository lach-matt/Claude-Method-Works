"""R-SLAB-G: the (1, D*) table of the review's section 7 from validate_r2's json (K = 50, all leaves) and validate_r3's
(SW, K = 50, 200, 800, line depths 0 and 3 on the fixed code).  usage: v7_dstar.py R2JSON R3JSON"""
import json, sys, math
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2]))
E = a['E']; lg = math.log10
B50 = a['B']['tau|50']; R3 = b['B']
f = lambda x: '%+.4f' % x
rows = [('𝔯_w, coefficient of ϱ (Rrho)', 'Rrho', 'Rrho', None), ('𝔯_w, coefficient of η₀ (R0)', 'R0', 'R0', None),
        ('𝔯_M, coefficient of ϱ (rMr)', 'rMr', None, None), ('𝔯_M, coefficient of η₀ (rM0)', 'rM0', None, None), ('ε_M/(ϱη₀) (eMc)', 'eMc', None, None),
        ('𝒮₀[s_N[2R̂ic]] per unit f (conv_s), weight 1', 'conv_s', 'conv_s', 'conv_s_d3'), ('the same with e^(−φ), the text\'s 𝒮', 'conv_s', 'conv_s_w', 'conv_s_w_d3'),
        ('𝒮₀ of ε\'s ϱ part (conv_r), weight 1', 'conv_r', 'conv_r', 'conv_r_d3'), ('the same with e^(−φ)', 'conv_r', 'conv_r_w', 'conv_r_w_d3')]
print('| leaf | E (log₁₀) | E′ − E | B(50) − E | B(200) − E | B(800) − E | depth 3, fixed code: K = 50 / 200 / 800 |')
print('|---|---|---|---|---|---|---|')
for nm, e, k3, d3 in rows:
    first = '_w' not in (k3 or '')
    b50 = B50[k3 if k3 else e]
    c = [f(lg(b50 / E[e]))]
    for K in (200, 800):
        c.append(f(lg(R3['tau|%d' % K][k3] / E[e])) if k3 and ('tau|%d' % K) in R3 else '')
    dd = ' / '.join(f(lg(R3['tau|%d' % K][d3] / E[e])) for K in (50, 200, 800) if d3 and ('tau|%d' % K) in R3) if d3 else ''
    print('| %s | %s | %s | %s | %s |' % (nm, '%.4f' % lg(E[e]) if first else '', '0' if first else '', ' | '.join(c), dd))
for K in (50, 200, 800):
    k = 'tau|%d' % K
    if k in R3:
        r = R3[k]
        print(K, 'rw split/text at record', r.get('rw_split_at_record'), r.get('rw_text_at_record'), 't_rw', r.get('t_rw'), 't_S', r.get('t_S'), 'cells', r.get('cells'))
