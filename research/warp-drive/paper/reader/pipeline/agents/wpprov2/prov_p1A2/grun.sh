#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2/prov_p1A2/cons/wpp
EV=ev/wppdump_s1_-2.0_mu1e-05_sb0.0003_x0.2.npz; SG=sg/sgdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz
WPP_RW=0 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2/prov_p1A2/job.sh g_stub.log 3000 python3 wpp_e2e.py $EV $SG 50
WPP_RW=0 WPPROV_STORE=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2/prov_p1A2/p1Acopy WPPROV_CASE=1A WPPROV_TRACE=60 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2/prov_p1A2/job.sh g_store_p1A.log 4000 python3 wpp_e2e.py $EV $SG 50
