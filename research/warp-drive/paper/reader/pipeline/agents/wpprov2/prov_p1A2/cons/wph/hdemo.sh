#!/bin/bash
# WP-PROV, consumer H end to end: the stub reproduced, then the p1A copy, then the binding.  usage: hdemo.sh DW DSF
# (DW, DSF: the decades by which F's W and G's S_F moved with the store).  Run through job.sh.
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2/prov_p1A2
H=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwph/code_fix/wph
C=$H/cases/1DA_form_cr1.json; O=$P/out; W=$P/cons/wph; RUN=$P/p1Acopy
echo "== 1. stub: h.py on the case file, and on h_conv's copy with nothing set"
python3 $H/h.py run $C $O/h_1DA_orig.json
python3 $W/h_conv.py $C $O/h_1DA_conv0.json > /dev/null
python3 $H/h.py run $O/h_1DA_conv0.json $O/h_1DA_conv0_res.json
python3 -c "import json,sys; a=json.load(open(sys.argv[1])); b=json.load(open(sys.argv[2])); print('stub outputs identical:', a==b)" $O/h_1DA_orig.json $O/h_1DA_conv0_res.json
md5sum $O/h_1DA_orig.json $O/h_1DA_conv0_res.json
echo "== 2. the p1A copy: K3, G_rho, C_f from the store; W and S_F moved by F's and G's store runs"
python3 $W/h_conv.py $C $O/h_1DA_p1A.json --store $RUN --dW $1 --dSF $2 | cut -c1-1500
python3 $H/h.py run $O/h_1DA_p1A.json $O/h_1DA_p1A_res.json
echo "== 3. bind both sets"
python3 $W/hbind.py bind $C $O/h_1DA_orig.json --out $O/hset_stub.json
python3 $W/hbind.py bind $O/h_1DA_p1A.json $O/h_1DA_p1A_res.json --store $RUN --input F=$O/F.digests.json --input G=$O/G.digests.json --out $O/hset_p1A.json
echo "== 4. certificates"
python3 - $O <<'PY'
import json, sys
from fractions import Fraction as Fr
O = sys.argv[1]
for nm in ('stub', 'p1A'):
    st = json.load(open('%s/hset_%s.json' % (O, nm))); T = st['targets']
    c = dict(set_id=st['set_id'], s1=st['s1'], values=dict(rho=T['rho_t'], f=T['f_t'], eta0=T['eta0_sharp'], delta_w=T['eps_sharp']))
    json.dump(c, open('%s/cert_at_%s.json' % (O, nm), 'w'), indent=1)
    print(nm, 'set', st['set_id'][:16], 'store', (st['store'] or {}).get('digest', 'none')[:16], 's1', st['s1'],
          'rho_t %.6e f_t %.6e eta0# %s eps# %s' % (float(Fr(T['rho_t'])), float(Fr(T['f_t'])), T['eta0_sharp'], T['eps_sharp']))
# the stub's values re-held against the p1A set (the "hold again" of R-T-87's point 3)
a = json.load(open(O + '/cert_at_stub.json')); b = json.load(open(O + '/hset_p1A.json'))
a2 = dict(a, set_id=b['set_id'], s1=b['s1']); json.dump(a2, open(O + '/cert_stub_reheld.json', 'w'), indent=1)
PY
for x in "hset_p1A cert_at_p1A" "hset_stub cert_at_stub" "hset_p1A cert_at_stub" "hset_stub cert_at_p1A" "hset_p1A cert_stub_reheld"; do
  set -- $x; echo "-- check $1 against $2:"; python3 $W/hbind.py check $O/$1.json $O/$2.json --store $RUN; echo "   exit $?"
done
