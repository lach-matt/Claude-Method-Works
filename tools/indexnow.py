#!/usr/bin/env python3
"""Tell the search engines that take IndexNow which pages of the site a deploy changed.

IndexNow (indexnow.org) is free and needs no account: whoever changes a page sends its address to one endpoint, and
the engines that take part share it -- Bing, Yandex, Naver, Seznam, Yep and Amazon, not Google. What proves the sender
speaks for the site is a file on it that holds the key below. It is public by design and is no secret; the site stands
in a directory of its host, so the file does too, and its address is sent as keyLocation, which lets it speak for that
directory and nothing outside it.

.github/workflows/pages.yml runs this after each deploy, with the files that changed since the last one that succeeded.
IndexNow's own rules decide what is sent: only what changed, never the whole site at once, and not the same address
over and over, since each one sent counts against what an engine is willing to read here. So:

  * an address of the sitemap is sent when its own file changed; one the sitemap does not list is never sent;
  * the front page is sent when the explorer changed: its page, its script, or its data outside data/papers/;
  * the Warp page, which follows a map that changes many times a day, is sent with the day's first deploy only,
    when the map has changed since the last day's first.

    git diff --name-only LAST HEAD -- public | python3 tools/indexnow.py --changed - --last 2026-12-28 [--dry-run]
    python3 tools/indexnow.py --verify     # the key file is there and holds the key
    python3 tools/indexnow.py --selftest

Standard library only. A refusal by the endpoint is printed as a warning and does not fail the deploy, which is done.
"""
import argparse
import datetime
import json
import os
import sys
import time
import urllib.error
import urllib.request
from xml.etree import ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(os.path.dirname(HERE), "public")
SITE_URL = "https://lach-matt.github.io/Claude-Method-Works/"
KEY = "77e174a0387b731dcd933ad8e8189db2"
ENDPOINT = "https://api.indexnow.org/indexnow"
WARP = "warp/index.html"
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
MEANS = {200: "taken", 202: "taken; the key is still to be checked", 400: "not in the right form",
         403: "the key file was not found or does not hold the key", 422: "an address outside the key's directory, or too often",
         429: "too many in a short time"}


def addresses(sitemap):
    """The sitemap's addresses as {file under public/: address}, in its order."""
    locs = [u.findtext(NS + "loc").strip() for u in ET.fromstring(sitemap).iter(NS + "url")]
    return {(loc[len(SITE_URL):] or "index.html"): loc for loc in locs if loc.startswith(SITE_URL)}


def explorer(f):
    """Whether a file is the explorer's: its page, its script, or its data, a paper's own files apart."""
    return f == "index.html" or (f.endswith(".js") and not f.startswith("data/papers/"))


def to_tell(changed, listed, last, today, map_day):
    """The addresses to send: of the files changed, those the sitemap lists, and the Warp page once a day.

    changed: files under public/, without that prefix.  last: the day (YYYY-MM-DD, UTC) of the last deploy that
    succeeded, None when there was none.  map_day: the day of the map the Warp page holds, None when it has none.
    """
    changed = set(changed)
    out = [f for f in listed if f in changed and f != WARP]
    if "index.html" in listed and "index.html" not in out and any(map(explorer, changed)):
        out.insert(0, "index.html")
    if WARP in listed and (last is None or last < today) and (WARP in changed or (last and map_day and map_day >= last)):
        out.append(WARP)
    return [listed[f] for f in out]


def body(urls):
    return {"host": SITE_URL.split("/")[2], "key": KEY, "keyLocation": SITE_URL + KEY + ".txt", "urlList": urls}


def key_is_live(url=None, waits=(0, 5, 15, 30)):
    """Whether the site serves the key: the first deploy that carries it may take a moment to be seen."""
    for w in waits:
        time.sleep(w)
        try:
            with urllib.request.urlopen(url or SITE_URL + KEY + ".txt", timeout=20) as r:
                if r.read().decode("utf-8", "replace").strip() == KEY:
                    return True
        except (urllib.error.URLError, OSError):
            pass
    return False


