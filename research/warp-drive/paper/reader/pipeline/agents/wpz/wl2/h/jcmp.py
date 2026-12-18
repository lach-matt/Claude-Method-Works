"""WP-Z: the joint run on the (u, v) weights against W-L2's (out_final.json), entry by entry.
Prints W (as used, rounded up at the sixth decimal), pins, element (2,1)'s margin rounded down at the fourth decimal as
W-L2 prints it, with and without R-PHI-C's 0.27, the unrounded f and rho, admissibility and A1, for the own split and the
fifteen splits swept.  usage: jcmp.py OUT_NEW.json [OUT_OLD.json]"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
new = json.load(open(sys.argv[1]))
old = json.load(open(sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'out_final.json')))
assert len(new) == len(old)


def dn4(m):
    return math.floor(m * 1e4 + 1e-9) / 1e4


worst = dict(dW=0.0, drho=0.0, df=0.0)
changed = []
for a, b in zip(new, old):
    assert a['name'] == b['name'] and a['row'] == b['row']
    for k in ('own_split', 'swept'):
        x, y = a[k], b[k]
        dW = a['log10W'] - b['log10W']
        drho, df = x['rho'] - y['rho'], x['f'] - y['f']
        for kk, v in (('dW', dW), ('drho', drho), ('df', df)):
            if abs(v) > abs(worst[kk]):
                worst[kk] = v
        same = (x['pin_rho_t'], x['pin_f'], x['by_eps'], x['admissible'], x['A1_at_targets'], x['F1_rows']) == \
               (y['pin_rho_t'], y['pin_f'], y['by_eps'], y['admissible'], y['A1_at_targets'], y['F1_rows'])
        m_new = (dn4(x['margin21']), dn4(x['margin21_allow'])) if 'margin21' in x else None
        m_old = (dn4(y['margin21']), dn4(y['margin21_allow'])) if 'margin21' in y else None
        if not same or m_new != m_old:
            changed.append((a['name'], k))
        if k == 'own_split':
            print('%-58s W %.6f -> %.6f | pins (%.2f, %.2f) -> (%.2f, %.2f) %s | margin %s -> %s | drho %+.2e df %+.2e | adm %s A1 %s'
                  % (a['name'][:58], b['log10W'], a['log10W'], y['pin_rho_t'], y['pin_f'], x['pin_rho_t'], x['pin_f'],
                     x['by_eps'], m_old, m_new, drho, df, x['admissible'], all(x['A1_at_targets'].values())))
print('largest change: W %+.3e, rho %+.3e, f %+.3e decades' % (worst['dW'], worst['drho'], worst['df']))
print('entries whose pins, binding, admissibility, A1, F1 or printed margins changed: %d %s' % (len(changed), changed))
