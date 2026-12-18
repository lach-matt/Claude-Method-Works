# --- a paper read in chapters: the reader's edition -----------------------------------------------
# The reader's edition of the five-dimensional Vaidya paper is 10.6 MB of text, 2,454 pages in print, where
# data/papers.js carried 1.57 MB for the seventeen papers before it. Its record there therefore holds the
# title block, the abstract and the contents alone, and its text is one script file per chapter under
# data/papers/<slug>/, loaded when a reader opens that chapter by the protocol the rest of data/ uses (a
# <script src>, so the page still opens from file://):
#
#     window.__mi = window.__mi || {}; (window.__mi.chapter = window.__mi.chapter || {})["vaidya/chapter-12"] = {...};
#
# Each chapter, appendix and the references is also a plain page of its own, data/papers/<slug>/<id>/,
# beside the paper's page, which alone carries the bibliographic tags (a scholarly index is to see one
# article, not seventy).
#
# The text is rendered by the edition's own renderer, so that the site shows what the PDF shows. That
# renderer does its work when it is loaded, so it is run as a program, once per piece of the source: the
# front matter, then each chapter with the heading of the Part it opens. A piece is a run of whole lines cut
# before a heading at the margin, where no code span or display block is open, and every step of the
# renderer but pandoc's numbering of repeated heading identifiers is local to a block, so the pieces render
# as the whole does. (Rendered whole, pandoc needs more memory than a build may take: it was refused at
# 2.5 GB.) Addresses come from the printed labels -- chapter-12, appendix-a, references, part-v -- and never
# from pandoc's identifiers or a title, so a title a repair edits moves no address a sitemap already holds.
EDITION_PREFIX = "window.__mi = window.__mi || {}; (window.__mi.chapter = window.__mi.chapter || {})[%s] = "
_ED_HEADS = (("part", re.compile(r"^# Part ([IVXLC]+)\. (\S.*?)\s*$")),
             ("chapter", re.compile(r"^## ([1-9]\d*)\. (\S.*?)\s*$")),
             ("appendix", re.compile(r"^## Appendix ([A-Z])\. (\S.*?)\s*$")),
             ("references", re.compile(r"^## (References)\s*$")))
_ED_ID = re.compile(r"\A(?:part-[ivxlc]+|chapter-[1-9]\d*|appendix-[a-z]|references)\Z")
_ED_KIND_WORD = {"chapter": "Chapter", "appendix": "", "references": "", "part": ""}


def edition_id(kind, label):
    """The address of a contents entry, read from its printed label alone: "Part V" is part-v, "12" is
    chapter-12, "Appendix A" is appendix-a and "References" is references."""
    if kind == "chapter":
        return "chapter-" + label
    if kind == "references":
        return "references"
    return kind + "-" + label.split()[-1].lower()


def edition_name(e):
    """How the site names a contents entry: "Chapter 12. The spectral family …", "Appendix A. Results …",
    "Part V. The stability theory, I …", "References"."""
    if e["kind"] == "references":
        return e["label"]
    return "%s. %s" % ("Chapter " + e["label"] if e["kind"] == "chapter" else e["label"], e["title"])


def edition_ids_stable(contents):
    """What is wrong with a paper's contents as addresses, [] when nothing is: every id of the printed-label
    form, equal to the one its label gives, and none repeated."""
    bad = []
    seen = set()
    for e in contents:
        want = edition_id(e["kind"], e["label"])
        if not _ED_ID.match(e["id"] or "") or e["id"] != want:
            bad.append("%s: id %r, its label %r gives %r" % (e["kind"], e["id"], e["label"], want))
        if e["id"] in seen:
            bad.append("%s: id %r repeated" % (e["kind"], e["id"]))
        seen.add(e["id"])
    return bad


def edition_split(text):
    """The edition's source cut where the site cuts it: the front matter (the title block and the abstract,
    everything before the first Part) and one piece per chapter, appendix and the references, a Part's
    heading at the head of the piece of the chapter it opens. Each piece names its kind, its printed label
    and title, and the Part it opens; the pieces joined are the source, byte for byte."""
    lines = text.split("\n")
    heads = []
    for i, ln in enumerate(lines):
        for kind, rx in _ED_HEADS:
            m = rx.match(ln)
            if m:
                heads.append((i, kind, m))
                break
    pieces, part = [], None
    for i, kind, m in heads:
        if kind == "part":
            if part is not None:
                raise ValueError("line %d: a Part that opens no chapter" % (part[0] + 1))
            part = (i, "Part " + m.group(1), m.group(2))
            continue
        label = {"chapter": m.group(1), "appendix": "Appendix " + m.group(1), "references": "References"}[kind]
        pieces.append({"kind": kind, "label": label, "title": m.group(2) if kind != "references" else "References",
                       "start": part[0] if part else i, "opens": {"label": part[1], "title": part[2]} if part else None})
        part = None
    if part is not None:
        raise ValueError("line %d: a Part that opens no chapter" % (part[0] + 1))
    if not pieces:
        raise ValueError("no chapter heading: the source is not cut into chapters")
    for k, c in enumerate(pieces):
        c["md"] = "\n".join(lines[c["start"]:pieces[k + 1]["start"] if k + 1 < len(pieces) else len(lines)])
    front = "\n".join(lines[:pieces[0]["start"]])
    if "\n".join([front] + [c["md"] for c in pieces]) != text:
        raise ValueError("the pieces do not join to the source")
    return front, pieces


