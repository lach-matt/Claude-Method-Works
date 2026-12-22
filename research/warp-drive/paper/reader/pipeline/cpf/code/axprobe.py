"""WP-CPF: the independent float near the axis x = -1 or +1 (FLOAT).  (1) at one (t, s), x = -1 + 2^-j for j = 5..30, m <= 1:
does the float converge as the axis is approached, and where does it break down?  (2) the corners of val/va_s1.json's
four axis cells (half-width 2^-6, x-centre +-0.984375) re-evaluated with x moved 2^-J inside the axis, J = 12 and 16,
against the TMK upper ends of those cells.  usage: axprobe.py OUT"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import memguard, ffloat
out = sys.argv[1]
c0 = time.process_time()
js = [5, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30]
t, s = -0.2848910093307495, 0.24762499332427979
pts = [(t, s, -1 + 2.0 ** -j) for j in js]
fl = ffloat.point_F(1, pts, 1)
res = dict(series=[dict(j=j, p=p, vals={k: v for k, v in fl['%d_0' % i].items() if k.startswith(('F_', 'FD_'))}) for i, (j, p) in enumerate(zip(js, pts))])
R = json.load(open(os.path.join(os.path.dirname(out), 'va_s1.json')))
cen = []
for c in R['cells']:
    if tuple(c['c']) not in cen:
        cen.append(tuple(c['c']))
chk = []
for J in (12, 16):
    P = []; own = []
    for i, c in enumerate(cen):
        if abs(c[2]) < 0.98:
            continue
        for f in R['float']:
            if f['owner'][0] == i and f['owner'][1] == 6 and abs(abs(f['p'][2]) - 1) < 1e-6:
                p = list(f['p']); p[2] = (1 - 2.0 ** -J) * (1 if p[2] > 0 else -1)
                P.append(tuple(p)); own.append(i)
    flj = ffloat.point_F(1, P, 1)
    for n, (p, i) in enumerate(zip(P, own)):
        jc = [q for q, cc in enumerate(R['cells']) if tuple(cc['c']) == cen[i] and cc['k'] == 6][0]
        v = {k: x for k, x in flj['%d_0' % n].items() if k.startswith(('F_', 'FD_'))}
        chk.append(dict(J=J, p=p, cell=cen[i], vals=v, U={k: R['tmk'][k][jc] for k in v if k in R['tmk']}))
res['axis_corners'] = chk
res['cpu'] = time.process_time() - c0
res['vmhwm'] = int([l for l in open('/proc/self/status') if l.startswith('VmHWM')][0].split()[1])
json.dump(res, open(out, 'w'))
print('series (x = -1 + 2^-j):')
for r in res['series']:
    print('  j=%2d' % r['j'], ' '.join('%s %.6g' % (k, r['vals'][k]) for k in ('F_0_m', 'F_0_par', 'F_0_0', 'F_1_0')))
bad = [(c['J'], k) for c in chk for k in c['U'] if c['vals'][k] > c['U'][k]]
print('axis corners: %d points x %d quantities, %d above the upper end: %s' % (len(chk), len(chk[0]['U']), len(bad), bad))
for J in (12, 16):
    sel = [c for c in chk if c['J'] == J]
    print('  J=%d: largest value / U per quantity:' % J, {k: round(max(c['vals'][k] / c['U'][k] for c in sel), 4) for k in sel[0]['U']})
print('cpu %.1f vmhwm %d' % (res['cpu'], res['vmhwm']))
