# `tools/sitecheck.mjs` — the site, clicked through

`tools/webindex.py --selftest` checks the data the site is built from; it cannot press a button.
`sitecheck.mjs` does: it opens the site in headless Chromium, clicks, types, goes Back and Forward,
reloads, rotates a phone, and checks what a reader would see. It was written when the Papers dialog
learnt to open a paper from its cite address (PRs #51 and #52) and the routing, focus and history
behaviour around it needed proving in a browser; its scenarios are the ones those reviews found.

## The address is always the site's own

Every run opens the page at **`https://lach-matt.github.io/Claude-Method-Works/`**, so the page's
origin, its history entries and every address it writes are the deployed site's — the history
behaviour under test depends on them. What changes between targets is only where the bytes come from:

| `--target` | The files served at that address | Use it to |
| --- | --- | --- |
| `worktree` (default) | this checkout's `public/` | check a change before committing it |
| `commit[=REV]` | `public/` of a commit, by `git archive` (default `origin/main`) | check what Pages deployed |
| `live` | the network | check GitHub's own serving, where the proxy allows it |

**`commit` holds the commit's key files against the copy GitHub serves** for that commit, from
`raw.githubusercontent.com` (reachable through this environment's proxy, which refuses
`lach-matt.github.io`), and stops if any differs: `index.html`, `script.js`, `style.css`,
`data/index.js`, `data/papers.js` and the Everything Is Relative, twenty-six constants and
positive-geometry index PDFs. The
Pages workflow uploads `public/` from the commit it deploys, so these are the bytes a reader
receives; what the run does not exercise is GitHub's server sending them.

**`live` needs the session's network access to allow `lach-matt.github.io`.** Where it does not, the
run stops at once with exit status 2 and says why — the proxy refusing the host, or a certificate the
browser does not trust — rather than reporting a page it never loaded. The session's proxy re-signs
TLS with its own CA, which curl and Node are given; Chromium is told to trust the same keys
(`--ignore-certificate-errors-spki-list`, read from `SSL_CERT_FILE`, `NODE_EXTRA_CA_CERTS` or
`/root/.ccr/ca-bundle.crt`) and nothing else is relaxed. For a commit, a key file the commit does not
hold (an older commit, before a paper) is noted and skipped; a commit without `public/index.html`
stops the run.

The page Back must reach before the site is a stand-in (`https://elsewhere.example/`) the harness
serves itself, and fonts and other hosts are refused: no target needs any other host.

## Running it

```
node tools/sitecheck.mjs                          # all scenarios, this checkout's public/
node tools/sitecheck.mjs --target commit          # the deployed main
node tools/sitecheck.mjs --target commit=HEAD~1   # any commit
node tools/sitecheck.mjs --target live            # the network, where allowed
node tools/sitecheck.mjs --suite papers,review    # some suites
node tools/sitecheck.mjs --nonav                  # a browser without the Navigation API
node tools/sitecheck.mjs --list                   # name the scenarios, run nothing
node tools/sitecheck.mjs --root /tmp/copy/public  # serve another directory (a built or a broken copy)
```

It records no trace and takes no `--trace` option: `--trace off`, as Playwright's own test runner
takes it, stops the run with exit status 2 as an unknown argument.

About ten minutes for all scenarios (619 s on 2026-12-18). It needs Node and Playwright with Chromium, which this
environment carries (`/opt/node22/lib/node_modules/playwright`, `/opt/pw-browsers/chromium`);
`PLAYWRIGHT_MODULE` and `CHROMIUM` point it elsewhere. Exit status: **0** every check passed and the
page reported no error, **1** a check failed or the page reported an error, **2** the run could not
start — an unknown argument or suite, a missing value, `--root` with another target, a commit that
cannot be extracted, files that differ from GitHub's copy, an unreachable live site, a browser that
will not launch, or no check run at all. Every argument is checked: a misspelt flag stops the run
rather than being ignored.

**A page error is anything the page throws or logs as an error**: the site catches a failed draw,
boot or element load and reports it on the console only, so console errors count — except a request
the harness itself turns away from another host (the fonts). Each scenario has three minutes; one
that stops responding is reported as failed and the run goes on.

## What it checks — 51 scenarios, 312 checks

Each scenario runs in fresh browser contexts, closed when it ends, so one cannot leak into the next;
a scenario that throws is reported as a failure and the run goes on.

- **`papers`** — the Papers dialog has a card for every held paper, Everything Is Relative the
  fifteenth, the twenty-six constants paper the sixteenth, the positive-geometry index paper the
  seventeenth and the reader's edition last; Everything Is Relative's reader shows the front matter's title block (title, standfirst, byline, no YAML), contents for
  every section heading and a contents link that scrolls to its heading, the PDF served whole and
  "matches the released copy", at desktop and phone width with no horizontal scroll; and what the
  renderer must get right: escaped pipes in table cells, no backslash escape printed (`R^{tr}_{tr}`
  as written), every arXiv and DOI identifier the paper cites linked — the JHEP DOIs whole, the
  versioned old-style arXiv id as printed at both its sites — a lazy list continuation kept in its
  item, and in five papers no escape printed and no dead link, the index paper's `cl[L](X)` printed
  as written. The twenty-six constants paper, at desktop and phone width: it opens at its own
  address under the author's title with its byline, the contents carry every section heading, its
  three figures are served whole at the sizes the paper records, its fourteen tables are drawn and its
  three numbered lists are numbered through (fourteen results, five consequences, five open questions —
  the loose-list repair, where a reader meets it), the PDF is served whole and matches the released
  copy,
  every identifier it cites is linked, and there is no horizontal scroll. And its text fits the
  dialog, each table wider than the text scrolling in its own frame, as does the tower paper's:
  on a phone a paper's widest table had set the width of the whole article, and every line ran
  past the right edge. Run against the stylesheet before that repair, the two checks fail at
  390 px and pass at 1400. The positive-geometry index paper, at desktop and phone width: it
  opens at its own address under the author's title with its byline, the contents carry every
  section heading, its three figures are served whole, its seven tables are drawn and its six
  results are one list numbered through, the PDF is served whole and the page says "matches the
  released copy", which the data records (the author released it on 2026-12-04; before that the
  check asked only that page and data agree), all 19 arXiv identifiers are linked, a subscript written with an underscore
  (`G_N`, `1/X_d`, `w_T`) is printed as written and sits inside no emphasis, its ledger reads as a
  table of sentences (four columns of prose wrap under headings that wrap, the labels stay on one
  line, and at desktop width the table is no wider than its frame — every cell of a paper's table had
  been set on one line, and this one was 4,143 px wide), there is no horizontal scroll, and its text
  fits the dialog. The reader's edition, the paper read a chapter at a time, at desktop and phone
  width: Read in the Papers dialog opens it at `#paper=vaidya` on its title block, abstract and
  contents (73 entries), with no chapter file loaded and a record under 64 KB; its PDF is served and
  the page claims no released copy; focus is on the paper body; a chapter chosen from the contents
  loads its own file and no other (counted by the browser's resource timing) at
  `#paper=vaidya/chapter-1`, the contents mark it, and the steps offer the title block before it and
  Chapter 2 after; the next button loads Chapter 2 in its place, the address following; and Appendix
  B, its tables and display blocks drawn, fits the dialog, what is wider than the text scrolling in
  its own frame.
- **`routing`** — a paper's cite address: opening it, Back and Forward, closing by Escape, ✕ and the
  list; reading another paper and reloading; every loose form a pasted citation takes; focus and the
  keyboard on every path, no key acting behind the dialog even with focus fallen to the page; the
  Papers button; a close raced by a new citation; the explorer's own
  routes; all the Cite addresses, each opening its own paper; and the history after citations are
  read and closed, with a real page before the site. A chapter's address in the reader's edition, at
  desktop and phone width: `#paper=vaidya/chapter-12` loaded fresh opens the paper on that chapter
  with focus on its body; an address followed from there (Appendix A) is an entry of its own, so
  Back returns to Chapter 12 and Forward to Appendix A; the next button moves to Chapter 13 in the
  same entry, so Back closes the paper onto the explorer at Fe, as for every paper, and Forward
  reopens it on Chapter 13; a reload keeps the chapter; a Part's address opens the chapter it opens
  and names it; an address the contents do not hold says so over the title block and keeps its
  address; and Escape closes it.
- **`review`** — what the reviews of that routing found, kept found: Back closing a paper without
  moving the explorer's camera or a phone's scroll; a paper never stepping back onto an older entry
  for itself; a selection that lands late behind an open paper, with the element load really held
  back past the Papers press; a rotation keeping the reading position; a reload on a paper closing
  onto the element behind it; a citation from another page; an address changed while a reload is
  still restoring the element behind a paper, which must open no paper and leave the explorer where
  the reader put it; and the explorer's own keys still acting, and writing the address, with no
  dialog open.

- **`solvers`** — the solver suite runs, and answers what a reader asks of it: every mode loads and
  each of the eleven selftests passes, in two scenarios (the record's own modes, then the chemistry
  and gravity modes); on a phone, the builder gives water its molar mass (18.015 g/mol) and its most
  abundant isotopologue (A = 18, 18.010565 u), glucose 180.156 g/mol, and sends "electron" to the
  gravity mode; the gravity mode gives iron a χ from its ground term with the bound decided at
  D = 4 and the χ ratio against ¹H, gives ¹²C exactly 12 u at the ground (not the banked excited
  level), reads "proton" as the baryon p, refuses a photon's χ as undefined rather than infinite,
  and lists the three pions rather than choosing one; and the search box offers a particle's plate
  and its gravity by its common name, the gravity suggestion opening the mode on it. These are the
  readings that were refusals or wrong before 2026-10-17 (docs/WEB-INDEX.md, the eleventh mode).

- **`pages`** — each paper as a plain page a search engine reads (docs/WEB-INDEX.md, "Found by a
  search engine"), opened **with scripting off**, at desktop and phone width. The list page is
  served, runs no script, names itself as canonical and lists every held paper in the explorer's
  order, each linked to its page, and every link on it is served. The positive-geometry index
  paper opens from the list at an address of its own, which it names as canonical; its head carries
  the title, the author, the date its byline prints, a description, and its PDF by an absolute
  address in the page's own directory, where it is served whole; its text is the explorer's text
  word for word; its three figures are served from beside it at the sizes the paper records, each set
as a `<figure>` with its caption and `alt` text, and the index paper's subtitle sits in its title's
`<hgroup>`, so that its outline skips no level ("What Bing's guidelines ask"); its one
  script element is the JSON-LD block; its links lead to the list, the PDF and itself in the
  explorer; and nothing scrolls sideways, a wide table scrolling in its own frame. The Löwdin
  paper prints no date: its page carries the day it first went onto the site, as its date and as
  the date it went online, with a footer that says that is what the date is, and no PDF, because it
  has none; the index paper's says its PDF is withheld and what was masked, and carries its own day. With scripting on: the sitemap names the explorer,
  the Warp page, the list, every page and every PDF, in that order and nothing else, and each address is served;
  the ownership file Google gave the author is served at the root as given; the robots file names
  the sitemap; the explorer names its own address as canonical; a paper in
  the explorer links to its plain page and the dialog to the list, with the PDF link still found by
  its exact text; and following those links goes there and back. The sitemap now names every
  chapter's page too (97 addresses), the explorer, the Warp page and the list carry no `lastmod`, and every
  `lastmod` is a W3C date; the sitemap read as a page, as Bing's site scan read it, has `lang="en"`,
  its title, a description of 25 to 160 characters and one `<h1>`, and read as XML it is
  well-formed with the same title and every address; the list holds all eighteen. And, with scripting on so that a script
  error would count, the reader's edition as plain pages at desktop and phone width: its own page
  names itself as canonical and carries the title, the author, the year (`2026`), no online date
  and its PDF beside it, which is served; its JSON-LD is a ScholarlyArticle of `2026-12`; it runs no
  script; its body is the title block, the abstract and the contents, all 73 entries linked to the
  61 pages, each served; Chapter 12 opens from the contents at an address of its own, canonical to
  itself, with no `citation_*` tag and no script element at all, its links up, back to Chapter 11
  and on to Chapter 13 served; it carries one `<h1>`, the masthead naming the paper, and a
  description of 25 to 160 characters, the two things Bing's report counted as errors on a page
  (docs/WEB-INDEX.md, "What Bing's report found"); nothing scrolls sideways; its next link opens Chapter 13, and its
  link to the explorer opens the paper there on the same chapter. The Warp page at desktop and phone
  width: its button reads "Warp", stands right after Indexes and is in view; it opens an address of its
  own, canonical to itself, with `lang="en"`, a title naming the site, a description of 25 to 160
  characters and one `<h1>`; it runs one script, its shell's own, and any other put on it is refused by
  the page's own policy; every link within it finds its place; nothing scrolls sideways; and its link back
  opens the explorer. It opens light on a device set to dark; its ◐ button is the one such switch in view,
  and turns it dark, and it is still dark when opened again; the explorer has the same choice, each way,
  also when gone back to and in another tab; and with scripting off the page is light and shows no button.
  The map's own words are not checked, because they change between builds.
  Every plain page the sitemap names is also opened 320 px wide, and every paper in the explorer (`papers`): no
  line pushes it sideways. The width matters: a line that cannot break is wider in the web fonts, which are not
  loaded here, and at 320 px it sticks out in any face. And the front page is timed as it loads, on a phone and
  a desk: nothing in view is pushed about (a layout shift under 0.1). Both fail on the site as it stood before
  2026-12-29.

- **`caveats`** — the caveats as reviewed on 2026-10-17 (docs/CAVEATS.md). The root plate lists
  eleven, each with its state, and every repaired one prints what it read before. The Z > 108 caveat
  names NIST's neutral ground levels and no longer says "because measurement does". On the plates:
  - Na I s gives the csv's B as the range of the series' defects, not a bound, and its series limit
    with its unit, cm⁻¹, inside the equation's domain;
  - Fe IV s is outside the domain, with the reason;
  - Rf's ground level is NIST's lone level, its ionisation energy ab initio;
  - Z = 119's B is named a bare 0, not a bound;
  - n₀ is `RECOVERED`;
  - Fe's plate lists its Λ cells as the record builds them (14, five composable within iron), with
    the ionisation ladder labelled a reconstruction;
  - H, with one listed subshell, has no cell.

**Each of those was proved to fail on the bug it guards against.** The review that hardened the
tool put ten known bugs back into copies of the site — the `#paper=` branch removed, `paperAddress`
replace-only, the dialog key guard removed, `focusPapers` a no-op, `select()` writing the address
unconditionally, the rotation observer removed, `entryBehind` returning nothing, the first-load
guard removed, a dead link in a paper, the dialog left open when the address moves on — plus a
canvas that throws on every draw, and served each with `--root`: every one now fails the run.

**The `solvers` suite was proved the same way, against the site it replaced.** Run on the deployed `main` of
2026-10-17 (`--target commit --suite solvers`), before the solver fixes, it fails all ten of its reader checks
and passes the twelve selftest checks. Those selftests had pinned the old behaviour, a mass refused without
isotopes and an excited level's energy included, which is how a suite that answered nothing useful reported
itself healthy. The reader checks are there so that cannot happen again.

**And the `pages` suite, against a copy broken eleven ways** (`--root`): the PDF tag removed from a
page, a script added to it, a figure's address broken, an entry dropped from the sitemap, two
entries of the list swapped, the Löwdin page's date moved a day, "PDF withheld" removed, the
canonical link taken out of `index.html`, the dialog's link pointed elsewhere, Google's ownership
file removed, and a minimum width that makes a phone scroll sideways. Twenty-one of the suite's 33
checks fail on it, every break by at least one, and the missing figure is a page error besides.

The checks name specific papers (Löwdin, Tower, Bracket, Lattice, the index paper, Everything Is
Relative, the twenty-six constants paper, the positive-geometry index paper, the reader's edition) and elements (Fe, Cu, U III), and pin some of their text, as `--selftest` pins figures: a
change to one of them is a reason to read the failure, not a fault in the site.

## Without the Navigation API

`--nonav` removes `window.navigation`. The page then writes every address by replacing the history
entry, as its explorer routes always have (docs/WEB-INDEX.md): nothing navigates wrongly, but a paper
read from the list is not an entry of its own, and a citation closed inside the page leaves one entry
Back passes through. The checks that need the API are marked and reported **n/a** under `--nonav`,
so the run still fails on anything else.
