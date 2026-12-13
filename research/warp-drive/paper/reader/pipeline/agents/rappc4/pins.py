import json, math, hashlib
exec(open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rappc4/rec.py').read().split('for s, u in')[0])
for s, u, fn in [('1', '-2.0', 'pgrd25/levelV_s1_4_-2.0_vq_dDK_ZSC.json'), ('2', '-1.1', 'scopeh/levelV_s2_4_-1.1_vq_dDK_ZS.json'),
                 ('1', '-1.1', 'scopeh/levelV_s1_4_-1.1_vq_dDK_ZS.json'), ('2', '-2.0', 'pgrd25/levelV_s2_4_-2.0_vq_dDK_ZSC.json')]:
    p = D0 + fn
    print(s, u, fn, hashlib.md5(open(p, 'rb').read()).hexdigest()[:8])
    J = load(p); show('pins 1|-', J['rule']['1|-'])
# round 24 (2, D*)
import glob
for p in sorted(glob.glob(D0 + 'scopeh/base/*') + glob.glob(D0 + 'pgrd25/base/*')):
    if p.endswith('.json') and 's2' in p and '-1.1' in p:
        J = load(p)
        print(p.replace(D0, 'S/'), hashlib.md5(open(p, 'rb').read()).hexdigest()[:8])
        try: show('r24 1|-', J['rule']['1|-'])
        except Exception as e: print('  ', e)
