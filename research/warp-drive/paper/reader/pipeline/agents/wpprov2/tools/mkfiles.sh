#!/bin/bash
# WP-PROV2: section 11 of the report: code.md5 regenerated, then the md5 table (filelist.py)
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2
cd $W
python3 tools/filelist.py --code-md5 > tmp/files_table.md 2> tmp/files_code.txt || exit 1
N=$(wc -l < prov_p1A2/code.md5); M=$(md5sum < prov_p1A2/code.md5 | cut -c1-32)
( cd prov_p1A2 && md5sum -c --quiet code.md5 ) > tmp/files_check.txt 2>&1; C=$?
{
echo "## 11. Files and md5s"
echo
echo "Every md5 below was measured when this report was assembled (\`tools/filelist.py\`). \`prov_p1A2/code.md5\` was"
echo "regenerated over every program of the copy: $N files, the \`.py\` and \`.sh\` files, the kept originals"
echo "(\`FILE.<md5[:8]>\`, \`.wl2orig\`), \`README.txt\` and \`vendor/\`. It leaves out \`p1Acopy\`, \`pilot\`, \`test\`, \`out\`,"
echo "\`logs\` and \`__pycache__\`. **code.md5's own md5 is $M.** \`cd S/wpprov2/prov_p1A2 && md5sum -c code.md5\`"
echo "checks every line (exit $C at assembly)."
echo
cat tmp/files_table.md
} > draft_files.md
echo "code.md5 $N lines md5 $M check rc $C"
