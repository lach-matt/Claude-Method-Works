for spec in "2 2 3.0 1.8 1.5" "1 1 3.0 1.8 1.5" "1 2 3.0 1.8 1.5" "2 1 3.0 1.6 1.4"; do set -- $spec
  python3 /home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/cert3.py s2A ../tab_30_z.pkl $1 $2 6 6 6 $3 $4 $5 128 0 m30_$1$2.json 2>&1 | grep -E 'majorant|Error|error'
done
