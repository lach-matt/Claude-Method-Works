#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2/prov_p1A2/cons/wpe
for t in tamper md5 interior noside hole; do
  WPPROV_STORE=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2/prov_p1A2/test/$t WPPROV_EXPECT=tB2 WPPROV_CASE=1A /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2/prov_p1A2/job.sh e_ref_$t.log 900 python3 e_run.py 1A 1 --prov store --out /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2/prov_p1A2/out/e_ref_$t.json
done
WPPROV_STORE=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2/prov_p1A2/pilot/tB2b WPPROV_EXPECT=tB2 WPPROV_CASE=1A /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2/prov_p1A2/job.sh e_pure_tB2b.log 900 python3 e_run.py 1A 1 --prov store --pure --out /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2/prov_p1A2/out/e_pure_tB2b.json
