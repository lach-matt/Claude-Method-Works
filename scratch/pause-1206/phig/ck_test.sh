#!/bin/bash
# PHI-G: the checkpoint guard on tB2 (new --out): pilot, resume, refused resume with another batch size
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/phig
O=grho_tB2_ck
A="--dir tB2 --cfg tB2.cfg --layout 1A --elements 2,1 --out $O"
echo "== run 1: --batch 4 --batches 1"; python3 cpujob.py python3 prodbg.py grho $A --batch 4 --batches 1 2>&1 | grep -v "^  block"
echo "== run 2: the same (resume)"; python3 cpujob.py python3 prodbg.py grho $A --batch 4 --batches 1 2>&1 | grep -v "^  block"
echo "== run 3: --batch 8 --batches 1 (must be refused)"; python3 cpujob.py python3 prodbg.py grho $A --batch 8 --batches 1 2>&1 | grep -v "^  block" | tail -3
