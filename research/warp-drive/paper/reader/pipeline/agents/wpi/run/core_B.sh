#!/bin/bash
# S5 (WP-I), core B: the strip regions touching (2,1) first and its overlap file, then the other regions and overlap
# files, then the own parts of (2,2) and (1,2).
source "$(dirname "${BASH_SOURCE[0]}")/lib.sh"
for k in 4 2 0; do until_done region $k || exit 1; done
until_done agg 21 || exit 1
try_partial_21
for k in 1 3; do until_done region $k || exit 1; done
for e in 11 12 22; do until_done agg $e || exit 1; done
until_done scan 22 || exit 1
until_done own 22 || exit 1
until_done scan 12 || exit 1
until_done own 12 || exit 1
try_sum
