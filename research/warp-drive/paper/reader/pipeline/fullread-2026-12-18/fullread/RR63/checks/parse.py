"""Parse the printed polynomials of 96-tables.md into sympy expressions.

Only the printed text is read; nothing is taken from any program of the repository.
"""
import re
import sympy as sp

P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md'

i, k, z, e, x, s, S, T, h = sp.symbols('i k z e x s S T h')
SYM = dict(i=i, k=k, z=z, e=e, x=x, s=s, S=S, T=T, h=h)

SUP = {'⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9'}


def lines():
    with open(P, encoding='utf-8') as f:
        return f.read().split('\n')


def to_expr(t):
    t = t.replace('−', '-').replace('·', '*')
    t = t.replace('ε₀', 'e').replace('ι', 'i').replace('κ', 'k').replace('ξ', 'z')
    # superscript runs -> **N
    t = re.sub('[⁰¹²³⁴⁵⁶⁷⁸⁹]+', lambda m: '**' + ''.join(SUP[c] for c in m.group(0)), t)
    t = t.replace(' ', '')
    # implicit multiplication
    t = re.sub(r'(?<=[0-9a-zA-Z)])(?=[a-zA-Z(])', '*', t)
    t = t.replace('**(', '**(')
    # fix '**' split by the previous rule ('k**2*x' is fine; '2**' not affected)
    return sp.sympify(t, locals=SYM, rational=True)


def block(a, b):
    """Return text of lines a..b (1-based, inclusive)."""
    L = lines()
    return '\n'.join(L[a - 1:b])
