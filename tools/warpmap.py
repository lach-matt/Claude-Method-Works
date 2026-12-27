#!/usr/bin/env python3
"""warpmap.py -- the Warp page of the site, made from the research tree's own map.

The map is research/warp-drive/docket68/chainmap.html, a page without its outer shell (it begins at its <title>),
as the research session writes and publishes it. This program sets it in a shell -- the document's head, a
description, its canonical address, a link back to the site -- and writes public/warp/index.html. The map itself is
carried byte for byte, its internal file names and references included, by the author's decision of 2026-12-23: the
one addition is the site's name at the end of its <title>, which a browser's tab and a search engine show and the page
itself does not. The page names the commit it was made from and the md5 of the map, so --verify can take the map back
out of the page, without that addition, and hold it against both.

The page opens light whatever the reader's device is set to, and a button in its bar turns it dark and back, by the
author's decisions of the same day. The map has both sets of colours and takes the one its page's <html> names in
data-theme, so the shell names it. The choice is the explorer's own, kept under the same name: made on either, it
holds on both. The map has a light and dark switch of its own for where it stands alone. Here it is set aside: its
scripts, those that name data-theme, are carried as text that no browser runs, and its button is hidden.

It refuses a map that would be unsafe or broken as a page of this site. The explorer at the same address can hold a
reader's own API key in the browser's storage, and a script on any page here could read it: so a map with any other
script, a frame, an event handler or a style sheet from anywhere but Google Fonts is refused, and the page's own policy tells
the browser to run one script, the button's, which it names by its sha256, and no other. That policy is the wall: it stands before anything of the map's, a browser applies it
whatever it makes of the markup, and tools/sitecheck.mjs tries it in one. The refusals here are the check before it.
They read the map twice, as elements and as plain text, because a browser and Python's parser can take odd markup two
ways. It also refuses a map that already has its outer shell, or has not one title and one <h1>,
and any map whose page would not pass --verify: such a page is never written.

.github/workflows/warp-map.yml runs it whenever the map changes; see "The Warp page" in docs/WEB-INDEX.md.

    python3 tools/warpmap.py MAP.html --commit SHA --date 2026-12-23T02:03:30Z     write the page
    python3 tools/warpmap.py --recorded      the commit and date the page on the site was made from
    python3 tools/warpmap.py --verify        the page against the commit, the md5 and this program
    python3 tools/warpmap.py --selftest
"""
import argparse
import base64
import contextlib
import hashlib
import html
import io
import os
import re
import sys
import tempfile
from html.parser import HTMLParser

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_URL = "https://lach-matt.github.io/Claude-Method-Works/"
PAGE = "warp/index.html"                                   # from the site's root
OUT = os.path.join(REPO, "public", PAGE)
SUFFIX = " · The Master Index"
DESCRIPTION = ("The warp chain from start to finish: what happens at each stage of the trip, what decides it, "
               "and what is still open, updated as the research moves.")
FONTS = ("https://fonts.googleapis.com", "https://fonts.gstatic.com")
# the button's: it reads and writes the explorer's 'theme' and nothing else, and is the one script the page may run.
# Its text is what the policy's sha256 is of, so no other can stand in for it. Without scripting the button stays hidden
SCRIPT = """
(function () {
  var root = document.documentElement;
  function follow() {
    try { var t = localStorage.getItem('theme'); if (t === 'dark' || t === 'light') root.setAttribute('data-theme', t); } catch (e) { /* none */ }
  }
  follow();
  addEventListener('pageshow', function (e) { if (e.persisted) follow(); });      // back to a page the browser kept
  addEventListener('storage', function (e) { if (e.key === 'theme') follow(); });   // changed in another tab
  addEventListener('DOMContentLoaded', function () {
    var b = document.querySelector('.mi-bar .mi-theme');
    b.hidden = false;
    b.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('theme', next); } catch (e) { /* private window */ }
    });
  });
})();
"""
SCRIPT_HASH = "sha256-" + base64.b64encode(hashlib.sha256(SCRIPT.encode("utf-8")).digest()).decode("ascii")
POLICY = ("default-src 'none'; script-src '" + SCRIPT_HASH + "'; style-src 'unsafe-inline' https://fonts.googleapis.com; "
          "font-src https://fonts.gstatic.com; img-src 'self' data:; base-uri 'none'; form-action 'none'")
