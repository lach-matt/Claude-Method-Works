import json, sys
L = open(sys.argv[1]).read().splitlines()
d = json.loads([l for l in L if l.startswith('{')][0])
print('cpu', d['cpu'])
for r in d['rows']:
    print('%7.3f %6.3f %6.3f | F0p %.3g F0m %.3g F0par %.3g F00 %.3g | stubD %.3g stubY %.3g | rp %.3g rm %.3g rpar %.3g r0 %.3g' % (r['u'], r['v'], r['x'], r['F0p'], r['F0m'], r['F0par'], r['F00'], r['stubD'], r['stubY'], r['rp'], r['rm'], r['rpar'], r['r0']))