def tell(urls, endpoint=ENDPOINT, waits=(0, 10, 30, 60)):
    """Send the addresses; (status, what it means). An endpoint that is down or busy is asked again: the next deploy
    looks only at what changed after this one, so what is lost here is left to the sitemap. A refusal is not asked twice."""
    for w in waits:
        time.sleep(w)
        code, means = _send(urls, endpoint)
        if code and code != 429 and code < 500:
            break
    return code, means


def _send(urls, endpoint):
    req = urllib.request.Request(endpoint, json.dumps(body(urls)).encode("utf-8"), {"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            code = r.status
    except urllib.error.HTTPError as e:
        code = e.code
    except (urllib.error.URLError, OSError) as e:
        return 0, "not reached: %s" % getattr(e, "reason", e)
    return code, MEANS.get(code, "an answer IndexNow's pages do not name")


def verify(public=PUBLIC):
    p = os.path.join(public, KEY + ".txt")
    ok = os.path.isfile(p) and open(p, "rb").read() == KEY.encode("ascii")
    print("  public/%s.txt  %s" % (KEY, "ok" if ok else "MISSING, or it does not hold the key"))
    return 0 if ok else 1


def map_day_of(public=PUBLIC):
    sys.path.insert(0, HERE)
    import warpmap
    try:
        with open(os.path.join(public, WARP), "rb") as fh:
            got = warpmap.unwrap(fh.read())
    except OSError:
        return None
    return got[2][:10] if got else None


def selftest():
    import http.server
    import threading
    results = []

    def check(what, got, want):
        results.append(got == want)
        print("%s  %s%s" % ("ok  " if got == want else "FAIL", what, "" if got == want else "\n      got  %r\n      want %r" % (got, want)))

    with open(os.path.join(PUBLIC, "sitemap.xml"), "rb") as fh:
        listed = addresses(fh.read())
    U = lambda *fs: [SITE_URL + ("" if f == "index.html" else f) for f in fs]
    T, Y, B = "2026-12-29", "2026-12-28", "2026-12-27"
    page, pdf = "data/papers/tower/index.html", next(f for f in listed if f.endswith(".pdf"))
    check("every address of the sitemap is a file of the site", [f for f in listed if not os.path.isfile(os.path.join(PUBLIC, f))], [])
    check("the front page, the Warp page and a paper's page are among them", [f in listed for f in ("index.html", WARP, page)], [True] * 3)
    check("the key file holds the key and nothing else", verify(), 0)
    check("the key is one IndexNow takes: 8 to 128 letters, figures and dashes", 8 <= len(KEY) <= 128 and all(c.isalnum() and c.isascii() or c == "-" for c in KEY), True)
    check("nothing changed, nothing sent", to_tell([], listed, T, T, T), [])
    check("a paper's page and PDF are sent when they change, and nothing beside them", to_tell([page, pdf], listed, T, T, T), [listed[f] for f in listed if f in (page, pdf)])
    check("a style, a figure, the key, the sitemap and the ownership file send nothing",
          to_tell(["style.css", "data/papers/tower/figure-1.png", KEY + ".txt", "sitemap.xml", "robots.txt", "google0ea082f8acaf644f.html"], listed, T, T, T), [])
    check("a paper's own script is not the explorer's", to_tell(["data/papers/vaidya/chapter-1.js"], listed, T, T, T), [])
    check("the explorer's script or data send the front page, once", [to_tell(c, listed, T, T, T) for c in (["script.js"], ["data/papers.js", "index.html"])], [U("index.html")] * 2)
    check("the Warp page goes with the day's first deploy", to_tell([WARP], listed, Y, T, T), U(WARP))
    check("and not with a later one the same day", to_tell([WARP], listed, T, T, T), [])
    check("what changed after the last day's first deploy goes with the next day's first, whatever that one changes", to_tell([page], listed, Y, T, Y), U(page, WARP))
    check("a map no newer than that is not sent again", to_tell([page], listed, Y, T, B), U(page))
    check("with no deploy before, what changed is sent", to_tell([WARP, page], listed, None, T, T), U(page, WARP))
    check("the day of the map is read from the page", (lambda d: d is not None and datetime.date.fromisoformat(d) >= datetime.date(2026, 12, 23))(map_day_of()), True)
    check("every address sent is in the key's directory, and the key's own address is too",
          all(u.startswith(SITE_URL) for u in [body([])["keyLocation"], *listed.values()]), True)

    seen, busy = [], []

    class H(http.server.BaseHTTPRequestHandler):
        def do_POST(self):
            seen.append((self.path, self.headers["Content-Type"], json.loads(self.rfile.read(int(self.headers["Content-Length"])))))
            self.send_response(busy.pop() if busy else int(self.path.rsplit("/", 1)[1])); self.end_headers()

        def do_GET(self):
            self.send_response(200); self.end_headers()
            self.wfile.write(KEY.encode() if self.path == "/key" else b"another")

        def log_message(self, *a):
            pass
    s = http.server.HTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    at = "http://127.0.0.1:%d/" % s.server_port
    urls = U("index.html", page)
    check("the endpoint is sent the host, the key, its address and the list, as JSON", (tell(urls, at + "200")[0], seen[-1][1:]),
          (200, ("application/json; charset=utf-8", {"host": "lach-matt.github.io", "key": KEY, "keyLocation": SITE_URL + KEY + ".txt", "urlList": urls})))
    check("a refusal is reported with its number and never raised", [tell(urls, at + str(c), (0,)) for c in (202, 403, 429)], [(c, MEANS[c]) for c in (202, 403, 429)])
    asked = lambda first, then, waits: (busy.extend(first), seen.clear(), tell(urls, at + str(then), waits)[0], len(seen))[2:]
    check("an endpoint down or busy is asked again until it takes them, a refusal once, and one that stays down no more than the tries given",
          [asked([503, 429], 200, (0, 0, 0, 0)), asked([], 403, (0, 0, 0, 0)), asked([], 503, (0, 0, 0))], [(200, 3), (403, 1), (503, 3)])
    check("the key is found where it is served, and not where something else is", [key_is_live(at + "key", (0,)), key_is_live(at + "other", (0,))], [True, False])
    s.shutdown()
    s.server_close()
    check("an endpoint that does not answer is reported, never raised", tell(urls, at + "200", (0, 0))[0], 0)
    print("%d of %d" % (sum(results), len(results)))
    return 0 if all(results) else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--changed", metavar="FILE", help="the files changed, one a line, as git names them; - for standard input")
    ap.add_argument("--last", metavar="YYYY-MM-DD", help="the day of the last deploy that succeeded")
    ap.add_argument("--dry-run", action="store_true", help="say what would be sent, and send nothing")
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.verify:
        return verify()
    if not a.changed:
        ap.error("--changed, --verify or --selftest")
    with (sys.stdin if a.changed == "-" else open(a.changed, encoding="utf-8")) as fh:
        changed = [x.strip()[len("public/"):] for x in fh if x.startswith("public/")]
    with open(os.path.join(PUBLIC, "sitemap.xml"), "rb") as fh:
        listed = addresses(fh.read())
    last = datetime.date.fromisoformat(a.last).isoformat() if a.last else None
    urls = to_tell(changed, listed, last, datetime.datetime.now(datetime.timezone.utc).date().isoformat(), map_day_of())
    print("%d file%s changed; %d address%s to send" % (len(changed), "s" * (len(changed) != 1), len(urls), "es" * (len(urls) != 1)))
    for u in urls:
        print("  " + u)
    if not urls or a.dry_run:
        return 0
    if not key_is_live():
        print("::warning::IndexNow was not told: the site does not serve the key file")
        return 0
    code, means = tell(urls)
    print("%s: %d, %s" % ("sent" if code in (200, 202) else "::warning::IndexNow did not take them", code, means))
    return 0


if __name__ == "__main__":
    sys.exit(main())
