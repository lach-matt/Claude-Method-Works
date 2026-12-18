import re, json, sys
src = sys.argv[1]
lines = open(src, encoding="utf-8").read().split("\n")
entries, cur = [], None
for i, ln in enumerate(lines, 1):
    if ln.startswith("- ["):
        cur = {"line": i, "text": ln[2:]}
        entries.append(cur)
    elif cur and ln.startswith("  "):
        cur["text"] += " " + ln.strip()
    else:
        cur = None
out = []
for e in entries:
    t = e["text"]
    m = re.match(r"\[([^\]]+)\] (.*?), \*(.*?)\*,? ?(.*)$", t)
    key, auth, title, rest = m.groups()
    dois = [x.rstrip(";,.") for x in re.findall(r"doi[:,]\s*(10\.\S+?)[,.;]?(?=\s|$)", rest)]
    arx = re.findall(r"arXiv:(\S+)", rest)
    urls = re.findall(r"https?://\S+?(?=[,.]?(?:\s|$))", rest)
    years = re.findall(r"\((\d{4})", rest)
    out.append(dict(key=key, line=e["line"], authors=[a.strip() for a in auth.split(",")], title=title, rest=rest,
                    dois=dois, arxiv=arx, urls=urls, years=years))
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
for o in out:
    print(o["key"], "|", o["dois"], "|", o["arxiv"], "|", o["years"])
