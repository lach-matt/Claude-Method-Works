#!/usr/bin/env python3
"""R-WP-DN1: E4 := Ric(e3, d_x) = Ric_ux + b Ric_xx (fourth line of eq:tl5-cip-ricci), which the development never
uses. It vanishes on N1 for the true solution (contracted Bianchi along the generators, zero on S), so evaluating it
on the development's rows tests the transverse solve (g_u, W_u, Z = b_uv, b_u) independently."""
import sys, os, pickle
import sympy as sp
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn1/repro/code')
import ricci_sym as rs
G = rs.metric(); Gi = rs.inverse(G)
Gam, Ric = rs.ricci(G, Gi)
b = rs.F['b']
E4 = sp.expand(rs.to_symbols(sp.expand(Ric[(0, 2)] + b * Ric[(2, 2)])))
syms = sorted(str(s) for s in E4.free_symbols)
print('E4 terms', len(E4.args), 'symbols', syms)
print('u-derivatives', [s for s in syms if '_' in s and 'u' in s.split('_')[1]])
print('second u-derivatives present:', [s for s in syms if '_' in s and s.split('_')[1].count('u') >= 2])
pickle.dump({'E4': sp.srepr(E4)}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', 'e4.pkl'), 'wb'))
