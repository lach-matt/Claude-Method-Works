"""R-WP-Z: do C9's diff check and C11's record comparison catch the faults they exist for?  C9's logic and C11's
comparison are copied from wpz_selftest.py (e77278f0) and run on mutated copies held in memory (no file under S/wpz is
written)."""
import os, json, difflib, copy
S_ = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
def c9(a, b):
    dl = [x for x in difflib.unified_diff(a, b, lineterm='', n=0) if x[:1] in '+-' and not x.startswith(('+++', '---'))]
    rem_ = [x for x in dl if x.startswith('-')]; add_ = [x for x in dl if x.startswith('+')]
    return len(rem_) == len(add_) and all('lR = ' in x and ('Rr.log()' in x or "S['R'].log()" in x) for x in rem_) \
        and all("__import__('wz').logR(" in x for x in add_)
old = open(os.path.join(S_, 'wpf', 'pb', 'cs.py')).read().splitlines(); new = open(os.path.join(S_, 'wpz', 'wpf', 'pb', 'cs.py')).read().splitlines()
print('C9 on the real pair (cs.py):', c9(old, new))
m1 = list(new); i = [k for k, l in enumerate(m1) if 'k2p = iO2 * 50.0' in l][0]; m1[i] = m1[i].replace('50.0', '49.0')
print('C9 with a second changed line (k2p 50 -> 49) -> must be False:', c9(old, m1))
m2 = [l.replace("logR(Rr, Ut, Vt)", "logR(Rr, Vt, Ut)") for l in new]
print('C9 with the arguments swapped, logR(Rr, Vt, Ut) -> passes the diff check (C9 does not read the arguments):', c9(old, m2))
m3 = [l.replace("__import__('wz').logR(Rr, Ut, Vt)", "__import__('wz').logR(Rr, Ut, Vt) * 0 + Rr.log()") for l in new]
print('C9 with the old radius smuggled back on the same line -> passes the diff check:', c9(old, m3))
# C11
def jl(*a): return json.load(open(os.path.join(*a)))
def wpf_ok(n_, o_):
    return n_['at_W_box'] == o_['at_W_box'] and [q['cells'] for q in n_['query_levels']] == [q['cells'] for q in o_['query_levels']] and max(abs(n_['log10W'][k] - o_['log10W'][k]) for k in o_['log10W']) <= 1.1e-6
n_, o_ = jl(S_, 'wpz', 'wpf', 'out', 'wpfrun_s1_A.json'), jl(S_, 'wpf', 'out', 'wpfrun_s1_A.json')
print('C11 real 1A pair:', wpf_ok(n_, o_), ' max |dW| = %.3e' % max(abs(n_['log10W'][k] - o_['log10W'][k]) for k in o_['log10W']))
for what, f in (('W + 2e-6 in one key', lambda d: d['log10W'].__setitem__('entry_Pi1L2', d['log10W']['entry_Pi1L2'] + 2e-6)),
                ('one query level with one more cell', lambda d: d['query_levels'][1].__setitem__('cells', d['query_levels'][1]['cells'] + 1)),
                ('W cell moved by one cell width in t', lambda d: d['at_W_box'].__setitem__(1, [d['at_W_box'][1][0] + 0.0625, d['at_W_box'][1][1] + 0.0625]))):
    m = copy.deepcopy(n_); f(m); print('C11 with %s -> must be False:' % what, wpf_ok(m, o_))
for t in ('ad_wpf', 'ad_rc7cr'):
    a, b = jl(S_, 'wpz', 'wl2', 'code', 'out', 'wdv_%s.json' % t), jl(S_, 'wl2', 'code', 'out', 'wdv_%s.json' % t)
    st = [('query', a['query']['log10W'], b['query']['log10W'])] + [('ref%d' % i, x['log10W'], y['log10W']) for i, (x, y) in enumerate(zip(a['ref'], b['ref']))] + \
         [('deep', a['deep']['log10W'], b['deep']['log10W']), ('covq', a['final_covq']['log10W'], b['final_covq']['log10W'])]
    print('W-L2 %s: %s' % (t, ', '.join('%s %.9f -> %.9f (%+.2e)' % (s, y, x, x - y) for s, x, y in st)))
    print('   covers same %s, deep W box same %s, covq cells same %s' % ([r['cover'] for r in a['ref']] == [r['cover'] for r in b['ref']], a['deep']['at_W_box'] == b['deep']['at_W_box'], a['final_covq']['cells'] == b['final_covq']['cells']))
