import sys, os, json, shutil, io, contextlib
W = sys.argv[1]
sys.path.insert(0, os.path.join(W, 'cons', 'wph')); sys.path.insert(0, os.path.join(W, 'prov'))
import h_conv, hbind
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
case = S + '/rwph/code_fix/wph/cases/1DA_form_cr1.json'
d = os.path.join(W, 'test', 'probe'); os.makedirs(d, exist_ok=True)
run = os.path.join(d, 'tB2b'); shutil.rmtree(run, ignore_errors=True); shutil.copytree(os.path.join(W, 'pilot', 'tB2b'), run)
H = hbind._load_h(hbind.H_PATH)
out = os.path.join(d, 'c.json')
with h_conv.served_fixture():
    with contextlib.redirect_stdout(io.StringIO()):
        h_conv.convert([case, out, '--store', run, '--expect', 'tB2'])
C = json.load(open(out)); C0 = json.load(open(case))
print('K3 store vs case:', [(r['id'], r['K3']['value'][:10], r0['K3']) for r, r0 in zip(C['rows'], C0['rows'])])
print('elements', C.get('elements'))
for nm, mod in (('K3 only', lambda c: c.pop('elements', None)), ('elements only', lambda c: [r.__setitem__('K3', r0['K3']) for r, r0 in zip(c['rows'], C0['rows'])])):
    c = json.loads(json.dumps(C)); mod(c)
    try:
        rep = H.report(H.load_case(c), H.run_case(H.load_case(json.loads(json.dumps(c))))); print(nm, 'admissible, picked', rep['picked_row'])
    except ValueError as e:
        print(nm, 'ValueError', e)
shutil.rmtree(d)
