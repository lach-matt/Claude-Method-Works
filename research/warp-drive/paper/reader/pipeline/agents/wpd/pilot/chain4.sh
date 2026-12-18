#!/bin/bash
# launcher test on a MOCK run (synthetic letters, no engine): init, start 2 workers, stop in mid-chunk, check nothing is
# half-written, resume, run to DONE (refine + maxlev), status, finish (verify + 95 MB parts), parts check
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpd
L=$W/run/wpd_run.sh; R=$W/pilot/mock
while pgrep -f "pilot/chain3.sh" > /dev/null; do sleep 10; done
export WPD_NICE=19
rm -rf $R
echo "== init"; WPD_INIT_ARGS="--nt 4 --ns 4 --nx 4 --chunk 8 --batch 8 --tol 0.08 --maxlev 1 --mock" bash $L init-prov 1 $R
echo "== start (each chunk sleeps 20 s)"; WPD_MOCK_SLEEP=20 bash $L start $R 2
sleep 30
echo "== status"; bash $L status $R
echo "== stop in mid-chunk"; bash $L stop $R; sleep 3
echo "processes of this run left: $(pgrep -f "wpd.py .*pilot/mock" | wc -l) (worker.sh: $(pgrep -f "worker.sh $R" | wc -l))"
echo "chunks written: $(ls $R/store/L00/c?????.npz 2>/dev/null | wc -l), with checksum: $(ls $R/store/L00/c?????.npz.sha256 2>/dev/null | wc -l), tmp files: $(ls $R/store/L00/*.tmp* 2>/dev/null | wc -l)"
echo "claims left: $(find $R/claims -mindepth 2 -maxdepth 2 -type d | wc -l)"
echo "== resume"; WPD_MOCK_SLEEP=0 bash $L resume $R 2
for i in $(seq 1 60); do [ -f $R/DONE.json ] && ! pgrep -f "worker.sh $R" > /dev/null && break; sleep 5; done
echo "== status after DONE"; bash $L status $R
echo "== worker logs"; tail -4 $R/workers/w0.log $R/workers/w1.log
echo "== refine.log"; cat $R/refine.log
echo "== finish"; bash $L finish $R
echo "== parts check"; (cd $R/pack && sha256sum -c parts.sha256 && cat wpd_mock.tar.part* | sha256sum | cut -c1-64 && cut -c1-64 wpd_mock.tar.sha256)
echo "processes of this run left: $(pgrep -f "pilot/mock" | grep -v $$ | wc -l)"
echo chain4 done
