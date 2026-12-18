#!/bin/bash
# the worker's memory path: a copy of the finished run with one chunk removed, WPD_MEMLIM_MB=100, one worker
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
R=$S/rwpd/runs/s1m; rm -rf $R; cp -a $S/rwpd/runs/s1 $R; rm -rf $R/pack $R/DONE.json $R/workers/* $R/claims/* $R/STOP
rm -f $R/store/L01/c00001.npz $R/store/L01/c00001.npz.sha256
python3 - <<PY
import json; p='$R/config.json'; c=json.load(open(p)); c['run']='$R'; open(p,'w').write(json.dumps(c, indent=1))
PY
cd $S/rwpd
WPD_NICE=19 WPD_MEMLIM_MB=100 WPD_MINFREE_MB=4000 WPD_CHUNK_TIMEOUT=600 bash w/run/wpd_run.sh start $R 1
for i in $(seq 1 30); do sleep 10; grep -q "given up" $R/workers/w0.log && break; done
sleep 35; cat $R/workers/w0.log | cut -c1-200; ls -R $R/claims; ls $R/store/L01
bash w/run/wpd_run.sh stop $R; sleep 2; P=$(cut -d' ' -f1 $R/workers/w0.pid); echo "left in session: $(ps -e -o sid= | awk -v p=$P '$1==p' | wc -l)"
