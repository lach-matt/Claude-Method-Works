"""fill placeholders in the report parts from the JSON outputs and build the u* sweep table (computed numbers only)"""
import json, re, numpy as np
fa = json.load(open('final_appD_appC_R528_264_40_48.npz.json'))
fs = json.load(open('final_seedD.json'))
mp = json.load(open('mu_pi.json'))
ma = {}
for f in ('mu_appD_appC_R528_264_40_48.npz.json',):
    try:
        ma.update(json.load(open(f)))
    except Exception:
        pass
import glob
for f in glob.glob('mu_appD_appC_R528_264_40_48.npz__*.json'):
    ma.update(json.load(open(f)))

def mu_row(m):
    b = m['best_F3sqG']; bw = m['best_Mw']; s = m['same_level']
    return dict(L3=b[3], mu=b[0], FG=b[5], M1=b[6], Mw=bw[7], muw=bw[0], L3s=s[3], FGs=s[5], M1s=s[6], Mws=s[7])

def fmtmu(mu):
    e = int(round(np.log10(mu)))
    return '10^%d' % e

rep = {}
# Pi u* = -2
r = mu_row(mp['-2.00']); rep.update(P2L3='%.2f' % r['L3'], P2mu=fmtmu(r['mu']), P2FG='%.2f' % r['FG'], P2M1='%.2f' % r['M1'], P2Mw='%.2f' % r['Mw'])
sweep = []
for k in ('-2.00', '-1.50', '-1.30', '-1.20', '-1.10'):
    a = fa[k]; s = fs[k]
    row = dict(u=k, sV=s['V']['log10F2'], sFG=s['closing']['log10_F3sqG'], sM1=np.log10(s['closing']['M1']), sMw=np.log10(s['closing']['Mw']),
               aV=a['V']['log10F2'], aL3s=a['L3']['log10F2'], G=a['G']['G'])
    if k in ma:
        r = mu_row(ma[k]); row.update(aL3=r['L3'], mu=r['mu'], aFG=r['FG'], aM1=r['M1'], aMw=r['Mw'], aFGs=r['FGs'], aMws=r['Mws'], aM1s=r['M1s'])
    sweep.append(row)
    if k == '-2.00' and 'aL3' in row:
        rep.update(A2L3='%.2f' % row['aL3'], A2mu=fmtmu(row['mu']), A2FG='%.2f' % row['aFG'], A2M1='%.2f' % row['aM1'], A2Mw='%.2f' % row['aMw'])
    if k == '-1.10':
        rep.update(D1V='%.2f' % row['aV'], D1L3s='%.2f' % row['aL3s'], D1G='%.1f × 10³' % (row['G'] / 1e3),
                   CSD='%.1f' % a['G']['CSmax'], SNLD='%.1f' % a['G']['SNL'], GD='%.1f × 10³' % (a['G']['G'] / 1e3))
        if 'aL3' in row:
            rep.update(D1L3='%.2f' % row['aL3'], D1mu=fmtmu(row['mu']), D1FG='%.2f' % row['aFG'], D1M1='%.2f' % row['aM1'], D1Mw='%.2f' % row['aMw'])
            for tag, f in (('d', 1e-12), ('dd', 1e-20), ('qd', 1e-30), ('qd2', 1e-35)):
                eps = 2e3 * f * 2
                rep['X1' + tag] = '10^%.1f' % (row['aM1'] + np.log10(1.5 * eps))
                rep['Xw' + tag] = '10^%.1f' % (row['aMw'] + np.log10(1.5 * eps))
# extra derived placeholders
try:
    r2 = [r for r in sweep if r['u'] == '-2.00'][0]; r1 = [r for r in sweep if r['u'] == '-1.10'][0]
    rep['A2X1dd'] = '%.1f' % (r2['aM1'] + np.log10(6e3 * 1e-20))
    rep['A2fw'] = '%.1f' % (r2['aMw'] + 3.78)
    rep['D1X'] = '%.1f' % (r1['aFG'] - r1['aL3s'] - np.log10(r1['G']))
    rep['D1FGs'] = '%.2f' % (r1['aL3s'] + np.log10(r1['G']))
    us = np.array([float(r['u']) for r in sweep]); fg = np.array([r['aFG'] for r in sweep])
    o = np.argsort(us); us, fg = us[o], fg[o]
    rep['ULINE'] = '%.2f' % (np.interp(25.0, fg, us) if fg.min() < 25 < fg.max() else float('nan'))
except Exception as e:
    print('extra placeholders failed:', e)
json.dump(dict(rep=rep, sweep=sweep), open('report_numbers.json', 'w'), indent=1, default=float)
lines = ['| u\\* | seed: log₁₀F₃² | seed: log₁₀F₃²G | approx: L0 | approx: L3 same | approx: L3 (μ\\*) | μ\\* | approx: log₁₀F₃²G | log₁₀M₁ | log₁₀M_w | same-level floor: log₁₀F₃²G |',
         '|---|---|---|---|---|---|---|---|---|---|---|']
for r in sweep:
    lines.append('| %s | %.2f | %.2f | %.2f | %.2f | %s | %s | %s | %s | %s | %s |' % (
        r['u'], r['sV'], r['sFG'], r['aV'], r['aL3s'], ('%.2f' % r['aL3']) if 'aL3' in r else '—', fmtmu(r['mu']) if 'mu' in r else '—',
        ('**%.2f**' % r['aFG']) if 'aFG' in r else '—', ('%.2f' % r['aM1']) if 'aM1' in r else '—', ('%.2f' % r['aMw']) if 'aMw' in r else '—',
        ('%.2f' % r['aFGs']) if 'aFGs' in r else '—'))
open('sweep_table.md', 'w').write('\n'.join(lines) + '\n')
for fn in ('part_eval.md', 'part_lower.md', 'part_head.md'):
    s = open(fn).read()
    for k, v in rep.items():
        s = s.replace('{{%s}}' % k, v)
    open(fn.replace('part_', 'filled_'), 'w').write(s)
print(json.dumps(rep, indent=0)); print(open('sweep_table.md').read())
