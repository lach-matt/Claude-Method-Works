import json, sys
for f in sys.argv[1:]:
    d = json.load(open(f)); e = d[list(d)[0]]
    r = e['rule']['1|-']; dd = [x for x in r if isinstance(x, dict)][0]
    print('%-40s f/10 %.5f rho/10 %.5f  th %.4g vt1 %.4g vt2 %.3g sb %.3g split %.3g  s1 %.5g xa %.4g x %.3g k3 %.2f  sstar-margin? %s' % (
        f.split('/')[-1], r[0], r[2], r[5], r[6], r[7], r[9], r[11], r[13], r[21], r[22], dd['k3'], r[12]))
