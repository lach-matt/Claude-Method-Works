"""R-W-L2: every stage of every W-L2 run record, exact, with up6 and the least stage"""
import json, math, os, sys
OUT = sys.argv[1]
def up6(x): return math.ceil(x * 1e6 + 1e-6) / 1e6
for tag in sys.argv[2:]:
    d = json.load(open(os.path.join(OUT, 'wdv_%s.json' % tag)))
    st = [('first', d['query']['log10W'])]
    st += [('REF%d' % r['step'], r['log10W']) for r in d.get('ref') or []]
    if d.get('deep'): st.append(('deep', d['deep']['log10W']))
    if d.get('final_covq'): st.append(('covq', d['final_covq']['log10W']))
    k, v = min(st, key=lambda t: t[1])
    print(tag, ' '.join('%s=%r' % s for s in st))
    print('   least %s %.15f up6 %.6f  rec %.12f  cpu %.1f wall %.0f HWM %.1f cover %s' % (k, v, up6(v), d['record_log10W'], d['cpu_s'], d['wall_s'], d.get('VmHWM_MB', 0), d.get('cover')))
