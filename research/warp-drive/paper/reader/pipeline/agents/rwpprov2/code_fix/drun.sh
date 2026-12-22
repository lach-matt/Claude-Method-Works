#!/bin/bash
# usage: drun.sh RUN pass_K/NAME OUTPUT LOGNAME TIMEOUT_S cmd...
# A consumer run bound to one store state: the store's digest (prov/rundigest.py) before and after job.sh runs the
# command, the command's exit status, and the sha256 of the consumer's OUTPUT, go to out/pass_K/NAME.digests.json, which
# h_conv.py --F/--G and hbind.py bind --input check.  R-WP-PROV fix: rc is recorded and returned (job.sh passes it on),
# and a missing OUTPUT is an error, not a null hash.  WP-PROV2 (m6): every pass has its own directory out/pass_K/ and
# nothing is overwritten: drun refuses (exit 8, nothing run) if the digests, the before/after files, the log, or the
# OUTPUT itself already exist (an OUTPUT left by an earlier run would otherwise be hashed as this run's, e.g. when
# wdrun2.py skips a variant whose result file exists).  Undo: rm -r out/pass_K (and the consumer's OUTPUT).
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
P=${WPPROV_HOME:-/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2/prov_p1A2}
RUN=$1; NAME=$2; OUTF=$3; LOG=$4; T=$5; shift 5
# R-WP-PROV2: the whole NAME and LOG are matched, so '..' and '/' cannot take a write outside out/pass_K/ or logs/
if ! [[ "$NAME" =~ ^pass_[0-9]+/[A-Za-z0-9_-]+$ ]]; then
  echo "drun: NAME must be pass_K/NAME (a pass's own directory), not $NAME"; exit 8
fi
if ! [[ "$LOG" =~ ^[A-Za-z0-9_][A-Za-z0-9_.-]*$ ]]; then
  echo "drun: LOGNAME must be a plain file name under logs/, not $LOG"; exit 8
fi
D=$P/out/$(dirname $NAME); B=$P/out/$NAME
for f in $B.digests.json $B.before.json $B.after.json $P/logs/$LOG "$OUTF"; do
  if [ -e "$f" ]; then echo "drun: refused, $f exists (no pass overwrites another; move it aside or start pass K+1)"; exit 8; fi
done
mkdir -p $D
nice -n 19 python3 $P/prov/rundigest.py $RUN --out $B.before.json > /dev/null || exit 9
$P/job.sh $LOG $T "$@"; rc=$?
nice -n 19 python3 $P/prov/rundigest.py $RUN --out $B.after.json > /dev/null || exit 9
nice -n 19 python3 - "$B" "$OUTF" "$rc" <<'PY'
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
