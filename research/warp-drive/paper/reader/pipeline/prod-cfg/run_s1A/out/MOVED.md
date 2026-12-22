# Element files moved to the repository

2026-12-11T15:24:47Z: on the author's instruction (move, do not delete), the local copies of elem_00.bin and
elem_01.bin were removed after their copies in the repository were checked. Both are on the never-merged branch
ccr-af9edcf6-checkpoint of lach-matt/Claude-Method-Works (commit a87b093 and earlier), under handoffs/s1A/elem_00/
and handoffs/s1A/elem_01/, in 95 MB parts with parts.sha256. Before removal, the concatenated parts, the local file and
the recorded checksum agreed:

- elem_00.bin  34cf8d16443ad2cdb1e4b69eb6656527923f714f793599a69c88042a9489984f  (1,124,559,907 bytes)
- elem_01.bin  2bd04a114b606a1fedc51578105d1e021cb6dcada3486a1ad19027a2071eaf27  (519,265,727 bytes)

To restore one (from a clone of that branch):

    cat handoffs/s1A/elem_00/elem_00.bin.part* > elem_00.bin && sha256sum -c elem_00.bin.sha256
- elem_02.bin  82d84af3d40d7e9e6ba5c381e8ccee89a9cd7940c01824928dff3b8415d2b147  moved 2026-12-11T18:04:13Z (branch ccr-af9edcf6-checkpoint at 067d0d8)
- elem_03.bin  47d874f5621f4c8da69c2e19dc7b5568df0b0c3f512bd2dfab7d707e41ed081c  moved 2026-12-11T21:21:08Z (branch ccr-af9edcf6-checkpoint at 78ec739)
- elem_04.bin  a8e14bfa55da627e03b5ac9351d67c2458f9717e3f9c85c2d9ae4b558be52652  moved 2026-12-11T22:53:58Z (branch ccr-af9edcf6-checkpoint at 17d857f)
- elem_05.bin  32d48016c9db0bd96fcc90ed7059502235a8176d046ac3824eb2acf66cd127da  moved 2026-12-12T00:28:57Z (branch ccr-af9edcf6-checkpoint at 27d25cc)

2026-12-12T00:37:09Z: elem_00.bin to elem_05.bin restored from the branch (each checked against its sha256) for
`rule assemble`, then removed again; the assembled case (case.txt 51bac7e8…, digests.txt c96e8a09…) is kept here for
the jets pass and is on the branch too (handoffs/s1A/case/, in 95 MB parts, branch at cbc0bcb6b148f33be0ba7c3e27b1210612e2aa73).
