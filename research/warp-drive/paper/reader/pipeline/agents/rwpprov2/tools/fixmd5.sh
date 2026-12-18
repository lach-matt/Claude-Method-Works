#!/bin/bash
# R-WP-PROV2: md5 of every code_fix file beside the md5 of the file it replaces in prov_p1A2, and the unified diff
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov2
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
cd $R/code_fix
: > $R/code_fix.md5; : > $R/code_fix.diff
for f in $(find . -type f ! -name '*.pyc' | sed 's#^\./##' | sort); do
  n=$(md5sum < $f | cut -c1-32); o=$(md5sum < $S/wpprov2/prov_p1A2/$f | cut -c1-32)
  echo "$n  $f" >> $R/code_fix.md5
  echo "# $f  was $o  now $n" >> $R/code_fix.diff
  diff -u $S/wpprov2/prov_p1A2/$f $f >> $R/code_fix.diff
done
cat $R/code_fix.md5; md5sum $R/code_fix.md5 $R/code_fix.diff
