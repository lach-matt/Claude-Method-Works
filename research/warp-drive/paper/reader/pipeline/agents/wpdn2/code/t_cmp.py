"""quick check: devr (3 steps, N=20) against WP-DN1's dev_n1 (same equations) at x = 0.3, h = 39/800"""
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'base'))
from fractions import Fraction as Fr
from flint import arb, ctx
import devr
t = time.process_time()
dev = devr.Dev(1, arb('0.3'), K=4)
rs, S, res = devr.run(dev, 20, steps=devr.grid()[:3], log=print)
print('devr cpu', time.process_time() - t)
for k in ['R', 'Rv', 'y0', 'Wu', 'bu']:
    print(k, [z.str(15) for z in S[k][:3]])
print('r', S['r'].str(20), 'rs', rs.str(20))
import dev_n1
dev_n1.HERE = HERE  # ricci_sym.pkl beside devr
dev_n1.load_eqs = lambda: devr.load_eqs()
E = devr.load_eqs(); funcs = dev_n1.build(E)
t = time.process_time()
R = dev_n1.Run(1, '0.3', N=20, h='0.04875', K=4, nout=1)
out = R.run(funcs, vend=str(0.5 + 3 * 0.04875))
last = out[-1]
print('dev_n1 cpu', time.process_time() - t, 'v', last['v'].str(10))
for k in ['R', 'Ru', 'Wu', 'bu']:
    print(k, [z.str(15) for z in last[k][:3]])
print('devr Ru', [(S['R'][0] * (S['y0'][0] + S['y1'][0] + S['y2'][0]) / 6).str(15)])
for st in res:
    print(st['k'], 'Bsize R', st['Bsize']['R'][0].str(5), 'qsup R', st['qsup']['R'][0].str(5), 'it', st['apriori_it'])
