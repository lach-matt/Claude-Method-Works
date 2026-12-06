"""R-PHI-G (diagnostic copy of t_elem_mine.py: part 4 also prints the absolute sizes): segment 0's element file of the s1A run, re-checked with my own reader (rule.cpp 470-478 and put_int 167-170;
nothing of PHI-G's elemfile.py / t_elem.py is used).  The file is memory-mapped read-only, never copied.
 1. sha256 of the bytes (streamed through the map) against the .sha256 file;
 2. header: 'RULEEL2', 'case <digest> seg 0 records N' -- the digest against `rule params s1A.cfg` (argv[2]);
 3. records: (e, a, b, NXe) int32, then 5 NXe compact integers; N records, (e, a, b) strictly increasing, no trailing bytes,
    and the (a, b) set of each element against the nodes segment 0 owns, computed here (mpmath, 100 digits) from
    rule.cpp setup_elements: node xi_a = m - h cos(pi a/N_t) is owned by the first column i with xi_a <= XB[i+1],
    XB[i] = xi0 + (xi_e - xi0) i/nc, xi0 = -arsinh 4500; segment 0 = columns [c0, c1) of its 'segment' line;
 4. (float) Gamma against (F_prov - F_seed)/(v - 1/2)^4 of the provisional table at nodes I pick (seed from myghat.py).
usage: t_elem_mine.py ELEMFILE PARAM_DIGEST CFG"""
import sys, os, mmap, hashlib, struct, time, random
from fractions import Fraction as Fr
import numpy as np
from numpy.polynomial import chebyshev as Ch
import mpmath as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import myghat as MG

FN, DIG, CFG = sys.argv[1:4]
FIELDS = ('R', 'm', 'n', 'W', 's')
T0 = time.process_time()
cfg = dict(el=[], segs=[])
for line in open(CFG):
    w = line.split('#')[0].split()
    if not w:
        continue
    if w[0] == 'elem':
        cfg['el'].append(dict(i=int(w[1]), j=int(w[2]), box=[Fr(z) for z in w[3:7]], Nt=int(w[7]), Ns=int(w[8])))
    elif w[0] == 'segment':
        cfg['segs'].append(tuple(int(z) for z in w[1:6]))
    elif w[0] in ('ncol', 'nrow'):
        cfg[w[0]] = int(w[1])
    elif w[0] in ('xi_e', 'v_e'):
        cfg[w[0]] = Fr(w[1])
f = open(FN, 'rb'); mm = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
L = len(mm)
# 1
h = hashlib.sha256()
for p in range(0, L, 1 << 24):
    h.update(mm[p:p + (1 << 24)])
sha = h.hexdigest(); sref = open(FN + '.sha256').read().split()[0]
print('1. %d bytes; sha256 %s; .sha256 %s; agree: %s (%.1f CPU-s)' % (L, sha, sref, sha == sref, time.process_time() - T0), flush=True)
ok = sha == sref
# 2
l1 = mm.readline(); l2 = mm.readline(); pos = mm.tell()
hd = l2.split()
print('2. header %r / %r: digest = rule params: %s' % (l1, l2[:90], hd[1].decode() == DIG), flush=True)
ok &= l1 == b'RULEEL2\n' and hd[0] == b'case' and hd[1].decode() == DIG and hd[2] == b'seg' and hd[3] == b'0' and hd[4] == b'records'
nrec = int(hd[5])
# 3
mp.mp.dps = 100
xi0 = -mp.asinh(4500); xe = MG.q(cfg['xi_e']); nc = cfg['ncol']
XB = [xi0 + (xe - xi0) * i / nc for i in range(nc + 1)]
c0, c1 = cfg['segs'][0][0], cfg['segs'][0][1]
own = {}; least = None; ties = []
for e, E in enumerate(cfg['el']):
    m, hh = MG.q((E['box'][0] + E['box'][1]) / 2), MG.q((E['box'][1] - E['box'][0]) / 2)
    own[e] = []
    for a in range(E['Nt'] + 1):
        xn = m - hh * mp.cos(mp.pi * a / E['Nt'])
        col = nc - 1
        for i in range(nc):
            dlt = XB[i + 1] - xn
            if abs(dlt) < mp.mpf(10) ** -80:
                ties.append((e, a, i + 1))          # an exact tie; rule's 'xi_a <= XB' and the default agree only if i + 1 = nc
                if i + 1 < nc:
                    raise RuntimeError('tie inside the grid')
            else:
                least = abs(dlt) if least is None or abs(dlt) < least else least
            if dlt >= 0 or abs(dlt) < mp.mpf(10) ** -80:
                col = i
                break
        if c0 <= col < c1:
            own[e].append(a)
print('3. segment 0 (columns %d-%d) owns xi-nodes %s; exact ties %s; least |XB - xi_a| over the other comparisons %s' % (
    c0, c1 - 1, {e: (min(v), max(v), len(v)) for e, v in own.items()}, ties, mp.nstr(least, 3)), flush=True)
