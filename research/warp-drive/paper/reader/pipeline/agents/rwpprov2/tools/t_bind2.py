"""R-WP-PROV2: break h_conv/hbind bindings in a copy.  usage: t_bind.py WDIR   (WDIR = a copy of prov_p1A2)
Every file is written under WDIR/test/tbind_<pid>; the pilot store is copied there.  Prints one line per check."""
import sys, os, json, hashlib, shutil, io, contextlib
from fractions import Fraction as Fr
W = os.path.abspath(sys.argv[1])
sys.path.insert(0, os.path.join(W, 'cons', 'wph')); sys.path.insert(0, os.path.join(W, 'prov'))
import h_conv, hbind, rundigest
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
case = S + '/rwph/code_fix/wph/cases/1DA_form_cr1.json'
d = os.path.join(W, 'test', 'tbind_%d' % os.getpid()); os.makedirs(d)
run = os.path.join(d, 'tB2b'); shutil.copytree(os.path.join(W, 'pilot', 'tB2b'), run)
H = hbind._load_h(hbind.H_PATH)
FIXED = hasattr(h_conv, 'served_fixture')
if FIXED:
    FX = h_conv.served_fixture(case); FX.__enter__()
res = []


def rec(name, cond, detail=''):
    res.append(cond); print('%-5s %s %s' % ('ok' if cond else 'FAIL', name, detail), flush=True)


def sha(f):
    return hashlib.sha256(open(f, 'rb').read()).hexdigest()


q1 = Fr(0.00011636501258745998); s1x = '%d/%d' % (q1.numerator, q1.denominator)
dg = rundigest.store_digest(run)
FV = 12.321921895471224                                  # F's p1A W (WP-PROV2 §6), as a stand-in output
fo = os.path.join(d, 'F.json'); json.dump(dict(log10W=dict(entry_txtPi1L2=FV), s1_exact=s1x), open(fo, 'w'))
go = os.path.join(d, 'G.json'); json.dump(dict(steps=[dict(K=50, wpp=dict(SF_o=15.69463915381859))], s1_used=dict(s1=s1x)), open(go, 'w'))


def dig(nm, out, rc=0, before=dg, after=dg):
    p = os.path.join(d, nm + '.digests.json')
    json.dump(dict(before=before, after=after, output=out, rc=rc, output_sha256=sha(out),
                   moved=before['digest'] != after['digest']), open(p, 'w'))
    return p


def conv(name, extra, s1=s1x):
    out = os.path.join(d, name + '.json')
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            h_conv.convert([case, out, '--store', run, '--expect', 'tB2', '--s1', s1] + extra)
    except h_conv.ConvRefused as e:
        return None, 'REFUSED ' + str(e)[:90]
    except SystemExit as e:
        return None, 'EXIT %s' % e.code
    ho = out.replace('.json', '_h.json')
    C = json.load(open(out))
    open(ho, 'w').write(json.dumps(H.report(H.load_case(C), H.run_case(H.load_case(json.load(open(out))))), indent=1) + '\n')
    return out, ho


def bind(c, ho, ins, s1u):
    try:
        return hbind.bind(c, ho, run, ins, s1_used=s1u), ''
    except hbind.Refused as e:
        return None, 'REFUSED ' + str(e)[:90]


def roww(c):
    C = json.load(open(c)); r = C['rows'][0]
    return [float(Fr(str(r[q]['value'] if isinstance(r[q], dict) else r[q]))) for q in ('W', 'S_F')]


fd, gd = dig('F', fo), dig('G', go)
INS = [('F', fd), ('G', gd)]; S1U = [('F', s1x), ('G', s1x)]
case_W = [float(Fr(str(r['W']))) for r in json.load(open(case))['rows']][0]
# A: baseline
c, ho = conv('A', ['--F', fd, '--G', gd])
st, why = bind(c, ho, INS, S1U)
w, sf = roww(c)
import math
rec('A baseline: h_conv + H + hbind bind -> BOUND, row W = 10^F%s' % (' (fixed code, served-values fixture)' if FIXED else ''), st is not None and abs(math.log10(w) - FV) < 1e-9,
    'log10 W %.9f, case W log10 %.6f' % (math.log10(w), math.log10(case_W)))
