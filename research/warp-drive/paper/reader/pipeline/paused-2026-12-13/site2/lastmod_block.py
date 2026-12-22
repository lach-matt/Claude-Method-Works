# --- when a page last changed: the sitemap's lastmod ----------------------------------------------------
# A URL of the sitemap carries <lastmod> only where the build can state the day exactly: the date (UTC, as a
# W3C date, YYYY-MM-DD) of the last commit that touched the files the URL is made from. A paper's page is
# made from its text and its PDF (it states the PDF's bytes and md5); a chapter's page from the text alone;
# a PDF from itself. The day is omitted where git cannot say: no checkout, a file never committed or changed
# since its last commit (the commit that will carry it is not yet made), a shallow clone's boundary commit
# (listed in its shallow file: its date is the clone's horizon, not the file's), and a paper read from
# another tree whose bytes are not the repository's own. The explorer's root and the list of papers carry
# none: each is made from every paper's record, the hand-written page and the generator, and the build
# writes data/ itself, so no commit it can read dates the page a reader is served. The dates are recorded in
# each paper's record ("lastmod"), so the sitemap stays a function of the records, as every plain page is.
_W3C_DATE = re.compile(r"\A\d{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01])\Z")
_SHALLOW = {}


def shallow_commits():
    """The boundary commits of a shallow clone, from its shallow file; empty for a full clone."""
    if "set" not in _SHALLOW:
        try:
            f = subprocess.run(["git", "rev-parse", "--git-path", "shallow"], cwd=REPO, capture_output=True, text=True, check=True).stdout.strip()
            f = f if os.path.isabs(f) else os.path.join(REPO, f)
            with open(f, encoding="ascii") as fh:
                _SHALLOW["set"] = {ln.strip() for ln in fh if ln.strip()}
        except (OSError, subprocess.CalledProcessError):
            _SHALLOW["set"] = set()
    return _SHALLOW["set"]


def source_lastmod(rels, md5s=None):
    """The W3C date of the last commit that touched any of `rels` (paths from the repository's root), or None
    where git cannot say it exactly (see above). `md5s`, where given, are the md5s of the bytes the site
    shipped for each path, None for a path the build read from this checkout itself."""
    if not rels or not all(os.path.isfile(os.path.join(REPO, r)) for r in rels):
        return None
    for r, m in zip(rels, md5s or [None] * len(rels)):
        if m and _md5(os.path.join(REPO, r)) != m:
            return None
    try:
        if subprocess.run(["git", "status", "--porcelain", "--"] + list(rels), cwd=REPO, capture_output=True, text=True, check=True).stdout.strip():
            return None
        out = subprocess.run(["git", "log", "-1", "--format=%H %ct", "--"] + list(rels), cwd=REPO, capture_output=True, text=True, check=True).stdout.split()
    except (OSError, subprocess.CalledProcessError):
        return None
    if len(out) != 2 or out[0] in shallow_commits():
        return None
    return _dt.datetime.fromtimestamp(int(out[1]), _dt.timezone.utc).strftime("%Y-%m-%d")


def _paper_sources(slug):
    """Where a paper's text and PDF sit in the repository, and whether the build reads them from another tree
    (a research-tree paper not marked from_repo is read from --warp-root)."""
    for fn, sl in PAPER_SLUGS.items():
        if sl == slug:
            return os.path.relpath(os.path.join(MEMBERS, fn), REPO), None, False
    for rel, spec in RESEARCH_PAPERS.items():
        if spec["slug"] == slug:
            return rel, spec.get("pdf"), rel.startswith("research/warp-drive/") and not spec.get("from_repo")
    return None, None, False


def paper_lastmod(p):
    """A held paper's dates for the sitemap: its page (text and PDF), its text alone (its chapters' pages)
    and its PDF, each a W3C date or None."""
    text, pdf, other = _paper_sources(p["slug"])
    if text is None:
        return {"page": None, "text": None, "pdf": None}
    m = p.get("md5") if other else None
    out = {"text": source_lastmod([text], [m])}
    if p.get("pdf") and pdf:
        pm = p["pdf"]["md5"] if other else None
        out["pdf"] = source_lastmod([pdf], [pm])
        out["page"] = source_lastmod([text, pdf], [m, pm])
    else:
        out["pdf"] = None
        out["page"] = out["text"]
    return {k: out[k] for k in ("page", "text", "pdf")}
