# WP-GF test of fix/gf/supersede.py on a scratch run (srun2: p1A's config with the run path changed, its level-0 plan,
# case cache and blocks linked read only, and copies of chunks 24, 25, 26 with their checksums).  Never touches p1A.
set -u
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
G=$S/wpgf; RUN=$S/wpdp/runs/p1A; R2=$G/srun2; SUP=$G/fix/gf/supersede.py
rm -rf $R2; mkdir -p $R2/levels $R2/store/L00 $R2/claims/L00 $R2/workers
python3 -c "import json,sys; c=json.load(open('$RUN/config.json')); c['run']='$R2'; json.dump(c, open('$R2/config.json','w'), indent=1)"
ln -s $RUN/case_cache.npz $R2/case_cache.npz; ln -s $RUN/blocks $R2/blocks; cp $RUN/levels/L00.npz $RUN/levels/L00.npz.sha256 $R2/levels/
for c in 00024 00025 00026; do cp $RUN/store/L00/c$c.npz $RUN/store/L00/c$c.npz.sha256 $R2/store/L00/; done
echo "-- list (expect chunks [25, 26]: 24's hot cells carry no residue)"; python3 $SUP $R2 2>&1 | grep -v Warn
echo "-- neg: a live worker of this run (a process whose command line is worker.sh R2 0)"
bash -c 'sleep 60; true' worker.sh $R2 0 & WP=$!; sleep 0.5; echo "$WP x" > $R2/workers/w0.pid   # a compound command, so bash stays (not exec'd into sleep) and keeps worker.sh in its command line
echo "   fake worker's command line: $(tr '\\0' ' ' < /proc/$WP/cmdline)"
python3 $SUP $R2 --move 2>&1 | tail -1; kill $WP; rm -f $R2/workers/w0.pid
echo "-- neg: a wpd.py work process on this run"
bash -c 'sleep 60; true' wpd.py work $R2 0 25 & WQ=$!; sleep 0.5
python3 $SUP $R2 --move 2>&1 | tail -1; kill $WQ
echo "-- neg: chunk 25 claimed"; mkdir $R2/claims/L00/c00025; python3 $SUP $R2 --move 2>&1 | tail -1; rmdir $R2/claims/L00/c00025
echo "-- move"; python3 $SUP $R2 --move 2>&1 | tail -1
ls $R2/store/L00 $R2/superseded_gf/L00; cut -f1-9 $R2/superseded_gf/superseded.tsv
(cd $R2/superseded_gf/L00 && sha256sum c00025.npz c00026.npz | cut -c1-64 | paste - - ) ; cut -c1-64 $R2/superseded_gf/L00/c00025.npz.sha256 $R2/superseded_gf/L00/c00026.npz.sha256 | paste - -
echo "-- list again (expect none)"; python3 $SUP $R2 2>&1 | grep -v Warn | head -1
rm -rf $R2
