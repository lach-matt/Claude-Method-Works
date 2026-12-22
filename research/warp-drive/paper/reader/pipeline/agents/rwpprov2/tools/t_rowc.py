"""R-WP-PROV2: R-WP-G1 M2 on a tree (original w or fixed wfix).  usage: t_rowc.py WDIR
(a) rowc.py hconv's change after h_conv (R_rho, R_0 at theta 11/16 and consumers.rowc) with a rowc.json that read
another store and another s1: does hbind bind it?  (b) the same change before h_conv: does h_conv keep consumers.rowc?
Writes only under WDIR/test/trowc_<pid>.  Uses the served fixture where the tree has one (fixed), else the pilot as is."""
import sys, os, json, hashlib, shutil, io, contextlib
from fractions import Fraction as Fr
W = os.path.abspath(sys.argv[1])
sys.path.insert(0, os.path.join(W, 'cons', 'wph')); sys.path.insert(0, os.path.join(W, 'prov'))
import h_conv, hbind, rundigest
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
case = S + '/rwph/code_fix/wph/cases/1DA_form_cr1.json'
d = os.path.join(W, 'test', 'trowc_%d' % os.getpid()); os.makedirs(d)
run = os.path.join(d, 'tB2b'); shutil.copytree(os.path.join(W, 'pilot', 'tB2b'), run)
H = hbind._load_h(hbind.H_PATH)
FX = getattr(h_conv, 'served_fixture', None)
if FX:
    FX(case).__enter__()
sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest()
q1 = Fr(0.00011636501258745998); s1x = '%d/%d' % (q1.numerator, q1.denominator)
dg = rundigest.store_digest(run)
fo = os.path.join(d, 'F.json'); json.dump(dict(log10W=dict(entry_txtPi1L2=12.321921895471224), s1_exact=s1x), open(fo, 'w'))
go = os.path.join(d, 'G.json'); json.dump(dict(steps=[dict(K=50, wpp=dict(SF_o=15.69463915381859))], s1_used=dict(s1=s1x)), open(go, 'w'))
def dig(nm, out):
    p = os.path.join(d, nm + '.digests.json')
    json.dump(dict(before=dg, after=dg, output=out, rc=0, output_sha256=sha(out), moved=False), open(p, 'w')); return p
fd, gd = dig('F', fo), dig('G', go); INS = [('F', fd), ('G', gd)]; S1U = [('F', s1x), ('G', s1x)]
def hrun(p):
    h = p.replace('.json', '_h.json')
    open(h, 'w').write(json.dumps(H.report(H.load_case(json.load(open(p))), H.run_case(H.load_case(json.load(open(p))))), indent=1) + '\n')
    return h
conv = os.path.join(d, 'h.json')
with contextlib.redirect_stdout(io.StringIO()):
    h_conv.convert([case, conv, '--store', run, '--expect', 'tB2', '--s1', s1x, '--F', fd, '--G', gd])
# a rowc.json that read another store and another s1, with a G output that exists nowhere
rc = os.path.join(d, 'rowc.json')
json.dump(dict(schema='WPG1-ROWC/1', G=dict(given='/nonexistent/G1.json', given_sha256='0' * 64), s1=dict(s1='1/10000'),
               store_digest='f' * 64, theta='0.6875', rows=dict(R_rho=dict(hi='1', label='PROVED'), R_0=dict(hi='1', label='PROVED'))), open(rc, 'w'))
def rowc_set(src, dst):                    # what rowc.py hconv (d73256cb) writes, without its --store/--s1 checks
    cx = json.load(open(src)); rep = []
    for r in cx['rows']:
        if abs(float(r['theta']) - 0.6875) > 1e-12:
            rep.append(dict(theta=r['theta'], set=[])); continue
        r['R_rho'] = dict(value='1', label='PROVED'); r['R_0'] = dict(value='1', label='PROVED'); rep.append(dict(theta=r['theta'], set=['R_rho', 'R_0']))
    cx.setdefault('consumers', {})['rowc'] = dict(path=rc, sha256=sha(rc), rows=rep)
    json.dump(cx, open(dst, 'w'), indent=1); return dst
cg = rowc_set(conv, os.path.join(d, 'h_g.json')); hg = hrun(cg)
try:
    st = hbind.bind(cg, hg, run, INS, s1_used=S1U); res = 'BOUND set %s; set records rowc: %s' % (st['set_id'][:16], 'rowc' in st)
except hbind.Refused as e:
    res = 'REFUSED ' + str(e)[:150]
print('(a) rowc after h_conv, rowc.json of another store and s1, R_rho = R_0 = 1 PROVED at 11/16, no --rowc: ' + res)
# (b) the same edit before h_conv
cb = rowc_set(case, os.path.join(d, 'case_g.json')); ob = os.path.join(d, 'h_b.json')
try:
    with contextlib.redirect_stdout(io.StringIO()):
        h_conv.convert([cb, ob, '--store', run, '--expect', 'tB2', '--s1', s1x, '--F', fd, '--G', gd])
    C = json.load(open(ob)); th = [r for r in C['rows'] if abs(float(r['theta']) - 0.6875) < 1e-12][0]
    res = 'written; consumers = %s; row 11/16 R_0 = %s' % (sorted(C['consumers']), th['R_0'])
    try:
        st = hbind.bind(ob, hrun(ob), run, INS, s1_used=S1U); res += '; hbind BOUND %s' % st['set_id'][:16]
    except hbind.Refused as e:
        res += '; hbind REFUSED ' + str(e)[:100]
except h_conv.ConvRefused as e:
    res = 'REFUSED ' + str(e)[:150]
print('(b) rowc before h_conv: ' + res)
shutil.rmtree(d)
