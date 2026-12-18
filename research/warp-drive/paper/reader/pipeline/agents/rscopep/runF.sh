#!/bin/bash
# usage: runF.sh TAG STORE [SU]  -- WPF hybrid on a copy of the store, in S/rscopep/w only
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad; R=$S/rscopep
TAG=$1; ST=$2; SU=$3
cd $R/w/cons/wpf
export WPPROV_HOME=$R/w
exec $R/w/job.sh f_$TAG.log 5400 env RSP_TAG=$TAG ${SU:+RSP_SU=$SU} WPPROV_STORE=$ST WPPROV_CASE=1A WPPROV_TRACE=0 WPPROV_ACCT=$R/w/out/f_${TAG}_acct.json python3 wpfrun_r.py 1 A
