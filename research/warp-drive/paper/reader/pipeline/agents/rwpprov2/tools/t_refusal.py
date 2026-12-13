"""does h_conv write a store-read case file when the provider refused a row's K3 or an element's G_rho?  usage: t_refusal.py WDIR"""
import sys, os, json, shutil, io, contextlib
W = os.path.abspath(sys.argv[1])
sys.path.insert(0, os.path.join(W, 'cons', 'wph')); sys.path.insert(0, os.path.join(W, 'prov'))
import h_conv, hbind
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
case = S + '/rwph/code_fix/wph/cases/1DA_form_cr1.json'
d = os.path.join(W, 'test', 'tref_%d' % os.getpid()); os.makedirs(d)
run = os.path.join(d, 'tB2b'); shutil.copytree(os.path.join(W, 'pilot', 'tB2b'), run)
out = os.path.join(d, 'c.json')
with contextlib.redirect_stdout(io.StringIO()):
    h_conv.convert([case, out, '--store', run, '--expect', 'tB2'])
rep = json.load(open(out.replace('.json', '.prov.json'))); C = json.load(open(out))
print('baseline refusals:', rep['refusals'][:4], 'n', len(rep['refusals']))
print('row K3 labels:', [(r['id'], r['K3']['label'] if isinstance(r['K3'], dict) else 'hand') for r in C['rows']])
# remove one gphi record (a complete element record) and one chunk's L-letters: does h_conv still write the case?
g = sorted(os.listdir(os.path.join(run, 'store', 'gphi')))
print('gphi files', g)
for f in g:
    if f.endswith('.npz'):
        os.remove(os.path.join(run, 'store', 'gphi', f)); os.remove(os.path.join(run, 'store', 'gphi', f + '.sha256')); print('removed', f); break
out2 = os.path.join(d, 'c2.json')
try:
    with contextlib.redirect_stdout(io.StringIO()):
        h_conv.convert([case, out2, '--store', run, '--expect', 'tB2'])
    rep2 = json.load(open(out2.replace('.json', '.prov.json'))); C2 = json.load(open(out2))
    print('after removing a gphi record: case written', os.path.exists(out2), 'provider block', 'provider' in C2,
          'refusals', rep2['refusals'][:3], 'elements in case', [e['id'] for e in C2.get('elements', [])])
except Exception as e:
    print('raised', type(e).__name__, e)
shutil.rmtree(d)
