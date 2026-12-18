import sympy as sp
exec(open('ricci83.py').read().split('checks = {}')[0])
def th(f, n=1): return sp.diff(f, th_, n)
th_ = th
