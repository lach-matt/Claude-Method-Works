#!/bin/bash
# plan level 0: every V0x cell -> chart boxes, x cut into NX pieces; the coarse tier's boxes; config.json with the bindings
. "$(dirname "$0")/env.sh"
[ "$(md5sum "$COVER" | cut -c1-32)" = "$COVER_MD5" ] || { echo "cover md5 differs"; exit 2; }
( cd "$CODE" && md5sum -c --quiet code.md5 ) || { echo "code differs from code.md5"; exit 2; }
$J init "$RUN" --cover "$COVER" --nx "$NX" --nxc 8 --coarse 6 --m0 coarse --chunk-cells 2 --chunk-coarse 4 --blocks p1A
