#!/bin/bash
# WP-PROV2: negative controls for drun.sh (m6, m2) in a scratch home; prints ok/FAIL per check
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov2
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
H=$W/tmp/drunhomefix; rm -rf $H; mkdir -p $H/out $H/logs
ln -s $W/wfix/prov $H/prov; cp $W/wfix/job.sh $W/wfix/cpurun.py $H/
RUN=$H/store; cp -r $W/wfix/pilot/tB2b $RUN
export WPPROV_HOME=$H; D=$W/wfix/drun.sh
n=0; f=0
chk() { n=$((n+1)); if [ "$2" = 1 ]; then echo "ok   $1"; else echo "FAIL $1"; f=$((f+1)); fi; }
bash $D $RUN pass_0/T $H/o1.json t1.log 60 python3 -c "import json; json.dump({'x':1}, open('$H/o1.json','w'))" > /dev/null; rc=$?
chk "a run that writes its output: rc 0, digests with rc 0 and the output's sha256" $([ $rc = 0 ] && python3 -c "import json,sys; d=json.load(open('$H/out/pass_0/T.digests.json')); sys.exit(0 if d['rc']==0 and d['output_sha256'] and not d['moved'] else 1)" && echo 1)
s0=$(md5sum < $H/out/pass_0/T.digests.json)
bash $D $RUN pass_0/T $H/o9.json t9.log 60 python3 -c "pass" > /dev/null; rc=$?
chk "the same pass and name again is refused (exit 8) and the digests are untouched" $([ $rc = 8 ] && [ "$(md5sum < $H/out/pass_0/T.digests.json)" = "$s0" ] && echo 1)
bash $D $RUN pass_1/T $H/o1.json t2.log 60 python3 -c "pass" > /dev/null; rc=$?
chk "an OUTPUT left by an earlier run is refused (exit 8), nothing run" $([ $rc = 8 ] && [ ! -e $H/out/pass_1/T.before.json ] && echo 1)
bash $D $RUN T $H/o3.json t3.log 60 python3 -c "pass" > /dev/null; rc=$?
chk "a NAME without pass_K/ is refused (exit 8)" $([ $rc = 8 ] && echo 1)
bash $D $RUN pass_1/U $H/o4.json t1.log 60 python3 -c "pass" > /dev/null; rc=$?
chk "an existing log name is refused (exit 8)" $([ $rc = 8 ] && echo 1)
bash $D $RUN pass_1/V $H/o5.json t5.log 60 python3 -c "import sys; sys.exit(4)" > /dev/null; rc=$?
chk "a failed command: drun exits with its rc (4) and records it" $([ $rc = 4 ] && python3 -c "import json,sys; sys.exit(0 if json.load(open('$H/out/pass_1/V.digests.json'))['rc']==4 else 1)" && echo 1)
bash $D $RUN pass_1/X $H/o6.json t6.log 60 python3 -c "pass" > /dev/null; rc=$?
chk "rc 0 but no output: drun exits 1, output_sha256 null" $([ $rc = 1 ] && python3 -c "import json,sys; sys.exit(0 if json.load(open('$H/out/pass_1/X.digests.json'))['output_sha256'] is None else 1)" && echo 1)
bash $D $RUN pass_1/Y $H/o7.json t7.log 60 python3 -c "
import json, hashlib; f='$RUN/store/gphi'; import os; os.makedirs(f, exist_ok=True)
open(f+'/el_7_7.npz','wb').write(b'z'); open(f+'/el_7_7.npz.sha256','w').write(hashlib.sha256(b'z').hexdigest()+'  el_7_7.npz\n')
json.dump({}, open('$H/o7.json','w'))" > /dev/null; rc=$?
chk "the store moved during the run: drun exits 1, moved true" $([ $rc = 1 ] && python3 -c "import json,sys; sys.exit(0 if json.load(open('$H/out/pass_1/Y.digests.json'))['moved'] else 1)" && echo 1)
bash $D $RUN 'pass_1/a/../../escaped' $H/o8.json t8.log 60 python3 -c "import json; json.dump({}, open('$H/o8.json','w'))" > /dev/null; rc=$?
chk "[R] a NAME pass_1/a/../../escaped is refused (exit 8), nothing written outside out/pass_1" $([ $rc = 8 ] && [ ! -e $H/out/escaped.digests.json ] && [ ! -e $H/o8.json ] && echo 1)
bash $D $RUN pass_1/Z $H/o10.json ../escaped.log 60 python3 -c "import json; json.dump({}, open('$H/o10.json','w'))" > /dev/null; rc=$?
chk "[R] a LOGNAME ../escaped.log is refused (exit 8), no log outside logs/" $([ $rc = 8 ] && [ ! -e $H/escaped.log ] && echo 1)
ls $H/out
echo "$n checks, $f failed"; rm -rf $H
