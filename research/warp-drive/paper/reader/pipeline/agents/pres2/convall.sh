#!/bin/sh
# P-RES2: chunk files of one seed -> levelS conversion lattices, per case (variant x chart), and the spec list.
# usage: convall.sh SEED     writes cv/SEED_<case>_<var><chart>/ and prints, per case, "RIG_GRES spec" and "MULTI specs"
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2
cd "$G" || exit 1
S=$1
if [ "$S" = 1 ]; then MUA=1e-5; MUD=1e-6; LD=S1; else MUA=3e-5; MUD=3e-6; LD=S2; fi
for V in v0 v2 v3 v4 v4w; do
  python3 -B conv.py $S A $V A cv/${S}A_${V}e > /dev/null || exit 1
  python3 -B conv.py $S X $V $LD cv/${S}D_${V}e > /dev/null || exit 1
done
for V in v0 v4 v4w; do
  python3 -B conv.py $S A $V g cv/${S}A_${V}g $MUA > /dev/null || exit 1
  python3 -B conv.py $S X $V g cv/${S}D_${V}g $MUD > /dev/null || exit 1
done
for C in A D; do
  L=sub2x; [ $C = A ] && L=sub2xA
  M=""
  for d in cv/${S}${C}_*; do M="$M;$d/s${S}_${L}_c*.npz|$L.npz"; done
  echo "$C ${M#;}"
done
