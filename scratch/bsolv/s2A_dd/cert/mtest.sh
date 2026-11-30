for e in "2 2" "1 1" "1 2" "2 1"; do set -- $e
  for rho in "2.0 1.6 1.6" "1.8 1.5 1.5"; do
    python3 /home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/cert3.py s2A ../tab_e_z.pkl $1 $2 6 6 6 $rho 128 0 m_$1$2_$(echo $rho | tr ' ' '_').json 2>&1 | grep -E 'majorant|prepared|Error|error' 
  done
done
