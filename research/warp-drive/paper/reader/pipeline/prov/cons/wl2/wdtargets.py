"""W-DEC: targets from a proved W by WPH's relation (FLOAT).  usage: wdtargets.py W_wpfleaf [W_rc7crleaf]
WPH (WPH.md 704-716): at the (1, D_A) rule row the record's pins (-20.47, -20.62) are met with slack (+0.0022, +0.0025) under
the closing; with W x 10^0.0499 eps_* binds and the slack is (-0.0366, -0.0363); with W x 10^0.6314 it is (-0.6181, -0.6178).
Two readings: (a) the brief's: each target falls 0.979 dec per decade of W over the record (0.618 / 0.6314);
(b) WPH's two eps_* rows: the slack falls one for one with W once eps_* binds, slack = (0.0133, 0.0136) - Delta."""
import sys, json
REC, REC_RC = 11.297089, 11.293769
def tg(W, rec, margin0):
    d = W - rec
    a = 0.618 / 0.6314
    return dict(W=W, delta=d, pins_a=(-20.47 - a * d, -20.62 - a * d), slack_b=(0.0133 - d, 0.0136 - d),
                margin_a=margin0 - a * d, margin_b=margin0 - (d - 0.0133), margin_a_allow=margin0 - a * d - 0.27,
                margin_b_allow=margin0 - (d - 0.0133) - 0.27)
W = float(sys.argv[1]); out = {'wpf_leaf': tg(W, REC, 1.26)}
if len(sys.argv) > 2: out['rc7cr_leaf'] = tg(float(sys.argv[2]), REC_RC, 0.78)
print(json.dumps(out, indent=1))
