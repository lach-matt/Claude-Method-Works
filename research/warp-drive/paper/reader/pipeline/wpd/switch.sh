#!/bin/bash
# At the end of the reference rerun's column 19 (its checkpoint written), restart it on two threads in place of four,
# then start the jets pass's two workers at production's share (autogroup 0, nice 5).  Nothing of a column is lost.
# Abort cleanly before the switch: touch $P/logs/switch.STOP.
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
B=$S/bsolv/s1C_r; L=$B/s1C.log; P=$S/wpdp; RUN=$P/runs/p1A; LOG=$P/logs/switch.log
PID=9455; COL="Q1 column 19/30"
log() { echo "$(date -u +%FT%TZ) $*" >> $LOG; }
isref() { [ -d /proc/$1 ] && [ "$(tr '\0' ' ' < /proc/$1/cmdline)" = "../solver_qd_fix s1C.cfg " ] && [ "$(readlink /proc/$1/cwd)" = "$B" ]; }
log "switch start (pid $$): waiting for '$COL' and its checkpoint; reference pid $PID"
isref $PID || { log "pid $PID is not the reference: nothing done"; exit 1; }
[ -f $RUN/config.json ] || { log "no $RUN/config.json: nothing done"; exit 1; }
# the column's line, then a 'checkpoint written' line after it
done_col() { awk -v c="$COL" 'index($0, c) {f = NR} f && NR > f && /checkpoint written/ {ok = 1} END {exit !ok}' $L; }
until done_col; do
  [ -f $P/logs/switch.STOP ] && { log "STOP file: nothing done"; exit 0; }
  isref $PID || { log "reference $PID ended before its column did: nothing done"; exit 1; }
  sleep 20
done
log "column ended: $(grep -F "$COL" $L | tail -1)"
isref $PID || { log "pid $PID is no longer the reference: nothing done"; exit 1; }
sed -i 's/^threads 4$/threads 2/' $B/s1C.cfg
grep -q '^threads 2$' $B/s1C.cfg || { log "cfg not changed to threads 2: nothing more done"; exit 1; }
n0=$(grep -c '^RESUME' $L)
kill -TERM $PID
for i in $(seq 1 120); do [ -d /proc/$PID ] || break; sleep 0.5; done
[ -d /proc/$PID ] && { log "reference $PID did not exit after TERM: stopping here (cfg says threads 2)"; exit 1; }
log "reference $PID stopped; checkpoint $(ls -l --time-style=+%FT%T $B/s1C.ckpt | awk '{print $5, $6}')"
( cd $B && setsid nohup nice -n 5 ../solver_qd_fix s1C.cfg > run.out 2>&1 < /dev/null & )
for i in $(seq 1 400); do [ "$(grep -c '^RESUME' $L)" -gt "$n0" ] && break; sleep 3; done
NEW=$(pgrep -f '^../solver_qd_fix s1C.cfg$' | head -1)
log "reference resumed: pid ${NEW:-none}; $(grep '^RESUME' $L | tail -1)"
grep '^RESUME' $L | tail -1 | grep -q 'threads 2' || { log "no RESUME with threads 2: jets pass NOT started"; exit 1; }
[ -f $P/logs/switch.STOP ] && { log "STOP file: jets pass not started"; exit 0; }
cd $P && WPD_AUTOGROUP=0 WPD_NICE=5 bash $P/run/wpd_run.sh start $RUN 2 >> $LOG 2>&1
log "jets pass start returned $?"
sleep 30
bash $P/run/wpd_run.sh status $RUN >> $LOG 2>&1
log "switch done"
