# K3-DEC: the K3 floor tables (PF_K3T format) for the scenarios priced with R-PREFLIGHT's RC7cr setting, and each
# scenario's x levels (G0L_XL): RC7cr's 40 levels, plus 0.01-step windows of +-0.05 around each front row's x moved by
# the K3 ratio of its theta (as mk6r.py moves the rule row's), plus xcap(theta) = cap K3 0.625/(1 - cap) when < 0.95.
# The coarse set below replaces RC7cr's 40 levels (thinned).  Reads L_1A.json (PREFLIGHT's L table, read only) and k3table_cover.json (this directory); writes eval/K3_<sc>.json and
# eval/XL_<sc>.txt.  Scenarios:
#   A     retol 0.08: max(1.08 L, cover x 1.08 L / cover(11/16, 1e-4))  (estimated; the binding leaf's letter mix kept)
#   T25   retol 0.25: the same with 1.25                                    (estimated)
#   Blow  'thr' as read now: the cover of the leaves 'thr' never refines     (computed; a floor of what thr leaves)
#   Bhigh 'thr' worst case: cover x 21,332.0333 / cover(11/16, 1e-4)         (estimated; a seam child just under thr)
import json, math, sys
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
L = json.load(open(S + '/pflt/k3scan/L_1A.json'))['table']
C = json.load(open(S + '/k3dec/k3table_cover.json'))['table']
LREF = 3791.25; THR = 21332.0333; C0 = C['0.6875|0.0001']
RC7CR = [0, 0.005, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.1, 0.12, 0.14, 0.17, 0.2, 0.25, 0.26, 0.27, 0.28, 0.29, 0.3,
         0.31, 0.32, 0.33, 0.34, 0.35, 0.4, 0.45, 0.5, 0.534669388, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95]
COARSE = [0, 0.005, 0.01, 0.02, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95]
# (after the 02:21 incident, to shorten each run: RC7cr's 40 levels thinned to this coarse set; the windows below carry the
#  0.01 steps where each front row's x moves.  RC7cr's own rows at 0.17 and 0.25-0.35 are inside the A windows.)
ROWS = [('rule', 0.75, 0.17), ('same-floor', 0.625, 0.35), ('floor-0.05', 0.625, 0.34), ('floor-0.10', 0.6875, 0.25)]
CAP = 0.00022499683598199398          # min(2 sbh, cK, capv) of RC7cr's rows at s_b 3e-4 (read from its JSON)
def scen(name):
    t = {}
    for k in L:
        if name in ('A', 'T25'):
            f = 1.08 if name == 'A' else 1.25
            t[k] = max(f * L[k], C[k] * f * LREF / C0)
        elif name == 'Blow':
            t[k] = C[k]
        elif name == 'Bhigh':
            t[k] = C[k] * THR / C0
    return t
rep = {}
for sc in ('A', 'T25', 'Blow', 'Bhigh'):
    t = scen(sc)
    json.dump(dict(case='1A', mu=1e-05, scenario=sc, table=t), open(S + '/k3dec/eval/K3_%s.json' % sc, 'w'), indent=1)
    xl = set(COARSE); r_ = {}
    for th in (0.625, 0.6875, 0.75):
        key = '%g|%g' % (th, 3e-4); s = t[key] / L[key]
        xc = CAP * t[key] * 0.625 / (1 - CAP)
        if xc < 0.95: xl.add(math.ceil(xc * 1e9) / 1e9)
        r_[th] = dict(K3=t[key], L=L[key], ratio=s, xcap=xc)
    for nm, th, x in ROWS:
        s = r_[th]["ratio"]; lo, hi = min(0.90, max(0.0, x * s - 0.05)), min(0.95, x * s + 0.05)   # past 0.95: the top window 0.90-0.95
        v = math.floor(lo * 100) / 100
        while v < hi + 1e-9:
            if min(abs(v - l_) for l_ in xl) > 1e-8: xl.add(round(v, 6))
            v += 0.01
        r_[nm] = dict(x=x, x_moved=x * s)
    xl = sorted(l for l in xl if 0 <= l < 1)
    open(S + '/k3dec/eval/XL_%s.txt' % sc, 'w').write(','.join(repr(l) for l in xl))
    rep[sc] = dict(rows=r_, nlevels=len(xl))
    print('%-5s levels %d' % (sc, len(xl)))
    for th in (0.625, 0.6875, 0.75):
        q = r_[th]; print('   theta %-6g K3 %10.2f  L %8.2f  ratio %.3f  xcap %s' % (th, q['K3'], q['L'], q['ratio'], '%.4f' % q['xcap'] if q['xcap'] < 0.95 else '>0.95 (none)'))
    for nm, th, x in ROWS:
        print('   %-10s theta %-6g x %.2f -> %.3f' % (nm, th, x, r_[nm]['x_moved']))
json.dump(rep, open(S + '/k3dec/eval/tables_rep.json', 'w'), indent=1)
