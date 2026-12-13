"""WP-Z: the joint run's spec with each proved W replaced by its value on the (u, v) weights.
For a tag rerun here (S/wpz/wl2/code/out/wdv_<tag>.json) the new W is that run's (stage 'covq' = final_covq, 'deep query'
= deep).  For a tag not rerun, new W = W-L2's unrounded W (S/wl2/code/out/wdv_<tag>.json) + the change measured at the
same leaf on the evaluator's rates (the rates enter W only through e^(phi/2), which the weights do not touch; the leaf
map is LEAF below), or, for a leaf not run, the largest shift of the leaves run; labelled 'estimated'.  Every W is rounded up at the sixth decimal, as W-L2 does.
usage: mkspec.py OUT_SPEC.json"""
import json, math, os, sys
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
NEW, OLD = S + '/wpz/wl2/code/out', S + '/wl2/code/out'
LEAF = {'ad_wpf': 'ad_wpf', 'ad_wpf_c2p': 'ad_wpf', 'ad_wpf_V0': 'ad_wpf', 'ad_wpf_V0x': 'ad_wpf',
        'ad_rc7cr': 'ad_rc7cr', 'ad_rw1_c2p': 'ad_rc7cr',            # rw1_own (0.75, 0.2) nearest rc7cr_own (0.75, 0.17)
        'ad_wpe': 'ad_wpe', 'ad_wpe_c2p': 'ad_wpe', 'ad_wpe_V0': 'ad_wpe', 'ad_wpe_V0x': 'ad_wpe'}
STAGE = {'covq': 'final_covq', 'deep query': 'deep'}


def W(d, st):
    return float(d[STAGE[st]]['log10W'])


def up6(w):
    return math.ceil(w * 1e6 - 1e-9) / 1e6


spec = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_final.json')))
log = []
for e in spec:
    if e.get('W') is None:
        continue
    tag, st = e['W_tag'], e['W_stage']
    old = W(json.load(open(os.path.join(OLD, 'wdv_%s.json' % tag))), st)
    assert up6(old) == e['W'], (tag, st, old, e['W'])                 # the spec's W is W-L2's, rounded up
    fn = os.path.join(NEW, 'wdv_%s.json' % tag)
    if os.path.exists(fn):
        new = W(json.load(open(fn)), st); how = 'computed'
    else:
        def shift(lf):
            return W(json.load(open(os.path.join(NEW, 'wdv_%s.json' % lf))), st) - \
                W(json.load(open(os.path.join(OLD, 'wdv_%s.json' % lf))), st)
        lf = LEAF[tag]
        if os.path.exists(os.path.join(NEW, 'wdv_%s.json' % lf)):
            d_ = shift(lf); how = 'estimated (shift of %s, %+.3e)' % (lf, d_)
        else:                                            # a leaf not run: the largest shift of the leaves run (a larger W lowers the pins)
            run = [l for l in ('ad_wpf', 'ad_rc7cr') if os.path.exists(os.path.join(NEW, 'wdv_%s.json' % l))]
            d_, lf = max((shift(l), l) for l in run); how = 'estimated (largest shift of the leaves run, %s, %+.3e)' % (lf, d_)
        new = old + d_
    e['W_old'] = e['W']; e['W'] = up6(new); e['W_how'] = how; e['W_unrounded'] = new; e['W_old_unrounded'] = old
    log.append((e['name'], old, new, e['W_old'], e['W'], how))
    print('%-58s old %.9f new %.9f | rounded %.6f -> %.6f | %s' % (e['name'][:58], old, new, e['W_old'], e['W'], how))
json.dump(spec, open(sys.argv[1], 'w'), indent=1)
print('changed at the sixth decimal: %d of %d' % (sum(r[3] != r[4] for r in log), len(log)))