def pandoc_version():
    """The version of the pandoc on the path, as it prints it ("3.1.3"); None where there is none."""
    try:
        out = subprocess.run(["pandoc", "--version"], capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return None
    m = re.match(r"pandoc(?:\.exe)? (\S+)", out)
    return m.group(1) if m else None


def edition_render(pieces, renderer):
    """Each piece of the source through the edition's renderer, run as a program on a temporary copy: the
    <body> of each page it writes, in order. The renderer reads its source and writes its page, nothing else."""
    out = []
    with tempfile.TemporaryDirectory(prefix="edition-") as td:
        for k, md in enumerate(pieces):
            src, dst = os.path.join(td, "%03d.md" % k), os.path.join(td, "%03d.html" % k)
            with open(src, "w", encoding="utf-8", newline="") as fh:
                fh.write(md)
            r = subprocess.run([sys.executable, renderer, src, dst], cwd=td, capture_output=True, text=True)
            if r.returncode:
                raise RuntimeError("the edition's renderer failed on piece %d: %s" % (k, (r.stderr.strip().split("\n") or ["?"])[-1]))
            with open(dst, encoding="utf-8") as fh:
                doc = fh.read()
            m = re.search(r"<body>(.*)</body></html>\s*\Z", doc, re.S)
            if not m:
                raise RuntimeError("the edition's renderer wrote no <body> for piece %d" % k)
            out.append(m.group(1))
    return out


def edition_blob(slug, cid, payload):
    """A chapter's script file: its payload in the wrapper the page reads, keyed by "<slug>/<id>"."""
    return ((EDITION_PREFIX % json.dumps("%s/%s" % (slug, cid))) + json.dumps(payload, ensure_ascii=False, allow_nan=False)
            + WRAP_SUFFIX).encode("utf-8")


def edition_unwrap(blob, slug, cid):
    """A chapter's payload back out of its script file, or None where the file is not one."""
    text = blob.decode("utf-8") if isinstance(blob, bytes) else blob
    pre = EDITION_PREFIX % json.dumps("%s/%s" % (slug, cid))
    if not (text.startswith(pre) and text.endswith(WRAP_SUFFIX)):
        return None
    return json.loads(text[len(pre):-len(WRAP_SUFFIX)])


def _headings_of(html):
    return [{"level": int(m.group(1)), "text": _text_of(m.group(3)), "id": m.group(2)}
            for m in re.finditer(r'<h([1-6]) id="([^"]*)">(.*?)</h\1>', html, re.S)]


def edition_record(rel, spec, path, raw, out_dir=OUT, write=True, log=print, wr=None):
    """A paper read in chapters, as its record in data/papers.js and its chapter files: the front matter and
    abstract as the record's html, the contents (one entry per Part, chapter, appendix and the references:
    printed label, title, address, file and md5), the PDF, the source md5, and the renderer and pandoc that
    made the text. The chapter texts ride in "_chapters" for the plain pages and are never shipped in the record."""
    text = raw.decode("utf-8")
    slug, ed = spec["slug"], spec["edition"]
    renderer = os.path.join(REPO, ed["renderer"])
    pv = pandoc_version()
    if pv is None:
        raise RuntimeError("pandoc is not on the path, and the edition's renderer needs it: install pandoc (%s) to build %s"
                           % (EDITION_PANDOC, spec["short"]))
    front_md, pieces = edition_split(text)
    bodies = edition_render([front_md] + [c["md"] for c in pieces], renderer)
    front = bodies[0]
    pdir = "%s/%s" % (PAGES_DIR, slug)
    contents, texts, files = [], {}, {}
    part = None
    for c, html in zip(pieces, bodies[1:]):
        cid = edition_id(c["kind"], c["label"])
        blob = edition_blob(slug, cid, {"paper": slug, "id": cid, "kind": c["kind"], "label": c["label"], "title": c["title"], "html": html})
        files[cid + ".js"] = blob
        where = {"file": "%s/%s.js" % (pdir, cid), "bytes": len(blob), "md5": hashlib.md5(blob).hexdigest(),
                 "page": "%s/%s/%s" % (pdir, cid, PAGE_NAME)}
        if c["opens"]:
            part = edition_id("part", c["opens"]["label"])
            contents.append(dict({"kind": "part", "label": c["opens"]["label"], "title": c["opens"]["title"], "id": part, "opens": cid}, **where))
        contents.append(dict({"kind": c["kind"], "label": c["label"], "title": c["title"], "id": cid,
                              "part": part if c["kind"] == "chapter" else None}, **where))
        texts[cid] = html
    if write:
        d = os.path.join(out_dir, PAGES_DIR, slug)
        os.makedirs(d, exist_ok=True)
        for f in sorted(os.listdir(d)):
            if f.endswith(".js") and f not in files:
                os.remove(os.path.join(d, f))
                log("  %s: removed %s, a chapter file the paper no longer has" % (pdir, f))
        for f, blob in files.items():
            with open(os.path.join(d, f), "wb") as fh:
                fh.write(blob)
    pdf = None
    if spec.get("pdf") and os.path.isfile(research_path(spec["pdf"], wr)):
        with open(research_path(spec["pdf"], wr), "rb") as fh:
            pblob = fh.read()
        prel = "%s/%s" % (pdir, os.path.basename(spec["pdf"]))
        if write:
            pd = os.path.join(out_dir, PAGES_DIR, slug)
            for f in sorted(os.listdir(pd)):
                if f.lower().endswith(".pdf") and f != os.path.basename(spec["pdf"]):
                    os.remove(os.path.join(pd, f))
                    log("  %s: removed %s, a PDF this paper no longer carries" % (pdir, f))
            with open(os.path.join(out_dir, prel), "wb") as fh:
                fh.write(pblob)
        # released from the repository, by the author's decision: the PDF is the repository's render at the
        # commit that last changed it, and no copy released elsewhere is looked for or claimed
        pdf = {"file": prel, "bytes": len(pblob), "md5": hashlib.md5(pblob).hexdigest(), "commit": research_commit(spec["pdf"], wr),
               "release": "the repository's render, at the commit that last changed it; not released to the Prints & Proofs folder"}
    with open(renderer, "rb") as fh:
        rblob = fh.read()
    own = spec.get("own_terms") or {}
    hits = private_hits(text)
    left = unexcused_hits(text, own)
    h1 = next((h for h in _headings_of(front) if h["level"] == 1), None)
    n = collections.Counter(e["kind"] for e in contents)
    return {
        "slug": slug, "short": spec["short"],
        "title": (h1 or {}).get("text") or spec["short"],
        "subtitle": _paper_byline(text),
        "author": SITE_AUTHOR,
        "held": True,
        "page": "%s/%s" % (pdir, PAGE_NAME),
        "bytes": len(raw), "md5": hashlib.md5(raw).hexdigest(),
        "md5_recorded": None,
        "tree": {"path": public_path(rel), "commit": research_commit(rel, wr)},
        "words": len(text.split()),
        "headings": _headings_of(front),
        "figures": [],
        "arxiv": sorted({m.group(1) for m in ARXIV_NEW.finditer(text)} | {m.group(1) for m in ARXIV_OLD.finditer(text)}),
        "doi": sorted({m.group(1).rstrip(".") for m in DOI_RX.finditer(text)}),
        "pdf": pdf, "pdf_note": None,
        "masked": [],
        "html": front,
        "contents": contents,
        "edition": {"renderer": public_path(ed["renderer"]), "renderer_md5": hashlib.md5(rblob).hexdigest(),
                    "renderer_commit": research_commit(ed["renderer"], wr), "pandoc": pv,
                    "parts": n["part"], "chapters": n["chapter"], "appendices": n["appendix"], "references": n["references"],
                    "protocol": "data/%s/<id>.js sets window.__mi.chapter[\"%s/<id>\"], loaded when a reader opens that chapter" % (pdir, slug),
                    "note": "rendered by the edition's own renderer, the source cut before each chapter's heading; the PDF is rendered from the same source"},
        "book_citations": left,
        "own_section_marks": [],
        "own_terms": [h for h in hits if h not in left],
        "note": spec.get("lead", "the paper as the author wrote it") + ", from the repository's research tree: no ledger row records its md5, "
                "so the md5 is measured at build and the file's last commit is recorded beside it; its text is rendered by the edition's own "
                "renderer and nothing in it is edited for the site",
        "_chapters": texts,
    }
