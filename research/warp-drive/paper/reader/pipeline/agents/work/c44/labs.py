import sys
sys.dont_write_bytecode = True
sys.path.insert(0, "/home/user/Claude-Method-Works/research/warp-drive/paper/reader")
import assemble as A
_, labels, _ = A.number(A.load())
for k in sys.argv[1:]:
    print(k, "->", labels.get(k))
