#!/bin/bash
# R-SCOPE-P: h.py (R-WPH f9c4165b, read only) on h_conv copies of 1DA_form_cr1.json with W and S_F moved; outputs here only
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
H=$S/rwph/code_fix/wph; C=$H/cases/1DA_form_cr1.json; W=$S/wpprov/cons/wph; O=$S/rscopep/h
export PYTHONDONTWRITEBYTECODE=1
run() { tag=$1; shift; python3 $W/h_conv.py $C $O/c_$tag.json "$@" > /dev/null && echo -n "$tag ($*): " && python3 $H/h.py run $O/c_$tag.json $O/r_$tag.json; }
run base
run wpprov --dW 0.3934 --dSF 1.1339
run wpprov_sum --dW 0.3934 --dSF 0.7522
run sp46_outer --dW 0.5431 --dSF 1.5985
run sp46_sum --dW 0.5431 --dSF 1.2367
run sp46_sum_W0 --dW 0 --dSF 1.2367
run sp46_W_only --dW 0.5431
