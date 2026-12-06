#!/bin/bash
echo 10 > /proc/self/autogroup 2>/dev/null   # CPU policy (coordinator): autogroup nice 10
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep
$P/tests/qtests.sh; $P/tests/chunk3.sh; echo ALLDONE > $P/tests/alltests.done
