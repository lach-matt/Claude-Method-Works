#!/bin/bash
# the covering check and the verdict per V0x cell (exit 0 iff every cell is certified at s)
. "$(dirname "$0")/env.sh"
$J verify "$RUN" --s "${1:-$SM}"
