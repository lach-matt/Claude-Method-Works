"""SCOPE-H: compare a variant record with round 24's (base/). usage: cmpH.py SEED N USTAR SUF"""
import json, sys, math
s, N, u, suf = sys.argv[1:5]
b = json.load(open('base/levelV_s%s_%s_%s_vq_dDK_w5s.json' % (s, N, u)))
v = json.load(open('levelV_s%s_%s_%s_vq_dDK%s.json' % (s, N, u, suf)))
kb = list(b.keys())[0]; b = b[kb]; v = v[list(v.keys())[0]]
def show(tag, r):
    x = r
    out = '%s mm %.4f lf %.4f lr %.4f by %d mu %g th %g t1 %.3g t2 %g r %g sb %g sp %g cl-es %.4f s1 %.3g x %g' % (tag, x[0], x[1], x[2], x[3], x[10], x[5], x[6], x[7], x[8], x[9], x[11], x[12], x[13], x[22])
    if N == '4':
        out += ' lSF %.4f lSM %.4f' % (x[23] - math.log10(8 * 2 ** 0.5), x[24])
        rf = x[29] if len(x) > 29 and isinstance(x[29], dict) else {}
        if 'SMab' in rf: out += ' SMab %s lsupW %.4f' % (' '.join('%.4f' % a_ for a_ in rf['SMab']), rf['lsupW'])
    print(out)
    if N == '4' and len(x) > 29 and isinstance(x[29], dict) and len(x[29].get('SMab', [])) == 4:
        rf = x[29]; L = math.log10; eta = x[14]; Kc = 4 * eta ** -1.5 * (1 + eta ** -0.5)
        lSF = x[23] - L(8 * 2 ** 0.5)
        def mmof(lSM):
            LC = L(0.1 / Kc) - L(10 ** lSF + 10 ** lSM); LS = LC0 - x[12]; le = min(LC, LS)
            lf = L(x[11]) + le - lcs; rt1 = x[15] + (le - le0); return min(lf, min(rt1, x[16], x[17])), LC - LS
        LC0 = L(0.1 / Kc) - L(10 ** lSF + 10 ** x[24]); le0 = min(LC0, LC0 - x[12]); lcs = L(0.5) + LC0 - x[20]
        a = mmof(x[24]); o = mmof(L(10 ** rf['SMab'][2] + 10 ** rf['SMab'][3]))
        print('   check mm at these params (new S_M) %.4f (rec %.4f); with the old S_M %.4f, closing - s_* %.4f; S_M old %.4f new %.4f' % (a[0], x[0], o[0], o[1], L(10 ** rf['SMab'][2] + 10 ** rf['SMab'][3]), x[24]))
for key in ('1|-', '0.1|-'):
    if key in b['rule'] and key in v['rule']:
        show('base %-6s' % key, b['rule'][key]); show('var  %-6s' % key, v['rule'][key])
        print('   gain %+.4f' % (v['rule'][key][0] - b['rule'][key][0]))
mu = '%g' % v['rule']['1|-'][10]
for nm, d in (('base', b), ('var', v)):
    p = d.get('patt', {}).get(N, {}).get(mu, {})
    print(nm, 'patt', {k: p[k] for k in ('CP_ratio', 'krec_over_C1', 'C1_over_2CS', 'CP_over_2CS', 'lead_frac', 'shsm') if k in p})
    rf = d.get('rf', {}).get(N, {}).get(mu, {})
    print(nm, 'rf', {k: rf[k] for k in ('CSh_over_CSl', 'CSf_over_CSl', 'CP0_over_gCSl', 'a_CSh_sup', 'a_CP0_sup', 'pt_fall_h', 'u0_med') if k in rf})
print('sh', v.get('sh'))