# B: one byte of F's output changed after its run
fo_b = os.path.join(d, 'Fb.json'); shutil.copy(fo, fo_b); fd_b = dig('Fb', fo_b)
b = bytearray(open(fo_b, 'rb').read()); i = b.index(b'12.32'); b[i + 4] = ord('4'); open(fo_b, 'wb').write(bytes(b))
c2, why = conv('B', ['--F', fd_b, '--G', gd])
rec('B changed output byte after the run: h_conv refuses', c2 is None, why)
open(fo_b, 'wb').write(open(fo, 'rb').read())         # restore, convert, then change again before bind
c2, ho2 = conv('B2', ['--F', fd_b, '--G', gd])
b = bytearray(open(fo_b, 'rb').read()); b[i + 4] = ord('4'); open(fo_b, 'wb').write(bytes(b))
st, why = bind(c2, ho2, [('F', fd_b), ('G', gd)], S1U)
rec('B2 output changed between h_conv and bind: hbind refuses', st is None, why)
# C: a wrong s1
c3, why = conv('C', ['--F', fd, '--G', gd], s1='1/10000')
rec('C h_conv --s1 other than the outputs\' s1: refused', c3 is None, why)
st, why = bind(c, ho, INS, [('F', s1x), ('G', '1/10000')])
rec('C2 hbind --s1-used G another s1: refused', st is None, why)
# D: rc != 0
c4, why = conv('D', ['--F', dig('Fr', fo, rc=1), '--G', gd])
rec('D rc 1 in F\'s digests: h_conv refuses', c4 is None, why)
# E: --F-base with --store (the base an unbound file): W in H is the case's hand W, not F's
c5, ho5 = conv('E', ['--F', fd, '--F-base', fo, '--G', gd])
st, why = bind(c5, ho5, INS + [], S1U) if c5 else (None, ho5)
if c5:
    # the digests files are the same as A's, so bind's input check passes against E's consumers block
    w5, _ = roww(c5)
    rec('E [M] --F-base F with --store: h_conv accepts, hbind BINDS, row W = case W (hand), not 10^F',
        st is not None and abs(w5 / case_W - 1) < 1e-12,
        'log10 W in H %.6f vs F %.6f; set W from %s' % (math.log10(w5), FV, st and [x['log10'] for x in st['inputs']]))
else:
    rec('E --F-base with --store refused (fixed: expected)', FIXED, ho5)
# E2: a base that is any file claiming the same s1 moves W anywhere
fx = os.path.join(d, 'Fx.json'); json.dump(dict(log10W=dict(entry_txtPi1L2=FV + 3), s1_exact=s1x), open(fx, 'w'))
c6, ho6 = conv('E2', ['--F', fd, '--F-base', fx, '--G', gd])
if not c6:
    rec('E2 an unbound base with --store refused (fixed: expected)', FIXED, ho6)
if c6:
    st, why = bind(c6, ho6, INS, S1U)
    w6, _ = roww(c6)
    rec('E2 [M] an unbound base 3 dec above F: hbind BINDS with row W 3 dec below the case W',
        st is not None, 'log10 W in H %.6f; %s' % (math.log10(w6), why))
# F: the case file hand-edited after h_conv (row W and K3), H rerun on it, bound
C = json.load(open(c)); C2 = json.loads(json.dumps(C))
for r in C2['rows']:
    r['W'] = dict(value='1000', label='FLOAT')
c7 = os.path.join(d, 'F_edit.json'); json.dump(C2, open(c7, 'w'))
ho7 = c7.replace('.json', '_h.json')
open(ho7, 'w').write(json.dumps(H.report(H.load_case(C2), H.run_case(H.load_case(json.loads(json.dumps(C2))))), indent=1) + '\n')
st, why = bind(c7, ho7, INS, S1U)
rec('F [M] rows W hand-edited to 1000 after h_conv, consumers block intact: hbind %s' % ('REFUSES (fixed)' if FIXED else 'BINDS'), (st is None) == FIXED, why)
# G: policy delta != eps_bar
C3 = json.loads(json.dumps(C)); C3['policy'] = dict(json.load(open(case)).get('policy', {}), delta='1e-40')
c8 = os.path.join(d, 'G_pol.json'); json.dump(C3, open(c8, 'w')); ho8 = c8.replace('.json', '_h.json')
open(ho8, 'w').write(json.dumps(H.report(H.load_case(C3), H.run_case(H.load_case(json.loads(json.dumps(C3))))), indent=1) + '\n')
st, why = bind(c8, ho8, INS, S1U)
rec('G policy delta 1e-40: hbind refuses (eps_sharp not eps_bar)', st is None, why)
print('%d checks; summary: %s' % (len(res), ' '.join('T' if x else 'F' for x in res)))
shutil.rmtree(d)
