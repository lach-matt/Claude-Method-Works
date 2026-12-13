#!/bin/bash
# WPE's R2 (R-WPE's fixed ratetest 82f7b04f) on the assembled ends at V0x * s:  30_r2.sh LEVEL [S]
. "$(dirname "$0")/env.sh"
$J r2 "$RUN" --level "${1:-0}" --s "${2:-$SM}"
