#!/usr/bin/env python3
"""W-L2: the joint run's spec from the proved W runs: for each case, the lowest proved stage of a wdv_<tag>.json (first
query, REF steps, deep query, covq: each a proved bound for its own admissible choices, so the least of them is one),
rounded up at the 6th decimal (H is nondecreasing in W's effect: a larger W only lowers the pins), on the record row it
belongs to.  usage: mkspec.py OUT.json"""
import json, math, os, sys
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
OUT = S + '/wl2/code/out'
def up6(x): return math.ceil(x * 1e6 + 1e-6) / 1e6
def lowest(tag):
    fn = os.path.join(OUT, 'wdv_%s.json' % tag)
    if not os.path.exists(fn): return None, None, None
    d = json.load(open(fn))
    st = [('first query', d['query']['log10W'])] + [('REF %d' % r['step'], r['log10W']) for r in d.get('ref') or []]
    if d.get('deep'): st.append(('deep query', d['deep']['log10W']))
    if d.get('final_covq'): st.append(('covq', d['final_covq']['log10W']))
    k, v = min(st, key=lambda t: t[1])
    dp = up6(d['deep']['log10W']) if d.get('deep') else None          # the deep stage alone (the stage every rate set has)
    return up6(v), k, dp
XSC = S + '/rwph/code_fix/wph/rec/levelV_s1_4_-2.0_vq_dDK_XSC.json'
RC7 = S + '/rpflt/run/levelV_s1_4_-2.0_vq_dDK_RC7cr.json'
R1 = S + '/wpe/ev/levelV_s1_4_-2.0_vq_dDK_R1c2p.json'
B0x = S + '/wl2/ev/levelV_s1_4_-2.0_vq_dDK_WB0x.json'
R1x = S + '/wl2/ev/levelV_s1_4_-2.0_vq_dDK_WR1x.json'
RW1 = S + '/wl2/ev7/levelV_s1_4_-2.0_vq_dDK_RW1.json'
WV0 = S + '/wl2/ev/levelV_s1_4_-2.0_vq_dDK_WV0.json'      # WPE's evaluator with WPE-K's V0 (+ WL2_XROWS), as WPE-K ran it
WV0x = S + '/wl2/ev/levelV_s1_4_-2.0_vq_dDK_WV0x.json'
P = ["-20.47", "-20.62"]
cases = [  # name, record, table, row, W tag, pins
    ('present pin (XSC x .2), ev rates', XSC, 'rule_th', '1|-|0.6875|1', 'ad_wpf', P),
    ('present pin (B0 x .2), ev rates', B0x, 'rule_thx', '1|-|0.6875|1|0.2', 'ad_wpf', P),
    ('present pin (x .2), c2p rates', R1x, 'rule_thx', '1|-|0.6875|1|0.2', 'ad_wpf_c2p', P),
    ('rule row (RC7cr th .75 x .17), ev', RC7, 'rule_th', '1|-|0.75|1', 'ad_rc7cr', None),
    ('rule row (RW1: th .75 x .2), c2p', RW1, 'rule_th', '1|-|0.75|1', 'ad_rw1_c2p', None),
    ('WPE leaf (x .25), ev rates', B0x, 'rule_thx', '1|-|0.6875|1|0.25', 'ad_wpe', None),
    ('WPE leaf (R1c2p x .25), c2p', R1, 'rule_th', '1|-|0.6875|1', 'ad_wpe_c2p', None),
    ('V0 rule row = present pin leaf (x .2), V0', WV0, 'rule_th', '1|-|0.6875|1', 'ad_wpf_V0', P),
    ('WPE leaf (x .25), V0', WV0, 'rule_thx', '1|-|0.6875|1|0.25', 'ad_wpe_V0', None),
    ('V0x rule row = present pin leaf (x .2), V0x', WV0x, 'rule_th', '1|-|0.6875|1', 'ad_wpf_V0x', P),
    ('WPE leaf (x .25), V0x', WV0x, 'rule_thx', '1|-|0.6875|1|0.25', 'ad_wpe_V0x', None),
]
spec = []
for name, rec, tab, row, tag, pins in cases:
    if not os.path.exists(rec):
        print('skip (no record):', name); continue
    d = json.load(open(rec)); k0 = list(d)[0]
    if tab == 'rule_th':                         # the rule's row: of the c_r = 1 rows, the one with the largest f (field 0)
        best = max((k for k in d[k0]['rule_th'] if k.startswith('1|')), key=lambda k: d[k0]['rule_th'][k][0])
        assert best == row, (name, best, row)
    W, stage, Wd = lowest(tag)
    if W is None:
        print('skip (no W yet):', name, tag); continue
    spec.append(dict(name=name, record=rec, table=tab, row=row, W=W, W_tag=tag, W_stage=stage, pins=pins))
    if Wd is not None and Wd != W:
        spec.append(dict(name=name + ' [deep stage W]', record=rec, table=tab, row=row, W=Wd, W_tag=tag, W_stage='deep query', pins=pins))
    spec.append(dict(name=name + ' [record W]', record=rec, table=tab, row=row, W=None, pins=pins))
    print('%-40s %s %s W %.6f (%s, %s)' % (name, os.path.basename(rec), row, W, tag, stage))
json.dump(spec, open(sys.argv[1], 'w'), indent=1)