ICON = ("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27%3E%3Crect x=%272%27 "
        "y=%272%27 width=%2728%27 height=%2728%27 rx=%273%27 fill=%27%231f4e8c%27/%3E%3Ctext x=%2716%27 y=%2722%27 "
        "text-anchor=%27middle%27 font-family=%27Georgia,serif%27 font-size=%2717%27 font-weight=%27600%27 "
        "fill=%27%23ffffff%27%3EM%3C/text%3E%3C/svg%3E")

# light until the reader says otherwise, whatever the device is set to: the first is what the map's own rules look for;
# the second is for a browser that would darken a light page itself ("only" refuses that). The map's dark rules replace it
LIGHT = ' data-theme="light"'
SCHEME = '<meta name="color-scheme" content="only light">\n'

RECORD = "<!-- made by tools/warpmap.py, never by hand: map at commit %s, %s, md5 %s -->\n"
_RECORD = re.compile(r"<!-- made by tools/warpmap\.py, never by hand: map at commit ([0-9a-f]{40}), "
                     r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ), md5 ([0-9a-f]{32}) -->\n")
# what a map opens with: its title, links, styles and comments, before its first visible element
_HEAD = re.compile(r"(?:\s*(?:<title>.*?</title>|<link\b[^>]*>|<meta\b[^>]*>|<style\b[^>]*>.*?</style>|<script\b[^>]*>.*?</script>|<!--.*?-->))+", re.S | re.I)
_TITLE = re.compile(r"(<title>)(.*?)(</title>)", re.S | re.I)
# stands before each part of the map. It carries the map's md5, which no map can contain, so no text of a map's is one.
MARK = "<!-- map %s -->"

# the link back and the button, in the map's own colours; the class names are this program's, so no rule of the map's
# meets them. The last rule hides the map's own switch, whose id its checker, map_audit.py, holds
BAR_STYLE = ("<style>.mi-bar { display: flex; justify-content: space-between; align-items: baseline; flex-wrap: wrap; "
             "gap: 4px 18px; padding: 10px 20px; font-size: 14px; background: var(--surface, Canvas); "
             "border-bottom: 1px solid var(--rule, GrayText); } .mi-bar a { color: var(--ink, CanvasText); } "
             ".mi-bar .mi-name { font-weight: 600; text-decoration: none; } .mi-bar .mi-tools { display: flex; align-items: center; gap: 10px; } "
             ".mi-bar .mi-theme { margin: -8px -10px -8px 0; min-width: 36px; min-height: 36px; padding: 0; border: 0; border-radius: 6px; "
             "background: transparent; color: var(--ink, CanvasText); font: inherit; font-size: 21px; line-height: 1; cursor: pointer; } "
             ".mi-bar .mi-theme:hover { background: var(--sunk, transparent); } button#theme { display: none; }</style>\n")
BAR = ('<nav class="mi-bar" aria-label="Site"><a class="mi-name" href="../index.html">The Master Index</a>'
       '<span class="mi-tools"><a href="../index.html">Open the explorer</a><button type="button" class="mi-theme" '
       'aria-label="Toggle light or dark theme" title="Toggle theme" hidden>◐</button></span></nav>\n')
FOOT = "</body>\n</html>\n"


