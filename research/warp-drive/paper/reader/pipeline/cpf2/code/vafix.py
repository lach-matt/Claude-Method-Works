"""WP-CPF: replace the float at val.py corners taken 2^-30 inside the axis x = +-1 (where the float's coordinate route breaks
down: axprobe.py) by the float at the same (t, s) 2^-J inside the axis, from axprobe.py's output; both points lie in the
cell.  usage: vafix.py VAL.json AXPROBE.json J OUT.json"""
import sys, json
R = json.load(open(sys.argv[1])); A = json.load(open(sys.argv[2])); J = int(sys.argv[3])
rep = {(round(c['p'][0], 12), round(c['p'][1], 12), 1 if c['p'][2] > 0 else -1): c for c in A['axis_corners'] if c['J'] == J}
n = 0
for f in R['float']:
    if abs(abs(f['p'][2]) - 1) < 1e-6:
        c = rep[(round(f['p'][0], 12), round(f['p'][1], 12), 1 if f['p'][2] > 0 else -1)]
        f['p'] = list(c['p']); f['vals'] = dict(c['vals']); f['replaced'] = 'axprobe J=%d' % J; n += 1
R['axis_fix'] = dict(source=sys.argv[2], J=J, replaced=n)
json.dump(R, open(sys.argv[4], 'w'))
print('replaced', n)
