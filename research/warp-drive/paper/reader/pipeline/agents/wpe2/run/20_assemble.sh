#!/bin/bash
# per cell and x piece: the max (upper) / min (lower) over every box meeting it; level >= 1 intersected with the parent
. "$(dirname "$0")/env.sh"
$J assemble "$RUN" --level "${1:-0}"
