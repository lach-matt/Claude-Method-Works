#!/bin/bash
# usage: drun.sh RUN NAME OUTPUT LOGNAME TIMEOUT_S cmd...
# A consumer run bound to one store state: the store's digest (prov/rundigest.py) before and after job.sh runs the
# command, the command's exit status, and the sha256 of the consumer's OUTPUT, go to out/NAME.digests.json, which
# hbind.py bind --input checks.  R-WP-PROV fix: rc is recorded and returned (job.sh now passes it on), and a missing
# OUTPUT is an error, not a null hash.
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
P=${WPPROV_HOME:-/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopep/w}
RUN=$1; NAME=$2; OUTF=$3; LOG=$4; T=$5; shift 5
nice -n 19 python3 $P/prov/rundigest.py $RUN --out $P/out/$NAME.before.json > /dev/null || exit 9
$P/job.sh $LOG $T "$@"; rc=$?
nice -n 19 python3 $P/prov/rundigest.py $RUN --out $P/out/$NAME.after.json > /dev/null || exit 9
nice -n 19 python3 - "$P/out/$NAME" "$OUTF" "$rc" <<'PY'
import json, sys, hashlib, os
b = json.load(open(sys.argv[1] + '.before.json')); a = json.load(open(sys.argv[1] + '.after.json'))
o = sys.argv[2]; rc = int(sys.argv[3])
d = dict(before=b, after=a, output=os.path.abspath(o), rc=rc,
         output_sha256=hashlib.sha256(open(o, 'rb').read()).hexdigest() if os.path.exists(o) else None,
         moved=b['digest'] != a['digest'])
json.dump(d, open(sys.argv[1] + '.digests.json', 'w'), indent=1)
print('digests %s: before %s after %s rc %d%s%s' % (sys.argv[1], b['digest'][:16], a['digest'][:16], rc,
      '  MOVED' if d['moved'] else '', '  NO OUTPUT' if d['output_sha256'] is None else ''))
sys.exit(0 if (rc == 0 and d['output_sha256'] and not d['moved']) else 1)
PY
prc=$?
[ $rc -ne 0 ] && exit $rc
exit $prc