expect = {e: {(a, b) for a in own[e] for b in range(cfg['el'][e]['Ns'] + 1)} for e in own}
got = {e: set() for e in own}; nxe = {}; last = None; order_ok = True; maxlen = 0
keep = {}
rng = random.Random(7)
picks = set()
for e, E in enumerate(cfg['el']):
    for _ in range(3):
        picks.add((e, rng.choice(own[e]), rng.randrange(1, E['Ns'] + 1)))
n = 0
while n < nrec:
    e, a, b, nx = struct.unpack_from('<4i', mm, pos); pos += 16
    if last is not None and (e, a, b) <= last:
        order_ok = False
    last = (e, a, b)
    got[e].add((a, b)); nxe.setdefault(e, set()).add(nx)
    want = (e, a, b) in picks
    vals = []
    for q in range(5 * nx):
        hb = mm[pos]; ln = hb & 0x7f
        if want:
            X = int.from_bytes(mm[pos + 1:pos + 1 + ln], 'little')
            vals.append(-X if (hb & 0x80) else X)
        maxlen = max(maxlen, ln)
        pos += 1 + ln
    if want:
        keep[(e, a, b)] = vals
    n += 1
trailing = L - pos
same = all(got[e] == expect[e] for e in own)
print('   %d records read; per element %s; expected %s; the same (a, b) sets: %s; NXe %s; order strictly increasing: %s; '
      'trailing bytes %d; longest value %d bytes (%.1f CPU-s)' % (n, {e: len(v) for e, v in got.items()}, {e: len(v) for e, v in expect.items()},
      same, {e: sorted(v) for e, v in nxe.items()}, order_ok, trailing, maxlen, time.process_time() - T0), flush=True)
ok &= same and order_ok and trailing == 0 and n == nrec == sum(len(v) for v in expect.values())
# 4
S = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
Z = np.load(os.path.join(S, 'g0', 'appC_R528_264_40_48.npz'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code', 'eng'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code'))
import cells as CL
ch = CL.CHART
print('4. (float) Gamma against (F_prov - F_seed)/(v - 1/2)^4, provisional table appC_R528_264_40_48.npz, global chart xa %.6f h %.6f va %g vb %g'
      % (ch.xa, ch.h, ch.va, ch.vb))
worst = 0.0
for (e, a, b) in sorted(keep):
    E = cfg['el'][e]; NX = list(nxe[e])[0]; Me = NX - 1
    with mp.workdps(40):
        xi = MG.q((E['box'][0] + E['box'][1]) / 2) - MG.q((E['box'][1] - E['box'][0]) / 2) * mp.cos(mp.pi * a / E['Nt'])
        v = MG.q((E['box'][2] + E['box'][3]) / 2) - MG.q((E['box'][3] - E['box'][2]) / 2) * mp.cos(mp.pi * b / E['Ns'])
        u = -1 + mp.sinh(xi) / 500
        Rs, Ws = MG.seed(u, v)
        e4 = float((v - mp.mpf(1) / 2) ** 4)
    tg = (float(xi) - ch.xa) / ch.h - 1.0; sg = (2 * float(v) - ch.va - ch.vb) / (ch.vb - ch.va)
    xs = np.cos(np.pi * np.arange(NX) / Me)
    line = []
    for fi, fn in enumerate(FIELDS):
        C = Z[fn]
        Ct = np.tensordot(Ch.chebvander(np.array([tg]), C.shape[0] - 1)[0], C, axes=(0, 0))
        Cs = np.tensordot(Ch.chebvander(np.array([sg]), C.shape[1] - 1)[0], Ct, axes=(0, 0))
        Fp = Ch.chebvander(xs, C.shape[2] - 1) @ Cs
        Gp = (Fp - (float(Rs) if fn == 'R' else float(Ws) if fn == 'W' else 0.0)) / e4
        G = np.array([float(Fr(keep[(e, a, b)][fi * NX + k], 1 << 320)) for k in range(NX)])
        r_ = float(np.max(np.abs(G - Gp)) / np.max(np.abs(G)))
        worst = max(worst, r_)
        line.append('%s %.1e [|G| %.1e |Gp| %.1e |dF| %.1e]' % (fn, r_, np.max(np.abs(G)), np.max(np.abs(Gp)), e4 * np.max(np.abs(G - Gp))))
    print('   e4 %.2e' % e4); print('   element %d (%d,%d) node a %d b %d (xi %.5f, v %.5f): max_k |Gamma - Gamma_prov| / max_k |Gamma|: %s' % (
        e, E['i'], E['j'], a, b, float(xi), float(v), ', '.join(line)), flush=True)
print('   worst %.2e' % worst)
print('ELEM CHECK:', 'PASS' if ok else 'FAIL', '(%.1f CPU-s)' % (time.process_time() - T0))