class _Reader(HTMLParser):
    """The elements of a map, for what stands in them."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, [(k, v or "") for k, v in attrs]))   # each one: of two alike, a browser takes the first

    def handle_decl(self, decl):
        self.tags.append(("!doctype", []))


# a script of the map's own light and dark switch: it names data-theme, and holds nothing a browser could read as the
# end of it, or as the start of another. Under HELD's tag it is text, which no browser runs, and it is escaped, so that
# no markup in it is markup wherever it stands. No map can contain HELD, since a script with an attribute is refused
_SCRIPT = re.compile(r"<script>((?:(?!<!--|(?i:</?script)).)*)</script>", re.S)
_HELD_ATTRS = [("type", "text/plain"), ("data-mi", "set-aside")]
HELD = "<script%s>" % "".join(' %s="%s"' % kv for kv in _HELD_ATTRS)
_HELD = re.compile(re.escape(HELD) + "([^<]*)</script>")


def _set_aside(text, leave_out=False):
    """The map with the scripts of its own switch as text, or without them."""
    return _SCRIPT.sub(lambda m: m.group(0) if "data-theme" not in m.group(1) else
                       "" if leave_out else HELD + html.escape(m.group(1), quote=False) + "</script>", text)


def _put_back(text):
    """The map again, from _set_aside's."""
    return _HELD.sub(lambda m: "<script>" + m.group(1).replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&") + "</script>", text)


BARRED = ("script", "iframe", "frame", "object", "embed", "base", "form", "portal")
# the same, looked for in the plain text, wherever they stand: in a comment, in a style, in a drawing
_BARRED_TEXT = re.compile(r"<(%s)[\s/>]" % "|".join(BARRED), re.I)
_HANDLER_TEXT = re.compile(r"<[a-z][^<>]*[\s/\"'](on[a-z]+)\s*=", re.I)


def _script_address(v):
    """Whether an attribute holds an address that runs as a script, read as a browser reads one: control characters
    and white space dropped, in any case; or, as a drawing's animation may, a list of them."""
    return any(p.startswith(("javascript:", "vbscript:", "data:text/html")) for p in re.sub(r"[\x00-\x20]", "", v).lower().split(";"))


def faults(text):
    """Why a map cannot be a page of this site; [] when it can."""
    held = _set_aside(text)
    text = _set_aside(text, leave_out=True)
    r = _Reader()
    r.feed(held)
    r.close()
    out = []
    if r.tags.count(("script", _HELD_ATTRS)) != held.count(HELD):
        out.append("a <script> of its own switch inside something else, a comment or an attribute")
    r.tags = [t for t in r.tags if t != ("script", _HELD_ATTRS)]
    n = lambda *names: sum(1 for t, _a in r.tags if t in names)
    if n("!doctype", "html", "head", "body"):
        out.append("it already has the outer shell of a page (a doctype, <html>, <head> or <body>)")
    for tag in ("title", "h1"):
        if n(tag) != 1:
            out.append("%d <%s> elements, where a page has one" % (n(tag), tag))
    m = _HEAD.match(text)
    if not m or not _TITLE.search(m.group(0)):
        out.append("it does not open with its title and styles")
    elif not text[m.end():].strip():
        out.append("nothing follows its styles")
    for tag in BARRED:
        if n(tag):
            out.append("%d <%s>: no page of this site may carry one" % (n(tag), tag))
        elif any(m.group(1).lower() == tag for m in _BARRED_TEXT.finditer(text)):
            out.append("<%s> in its text, where a browser might read it as an element: write it &lt;%s&gt;" % (tag, tag))
    for tag, a in r.tags:
        for k, v in a:
            if k.startswith("on"):
                out.append("an event handler, %s, on <%s>" % (k, tag))
            if _script_address(v):
                out.append("a script address on <%s>" % tag)
            if tag == "meta" and k == "http-equiv":
                out.append("a <meta http-equiv=%s>" % v)
        if tag == "link":
            for v in [v for k, v in a if k == "href"] or [""]:
                if not any(v == f or v.startswith(f + "/") for f in FONTS):
                    out.append("a <link> to %s, where only Google Fonts is loaded from outside" % (v or "nothing"))
    if not any(g.startswith("an event handler") for g in out):
        out += ["an event handler, %s, in its text, where a browser might read it as one" % m.group(1).lower() for m in _HANDLER_TEXT.finditer(text)]
    return sorted(set(out), key=out.index)


def wrap(source, commit, date):
    """The page, from the map's bytes. Raises ValueError with the reasons where the map is refused."""
    text = source.decode("utf-8")
    bad = faults(text)
    if bad:
        raise ValueError("; ".join(bad))
    head = _HEAD.match(text).group(0)
    md5 = hashlib.md5(source).hexdigest()
    record, mark = RECORD % (commit, date, md5), MARK % md5
    if not _RECORD.fullmatch(record):
        raise ValueError("a commit of 40 hexadecimal digits and a date as 2026-12-23T02:03:30Z, not %r and %r" % (commit, date))
    esc = lambda t: html.escape(t, quote=True)
    return ('<!DOCTYPE html>\n<html lang="en"%s>\n<head>\n<meta charset="utf-8">\n%s' % (LIGHT, SCHEME)
            + '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<meta http-equiv="Content-Security-Policy" content="%s">\n' % POLICY
            + record
            + '<meta name="description" content="%s">\n<link rel="canonical" href="%s">\n<link rel="icon" href="%s">\n'
              % (esc(DESCRIPTION), esc(SITE_URL + PAGE), ICON)
            + "<script>" + SCRIPT + "</script>\n" + BAR_STYLE
            + mark + _TITLE.sub(lambda m: m.group(1) + m.group(2) + SUFFIX + m.group(3), _set_aside(head), count=1)
            + "</head>\n<body>\n" + BAR + mark + _set_aside(text[len(head):]) + FOOT).encode("utf-8")


def unwrap(page):
    """(the map's bytes, commit, date, md5) back out of a page, or None where it is not one of these."""
    try:
        text = page.decode("utf-8")
    except UnicodeDecodeError:
        return None
    rec = _RECORD.search(text)
    parts = text.split(MARK % rec.group(3), 2) if rec else []
    if len(parts) != 3 or not parts[1].endswith("</head>\n<body>\n" + BAR) or not parts[2].endswith(FOOT):
        return None
    head = parts[1][:-len("</head>\n<body>\n" + BAR)]
    head = _TITLE.sub(lambda m: m.group(1) + m.group(2).removesuffix(SUFFIX) + m.group(3), head, count=1)
    return (_put_back(head + parts[2][:-len(FOOT)]).encode("utf-8"),) + rec.groups()


def page_faults(page):
    """What is wrong with a page on the site; [] when it is what this program makes of the map it names."""
    got = unwrap(page)
    if got is None:
        return ["not a page this program made"]
    source, commit, date, md5 = got
    if hashlib.md5(source).hexdigest() != md5:
        return ["the map in it has md5 %s, and the page names %s" % (hashlib.md5(source).hexdigest(), md5)]
    try:
        return [] if wrap(source, commit, date) == page else ["not what this program makes of the map in it"]
    except ValueError as ex:
        return [str(ex)]


def read_page(path=OUT):
    if not os.path.isfile(path):
        return None
    with open(path, "rb") as fh:
        return fh.read()


def verify(path=OUT):
    page = read_page(path)
    bad = ["missing"] if page is None else page_faults(page)
    if bad:
        print("  WARP PAGE public/%s  %s" % (PAGE, "; ".join(bad)))
        return 1
    _src, commit, date, md5 = unwrap(page)
    print("  %-52s ok (the map at %s, %s, md5 %s)" % ("public/" + PAGE, commit[:9], date, md5))
    return 0


def selftest():
    n = [0, 0]

    def check(name, got, want):
        n[0] += 1
        n[1] += got != want
        print("%s %s%s" % ("ok  " if got == want else "FAIL", name, "" if got == want else "\n     got  %r\n     want %r" % (got, want)))

    c, d = "0123456789abcdef0123456789abcdef01234567", "2026-12-23T02:03:30Z"
    head = '<title>A &amp; B</title>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=X">\n<style>\nh1 { color: red; }\n</style>\n'
    body = '<div id="a">\n<h1>One</h1><p>It names a &lt;script&gt; tag, ℓ and <a href="#a">here</a>.</p>\n</div>\n'
    src = (head + body).encode("utf-8")
    page = wrap(src, c, d)
    t = page.decode("utf-8")
    check("the map comes back out of the page byte for byte, with its commit, date and md5",
          unwrap(page), (src, c, d, hashlib.md5(src).hexdigest()))
    check("the page's body holds the map's own bytes, unchanged", body in t and "h1 { color: red; }" in t, True)
    r = _Reader()
    r.feed(t)
    names = [x for x, _a in r.tags]
    check("the page has one doctype, <html lang=en>, <head>, <body>, <title> and <h1>",
          [names.count(x) for x in ("!doctype", "html", "head", "body", "title", "h1")] + [dict(dict(r.tags)["html"]).get("lang")], [1] * 6 + ["en"])
    check("it opens light whatever the reader's device is set to: the map's dark rules and the browser are both told",
          (dict(dict(r.tags)["html"]).get("data-theme"), [dict(a)["content"] for x, a in r.tags if x == "meta" and dict(a).get("name") == "color-scheme"]), ("light", ["only light"]))
    check("its title is the map's with the site's name", _TITLE.search(t).group(2), "A &amp; B · The Master Index")
    check("its description is 25 to 160 characters", 25 <= len(DESCRIPTION) <= 160, True)
    check("it links back to the site and names its own address", ('href="../index.html"' in t, SITE_URL + PAGE in t), (True, True))
    ran = re.findall(r"<script\b[^>]*>(.*?)</script>", t, re.S)
    check("its policy runs one script, the button's, by the sha256 of its text, and loads no more than Google Fonts",
          ("default-src 'none'" in t, re.findall(r"script-src ([^;]*);", t), ran == [SCRIPT], sorted(set(re.findall(r"https?://[^\s;'\"]+", POLICY)))), 
          (True, ["'sha256-%s'" % base64.b64encode(hashlib.sha256(ran[0].encode("utf-8")).digest()).decode()], True, sorted(FONTS)))
    check("that script reads and writes the reader's light or dark, and nothing else the browser keeps",
          (sorted(set(re.findall(r"localStorage\W\w+\('(\w+)'", SCRIPT))), SCRIPT.count("localStorage"), re.findall(r"fetch|XMLHttp|cookie|eval|import|https?:|innerHTML", SCRIPT)), (["theme"], 2, []))
    check("its bar has the button, named, and hidden until the script that works it has run",
          re.findall(r'<button [^>]*>', t), ['<button type="button" class="mi-theme" aria-label="Toggle light or dark theme" title="Toggle theme" hidden>'])
    check("a page as made has no fault", page_faults(page), [])
    first, second = "<script>try{root.setAttribute('data-theme',1<2&&'&lt;')}catch(e){}</script>", "<script>\nb.onclick = 'data-theme';\n</script>"
    switch = (head.replace("</title>\n", "</title>\n" + first + "\n") + body.replace("<h1>", '<button id="theme">Dark</button><h1>') + second + "\n").encode("utf-8")
    for what, odd in (("a comment like the page's own markers", src.replace(b"</title>", b"</title>\n<!-- map -->", 1)),
                      ("another page's marker and record", src.replace(b"</title>\n", ("</title>\n" + RECORD % (c, d, "0" * 32) + MARK % ("0" * 32)).encode(), 1)),
                      ("its title tag in capitals", src.replace(b"<title>", b"<TITLE>").replace(b"</title>", b"</TITLE>")),
                      ("a title that already ends in the site's name", src.replace(b"</title>", (SUFFIX + "</title>").encode(), 1)),
                      ("a light and dark switch of its own", switch),
                      ("line ends as Windows writes them", src.replace(b"\n", b"\r\n"))):
        made = wrap(odd, c, d)
        check("a map with %s comes back out whole" % what, (odd != src, page_faults(made), unwrap(made)[0] == odd), (True, [], True))
    s = _Reader()
    s.feed(wrap(switch, c, d).decode("utf-8"))
    check("a map's own switch is set aside: the page runs its own script, the map's two are text, and the map's button is hidden",
          ([dict(a).get("type") for x, a in s.tags if x == "script"], "button#theme { display: none; }" in t), ([None, "text/plain", "text/plain"], True))
    # negative controls: each of these must be refused, or found
    check("a changed letter is found", page_faults(page.replace(b"One</h1>", b"Two</h1>"))[0][:18], "the map in it has ")
    check("a page that is not UTF-8 is found, and does not stop the check", page_faults(page.replace(b"One</h1>", b"\xff</h1>")), ["not a page this program made"])
    check("a changed shell is found", page_faults(page.replace(b"Open the explorer", b"Open")), ["not a page this program made"])
    check("a changed script is found", page_faults(page.replace(b"getItem('theme')", b"getItem('other')")), ["not what this program makes of the map in it"])
    check("a changed policy is found", page_faults(page.replace(b"default-src 'none'", b"default-src *")), ["not what this program makes of the map in it"])
    for name, bad, say in (
            ("a script", body + "<script>x()</script>", "<script>"),
            ("a script beside its own switch's", body + second + "<script>x()</script>", "1 <script>"),
            ("a script from an address, though it names data-theme", body + '<script src="x">data-theme</script>', "<script>"),
            ("its switch's script, opened inside a comment that hides its end", body + "<script><!--<script>data-theme</script>x()</script>", "<script>"),
            ("markup let out of an attribute by its switch's script", body + '<a title="<script>data-theme</script> <a href=javascript:x()>">', "a script address"),
            ("its switch's script in capitals, which would not come back as it was", body + "<SCRIPT>data-theme</script>", "<script>"),
            ("its switch's script inside a comment", body + "<!-- <script>data-theme</script> -->", "inside something else"),
            ("a map that already says what this program would", body + HELD + "data-theme</script>", "<script>"),
            ("a script in capitals", body + "<SCRIPT src=x></SCRIPT>", "<script>"),
            ("an event handler", body.replace("<p>", '<p onclick="x()">'), "an event handler, onclick"),
            ("a script address, spaced", body.replace('"#a"', '" java\tscript:x()"'), "a script address"),
            ("a script address, the first of two on one link", body.replace('"#a"', '"javascript:x()" href="#a"'), "a script address"),
            ("a script address on any attribute, or in a drawing's list of them", body + '<svg><set attributeName="href" to="#a;javascript:x()"/></svg>', "a script address"),
            ("a handler inside a drawing's style, which a browser reads as markup", body + '<svg><style><img src=x onerror=x()></style></svg>', "an event handler, onerror"),
            ("a script inside a comment, which a browser may end sooner", body + "<!--> <script>x()</script> -->", "<script>"),
            ("a second policy, or any <meta http-equiv>", body + '<meta name="a" http-equiv="refresh" content="0">', "a <meta http-equiv=refresh>"),
            ("a frame", body + "<iframe></iframe>", "<iframe>"),
            ("a <base>", body + '<base href="https://example.com/">', "<base>"),
            ("a second <h1>", body + "<h1>Two</h1>", "2 <h1>"),
            ("no <h1>", body.replace("h1>", "h2>"), "0 <h1>"),
            ("nothing after its styles", "", "nothing follows"),
            ("an outer shell", "<body>" + body, "outer shell")):
        got = faults(head + bad)
        check("refused: %s" % name, any(say in g for g in got), True)
    check("refused: a style sheet from anywhere else",
          ["only Google Fonts" in g for g in faults(head.replace("fonts.googleapis.com", "fonts.googleapis.com.example.com") + body)], [True])
    check("refused: a style sheet from elsewhere, before a second address that is allowed",
          ["https://example.com/x.css" in g for g in faults(head.replace('href="https://fonts', 'href="https://example.com/x.css" href="https://fonts') + body)], [True])
    check("refused: a map with no title at its head", [g[:23] for g in faults(body + head)], ["it does not open with i"])
    check("a word for a tag, escaped in the text, is not a tag", faults(head + body), [])
    for what, args in (("a short commit", ("5bcd18c83", d)), ("a date without its zone", (c, "2026-12-23"))):
        try:
            wrap(src, *args)
            check("refused: %s" % what, "made", "refused")
        except ValueError:
            check("refused: %s" % what, "refused", "refused")
    with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
        here = os.getcwd()
        try:
            os.chdir(tmp)
            with open("map.html", "wb") as fh:
                fh.write(src)
            code = main(["map.html", "--commit", c, "--date", d, "--out", "page.html"])
            wrote = read_page("page.html")
        finally:
            os.chdir(here)
    check("a page is written to a bare file name, with no directory in it", (code, wrote == page), (0, True))
    # GitHub reads a push's workflows from the branch pushed to: a push must never start the job that can write to main
    flows = os.path.join(REPO, ".github", "workflows")
    if os.path.isdir(flows):
        job, says = ("".join(ln for ln in open(os.path.join(flows, f), encoding="utf-8") if not ln.lstrip().startswith("#"))
                     for f in ("warp-map.yml", "warp-map-changed.yml"))
        starts = re.findall(r"^  (\w+):", job.split("\non:\n", 1)[1].split("\npermissions:", 1)[0], re.M)
        check("the job that can write to main is started by no push, only from main's own file",
              (sorted(starts), "contents: write" in job), (["schedule", "workflow_dispatch", "workflow_run"], True))
        check("the workflow a push does start holds no permission, and is the one the job waits for",
              ("\npermissions: {}\n" in says, says.count("permissions"), "write" in says,
               "workflows: [%s]" % re.search(r"^name: (.+)$", says, re.M).group(1) in job), (True, 1, False, True))
    held = read_page()
    if held is not None:
        check("the page on the site is what this program makes of the map it names", page_faults(held), [])
    print("%d of %d" % (n[0] - n[1], n[0]))
    return 1 if n[1] else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("map", nargs="?", help="the map to make the page from")
    ap.add_argument("--commit", help="the commit that last changed the map, in full")
    ap.add_argument("--date", help="that commit's date in UTC, as 2026-12-23T02:03:30Z")
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--recorded", action="store_true", help="print the commit and date the page was made from")
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args(argv)
    if args.selftest:
        return selftest()
    if args.verify:
        return verify(args.out)
    if args.recorded:
        got = unwrap(read_page(args.out) or b"")
        if got:
            print("%s %s" % (got[1], got[2]))
        return 0
    if not (args.map and args.commit and args.date):
        ap.error("a map, --commit and --date")
    with open(args.map, "rb") as fh:
        source = fh.read()
    try:
        page = wrap(source, args.commit, args.date)
        if page_faults(page):
            raise ValueError("its page would not pass --verify: " + "; ".join(page_faults(page)))
    except (ValueError, UnicodeDecodeError) as ex:
        print("refused: %s" % ex)
        return 1
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "wb") as fh:
        fh.write(page)
    print("wrote %s: %d bytes, the map at %s" % (os.path.relpath(args.out, REPO), len(page), args.commit[:9]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
