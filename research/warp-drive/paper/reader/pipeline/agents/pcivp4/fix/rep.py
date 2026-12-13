import sys, json
body = open('body.md', encoding='utf-8').read()
R = json.load(open(sys.argv[1], encoding='utf-8'))
for i, (old, new) in enumerate(R):
    c = body.count(old)
    if c != 1:
        print("FAIL", i, c, old[:90]); sys.exit(1)
    body = body.replace(old, new)
open('body.md', 'w', encoding='utf-8').write(body)
print("ok", len(R))
