"""COMB27 (computed, from the records): the D_A 2 x 2 at ONE (theta, theta2, s_b, split), the combined optimum's, with
s_1 and x re-chosen in each cell: base _BF and patch alone _PF (chainR.sh, restricted grids R1 / R2), levers alone
_LSC and both _XSC (whose optima carry the same theta, theta2, s_b and split).  Same leaves as why27.py."""
import json, math
L8 = math.log10(8 * math.sqrt(2))
def lsum(a, b): return max(a, b) + math.log10(1 + 10 ** (-abs(a - b)))
def leaves(fn):
    J = json.load(open(fn)); R = J[list(J)[0]]; v = R['rule']['1|-']
    e = R['patt']['4']['%g' % v[10]]['ssup']['%g|%g' % (v[6], v[7])]['%g' % v[22]]
    sf = v[23] - L8; sm = v[24]
    return dict(f=v[1] - 1, r=v[2] - 1, sf=sf, sm=sm, ls=lsum(sf, sm), kr=e[4], gap=v[12], cvr=v[18],
                ch='th %g t2 %g sb %g sp %g x %g s1 %.3g' % (v[5], v[7], v[9], v[11], v[22], v[13]))
for s, nm in (('1', '(1, D_A)'), ('2', '(2, D_A)')):
    c = 'levelV_s%s_4_-2.0_vq_dDK_%%s.json' % s
    Y = [leaves(c % k) for k in ('BF', 'PF', 'LSC', 'XSC')]
    print(nm, 'at one (theta, theta2, s_b, split)')
    for tag, y in zip(('base', 'patch', 'levers', 'both'), Y):
        print('   %-6s f/10 %.5f rho/10 %.5f | S_F %.3f S_M %.3f log(S_F+S_M) %.3f | k_rec %.3f | gap %+.3f | cr*cvr %.3f | %s'
              % (tag, y['f'], y['r'], y['sf'], y['sm'], y['ls'], y['kr'], y['gap'], y['cvr'], y['ch']))
    B = Y[0]
    for key, sg, name in (('f', 1, 'f'), ('r', 1, 'rho'), ('ls', -1, '-log(S_F+S_M)'), ('sf', -1, '-S_F'), ('sm', -1, '-S_M'), ('kr', -1, '-k_rec')):
        g = [sg * (y[key] - B[key]) for y in Y[1:]]
        print('     gain %-14s patch %+.5f levers %+.5f both %+.5f interaction %+.5f' % (name, g[0], g[1], g[2], g[2] - g[0] - g[1]))
