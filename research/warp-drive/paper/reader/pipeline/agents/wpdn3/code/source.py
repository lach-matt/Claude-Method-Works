#!/usr/bin/env python3
"""WP-DN3: Ric(g-hat) of the double-null class on XJ jets (du-series x dx-polynomial), from WP-DN1's symbolic Ricci
(ricci_sym.py, cached in ricci_full.pkl, md5-bound to ricci_sym.py's source), lambdified with exact rationals."""
import os, sys, pickle, hashlib, types
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'base'))
import sympy as sp
from flint import arb
import ricci_sym
from b7 import ArbPrinter, COMPS, DERS

PKL = os.path.join(HERE, '..', 'out', 'ricci_full.pkl')


def ricci_funcs(pkl=PKL):
    src_md5 = hashlib.md5(open(os.path.join(HERE, 'base', 'ricci_sym.py'), 'rb').read()).hexdigest()
    d = pickle.load(open(pkl, 'rb'))
    if d.get('src_md5') != src_md5:
        raise SystemExit('ricci_full.pkl not made from this ricci_sym.py')
    args = [sp.Symbol(ricci_sym.dsym(n, *dd).name) for n in ricci_sym.FN for dd in DERS]
    ex = lambda z: z.exp()
    ns = {'exp': ex, 'arb': arb, 'math': types.SimpleNamespace(exp=ex)}
    fs = {}
    for k in COMPS:
        e = sp.sympify(eval(d['comps'][str(k)], sp.__dict__))
        fs[k] = sp.lambdify(args, e, modules=[ns], printer=ArbPrinter)
    return fs


def ricci_jets(fs, flds):
    """flds: {name: (F, F_v, F_vv)} -> {comp: XJ} of Ric(g-hat)"""
    from gjets import ders
    argv = []
    for n in ricci_sym.FN:
        argv += ders(flds[n])
    return {k: fs[k](*argv) for k in COMPS}
