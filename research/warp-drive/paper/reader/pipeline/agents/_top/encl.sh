#!/bin/bash
# usage: encl.sh file line...
f=$1; shift
for n in "$@"; do
  lab=$(awk -v n=$n 'NR<=n && /\{#(thm|lem|prop|cor|def|rem|sec):[^}]*\}/ {match($0,/\{#(thm|lem|prop|cor|def|rem|sec):[^}]*\}/); l=substr($0,RSTART,RLENGTH); ln=NR} END{print ln": "l}' "$f")
  echo "$f:$n -> $lab"
done
