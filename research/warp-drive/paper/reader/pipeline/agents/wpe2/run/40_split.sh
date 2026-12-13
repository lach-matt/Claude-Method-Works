#!/bin/bash
# plan level LEVEL+1 from the cells failing at LEVEL:  40_split.sh LEVEL [S] [NXMULT]
. "$(dirname "$0")/env.sh"
$J split "$RUN" --level "${1:-0}" --s "${2:-$SM}" --nx-mult "${3:-1}"
