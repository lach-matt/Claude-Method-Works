# SCOPE-K: the round-25 optima, one line per case: NAME|S N U MU|PRE (restricted grids)|x*|ENVBASE
L4E="SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375"
L6E="SH_ROT=1 SH_CSTAR=0.375"
A4s1="1 4 -2.0 1e-05|G0V_TH=0.75 G0V_TH2=0.01 G0V_SB=1e-4 G0V_SPL=0.99|0.08"
A4s2="2 4 -2.0 3e-05|G0V_TH=0.6875 G0V_TH2=0.003 G0V_SB=1e-4 G0V_SPL=0.999|0.12"
S4s1="1 4 -1.1 1e-06|G0V_TH=0.75 G0V_TH2=0.1 G0V_SB=1e-3 G0V_SPL=0.95|0.65"
S4s2="2 4 -1.1 3e-06|G0V_TH=0.8125 G0V_TH2=0.03 G0V_SB=1e-4 G0V_SPL=0.95|0.8"
A6s1="1 6 -2.0 1e-05|G0V_TH2=0.03 G0V_SB=3e-4 G0V_SPL=0.999|0.95"
A6s2="2 6 -2.0 3e-05|G0V_TH2=0.03 G0V_SB=3e-4 G0V_SPL=0.999|0.95"
S6s1="1 6 -1.1 1e-06|G0V_TH2=0.03 G0V_SB=3e-4 G0V_SPL=0.999|0.4"
S6s2="2 6 -1.1 3e-06|G0V_TH2=0.03 G0V_SB=1e-4 G0V_SPL=0.999|0.95"
# job SUF CASEVAR LEVELENV EXTRAENV  -> prints "SUF|ENV G0L_XL=0.05,x*|S N U MU|PRE"
job() { c=$(eval echo \"\$$2\"); a=$(echo "$c" | cut -d'|' -f1); p=$(echo "$c" | cut -d'|' -f2); x=$(echo "$c" | cut -d'|' -f3); echo "$1|$3 $4 G0L_XL=0.05,$x|$a|$p"; }
