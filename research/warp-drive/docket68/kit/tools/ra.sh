# $1 = pre|post
S=/tmp/claude-0/s/274122499401/scratchpad; cd /home/user/Claude-Method-Works/research/warp-drive/docket68; mkdir -p $S/r1071/$1
L=$(grep -lE "ROWS-998|PREMISES-998|STATEMENT-998|WARPTHEOREM|SIGNS-998|TABLE-998|laterwords|CHECK-GRIP-1068|CHECK-INTURN|CHECK-LONGHOLE|CHECK-EXPERIMENT|JOINS-998|table_998|chainmap|bulkmap" lemmas/*.py | sed 's/lemmas.//; s/.py$//')
echo $L | tr ' ' '\n' | xargs -P3 -I{} sh -c 'timeout 90 python3.11 -B lemmas/{}.py --selftest > '$S/r1071/$1'/{}.txt 2>&1; c=$?; echo "{} $c $(tail -1 '$S/r1071/$1'/{}.txt | sed "s/[0-9.]* s\b//g" | cut -c1-110)"' | sort > $S/r1071/$1.txt
