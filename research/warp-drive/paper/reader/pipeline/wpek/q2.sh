#!/bin/sh
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek || exit 1
./job.sh t_full out/t_wpek_full.log python3 t_wpek.py
./job.sh r1ca_1A_n out/r1ca.log python3 r1ca.py 1A --d0 1 --dmax 4 --split dual --rounds 25 --rtol 1e-5 --tag A1n
