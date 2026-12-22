#!/bin/bash
# WP-CPF2 measurement queue, one job at a time through job.sh (each refuses below 4,000 MB available).
# Each step writes its own log and result; a step already done (result present) is skipped, so the queue can be rerun.
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf2
cd $W
run() { local out=$1; shift; local log=$1; shift
  if [ -f "$out" ] && [ "$(python3 -c "import json,sys;d=json.load(open('$out'));print(d.get('complete',1))" 2>/dev/null)" != "0" ]; then
    echo "skip $out"; return 0; fi
  ./job.sh $log 5900 "$@"; echo "$(date -u +%FT%TZ) $out rc $?"; }
B=pilot/tB2b
run res/prod_m0_b2.json logs/prod_m0_b2.log python3 vm.py scripts/prodtime.py $B $B/store/L00/c00100.npz 0 2 res/prod_m0_b2.json cpfm0
run res/prod_m2_b2.json logs/prod_m2_b2.log python3 vm.py scripts/prodtime.py pilot/tB2 pilot/tB2/store/L00/c00100.npz 2 2 res/prod_m2_b2.json cpf
run res/meetstat_s1x.json logs/meetstat.log python3 scripts/meetstat.py res/meetstat_s1x.json pilot/s1x:cpf pilot/s1x:cpf0
run res/split_m0.json logs/split_m0.log python3 vm.py scripts/splitmeas.py $B res/split_m0.json 0 "-0.999,-0.749,-0.499,-0.048,0.999" "1,1;2,1;4,1;8,1;8,2" 0.7442 5 9
run res/split_m0_t4.json logs/split_m0_t4.log python3 vm.py scripts/splitmeas.py $B res/split_m0_t4.json 0 "-0.048" "1,1;1,2;4,1;4,2;8,2" 0.7442 4 9
run res/split_m0_v07.json logs/split_m0_v07.log python3 vm.py scripts/splitmeas.py $B res/split_m0_v07.json 0 "-0.048,-0.999" "1,1;2,1;4,1" 0.7442 5 9 -0.7766
run res/split_m0_v10.json logs/split_m0_v10.log python3 vm.py scripts/splitmeas.py $B res/split_m0_v10.json 0 "-0.048" "1,1;2,1" 0.7442 5 9 -0.3839
run res/split_m1.json logs/split_m1.log python3 vm.py scripts/splitmeas.py $B res/split_m1.json 1 "-0.048,-0.999" "1,1" 0.7442 5 9
run res/split_m3.json logs/split_m3.log python3 vm.py scripts/splitmeas.py $B res/split_m3.json 3 "-0.048" "1,1" 0.7442 5 1
run res/meetprod_m1.json logs/meetprod_m1.log python3 vm.py scripts/meetprod.py $B res/meetprod_m1.json 1 4 0.7442,-0.999,-0.048
echo "$(date -u +%FT%TZ) queue done"
