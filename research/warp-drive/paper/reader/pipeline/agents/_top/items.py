import os
os.chdir('/home/user/Claude-Method-Works/research/warp-drive/paper/reader')
P = open('proofs/P-K.md', encoding='utf-8').read().split('\n')
def L(a, b): return '\n'.join(P[a-1:b])
ITEMS = [
 (2, '71-explicit-constants', (332, 333), (337, 341)),
 (3, '03-theorems', (345, 345), (349, 356)),
 (4, '46-s27-nonlinear', (360, 360), (364, 365)),
 (5, '46-s27-nonlinear', (369, 369), (373, 375)),
 (6, '63-own-data', (379, 379), (384, 388)),
 (7, '63-own-data', (392, 394), (398, 402)),
 (8, '90-scope', (406, 407), (411, 414)),
 (9, '90-scope', (418, 419), (423, 425)),
]
