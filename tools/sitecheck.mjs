#!/usr/bin/env node
// tools/sitecheck.mjs -- the site's click-through, in headless Chromium at the site's own address.
//
// The page is opened at https://lach-matt.github.io/Claude-Method-Works/ whatever the target, so its
// origin, its history and every address it writes are the deployed site's. Only where the bytes come
// from changes:
//
//   --target worktree        this checkout's public/ (the default: check a change before committing it)
//   --target commit[=REV]    the public/ of a commit (default origin/main, the one Pages deploys), each
//                            key file first held against the copy GitHub serves for that commit
//   --target live            the network, as a reader gets it; needs the session's proxy to allow
//                            lach-matt.github.io, and stops with a note where it does not
//
//   --root DIR               with the worktree target, serve DIR in place of public/ (a built copy,
//                            or a deliberately broken one to prove a check catches what it names)
//   --suite papers,routing,pages    which scenarios to run (default all)
//   --nonav     remove the Navigation API, as a browser without it has; the checks that need it are
//               reported n/a, since the page's fallback for them is documented in docs/WEB-INDEX.md
//   --list      name every scenario and check without running them
//
// The page Back must reach before the site is a stand-in served here (https://elsewhere.example/),
// so no target needs any other host. Exit status: 0 all pass, 1 a check failed or the page threw,
// 2 the run could not start. See docs/SITECHECK.md.
import { execFileSync, spawnSync } from 'node:child_process';
import { X509Certificate, createHash } from 'node:crypto';
import { existsSync, mkdtempSync, readFileSync, rmSync } from 'node:fs';
import { readFile } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const REPO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SITE = 'https://lach-matt.github.io/Claude-Method-Works/';
const ELSEWHERE = 'https://elsewhere.example/';
const RAW = 'https://raw.githubusercontent.com/lach-matt/Claude-Method-Works/';
// the files held against GitHub's copy before a commit's bytes are served
const KEY_FILES = ['index.html', 'script.js', 'style.css', 'data/index.js', 'data/papers.js',
  'data/papers/everything-is-relative/EVERYTHING-IS-RELATIVE.pdf', 'data/papers/constants/HIERARCHY-OF-THE-26-CONSTANTS.pdf',
  'data/papers/pirm/INDEX-AND-LEDGER-OF-POSITIVE-GEOMETRIES.pdf', 'data/papers/index.html', 'data/papers/pirm/index.html', 'warp/index.html', 'sitemap.xml'];
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'application/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8',
  '.pdf': 'application/pdf', '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.tsv': 'text/tab-separated-values; charset=utf-8',
  '.json': 'application/json', '.txt': 'text/plain; charset=utf-8', '.xml': 'application/xml; charset=utf-8' };

// ---------------------------------------------------------------- arguments
const argv = process.argv.slice(2);
const flag = (name) => argv.includes(name);
const opt = (name, dflt) => { const a = argv.find((x) => x === name || x.startsWith(name + '=')); if (!a) return dflt; const i = argv.indexOf(a); return a.includes('=') ? a.slice(name.length + 1) : (argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[i + 1] : dflt); };
const die = (m) => { console.error(m); process.exit(2); };
// every argument is a known flag, a known option with its value, or that value: anything else is a
// mistake to stop on, not to ignore (a misspelt --nonav would otherwise run with the API present)
for (let i = 0; i < argv.length; i++) {
  const a = argv[i], name = a.split('=')[0];
  if (a === '--nonav' || a === '--list') continue;
  if (!['--target', '--suite', '--root'].includes(name)) die(`unknown argument ${a}${a.startsWith('--') ? '' : ' (use --target commit=REV)'}`);
  if (a.includes('=') ? a.length === name.length + 1 : !argv[i + 1] || argv[i + 1].startsWith('--')) die(`${name} needs a value`);
  if (!a.includes('=')) i++;
}
const targetArg = opt('--target', 'worktree');
const tm = /^(worktree|live|commit)(?:=(.+))?$/s.exec(targetArg);
if (!tm || (tm[2] !== undefined && tm[1] !== 'commit')) die(`unknown --target ${targetArg}`);
const [TARGET, REV] = [tm[1], tm[1] === 'commit' ? (tm[2] || 'origin/main') : null];
if (opt('--root') !== undefined && TARGET !== 'worktree') die('--root serves a directory with the worktree target only');
let SUITES = new Set(opt('--suite', 'all').split(','));
const NONAV = flag('--nonav'), LIST = flag('--list');

// ---------------------------------------------------------------- the scenarios
// scenario(suite, name, fn): fn receives { open, st, ok, W } and opens its own pages; every page is
// its own browser context, closed when the scenario ends, so one scenario cannot leak into the next
const SCENARIOS = [];
const scenario = (suite, name, fn) => SCENARIOS.push({ suite, name, fn });
const B = SITE;
const LO = /LÖWDIN/;
const VD = 'Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes';
const DESK = { width: 1400, height: 900 }, PHONE = { width: 390, height: 844 };

// ---- papers: the Papers dialog, the reader and the renderer
for (const vp of [DESK, PHONE]) scenario('papers', `the Papers dialog and Everything Is Relative at ${vp.width} px`, async ({ open, ok, W }) => {
  const p = await open(vp); await p.goto(B); await W(p, 2500);
  await p.click('#btn-papers'); await W(p, 2500);
  const cards = await p.$$eval('.paper-card h3', (hs) => hs.map((h) => h.textContent));
  const held = await p.evaluate(() => (window.__mi.papers || []).filter((x) => x.held).length);
  ok('every held paper has a card, Everything Is Relative the fifteenth, the twenty-six constants paper the sixteenth, the positive-geometry index paper the seventeenth and the reader\'s edition last', cards.length === held && held >= 18 && cards[14] === 'Everything Is Relative' && /^Dynamical and Law-Deduced Hierarchy of the 26 Dimensionless Fundamental Constants/.test(cards[15]) && /^A Structural Index and Consistency Ledger of Positive Geometries/.test(cards[16]) && cards[cards.length - 1] === VD, { cards: cards.length, held, fifteenth: cards[14], sixteenth: cards[15], seventeenth: cards[16], last: cards[cards.length - 1] });
  await p.click('button[data-paper="everything-is-relative"]'); await W(p, 1500);
  const r = await p.evaluate(async () => {
    const a = document.querySelector('#paper-article'), pp = window.__mi.papers.find((x) => x.slug === 'everything-is-relative');
    const pdf = [...document.querySelectorAll('.paper-toc a')].find((x) => x.textContent === 'PDF');
    const got = pdf ? await fetch(pdf.getAttribute('href')).then(async (x) => [x.status, (await x.arrayBuffer()).byteLength]) : null;
    return { h1: a.querySelector('h1') && a.querySelector('h1').textContent, std: a.querySelectorAll('p')[0].textContent, by: a.querySelectorAll('p')[1].textContent,
      yaml: /title:\s*"/.test(a.textContent), toc: document.querySelectorAll('.paper-toc a[data-h]').length, heads: pp.headings.filter((h) => h.level >= 2 && h.level <= 3).length,
      pdf: got, pdfBytes: pp.pdf && pp.pdf.bytes, witness: /matches the released copy/.test(document.querySelector('.paper-toc').textContent),
      hscroll: document.documentElement.scrollWidth > document.documentElement.clientWidth };
  });
  ok('the title block is the front matter\'s: title, standfirst, byline, no YAML', r.h1 === 'Everything Is Relative' && /^How quantum physics stands to relativity/.test(r.std) && r.by === 'Matthew Lach · Independent Researcher · 16 October 2026' && !r.yaml, r);
  ok('the contents carry every section heading', r.toc === r.heads && r.toc > 0, { toc: r.toc, heads: r.heads });
  ok('the PDF is served whole and matches the released copy', r.pdf && r.pdf[0] === 200 && r.pdf[1] === r.pdfBytes && r.witness, r);
  ok('no horizontal scroll', !r.hscroll, r.hscroll);
  const id = await p.evaluate(() => document.querySelectorAll('.paper-toc a[data-h]')[4].dataset.h);
  await p.click(`.paper-toc a[data-h="${id}"]`); await W(p, 1200);
  const j = await p.evaluate((h) => { const b = document.querySelector('#papers-body'), t = document.getElementById(h);
    return { open: document.querySelector('#dlg-papers').open, hash: location.hash, scroll: b.scrollTop, off: t ? Math.round(t.getBoundingClientRect().top - b.getBoundingClientRect().top) : null }; }, id);
  ok('a contents link scrolls to its heading, the paper and its address kept', j.open && j.hash === '#paper=everything-is-relative' && j.scroll > 0 && j.off !== null && Math.abs(j.off) < 40, j);
});
// the sixteenth paper: a house-format text from the research tree with its figures beside it, a title of
// twenty words, nine tables and three numbered lists written with a blank line between their items
for (const vp of [DESK, PHONE]) scenario('papers', `the twenty-six constants paper at ${vp.width} px`, async ({ open, ok, W }) => {
  const p = await open(vp); await p.goto(B + '#paper=constants'); await W(p, 3000);
  const r = await p.evaluate(async () => {
    const a = document.querySelector('#paper-article'), pp = window.__mi.papers.find((x) => x.slug === 'constants');
    const pdf = [...document.querySelectorAll('.paper-toc a')].find((x) => x.textContent === 'PDF');
    const size = async (u) => fetch(u).then(async (x) => [x.status, (await x.arrayBuffer()).byteLength]);
    const hrefs = new Set([...a.querySelectorAll('a[href]')].map((x) => x.getAttribute('href')));
    return { hash: location.hash, h1: a.querySelector('h1') && a.querySelector('h1').textContent, by: a.querySelectorAll('p')[1].textContent,
      toc: document.querySelectorAll('.paper-toc a[data-h]').length, heads: pp.headings.filter((h) => h.level >= 2 && h.level <= 3).length,
      figs: await Promise.all([...a.querySelectorAll('img')].map((i) => size(i.getAttribute('src')))), figBytes: pp.figures.map((f) => f.bytes),
      tables: a.querySelectorAll('table').length, lists: [...a.querySelectorAll('ol')].map((o) => o.children.length),
      pdf: pdf ? await size(pdf.getAttribute('href')) : null, pdfBytes: pp.pdf && pp.pdf.bytes, witness: /matches the released copy/.test(document.querySelector('.paper-toc').textContent),
      unlinked: [...pp.arxiv.map((i) => 'https://arxiv.org/abs/' + i), ...pp.doi.map((i) => 'https://doi.org/' + i)].filter((u) => !hrefs.has(u)),
      escapes: (a.textContent.match(/\\[_|[\]*]/g) || []).length,
      hscroll: document.documentElement.scrollWidth > document.documentElement.clientWidth };
  });
  // the text fits the dialog: a paper's widest table once set the width of the whole article (a 1fr grid track is
  // never narrower than its content), so on a phone every line ran past the right edge
  const fits = () => p.evaluate(() => { const b = document.querySelector('#papers-body'), a = document.querySelector('#paper-article'), t = [...a.querySelectorAll('.tbl-wrap')];
    return { body: [b.scrollWidth, b.clientWidth], article: Math.round(a.getBoundingClientRect().right), edge: Math.round(b.getBoundingClientRect().right),
      tables: t.length, scrolling: t.filter((w) => w.scrollWidth > w.clientWidth + 1).length, h1: a.querySelector('h1').textContent.slice(0, 24) }; });
  const f = await fits();
  ok('it opens at its own address under the author\'s title, with its byline', r.hash === '#paper=constants' && r.h1 === 'Dynamical and Law-Deduced Hierarchy of the 26 Dimensionless Fundamental Constants: Dual-Basis Closure, RG Evolution, and UV Consistency Bounds' && r.by === 'Matthew Lach · Independent Researcher · 4 December 2026', { hash: r.hash, h1: r.h1, by: r.by });
  ok('the contents carry every section heading', r.toc === r.heads && r.toc > 0, { toc: r.toc, heads: r.heads });
  ok('its three figures are served whole, each at the size the paper records', r.figs.length === 3 && r.figs.every((f, k) => f[0] === 200 && f[1] === r.figBytes[k]), { figs: r.figs, figBytes: r.figBytes });
  ok('its fourteen tables are drawn, and its numbered lists are numbered through: fourteen results, five consequences, five open questions', r.tables === 14 && JSON.stringify(r.lists) === '[14,5,5]', { tables: r.tables, lists: r.lists });
  ok('the PDF is served whole and matches the released copy', r.pdf && r.pdf[0] === 200 && r.pdf[1] === r.pdfBytes && r.witness, { pdf: r.pdf, pdfBytes: r.pdfBytes, witness: r.witness });
  ok('every arXiv and DOI identifier the paper cites is linked, and no backslash escape survives', r.unlinked.length === 0 && r.escapes === 0, { unlinked: r.unlinked, escapes: r.escapes });
  ok('no horizontal scroll', !r.hscroll, r.hscroll);
  ok('its text fits the dialog, and a table wider than the text scrolls in its own frame', f.body[0] <= f.body[1] + 1 && f.article <= f.edge && f.tables === 14 && (vp.width > 720 || f.scrolling > 0), f);
  await p.goto(B + '#paper=tower'); await W(p, 2500);
  const g = await fits();
  ok('so does the tower paper\'s, whose tables set the width before', /^The Tower/.test(g.h1) && g.body[0] <= g.body[1] + 1 && g.article <= g.edge && g.tables > 0, g);
});
// the seventeenth paper: a house-format text whose subscripts are written with an underscore where no glyph
// exists (G_N, X_d), which the renderer must print as written and never as emphasis; seven tables, one numbered
// list, three figures of its own, and a PDF the page calls released only where the data records a released copy
for (const vp of [DESK, PHONE]) scenario('papers', `the positive-geometry index paper at ${vp.width} px`, async ({ open, ok, W }) => {
  const p = await open(vp); await p.goto(B + '#paper=pirm'); await W(p, 3000);
  const r = await p.evaluate(async () => {
    const a = document.querySelector('#paper-article'), pp = window.__mi.papers.find((x) => x.slug === 'pirm');
    const pdf = [...document.querySelectorAll('.paper-toc a')].find((x) => x.textContent === 'PDF');
    const size = async (u) => fetch(u).then(async (x) => [x.status, (await x.arrayBuffer()).byteLength]);
    const hrefs = new Set([...a.querySelectorAll('a[href]')].map((x) => x.getAttribute('href')));
    return { hash: location.hash, h1: a.querySelector('h1') && a.querySelector('h1').textContent, by: a.querySelectorAll('p')[1].textContent,
      toc: document.querySelectorAll('.paper-toc a[data-h]').length, heads: pp.headings.filter((h) => h.level >= 2 && h.level <= 3).length,
      figs: await Promise.all([...a.querySelectorAll('img')].map((i) => size(i.getAttribute('src')))), figBytes: pp.figures.map((f) => f.bytes),
      tables: a.querySelectorAll('table').length, lists: [...a.querySelectorAll('ol')].map((o) => o.children.length),
      pdf: pdf ? await size(pdf.getAttribute('href')) : null, pdfBytes: pp.pdf && pp.pdf.bytes,
      witness: /matches the released copy/.test(document.querySelector('.paper-toc').textContent), recorded: !!(pp.pdf && pp.pdf.witness && pp.pdf.witness.match),
      unlinked: [...pp.arxiv.map((i) => 'https://arxiv.org/abs/' + i), ...pp.doi.map((i) => 'https://doi.org/' + i)].filter((u) => !hrefs.has(u)), arxiv: pp.arxiv.length,
      escapes: (a.textContent.match(/\\[_|[\]*]/g) || []).length,
      under: ['G_N', '1/X_d', 'w_T'].filter((t) => !a.textContent.includes(t)), slanted: [...a.querySelectorAll('i, em')].filter((x) => x.textContent.includes('_')).length,
      ledger: (() => { const t = a.querySelectorAll('table')[5], w = t.querySelector('td.wrap'), l = t.querySelector('td:not(.wrap)'), cs = getComputedStyle(w);
        return { prose: t.querySelectorAll('td.wrap').length, heads: t.querySelectorAll('th.wrap').length, wraps: cs.whiteSpace, label: getComputedStyle(l).whiteSpace,
          lines: Math.round(w.getBoundingClientRect().height / parseFloat(cs.lineHeight)), frame: [t.parentElement.clientWidth, t.parentElement.scrollWidth] }; })(),
      hscroll: document.documentElement.scrollWidth > document.documentElement.clientWidth };
  });
  const f = await p.evaluate(() => { const b = document.querySelector('#papers-body'), a = document.querySelector('#paper-article'), t = [...a.querySelectorAll('.tbl-wrap')];
    return { body: [b.scrollWidth, b.clientWidth], article: Math.round(a.getBoundingClientRect().right), edge: Math.round(b.getBoundingClientRect().right),
      tables: t.length, scrolling: t.filter((w) => w.scrollWidth > w.clientWidth + 1).length }; });
  ok('it opens at its own address under the author\'s title, with its byline', r.hash === '#paper=pirm' && r.h1 === 'A Structural Index and Consistency Ledger of Positive Geometries: Eight Families, Four Checks, Sixteen Graded Pairings' && r.by === 'Matthew Lach · Independent Researcher · 4 December 2026', { hash: r.hash, h1: r.h1, by: r.by });
  ok('the contents carry every section heading', r.toc === r.heads && r.toc > 0, { toc: r.toc, heads: r.heads });
  ok('its three figures are served whole, each at the size the paper records', r.figs.length === 3 && r.figs.every((f, k) => f[0] === 200 && f[1] === r.figBytes[k]), { figs: r.figs, figBytes: r.figBytes });
  ok('its seven tables are drawn, and its six results are one list numbered through', r.tables === 7 && JSON.stringify(r.lists) === '[6]', { tables: r.tables, lists: r.lists });
  ok('the PDF is served whole and matches the released copy, as the data records', r.pdf && r.pdf[0] === 200 && r.pdf[1] === r.pdfBytes && r.witness && r.recorded, { pdf: r.pdf, pdfBytes: r.pdfBytes, witness: r.witness, recorded: r.recorded });
  ok('every arXiv identifier the paper cites is linked, and no backslash escape survives', r.arxiv === 19 && r.unlinked.length === 0 && r.escapes === 0, { arxiv: r.arxiv, unlinked: r.unlinked, escapes: r.escapes });
  ok('a subscript written with an underscore is printed as written and never as emphasis', r.under.length === 0 && r.slanted === 0, { missing: r.under, slanted: r.slanted });
  // a table of sentences: every cell of a paper's table was once set on one line, and this ledger was eight lines 4,143 px wide
  ok('its ledger reads as a table of sentences: four columns of prose wrap under headings that wrap, the labels stay on one line, and at desktop width the table is no wider than its frame',
    r.ledger.prose === 32 && r.ledger.heads === 4 && r.ledger.wraps === 'normal' && r.ledger.label === 'nowrap' && r.ledger.lines > 1 && (vp.width <= 720 || r.ledger.frame[1] <= r.ledger.frame[0] + 1), r.ledger);
  ok('no horizontal scroll', !r.hscroll, r.hscroll);
  ok('its text fits the dialog, and a table wider than the text scrolls in its own frame', f.body[0] <= f.body[1] + 1 && f.article <= f.edge && f.tables === 7 && (vp.width > 720 || f.scrolling > 0), f);
});
// the eighteenth paper: the reader's edition, 10.6 MB of text read a chapter at a time -- its record carries the
// title block, the abstract and the contents, and each chapter, appendix and the references is a file of its own,
// loaded when the reader opens it
const edState = (p) => p.evaluate(() => { const a = document.querySelector('#paper-article'), b = document.querySelector('#papers-body');
  return { open: document.querySelector('#dlg-papers').open, hash: location.hash, h1: (a.querySelector('h1') || {}).textContent || null, h2: (a.querySelector('h2') || {}).textContent || null,
    abstract: /Huneau and Luk proved/.test(a.textContent), loaded: Object.keys(window.__mi.chapter || {}).sort(),
    injected: performance.getEntriesByType('resource').map((x) => x.name.replace(/\?.*$/, '')).filter((x) => /\/papers\/vaidya\/[^/]+\.js$/.test(x)),
    current: (document.querySelector('.paper-toc a.is-current') || {}).textContent || null, prev: (document.querySelector('.ed-steps .ed-prev') || {}).textContent || null,
    next: (document.querySelector('.ed-steps .ed-next') || {}).textContent || null, note: [...a.querySelectorAll('.note')].map((n) => n.textContent).join(' | '),
    active: document.activeElement && (document.activeElement.id || document.activeElement.tagName), body: [b.scrollWidth, b.clientWidth],
    hscroll: document.documentElement.scrollWidth > document.documentElement.clientWidth }; });
for (const vp of [DESK, PHONE]) scenario('papers', `the reader's edition from the Papers dialog, a chapter at a time, at ${vp.width} px`, async ({ open, ok, W }) => {
  const p = await open(vp); await p.goto(B); await W(p, 2500);
  await p.click('#btn-papers'); await W(p, 2500);
  await p.click('button[data-paper="vaidya"]'); await W(p, 1500);
  const f = await edState(p);
  const r = await p.evaluate(async () => { const pp = window.__mi.papers.find((x) => x.slug === 'vaidya'), toc = document.querySelector('.paper-toc');
    const pdf = [...toc.querySelectorAll('a')].find((x) => x.textContent === 'PDF');
    return { toc: toc.querySelectorAll('a[data-ch]').length, contents: pp.contents.length, record: JSON.stringify(pp).length, by: pp.subtitle, note: toc.textContent,
      pdf: pdf ? await fetch(pdf.getAttribute('href'), { method: 'HEAD' }).then((x) => x.status) : null, pdfBytes: pp.pdf && pp.pdf.bytes }; });
  ok('Read opens it at its own address on its title block, abstract and contents, one entry for each Part, chapter, appendix and the references',
    f.open && f.hash === '#paper=vaidya' && f.h1 === VD && f.abstract && r.toc === r.contents && r.contents === 73 && r.by === 'Matthew Lach · Independent Researcher · December 2026', { f, toc: r.toc, contents: r.contents, by: r.by });
  ok('no chapter is loaded until one is opened, and the record carries no chapter\'s text', f.loaded.length === 0 && f.injected.length === 0 && r.record < 65536, { loaded: f.loaded, injected: f.injected, record: r.record });
  ok('its PDF is served, the repository\'s render, and no released copy is claimed', r.pdf === 200 && r.pdfBytes === 20143726 && /the repository's render at/.test(r.note) && !/released copy/.test(r.note), { pdf: r.pdf, pdfBytes: r.pdfBytes });
  ok('focus on the paper body, and no horizontal scroll', f.active === 'papers-body' && !f.hscroll, f);
  await p.click('.paper-toc a[data-ch="chapter-1"]:not(.toc-part)'); await W(p, 2500);
  const c = await edState(p);
  ok('a chapter chosen from the contents loads its own file and no other, at its own address', c.hash === '#paper=vaidya/chapter-1' && /^1\. Introduction/.test(c.h2 || '') && /^Part I\./.test(c.h1 || '')
    && JSON.stringify(c.loaded) === '["vaidya/chapter-1"]' && c.injected.length === 1 && /data\/papers\/vaidya\/chapter-1\.js$/.test(c.injected[0]), c);
  ok('the contents mark it, the way back is to the title block and the way on is Chapter 2', /Chapter 1\. Introduction|Introduction/.test(c.current || '') && /title, abstract and contents/.test(c.prev || '') && /^Chapter 2\. Setting/.test(c.next || ''), c);
  ok('focus stays on the paper body, and its text fits the dialog', c.active === 'papers-body' && c.body[0] <= c.body[1] + 1 && !c.hscroll, c);
  await p.click('.ed-steps .ed-next'); await W(p, 2500);
  const d = await edState(p);
  ok('the next button loads Chapter 2 in its place, and the address follows', d.hash === '#paper=vaidya/chapter-2' && /^2\. Setting/.test(d.h2 || '') && d.loaded.includes('vaidya/chapter-2') && d.active === 'papers-body', d);
  await p.click('.paper-toc a[data-ch="appendix-b"]'); await W(p, 3500);
  const t = await p.evaluate(() => { const a = document.querySelector('#paper-article'), b = document.querySelector('#papers-body'), tb = [...a.querySelectorAll('table')], pre = [...a.querySelectorAll('pre')];
    return { hash: location.hash, h2: (a.querySelector('h2') || {}).textContent, tables: tb.length, pres: pre.length, body: [b.scrollWidth, b.clientWidth],
      own: tb.filter((x) => x.scrollWidth > x.clientWidth + 1).length + pre.filter((x) => x.scrollWidth > x.clientWidth + 1).length,
      overflow: [...tb, ...pre].filter((x) => x.getBoundingClientRect().right > b.getBoundingClientRect().right + 1).length,
      hscroll: document.documentElement.scrollWidth > document.documentElement.clientWidth }; });
  ok('Appendix B, its tables and display blocks drawn, fits the dialog: what is wider than the text scrolls in its own frame', t.hash === '#paper=vaidya/appendix-b' && /^Appendix B\. Tables/.test(t.h2 || '') && t.tables + t.pres > 0 && t.body[0] <= t.body[1] + 1 && t.overflow === 0 && !t.hscroll, t);
});
scenario('papers', 'what the renderer must get right in the papers', async ({ open, ok, W }) => {
  const p = await open(DESK); await p.goto(B + '#paper=everything-is-relative'); await W(p, 3000);
  const r = await p.evaluate(() => {
    const a = document.querySelector('#paper-article');
    const p1 = [...a.querySelectorAll('li')].find((li) => li.textContent.startsWith('P1.'));
    return { pipes: [...a.querySelectorAll('td')].map((td) => td.textContent).filter((t) => /16\|α\|m|8\|Hḟ\||\|ξ\|²/.test(t)).length,
      escapes: (a.textContent.match(/\\[_|[\]*]/g) || []).length,
      jhep: [...a.querySelectorAll('a[href*="JHEP"]')].map((x) => x.getAttribute('href')),
      grqc: [...a.querySelectorAll('a[href="https://arxiv.org/abs/gr-qc/0411023"]')].map((x) => x.textContent),
      rtr: (a.textContent.match(/R\^\{tr\}_\{tr\}/g) || []).length,
      unlinked: (() => { const pp = window.__mi.papers.find((x) => x.slug === 'everything-is-relative');
        const hrefs = new Set([...a.querySelectorAll('a[href]')].map((x) => x.getAttribute('href')));
        return [...pp.arxiv.map((i) => 'https://arxiv.org/abs/' + i), ...pp.doi.map((i) => 'https://doi.org/' + i)].filter((u) => !hrefs.has(u)); })(),
      p1: p1 && /no other scale\.$/.test(p1.textContent.trim()), p1list: p1 && p1.parentElement.children.length };
  });
  ok('escaped pipes are literal pipes in their table cells', r.pipes === 3, r.pipes);
  ok('no backslash escape survives the render', r.escapes === 0, r.escapes);
  ok('a DOI with a balanced parenthesised group links whole', JSON.stringify(r.jhep.sort()) === JSON.stringify(['https://doi.org/10.1007/JHEP02(2016)020', 'https://doi.org/10.1007/JHEP08(2022)157']), r.jhep);
  ok('an old-style arXiv id with a version suffix is linked, as printed, at both its sites', r.grqc.length === 2 && r.grqc.every((t) => t === 'gr-qc/0411023v3'), r.grqc);
  ok('every arXiv and DOI identifier the paper cites is linked', r.unlinked.length === 0, r.unlinked);
  ok('an escaped underscore is its character: R^{tr}_{tr} as printed', r.rtr >= 1, r.rtr);
  ok('a list item\'s lazy continuation stays in it: P1 whole, P1–P4 one list', r.p1 && r.p1list === 4, r);
  for (const slug of ['closure-beyond', 'languages', 'bracket', 'closure-law', 'indexes']) {
    await p.evaluate((s) => { location.hash = '#paper=' + s; }, slug); await W(p, 1300);
    const q = await p.evaluate(() => { const a = document.querySelector('#paper-article'); return { escapes: (a.textContent.match(/\\[_|[\]*]/g) || []).length,
      dead: [...a.querySelectorAll('a')].filter((x) => !/^(https?:|mailto:|#|data\/)/.test(x.getAttribute('href') || '')).length, cl: (a.textContent.match(/cl\[[Lab]\]\(X\)/g) || []).length }; });
    ok(`${slug}: no escape printed, no dead link${slug === 'indexes' ? ', cl[L](X) printed as written' : ''}`, q.escapes === 0 && q.dead === 0 && (slug !== 'indexes' || q.cl >= 6), q);
  }
});

// ---- routing: a paper's cite address, the address and the dialog in step, history
scenario('routing', 'Back off a paper\'s address closes it; Forward reopens', async ({ open, st, ok, W }) => {
  const p = await open(); await p.goto(B + '#/Fe'); await W(p, 3000);
  await p.evaluate(() => { location.hash = '#paper=lowdin'; }); await W(p, 1800);
  let s = await st(p); ok('a hash to a paper opens it', s.open && LO.test(s.h1) && s.hash === '#paper=lowdin', s);
  await p.goBack(); await W(p, 1800); s = await st(p); ok('Back closes the paper, explorer at Fe', !s.open && s.hash === '#/Fe' && /Fe$/.test(s.crumbs), s);
  await p.goForward(); await W(p, 1800); s = await st(p); ok('Forward reopens it', s.open && LO.test(s.h1), s);
  await p.evaluate(() => { location.hash = '#/p/mesons'; }); await W(p, 3500); s = await st(p); ok('a particle route closes it', !s.open && s.hash.startsWith('#/p/mesons'), s);
});
scenario('routing', 'closing gives the explorer its address back; the same citation reopens', async ({ open, st, ok, W }) => {
  const p = await open(); await p.goto(B + '#paper=lowdin'); await W(p, 3000);
  await p.keyboard.press('Escape'); await W(p, 600); let s = await st(p); ok('Escape restores #/', !s.open && s.hash === '#/', s);
  await p.evaluate(() => { location.hash = '#paper=lowdin'; }); await W(p, 1500); s = await st(p); ok('the same citation reopens', s.open && LO.test(s.h1), s);
  await p.click('#dlg-papers [data-close="dlg-papers"]'); await W(p, 600); s = await st(p); ok('✕ restores #/', !s.open && s.hash === '#/', s);
  await p.goto(B + '#paper=lowdin'); await W(p, 2500); s = await st(p); ok('navigating to the same URL reopens', s.open && LO.test(s.h1), s);
});
scenario('routing', 'reading another paper keeps the address in step', async ({ open, st, ok, W }) => {
  const p = await open(); await p.goto(B + '#paper=tower'); await W(p, 3000);
  await p.click('[data-act="papers-back"]'); await W(p, 800); let s = await st(p); ok('the list gives the explorer address', s.open && s.cards >= 15 && s.hash === '#/', s);
  await p.click('button[data-paper="bracket"]'); await W(p, 1000); s = await st(p); ok('reading Bracket names it', /Bracket/.test(s.h1) && s.hash === '#paper=bracket', s);
  await p.reload(); await W(p, 3000); s = await st(p); ok('a reload shows Bracket', s.open && /Bracket/.test(s.h1), s);
});
scenario('routing', 'a citation read loosely, as it is pasted', async ({ open, st, ok, W }) => {
  for (const [h, want, canon] of [['#paper=lowdin.', LO, '#paper=lowdin'], ['#paper=lowdin)', LO, '#paper=lowdin'], ['#paper=lowdin/', LO, '#paper=lowdin'],
    ['#paper=lowdin&utm_source=x', LO, '#paper=lowdin'], ['#paper=three%2Dbody', /Three-Body/, '#paper=three-body'], ['#paper=Tower', /Tower/, '#paper=tower'],
    ['#paper=everything-is-relative', /Everything/, '#paper=everything-is-relative']]) {
    const p = await open(); await p.goto(B + h); await W(p, 3000); const s = await st(p); ok(h, s.open && want.test(s.h1 || '') && s.hash === canon, s); await p.context().close();
  }
  let p = await open(); await p.goto(B + '#paper='); await W(p, 3000); let s = await st(p); ok('#paper= (empty) gives the list', s.open && s.cards >= 15 && s.hash === '#/', s); await p.context().close();
  p = await open(); await p.goto(B + '#paper=nope'); await W(p, 3000); s = await st(p); ok('an unknown name keeps its address and says so', s.open && /no paper named “nope”/.test(s.note) && s.hash === '#paper=nope', s);
  await p.click('[data-act="papers-back"]'); await W(p, 800); s = await st(p); ok('an unknown name → the list restores #/', s.cards >= 15 && s.hash === '#/', s);
});
for (const vp of [DESK, PHONE]) scenario('routing', `focus on a cited paper at ${vp.width} px`, async ({ open, st, ok, W }) => {
  const p = await open(vp); await p.goto(B + '#paper=tower'); await W(p, 3000);
  let s = await st(p); ok('focus on the paper body', s.active === 'papers-body', s);
  await p.keyboard.press('PageDown'); await W(p, 400); await p.keyboard.press('Space'); await W(p, 400); s = await st(p);
  ok('PageDown and Space scroll it and keep it open', s.open && s.scroll > 0, s);
  ok('no horizontal scroll', await p.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth), null);
});
scenario('routing', 'the Papers button flow, and a close raced by a new citation', async ({ open, st, ok, W }) => {
  const p = await open(); await p.goto(B + '#/Fe'); await W(p, 3000);
  await p.click('#btn-papers'); await W(p, 1500); let s = await st(p); ok('the button opens the list, address unchanged', s.cards >= 15 && s.hash === '#/Fe', s);
  await p.click('button[data-paper="lattice"]'); await W(p, 1000); s = await st(p); ok('Read names the paper', s.hash === '#paper=lattice', s);
  await p.keyboard.press('Escape'); await W(p, 600); s = await st(p); ok('closing restores #/Fe', !s.open && s.hash === '#/Fe', s);
  await p.click('#btn-papers'); await W(p, 1000); s = await st(p); ok('reopening names the paper shown', s.open && /Lattice/.test(s.h1) && s.hash === '#paper=lattice', s);
  await p.evaluate(() => { document.querySelector('#dlg-papers').close(); location.hash = '#paper=tower'; }); await W(p, 1500); s = await st(p);
  ok('a close then a new citation at once: the new one wins', s.open && /Tower/.test(s.h1) && s.hash === '#paper=tower', s);
});
scenario('routing', 'the explorer\'s own routes, and every Cite address', async ({ open, st, ok, W }) => {
  const p = await open();
  for (const [h, re] of [['#/Fe/iso/56', /A = 56/], ['#/Fe/II', /Fe › II/], ['#/', /^Index$/]]) { await p.goto(B + h); await W(p, 3000); const s = await st(p); ok('route ' + h, !s.open && re.test(s.crumbs), s); }
  await p.goto(B); await W(p, 3000); await p.click('#btn-papers'); await W(p, 1500);
  const slugs = await p.$$eval('button[data-cite]', (bs) => bs.map((x) => x.dataset.cite)); const bad = [];
  for (const sl of slugs) {
    await p.click(`button[data-cite="${sl}"]`); await W(p, 120); const line = await p.evaluate(() => document.querySelector('#papers-body .cite-box').textContent);
    const q = await open({ width: 1200, height: 800 }); await q.goto(B + line.slice(line.indexOf('#'))); await W(q, 2500); const s = await st(q);
    if (!(line.includes(SITE) && s.open && s.h1 && s.hash === '#paper=' + sl)) bad.push([sl, line, s]); await q.context().close();
  }
  ok(`all ${slugs.length} Cite addresses name the site and open their paper`, slugs.length >= 15 && !bad.length, bad);
});
for (const vp of [DESK, PHONE]) scenario('routing', `Read from the list at ${vp.width} px: focus, scrolling, no keys behind the dialog`, async ({ open, st, ok, W }) => {
  const p = await open(vp); await p.goto(B + '#/Fe'); await W(p, 3000);
  await p.click('#btn-papers'); await W(p, 1500); await p.click('button[data-paper="lowdin"]'); await W(p, 1200);
  let s = await st(p); ok('focus on the paper', s.active === 'papers-body' && s.hash === '#paper=lowdin', s);
  for (let i = 0; i < 6; i++) await p.keyboard.press('ArrowDown'); await W(p, 300);
  s = await st(p); ok('ArrowDown scrolls the paper', s.scroll > 0, s);
  await p.keyboard.press('h'); await W(p, 600); s = await st(p); ok('h does not act behind the dialog', s.open && s.hash === '#paper=lowdin' && /Fe$/.test(s.crumbs), s);
  const cam = s.cam; await p.evaluate(() => document.activeElement.blur()); await W(p, 200);
  for (const k of ['h', '+', 'ArrowRight']) { await p.keyboard.press(k); await W(p, 400); }
  s = await st(p); ok('with focus fallen to the page, still no key acts behind the dialog', s.open && s.hash === '#paper=lowdin' && /Fe$/.test(s.crumbs) && Array.isArray(cam) && JSON.stringify(s.cam) === JSON.stringify(cam), s);
  await p.click('[data-act="papers-back"]'); await W(p, 800); s = await st(p); ok('back to the list keeps focus in the dialog', s.active === 'papers-body' && s.hash === '#/Fe', s);
});
scenario('routing', 'reopening with the Papers button: focus on the paper', async ({ open, st, ok, W }) => {
  const p = await open(); await p.goto(B + '#paper=lowdin'); await W(p, 3000);
  await p.keyboard.press('Escape'); await W(p, 600); await p.click('#btn-papers'); await W(p, 1200);
  let s = await st(p); ok('reopened on the paper, named, focused', s.open && LO.test(s.h1) && s.hash === '#paper=lowdin' && s.active === 'papers-body', s);
  await p.keyboard.press('Space'); await W(p, 400); s = await st(p); ok('Space scrolls it and keeps it open', s.open && s.scroll > 0, s);
});
scenario('routing', 'citations read and closed leave no dead Back presses', async ({ open, st, ok, W, onSite }) => {
  let p = await open(); await p.goto(ELSEWHERE); await p.goto(B + '#/Fe'); await W(p, 3000);
  for (const sl of ['lowdin', 'tower', 'bracket']) { await p.evaluate((x) => { location.hash = '#paper=' + x; }, sl); await W(p, 1500); await p.keyboard.press('Escape'); await W(p, 900); }
  let s = await st(p); ok('after three citations closed, at #/Fe', !s.open && s.hash === '#/Fe', s);
  await p.goBack(); await W(p, 1500); ok('one Back leaves the site', !onSite(p), p.url(), { nav: true }); await p.context().close();
  p = await open(); await p.goto(ELSEWHERE); await p.goto(B + '#/Fe'); await W(p, 3000);
  await p.evaluate(() => { location.hash = '#paper=lowdin'; }); await W(p, 1500);
  await p.click('[data-act="papers-back"]'); await W(p, 900); s = await st(p); ok('the list path: at #/Fe, the list open', s.open && s.cards >= 15 && s.hash === '#/Fe', s);
  await p.keyboard.press('Escape'); await W(p, 600); await p.goBack(); await W(p, 1500); ok('the list path: one Back leaves the site', !onSite(p), p.url(), { nav: true });
});
scenario('routing', 'Back and Forward through a citation', async ({ open, st, ok, W }) => {
  const p = await open(); await p.goto(B + '#/Fe'); await W(p, 3000);
  await p.evaluate(() => { location.hash = '#paper=lowdin'; }); await W(p, 1500);
  await p.evaluate(() => { location.hash = '#/Cu'; }); await W(p, 2500);
  let s = await st(p); ok('a route after a citation closes it', !s.open && /Cu$/.test(s.crumbs), s);
  await p.goBack(); await W(p, 1500); s = await st(p); ok('Back to the citation reopens it', s.open && LO.test(s.h1) && s.hash === '#paper=lowdin', s);
  await p.keyboard.press('Escape'); await W(p, 1200); s = await st(p); ok('closing it steps forward to #/Cu, no copy', !s.open && s.hash === '#/Cu', s);
  await p.goBack(); await W(p, 1500); s = await st(p); ok('Back from there reopens the citation', s.open && LO.test(s.h1), s, { nav: true });
});
// a chapter of the reader's edition has an address of its own, and Back and Forward treat it as they treat a
// paper: moving between chapters inside the dialog keeps the paper's one entry in step, and an address typed or
// followed is an entry of its own
for (const vp of [DESK, PHONE]) scenario('routing', `a chapter's address in the reader's edition: deep link, Back and Forward at ${vp.width} px`, async ({ open, ok, W }) => {
  const p = await open(vp); await p.goto(B + '#paper=vaidya/chapter-12'); await W(p, 4000);
  let s = await edState(p);
  ok('a chapter\'s address opens the paper on that chapter, its file loaded, focus on the paper body', s.open && s.hash === '#paper=vaidya/chapter-12' && /^12\. The spectral family/.test(s.h2 || '') && s.loaded.includes('vaidya/chapter-12') && s.active === 'papers-body' && !s.hscroll, s);
  await p.evaluate(() => { location.hash = '#paper=vaidya/appendix-a'; }); await W(p, 2500); s = await edState(p);
  ok('an address followed from there opens Appendix A', s.open && s.hash === '#paper=vaidya/appendix-a' && /^Appendix A\./.test(s.h2 || ''), s);
  await p.goBack(); await W(p, 2500); s = await edState(p);
  ok('Back returns to Chapter 12', s.open && s.hash === '#paper=vaidya/chapter-12' && /^12\./.test(s.h2 || ''), s);
  await p.goForward(); await W(p, 2500); s = await edState(p);
  ok('Forward returns to Appendix A', s.open && s.hash === '#paper=vaidya/appendix-a' && /^Appendix A\./.test(s.h2 || ''), s);
  await p.goto(B + '#/Fe'); await W(p, 3000);
  await p.evaluate(() => { location.hash = '#paper=vaidya/chapter-12'; }); await W(p, 3000);
  await p.click('.ed-steps .ed-next'); await W(p, 2500); s = await edState(p);
  ok('the next button moves to Chapter 13 in the same entry', s.open && s.hash === '#paper=vaidya/chapter-13' && /^13\./.test(s.h2 || ''), s);
  await p.goBack(); await W(p, 2000); s = await edState(p);
  const fe = await p.evaluate(() => [...document.querySelectorAll('#crumbs button')].map((x) => x.textContent).join(' › '));
  ok('Back closes the paper onto the explorer at Fe, as it does for every paper', !s.open && s.hash === '#/Fe' && /Fe$/.test(fe), { s, fe });
  await p.goForward(); await W(p, 3000); s = await edState(p);
  ok('Forward reopens it on the chapter the reader left', s.open && s.hash === '#paper=vaidya/chapter-13' && /^13\./.test(s.h2 || ''), s);
  await p.reload(); await W(p, 4000); s = await edState(p);
  ok('a reload shows the same chapter', s.open && s.hash === '#paper=vaidya/chapter-13' && /^13\./.test(s.h2 || ''), s);
  await p.evaluate(() => { location.hash = '#paper=vaidya/part-v'; }); await W(p, 3000); s = await edState(p);
  const opens = await p.evaluate(() => window.__mi.papers.find((x) => x.slug === 'vaidya').contents.find((x) => x.id === 'part-v').opens);
  ok('a Part\'s address opens the chapter it opens, and names that chapter', s.open && s.hash === '#paper=vaidya/' + opens && /^Part V\./.test(s.h1 || ''), { s, opens });
  await p.evaluate(() => { location.hash = '#paper=vaidya/chapter-99'; }); await W(p, 2500); s = await edState(p);
  ok('an address the contents do not hold says so over the title block, its address kept', s.open && s.hash === '#paper=vaidya/chapter-99' && /No page named “chapter-99”/.test(s.note) && s.h1 === VD, s);
  await p.keyboard.press('Escape'); await W(p, 800); s = await edState(p);
  ok('Escape closes it and gives the explorer its address back', !s.open && !/^#paper=/.test(s.hash), s);
});
scenario('routing', 'a pasted citation, then the list, the button or Back (with a page before the site)', async ({ open, st, ok, W, onSite }) => {
  const off = (p) => onSite(p) ? null : { url: p.url() };
  let p = await open(); await p.goto(ELSEWHERE); await p.goto(B + '#/Fe'); await W(p, 3000);
  await p.goto(B + '#paper=lowdin'); await W(p, 1800);
  await p.keyboard.press('Escape'); await W(p, 900); await p.click('#btn-papers'); await W(p, 1200);
  let s = await st(p); ok('Escape then Papers reopens Löwdin', s.open && LO.test(s.h1) && s.hash === '#paper=lowdin', s);
  await p.goBack(); await W(p, 1800); s = off(p) || await st(p); ok('Back closes it at #/Fe, on the site', onSite(p) && !s.open && s.hash === '#/Fe' && /Fe$/.test(s.crumbs), s); await p.context().close();
  p = await open(); await p.goto(ELSEWHERE); await p.goto(B + '#/Fe'); await W(p, 3000);
  await p.goto(B + '#paper=lowdin'); await W(p, 1800);
  await p.click('[data-act="papers-back"]'); await W(p, 900); await p.click('button[data-paper="tower"]'); await W(p, 1200);
  s = await st(p); ok('← all papers then Read Tower names it', /Tower/.test(s.h1) && s.hash === '#paper=tower', s);
  await p.goBack(); await W(p, 1800); s = off(p) || await st(p); ok('Back closes Tower at #/Fe, on the site', onSite(p) && !s.open && s.hash === '#/Fe', s); await p.context().close();
  p = await open(); await p.goto(ELSEWHERE); await p.goto(B + '#/Fe'); await W(p, 3000);
  await p.goto(B + '#paper=lowdin'); await W(p, 1800); await p.goto(B + '#/Cu'); await W(p, 2500);
  await p.goBack(); await W(p, 1800); s = await st(p); ok('Back reopens the citation', s.open && LO.test(s.h1), s);
  await p.keyboard.press('Escape'); await W(p, 1200); s = await st(p); ok('Escape leaves the paper for #/Cu', !s.open && s.hash === '#/Cu', s);
  await p.click('#btn-papers'); await W(p, 1500); s = await st(p); ok('Papers reopens Löwdin, named', s.open && LO.test(s.h1) && s.hash === '#paper=lowdin', s);
  await p.goBack(); await W(p, 1800); s = off(p) || await st(p); ok('the first Back closes it at #/Cu (no dead press)', onSite(p) && !s.open && s.hash === '#/Cu' && /Cu$/.test(s.crumbs), s, { nav: true }); await p.context().close();
  p = await open(); await p.goto(ELSEWHERE); await p.goto(B + '#/Fe'); await W(p, 3000);
  await p.click('#btn-papers'); await W(p, 1500); await p.click('button[data-paper="lattice"]'); await W(p, 1200);
  await p.goBack(); await W(p, 1800); s = off(p) || await st(p); ok('a plain Read: Back closes the paper, on the site', onSite(p) && !s.open && s.hash === '#/Fe', s, { nav: true });
});

// ---- review: what the reviews of the routing found, kept found
for (const [vp, mobile] of [[PHONE, true], [DESK, false]]) scenario('review', `Back closes a paper without moving the explorer or the page at ${vp.width} px`, async ({ open, st, ok, W, onSite }) => {
  const p = await open(vp, mobile); await p.goto(ELSEWHERE); await p.goto(B + '#/'); await W(p, 3000);
  await p.evaluate(() => document.querySelector('#canvas').focus()); for (let i = 0; i < 3; i++) { await p.keyboard.press('+'); await W(p, 250); }
  const before = await st(p);
  await p.click('#btn-papers'); await W(p, 1500); await p.click('button[data-paper="lowdin"]'); await W(p, 1200);
  await p.goBack(); await W(p, 1800); const after = onSite(p) ? await st(p) : { url: p.url() };
  ok('the paper closes; camera and scroll unmoved', onSite(p) && !after.open && after.hash === '#/' && after.y === before.y && Array.isArray(before.cam) && JSON.stringify(after.cam) === JSON.stringify(before.cam), { before, after }, { nav: true });
  if (!onSite(p)) { ok('Forward reopens it', false, 'Back had left the site', { nav: true }); return; }
  await p.goForward(); await W(p, 1500); const fw = await st(p); ok('Forward reopens it', fw.open && LO.test(fw.h1), fw, { nav: true });
});
scenario('review', 'a paper over the explorer never steps back onto an older entry for itself', async ({ open, st, ok, W, onSite }) => {
  let p = await open(); await p.goto(ELSEWHERE); await p.goto(B + '#paper=lowdin'); await W(p, 3000); await p.goto(B + '#/Cu'); await W(p, 2500);
  await p.click('#btn-papers'); await W(p, 1500); let s = await st(p); ok('Papers reopens Löwdin over #/Cu', s.open && LO.test(s.h1) && s.hash === '#paper=lowdin', s);
  await p.goBack(); await W(p, 1800); s = onSite(p) ? await st(p) : { url: p.url() }; ok('Back closes it at #/Cu, on the site', onSite(p) && !s.open && s.hash === '#/Cu' && /Cu$/.test(s.crumbs), s, { nav: true }); await p.context().close();
  p = await open(); await p.goto(ELSEWHERE); await p.goto(B + '#/Fe'); await W(p, 3000);
  await p.goto(B + '#paper=bracket'); await W(p, 1800); await p.goto(B + '#paper=lowdin'); await W(p, 1800); await p.goto(B + '#/Cu'); await W(p, 2500);
  await p.click('#btn-papers'); await W(p, 1500); s = await st(p); ok('Papers reopens Löwdin', s.open && LO.test(s.h1), s);
  await p.goBack(); await W(p, 1800); s = onSite(p) ? await st(p) : { url: p.url() }; ok('Back closes Löwdin at #/Cu, Bracket not opened', onSite(p) && !s.open && s.hash === '#/Cu', s, { nav: true });
});
scenario('review', 'a selection landing late behind an open paper leaves its entry alone', async ({ open, st, ok, W, onSite }) => {
  let held = 0; const p = await open(); await p.route(/\/data\/elements\/92\.js(\?|$)/, async (r) => { held++; await new Promise((res) => setTimeout(res, 5000)); await r.fallback(); });
  await p.goto(ELSEWHERE); await p.goto(B + '#/U/III', { waitUntil: 'commit' }); await W(p, 1200);
  const early = await st(p); ok('the element load is held back past the Papers press', held > 0 && !early.crumbs.endsWith('III'), { held, crumbs: early.crumbs });
  await p.click('#btn-papers'); await W(p, 1500); await p.click('button[data-paper="lowdin"]'); await W(p, 6000);
  let s = await st(p); ok('after the late load: the paper open, its address kept', s.open && LO.test(s.h1) && s.hash === '#paper=lowdin', s);
  await p.goBack(); await W(p, 1800); s = onSite(p) ? await st(p) : { url: p.url() }; ok('Back closes it at the element asked for', onSite(p) && !s.open && /^#\/U/.test(s.hash) && /U/.test(s.crumbs), s, { nav: true });
});
scenario('review', 'a rotation keeps the reading position', async ({ open, ok, W }) => {
  const p = await open(PHONE, true); await p.goto(B + '#/Fe'); await W(p, 3000);
  await p.click('#btn-papers'); await W(p, 1500); await p.click('button[data-paper="lowdin"]'); await W(p, 1500);
  await p.evaluate(() => { document.querySelector('#papers-body').scrollTop = 6000; }); await W(p, 400);
  const top = () => p.evaluate(() => { const h = document.querySelector('#papers-body'), t = h.getBoundingClientRect().top; const el = [...document.querySelector('#paper-article').children].find((c) => c.getBoundingClientRect().bottom > t + 2); return el ? el.textContent.slice(0, 60) : null; });
  const t0 = await top(); await p.setViewportSize({ width: 844, height: 390 }); await W(p, 900); const t1 = await top();
  await p.setViewportSize(PHONE); await W(p, 900); const t2 = await top();
  ok('the block at the top survives a turn and a turn back', t0 && t0 === t1 && t1 === t2, { t0, t1, t2 });
});
scenario('review', 'a reload on a paper closes onto the element behind it', async ({ open, st, ok, W }) => {
  const p = await open(); await p.goto(ELSEWHERE); await p.goto(B + '#/Fe'); await W(p, 3000);
  await p.click('#btn-papers'); await W(p, 1500); await p.click('button[data-paper="lowdin"]'); await W(p, 1200);
  await p.reload(); await W(p, 3500); let s = await st(p); ok('after the reload: the paper open, the explorer at Fe behind it', s.open && LO.test(s.h1) && /Fe$/.test(s.crumbs), s, { nav: true });
  await p.keyboard.press('Escape'); await W(p, 1200); s = await st(p); ok('Escape returns to #/Fe', !s.open && s.hash === '#/Fe' && /Fe$/.test(s.crumbs), s, { nav: true });
  await p.goForward(); await W(p, 1500); s = await st(p); ok('Forward reopens the paper', s.open && LO.test(s.h1), s, { nav: true });
});
scenario('review', 'a citation followed from another page opens over the root', async ({ open, st, ok, W }) => {
  const p = await open(); await p.goto(ELSEWHERE); await p.goto(B + '#paper=tower'); await W(p, 3500); const s = await st(p);
  ok('Tower over the root', s.open && /Tower/.test(s.h1) && s.crumbs === 'Index', s);
});
scenario('review', 'an address changed during the first load opens no paper', async ({ open, st, ok, W }) => {
  const p = await open(); await p.goto(ELSEWHERE); await p.goto(B + '#/U/III'); await W(p, 3000);
  await p.click('#btn-papers'); await W(p, 1500); await p.click('button[data-paper="lowdin"]'); await W(p, 1200);
  // the reload restores the ion behind the paper and waits on its element file, held back here
  await p.route(/\/data\/elements\/92\.js(\?|$)/, async (r) => { await new Promise((res) => setTimeout(res, 4000)); await r.fallback(); });
  await p.reload({ waitUntil: 'domcontentloaded' }); await W(p, 1000);
  const pending = await p.evaluate(() => !document.querySelector('#dlg-papers').open);
  await p.evaluate(() => { location.hash = '#/Fe'; }); await W(p, 6000);
  const s = await st(p);
  ok('no paper; the address and the explorer are the reader\'s', pending && !s.open && s.hash === '#/Fe' && /Fe$/.test(s.crumbs), { pending, ...s }, { nav: true });
});
scenario('review', 'the explorer\'s own keys still act with no dialog open', async ({ open, ok, W }) => {
  const p = await open(); await p.goto(B + '#/Fe/II'); await W(p, 3500);
  const at = () => p.evaluate(() => ({ crumbs: [...document.querySelectorAll('#crumbs button')].map((x) => x.textContent).join(' › '), hash: location.hash }));
  await p.evaluate(() => document.querySelector('#canvas').focus());
  await p.keyboard.press('Escape'); await W(p, 900); let s = await at(); ok('Escape goes up to Fe', /Fe$/.test(s.crumbs) && s.hash === '#/Fe', s);
  await p.keyboard.press('h'); await W(p, 900); s = await at(); ok('h goes home', s.crumbs === 'Index' && s.hash === '#/', s);
  await p.keyboard.press('/'); await W(p, 300); ok('/ focuses the search', (await p.evaluate(() => document.activeElement.id)) === 'q', null);
});

// ---- solvers: the suite runs, and answers what a reader asks of it
const pickMode = (p, title) => p.evaluate((t) => { const s = document.querySelector('#solver-mode'), o = [...s.options].find((x) => x.textContent === t);
  if (!o) return false; s.value = o.value; s.dispatchEvent(new Event('change')); return true; }, title);
const solve = async (p, title, fills = {}) => {
  if (!(await pickMode(p, title))) return { rows: {}, msg: `no mode "${title}"` };
  for (const [k, v] of Object.entries(fills)) await p.fill(`#solver-mode-body [data-name="${k}"]`, v);
  await p.click('#solver-mode-body [data-sv="run"]');
  await p.waitForFunction(() => !/running …/.test(document.querySelector('[data-sv-out]').innerText), null, { timeout: 60000 });
  return p.evaluate(() => { const out = document.querySelector('[data-sv-out]'), rows = {};
    out.querySelectorAll('tbody tr').forEach((tr) => { const td = tr.querySelectorAll('td'); rows[td[0].textContent] = { value: td[1].textContent, status: td[2].textContent.trim(), note: td[3].textContent }; });
    return { rows, msg: (out.querySelector('.solver-msg') || {}).textContent || '', toGravity: !!out.querySelector('[data-solver="gravity"]') }; });
};
const selftestOf = async (p, title) => {
  if (!(await pickMode(p, title))) return null;
  await p.click('#solver-mode-body [data-sv="selftest"]');
  await p.waitForFunction(() => !/selftest running/.test(document.querySelector('[data-sv-test]').innerText), null, { timeout: 120000 });
  return p.evaluate(() => { const b = [...document.querySelectorAll('[data-sv-test] .selftest-summary b')].map((x) => +x.textContent);
    return { checked: b[0], failed: b[1], failures: [...document.querySelectorAll('[data-sv-test] tbody tr')].map((tr) => tr.textContent.slice(0, 160)) }; });
};
const MODES = ['The channel equation', 'The Pauli bound', 'The collapse coordinate C(Z, l)', 'Order closure, R', 'A Lambda_8 cell against its constraints',
  'The coefficient calculator', 'The relativistic limit (c = 137 against c → ∞)', 'Chemical equation check', 'Balance a chemical equation',
  'Relative gravity of a body', 'Build an atom, ion or molecule'];
for (const [what, from, to] of [['the record\'s own modes', 0, 7], ['the chemistry and gravity modes', 7, 11]]) scenario('solvers', `${what}: each selftest passes`, async ({ open, ok, W }) => {
  const p = await open(); await p.goto(B); await W(p, 3000);
  if (from === 0) { const n = await p.evaluate(() => [...document.querySelectorAll('#solver-mode option')].map((o) => o.textContent));
    ok('the suite loads every mode', JSON.stringify(n) === JSON.stringify(MODES), n); }
  for (const t of MODES.slice(from, to)) { const r = await selftestOf(p, t); ok(`${t}: selftest passes`, r && r.checked > 0 && r.failed === 0, r); }
});
scenario('solvers', 'what a reader asks the builder and the gravity mode, on a phone', async ({ open, ok, W }) => {
  const p = await open(PHONE, true); await p.goto(B); await W(p, 3000);
  const B1 = 'Build an atom, ion or molecule', G1 = 'Relative gravity of a body';
  let r = await solve(p, B1, { formula: 'water' });
  ok('water: the molar mass 18.015 g/mol and the most abundant isotopologue, A = 18', /^18\.015 g\/mol/.test((r.rows['molar mass (standard atomic weights)'] || {}).value || '') && (r.rows['nucleons A, neutrons N'] || {}).value === '18, 8' && /^18\.010565 u/.test((r.rows['mass M (the most abundant isotopologue)'] || {}).value || ''), r.rows);
  r = await solve(p, B1, { formula: 'glucose' });
  ok('glucose: 180.156 g/mol', /^180\.156 g\/mol/.test((r.rows['molar mass (standard atomic weights)'] || {}).value || ''), r.rows['molar mass (standard atomic weights)']);
  r = await solve(p, B1, { formula: 'electron' });
  ok('electron: a particle, sent to the gravity mode', /particle e-/.test(r.msg) && r.toGravity, r);
  r = await solve(p, G1, { species: 'Fe', two_j: '', level: '', reference: '^1H' });
  ok('Fe: χ from the ground term, the bound decided at D = 4, the χ ratio against ¹H', /^\d\.\d+e[+-]\d+/.test((r.rows['χ, the Kerr spin'] || {}).value || '') && (r.rows['horizon bound at D = 4'] || {}).value === '1 · a bound' && /^\d/.test((r.rows['χ / χ_ref'] || {}).value || ''), r.rows);
  r = await solve(p, G1, { species: '^12C' });
  ok('¹²C: exactly 12 u at the ground, J from the ground term, not the banked excited level', /^12\.000000 u/.test((r.rows['mass M'] || {}).value || '') && /ground term 3P0/.test((r.rows['2J'] || {}).note || ''), r.rows);
  r = await solve(p, G1, { species: 'proton' });
  ok('proton: read as the baryon p', /^p \(a member of the baryons index\)/.test((r.rows.body || {}).value || ''), r.rows.body || r.msg);
  r = await solve(p, G1, { species: 'photon' });
  ok('photon: massless, χ not defined', (r.rows['mass M'] || {}).value === '0 (massless)' && (r.rows['χ, the Kerr spin'] || {}).value === 'not defined', r.rows);
  r = await solve(p, G1, { species: 'pion' });
  ok('pion: three particles listed, none chosen', /names 3 particles: pi\+, pi0, pi-/.test(r.msg), r.msg);
});
scenario('solvers', 'the search box reads a particle by its name', async ({ open, ok, W }) => {
  const p = await open(); await p.goto(B); await W(p, 3000);
  await p.fill('#q', 'proto'); await p.type('#q', 'n', { delay: 30 }); await W(p, 2500);
  await p.type('#q', ' '); await p.keyboard.press('Backspace'); await W(p, 600);   // again, the indexes now loaded
  const sug = await p.$$eval('#suggest li', (ls) => ls.map((l) => l.textContent));
  ok('proton: its plate and its gravity are offered', sug.some((s) => /proton → p.*baryons · its plate/i.test(s)) && sug.some((s) => /proton → p.*relative gravity/.test(s)), sug);
  const i = sug.findIndex((s) => /relative gravity/.test(s));
  if (i >= 0) await p.dispatchEvent(`#suggest li:nth-child(${i + 1})`, 'mousedown');
  await W(p, 1200);
  const m = await p.evaluate(() => ({ mode: document.querySelector('#solver-mode').selectedOptions[0].textContent, body: (document.querySelector('#solver-mode-body [data-name="species"]') || {}).value }));
  ok('...and the gravity suggestion opens the mode on it', m.mode === 'Relative gravity of a body' && m.body === 'proton', m);
});

// ---- caveats: the list as reviewed on 2026-10-17, and each repair where a reader meets it
const plate = (p) => p.evaluate(() => document.querySelector('#inspector-body').textContent.replace(/\s+/g, ' '));
scenario('caveats', 'the caveats carry their state, and each repair shows on its plate', async ({ open, ok, W }) => {
  const p = await open(); await p.goto(B + '#/'); await W(p, 3000);
  const cv = await p.evaluate(() => [...document.querySelectorAll('#inspector-body .cv-list li')].map((li) => ({ state: (li.querySelector('.cv-state') || {}).textContent || null, was: !!li.querySelector('.cv-was'), text: li.textContent })));
  ok('eleven caveats, each with a state; every repaired one says what it read before', cv.length === 11 && cv.every((c) => c.state) && cv.filter((c) => /^Repaired/.test(c.state)).every((c) => c.was), cv.map((c) => [c.state, c.was]));
  ok('the table stops where NIST\'s neutral ground levels stop, not "because measurement does"', cv.some((c) => /NIST's compilation of neutral ground levels/.test(c.text)) && !cv.some((c) => /because measurement does/.test(c.text.replace(/Before the review it read:.*$/, ''))), cv[0] && cv[0].text);
  await p.goto(B + '#/Na/I/s/2'); await W(p, 3000); let t = await plate(p);
  ok('Na I s: the csv\'s B is the range of the series\' defects, not a bound', /range of the series’ quantum defects, not a bound/.test(t) && /0\.02475/.test(t), t.slice(0, 600));
  ok('Na I s: the series limit carries its unit, cm⁻¹', /41449\.451 cm⁻¹/.test(t) && /cm⁻¹, the neutral ionisation energy/.test(t), t.match(/series limit.{0,120}/));
  ok('Na I s: inside the equation\'s domain', /equation domain\s*validated/.test(t), t.match(/equation domain.{0,60}/));
  await p.goto(B + '#/Fe/IV/s'); await W(p, 3000); t = await plate(p);
  ok('Fe IV s: outside the domain, with the reason', /equation domain\s*extrapolated — open-shell core at 16 parents/.test(t), t.match(/equation domain.{0,80}/));
  await p.goto(B + '#/Rf'); await W(p, 3500); t = await plate(p);
  ok('Rf: the ground level is NIST\'s lone level, its ionisation energy ab initio', /NIST holds the ground level of Rf I and no excited level/.test(t) && /ab initio/.test(t), t.match(/what it rests on.{0,160}/));
  await p.goto(B + '#/Uue/XI/s'); await W(p, 3500); t = await plate(p);
  ok('Z = 119: the csv\'s B is named a bare 0, not a bound', /0, not a bound/.test(t), t.slice(0, 500));
  await p.goto(B + '#/Fe/I/s'); await W(p, 3000); t = await plate(p);
  ok('Fe I s: n₀ is RECOVERED', /n₀\s*\d+\s*RECOVERED/.test(t), t.match(/n₀.{0,40}/));
  await p.goto(B + '#/Fe'); await W(p, 3500); t = await plate(p);
  ok('Fe: its Λ cells as the record builds them, 14, five composable within iron; the ladder labelled a reconstruction', /Λ cells, as the record builds them/.test(t) && /cells\s*14\s*RECOVERED/.test(t) && /composable within the element\s*5 of 14/.test(t) && /The ionisation ladder, a reconstruction/.test(t), t.match(/Λ cells, as the record.{0,300}/));
  await p.goto(B + '#/H'); await W(p, 3500); t = await plate(p);
  ok('H: one subshell listed, so no Λ cell', /One subshell is listed[^.]*: the element has no cell/.test(t), t.match(/Λ cells, as the record.{0,300}/));
});

// ---- pages: each paper as a plain page with an address of its own, which a search engine reads.
// The explorer is one page and a paper there differs only after the '#'; the generator therefore also
// writes each paper beside its PDF as a page that needs no script. These open them with scripting off.
const PAPER_DIR = 'data/papers/';
for (const vp of [DESK, PHONE]) scenario('pages', `the papers as plain pages, scripting off, at ${vp.width} px`, async ({ open, ok, W }) => {
  // what the explorer shows, to hold the plain pages against
  const e = await open(DESK); await e.goto(B + '#paper=pirm'); await W(e, 3000);
  const held = await e.evaluate(() => { const all = window.__mi.papers.filter((x) => x.held), pp = all.find((x) => x.slug === 'pirm');
    return { list: all.map((x) => [x.title, String(x.page).replace(/^papers\//, '')]), pdfs: all.filter((x) => x.pdf).length, title: pp.title,
      text: document.querySelector('#paper-article').textContent.replace(/\s+/g, ' ').trim(), pdf: [pp.pdf.file, pp.pdf.bytes], figs: pp.figures.map((f) => f.bytes) }; });
  const p = await open(vp, false, { js: false });
  const resp = await p.goto(B + PAPER_DIR + 'index.html'); await W(p, 400);
  const l = await p.evaluate(async () => ({ h1: (document.querySelector('h1') || {}).textContent, list: [...document.querySelectorAll('.plain-list h2 a')].map((x) => [x.textContent, x.getAttribute('href')]),
    status: await Promise.all([...document.querySelectorAll('.plain-list a')].map((x) => fetch(x.href).then((r) => r.status))),
    canonical: (document.querySelector('link[rel=canonical]') || {}).href, scripts: document.querySelectorAll('script:not([type="application/ld+json"])').length,
    right: Math.round(document.querySelector('.plain-list').getBoundingClientRect().right), vw: document.documentElement.clientWidth,
    hscroll: document.documentElement.scrollWidth > document.documentElement.clientWidth }));
  ok('the list page is served with no script, names itself as canonical, and lists every held paper in the explorer\'s order, each linked to its page',
    resp.status() === 200 && l.h1 === 'Papers' && l.scripts === 0 && l.canonical === B + PAPER_DIR + 'index.html' && l.list.length === 18 && JSON.stringify(l.list) === JSON.stringify(held.list), { status: resp.status(), h1: l.h1, scripts: l.scripts, canonical: l.canonical, n: l.list.length, first: l.list[0], want: held.list[0] });
  ok('every link on the list is served: a title and a Read for each paper, a PDF for each that has one', l.status.length === 2 * held.list.length + held.pdfs && l.status.every((x) => x === 200), { n: l.status.length, want: 2 * held.list.length + held.pdfs, bad: l.status.filter((x) => x !== 200) });
  ok('the list fits the window', !l.hscroll && l.right <= l.vw, { hscroll: l.hscroll, right: l.right, vw: l.vw });
  await Promise.all([p.waitForNavigation(), p.click('.plain-list h2 a[href="pirm/index.html"]')]); await W(p, 800);
  const r = await p.evaluate(async () => { const m = (n) => [...document.querySelectorAll(`meta[name="${n}"]`)].map((x) => x.content);
    const a = document.querySelector('article.paper'), size = async (u) => fetch(u).then(async (x) => [x.status, (await x.arrayBuffer()).byteLength]);
    const box = a.getBoundingClientRect();
    return { url: location.href, canonical: (document.querySelector('link[rel=canonical]') || {}).href, h1: a.querySelector('h1').textContent, text: a.textContent.replace(/\s+/g, ' ').trim(),
      title: m('citation_title'), author: m('citation_author'), date: m('citation_publication_date'), online: m('citation_online_date'), pdfUrl: m('citation_pdf_url'), desc: m('description').map((x) => x.length),
      pdf: m('citation_pdf_url').length ? await size(m('citation_pdf_url')[0]) : null, figs: await Promise.all([...a.querySelectorAll('img')].map((i) => size(i.src))),
      ld: [...document.querySelectorAll('script[type="application/ld+json"]')].map((x) => { const j = JSON.parse(x.textContent); return [j['@type'], j.name, j.datePublished, j.author && j.author.name]; }),
      scripts: document.querySelectorAll('script:not([type="application/ld+json"])').length,
      tables: a.querySelectorAll('table').length, wide: [...a.querySelectorAll('.tbl-wrap')].filter((w) => w.scrollWidth > w.clientWidth + 1).length,
      left: Math.round(box.left), right: Math.round(box.right), vw: document.documentElement.clientWidth, hscroll: document.documentElement.scrollWidth > document.documentElement.clientWidth,
      nav: [...document.querySelectorAll('.plain-head nav a')].map((x) => [x.textContent, x.getAttribute('href')]) }; });
  const here = B + PAPER_DIR + 'pirm/';
  ok('a paper opens from the list at an address of its own, which it names as canonical', r.url === here + 'index.html' && r.canonical === r.url, { url: r.url, canonical: r.canonical });
  ok('its head carries what a scholarly index reads: the title, the author, the date its byline prints, a description, and its PDF in the page\'s own directory',
    JSON.stringify(r.title) === JSON.stringify([held.title]) && JSON.stringify(r.author) === '["Matthew Lach"]' && JSON.stringify(r.date) === '["2026/12/4"]' && r.online.length === 0 && r.desc.length === 1 && r.desc[0] > 40 && r.desc[0] <= 301
    && r.pdfUrl.length === 1 && r.pdfUrl[0] === B + 'data/' + held.pdf[0] && r.pdfUrl[0].startsWith(here) && !r.pdfUrl[0].slice(here.length).includes('/'), { title: r.title, author: r.author, date: r.date, online: r.online, desc: r.desc, pdfUrl: r.pdfUrl });
  ok('that PDF is served whole from beside the page', r.pdf && r.pdf[0] === 200 && r.pdf[1] === held.pdf[1], { pdf: r.pdf, want: held.pdf[1] });
  ok('the text is the explorer\'s text, word for word, under the same title', r.h1 === held.title && r.text === held.text, { h1: r.h1, chars: [r.text.length, held.text.length] });
  ok('its three figures are served whole from beside the page, each at the size the paper records', r.figs.length === 3 && r.figs.every((f, k) => f[0] === 200 && f[1] === held.figs[k]), { figs: r.figs, want: held.figs });
  // what Bing's guidelines ask of a page's images and headings (2026-12-22): each figure set as one, with its caption and
  // alt text; a title's subtitle set in the title's <hgroup>, so that the outline skips no level
  const fg = await p.evaluate(() => [...document.querySelectorAll('article.paper img')].map((i) => { const f = i.closest('figure'); return [!!f, !!(f && f.querySelector('figcaption')), (i.getAttribute('alt') || '').length]; }));
  ok('each of its figures is set as a figure, with its caption and alt text', fg.length === 3 && fg.every(([f, c, a]) => f && c && a > 0), { fg });
  const o = await p.evaluate(async () => { const d = new DOMParser().parseFromString(await (await fetch('../indexes/index.html')).text(), 'text/html');
    const lv = [...d.querySelectorAll('h1,h2,h3,h4,h5,h6')].map((h) => +h.tagName[1]);
    return { skips: lv.filter((b, k) => k && b > lv[k - 1] + 1).length, sub: (d.querySelector('hgroup > h1 + p.subtitle') || {}).textContent || null }; });
  ok('a paper with a subtitle under its title sets the two as one <hgroup>, and its outline skips no level', o.skips === 0 && /admissible chart/.test(o.sub || ''), o);
  ok('the page runs no script: its one script element is data for an indexer, naming the paper, its author and its date',
    r.scripts === 0 && JSON.stringify(r.ld) === JSON.stringify([['ScholarlyArticle', held.title, '2026-12-04', 'Matthew Lach']]), { scripts: r.scripts, ld: r.ld });
  ok('it leads back by plain links: to the list, to its PDF, and to itself in the explorer',
    JSON.stringify(r.nav) === JSON.stringify([['All papers', '../index.html'], ['PDF', held.pdf[0].split('/').pop()], ['Open in the explorer', '../../../index.html#paper=pirm']]), r.nav);
  ok('no horizontal scroll: the text stands inside the window, and a table wider than it scrolls in its own frame', !r.hscroll && r.left >= 0 && r.right <= r.vw && r.tables === 7 && (vp.width > 720 || r.wide > 0), { hscroll: r.hscroll, left: r.left, right: r.right, vw: r.vw, tables: r.tables, wide: r.wide });
  // the two that carry no PDF tag, each for its own reason; neither prints a date, and each carries the day it first went onto the site
  const head = () => p.evaluate(() => { const m = (n) => [...document.querySelectorAll(`meta[name="${n}"]`)].map((x) => x.content);
    return { title: m('citation_title').length, author: m('citation_author'), date: m('citation_publication_date'), online: m('citation_online_date'), pdfUrl: m('citation_pdf_url'), h1: !!document.querySelector('article.paper h1'),
      printed: /\b\d{1,2} (January|February|March|April|May|June|July|August|September|October|November|December) \d{4}\b/.test(document.querySelector('article.paper').textContent.slice(0, 600)),
      pdfs: [...document.querySelectorAll('a[href]')].filter((x) => /\.pdf$/i.test(x.getAttribute('href'))).length, foot: document.querySelector('.plain-foot').textContent }; });
  await p.goto(B + PAPER_DIR + 'lowdin/index.html'); await W(p, 400); const u = await head();
  ok('a paper that prints no date carries the day it first went onto the site, as its date and as the date it went online, and its footer says that is what the date is; with no PDF it names none',
    u.h1 && u.title === 1 && u.author[0] === 'Matthew Lach' && !u.printed && JSON.stringify(u.date) === '["2026/9/19"]' && JSON.stringify(u.online) === '["2026/9/19"]'
    && /The paper prints no date\. The date this page gives for it, 19 September 2026, is the day it first went onto this site/.test(u.foot) && u.pdfUrl.length === 0 && u.pdfs === 0, u);
  await p.goto(B + PAPER_DIR + 'indexes/index.html'); await W(p, 400); const w = await head();
  ok('the paper whose PDF is withheld says so, with what was masked at build, and offers no PDF; its date is the day it went onto the site, a day after', w.h1 && w.title === 1 && w.pdfUrl.length === 0 && w.pdfs === 0 && /PDF withheld/.test(w.foot) && /Masked at build/.test(w.foot)
    && JSON.stringify(w.date) === '["2026/9/20"]' && JSON.stringify(w.online) === '["2026/9/20"]', w);
});
scenario('pages', 'the sitemap, and the way between the explorer and the plain pages', async ({ open, ok, W }) => {
  const p = await open(DESK); await p.goto(B + '#paper=pirm'); await W(p, 3000);
  const s = await p.evaluate(async (base) => { const xml = await fetch('sitemap.xml').then((r) => r.text()), robots = await fetch('robots.txt').then((r) => r.text());
    const locs = [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]), want = [base, base + 'warp/index.html', base + 'data/papers/index.html'];
    for (const x of window.__mi.papers.filter((y) => y.held)) { want.push(base + 'data/' + x.page); if (x.pdf) want.push(base + 'data/' + x.pdf.file); for (const e of (x.contents || []).filter((c) => c.kind !== 'part')) want.push(base + 'data/' + e.page); }
    const plain = [...document.querySelectorAll('.paper-toc a')].find((x) => x.textContent === 'plain page'), pages = document.querySelector('#dlg-papers .dlg-pages');
    const own = await fetch('google0ea082f8acaf644f.html').then(async (r) => [r.status, await r.text()]);
    const dates = [...xml.matchAll(/<url><loc>([^<]+)<\/loc>(?:<lastmod>([^<]+)<\/lastmod>)?<\/url>/g)].map((m) => [m[1], m[2] || null]);
    // the sitemap read as a page, as Bing's site scan read it, and as the XML a sitemap reader parses
    const hp = new DOMParser().parseFromString(xml, 'text/html'), xp = new DOMParser().parseFromString(xml, 'application/xml'), dm = hp.querySelector('meta[name=description]');
    const asPage = { lang: hp.documentElement.lang, title: hp.title, desc: dm ? dm.content.length : 0, h1: hp.querySelectorAll('h1').length };
    const asXml = { err: !!xp.querySelector('parsererror'), title: xp.title, urls: xp.getElementsByTagNameNS('http://www.sitemaps.org/schemas/sitemap/0.9', 'url').length };
    return { own, asPage, asXml, locs: locs.length, same: JSON.stringify(locs) === JSON.stringify(want), xml: xml.startsWith('<?xml'), status: await Promise.all(locs.map((u) => fetch(u, { method: 'HEAD' }).then((r) => r.status))),
      undated: dates.slice(0, 3).map((d) => d[1]), lastmod: dates.filter((d) => d[1]).every((d) => /^\d{4}-\d{2}-\d{2}$/.test(d[1])), every: dates.length === locs.length,
      robots: (/^Sitemap: (.+)$/m.exec(robots) || [])[1], plain: plain && plain.href, pages: pages && pages.href, pdf: [...document.querySelectorAll('.paper-toc a')].filter((x) => x.textContent === 'PDF').length,
      canonical: (document.querySelector('link[rel=canonical]') || {}).href }; }, B);
  ok('the sitemap names the explorer, the Warp page, the list, every paper\'s page, every PDF and every chapter\'s page, in that order and nothing else, and each address is served',
    s.xml && s.same && s.locs === 97 && s.status.every((x) => x === 200), { xml: s.xml, same: s.same, locs: s.locs, bad: s.status.filter((x) => x !== 200) });
  ok('the explorer, the Warp page and the list carry no lastmod, and every lastmod is a W3C date', s.every && JSON.stringify(s.undated) === '[null,null,null]' && s.lastmod, { every: s.every, undated: s.undated, lastmod: s.lastmod });
  ok('the sitemap, read as a page, has lang "en", its title, a description of 25 to 160 characters and one <h1>; read as XML it is well-formed, with the same title and every address',
    s.asPage.lang === 'en' && s.asPage.title === 'Sitemap \u00b7 The Master Index' && s.asPage.desc >= 25 && s.asPage.desc <= 160 && s.asPage.h1 === 1
    && !s.asXml.err && s.asXml.title === s.asPage.title && s.asXml.urls === 97, { asPage: s.asPage, asXml: s.asXml });
  // Search Console reads this file at the site's root for as long as the site stays verified: removing it un-verifies the site
  ok('the ownership file Google gave the author is served at the site\'s root, as given', s.own[0] === 200 && s.own[1] === 'google-site-verification: google0ea082f8acaf644f.html', s.own);
  ok('the robots file names the sitemap at its address, and the explorer names its own address as canonical', s.robots === B + 'sitemap.xml' && s.canonical === B, { robots: s.robots, canonical: s.canonical });
  ok('a paper in the explorer links to its plain page, the dialog to the list, and the PDF link stands as it did', s.plain === B + 'data/papers/pirm/index.html' && s.pages === B + 'data/papers/index.html' && s.pdf === 1, { plain: s.plain, pages: s.pages, pdf: s.pdf });
  await Promise.all([p.waitForNavigation(), p.click('.paper-toc a:text-is("plain page")')]); await W(p, 800);
  const a = await p.evaluate(() => ({ url: location.href, h1: (document.querySelector('article.paper h1') || {}).textContent, plain: document.body.classList.contains('plain') }));
  ok('following it opens the plain page', a.url === B + 'data/papers/pirm/index.html' && a.plain && /^A Structural Index and Consistency Ledger/.test(a.h1 || ''), a);
  await Promise.all([p.waitForNavigation(), p.click('.plain-head nav a:text-is("Open in the explorer")')]); await W(p, 3000);
  const b = await p.evaluate(() => ({ url: location.href, open: document.querySelector('#dlg-papers').open, h1: (document.querySelector('#paper-article h1') || {}).textContent }));
  ok('and its link back opens the explorer on the same paper', b.url === B + 'index.html#paper=pirm' && b.open && /^A Structural Index and Consistency Ledger/.test(b.h1 || ''), b);
  await Promise.all([p.waitForNavigation(), p.click('#dlg-papers .dlg-pages')]); await W(p, 800);
  const c = await p.evaluate(() => ({ url: location.href, n: document.querySelectorAll('.plain-list > li').length }));
  ok('the dialog\'s link opens the list of all eighteen', c.url === B + 'data/papers/index.html' && c.n === 18, c);
});

// the Warp page: the research tree's map as tools/warpmap.py sets it, opened from the explorer's bar. The map changes
// between builds, so what is held here is the page's shape and never the map's words
for (const vp of [DESK, PHONE]) scenario('pages', `the Warp page, from its button and back, at ${vp.width} px`, async ({ open, ok, W }) => {
  const p = await open(vp, vp === PHONE); await p.goto(B); await W(p, 2500);
  const bar = await p.evaluate(() => { const a = document.querySelector('#btn-warp'), r = a.getBoundingClientRect();
    return { text: a.textContent, after: a.previousElementSibling.id, seen: r.width > 0 && r.left >= 0 && r.right <= innerWidth, wide: document.documentElement.scrollWidth > innerWidth }; });
  ok('the bar has a button reading "Warp" right after Indexes, in view, and the page is no wider than the screen', bar.text === 'Warp' && bar.after === 'btn-particles' && bar.seen && !bar.wide, bar);
  await Promise.all([p.waitForNavigation(), p.click('#btn-warp')]); await W(p, 800);
  const w = await p.evaluate(() => { const ids = new Set([...document.querySelectorAll('[id]')].map((x) => x.id)), d = document.querySelector('meta[name=description]').content.length;
    const inner = [...document.querySelectorAll('a[href^="#"]')].map((x) => x.getAttribute('href').slice(1));
    return { url: location.href, lang: document.documentElement.lang, title: document.title, h1: [...document.querySelectorAll('h1')].map((x) => x.textContent), desc: d,
      canonical: document.querySelector('link[rel=canonical]').href, scripts: [...document.scripts].filter((s) => s.type !== 'text/plain').map((s) => s.parentElement.tagName + (s.src || '')), mode: document.compatMode, robots: !!document.querySelector('meta[name=robots]'),
      inner: inner.length, broken: inner.filter((x) => !ids.has(x)), wide: document.documentElement.scrollWidth > innerWidth, words: document.body.innerText.length }; });
  ok('it opens the map at an address of its own, which it names as canonical and lets a search engine list', w.url === B + 'warp/index.html' && w.canonical === w.url && !w.robots, w);
  ok('the page has lang "en", its title with the site\'s name, a description of 25 to 160 characters and one <h1>', w.lang === 'en' && / \u00b7 The Master Index$/.test(w.title) && w.desc >= 25 && w.desc <= 160 && w.h1.length === 1 && w.mode === 'CSS1Compat', w);
  ok('it runs one script, its shell\'s own, every link within it finds its place, and it is no wider than the screen', JSON.stringify(w.scripts) === '["HEAD"]' && w.inner > 0 && !w.broken.length && !w.wide && w.words > 2000, w);
  const heard = p.listeners('console'); p.removeAllListeners('console');   // the refusal below is reported on the console, and is the point
  const ran = await p.evaluate(() => { const s = document.createElement('script'); s.textContent = 'window.__ran = 1'; let refused = false;
    let n = 0; document.addEventListener('securitypolicyviolation', () => { refused = true; n++; }); document.head.appendChild(s);
    // a handler, one hidden in a drawing's style, and a link whose first address is a script, with a second one after it
    const d = document.createElement('div'); d.innerHTML = '<img src="data:," onerror="window.__ran = 2"><svg><style><img src="data:," onerror="window.__ran = 3"></style></svg><a href="javascript:window.__ran = 4" href="#top">x</a>';
    document.body.appendChild(d); d.querySelector('a').click(); return new Promise((r) => setTimeout(() => { d.remove(); r({ ran: window.__ran || 0, refused, n }); }, 300)); });
  ok('no script put on the page runs, as an element, a handler, one inside a drawing, or a link\'s first address: the page\'s own policy refuses all four', !ran.ran && ran.refused && ran.n === 4, ran);
  for (const f of heard) p.on('console', f);   // and from here on an error on the console counts again
  await Promise.all([p.waitForNavigation(), p.click('.mi-bar a:text-is("Open the explorer")')]); await W(p, 2500);
  ok('its link back opens the explorer', p.url() === B + 'index.html#/' && await p.evaluate(() => !!document.querySelector('#btn-warp')), p.url());
});

// its light and dark: light until the reader says otherwise, whatever the device is set to, and one choice with the
// explorer's. The browser here keeps no page to go back to, so that return is told to the page as a browser tells it
for (const vp of [DESK, PHONE]) scenario('pages', `the Warp page's light and dark, one choice with the explorer's, at ${vp.width} px`, async ({ open, ok, W }) => {
  const p = await open(vp, vp === PHONE); await p.emulateMedia({ colorScheme: 'dark' }); await p.goto(B + 'warp/index.html'); await W(p, 600);
  const tone = () => p.evaluate(() => { const lum = (s) => { const [r, g, b] = s.match(/[\d.]+/g).map(Number); return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255; }, css = (q) => getComputedStyle(document.querySelector(q));
    const at = [css('body').backgroundColor, (document.querySelector('.mi-bar') ? css('.mi-bar') : css('header')).backgroundColor, css('h1').color].map(lum);
    return { is: at[0] > 0.85 && at[1] > 0.85 && at[2] < 0.3 ? 'light' : at[0] < 0.2 && at[1] < 0.2 && at[2] > 0.7 ? 'dark' : 'neither', at, saved: localStorage.getItem('theme'), device: matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light' }; });
  const back = (saved) => p.evaluate((t) => { localStorage.setItem('theme', t); dispatchEvent(new PageTransitionEvent('pageshow', { persisted: true })); }, saved);
  const is = (t, want, saved) => t.is === want && t.saved === saved;
  const first = await tone();
  ok('it opens light on a device set to dark, with nothing saved', is(first, 'light', null) && first.device === 'dark', first);
  const b = await p.evaluate(() => { const x = document.querySelector('.mi-theme'), r = x.getBoundingClientRect(), a = document.querySelector('.mi-tools a').getBoundingClientRect();
    return { name: x.getAttribute('aria-label'), text: x.textContent, w: r.width, h: r.height, seen: r.right <= innerWidth && r.top >= 0, beside: Math.abs((r.top + r.bottom) - (a.top + a.bottom)) < 6 && r.left >= a.right, bar: document.querySelector('.mi-bar').getBoundingClientRect().height, switches: [...document.querySelectorAll('button')].filter((y) => y.getClientRects().length && /light|dark/i.test((y.getAttribute('aria-label') || '') + y.textContent)).length, wide: document.documentElement.scrollWidth > innerWidth }; });
  ok('its bar has the explorer\'s button, named as there, in view beside the link back, big enough to press', b.name === 'Toggle light or dark theme' && b.text === '\u25d0' && b.w >= 32 && b.h >= 32 && b.seen && b.beside && !b.wide, b);
  ok('it is the one light and dark switch in view: one the map brings for itself is put away', b.switches === 1, b);
  await p.click('.mi-theme'); const dark = await tone(); await p.reload(); await W(p, 600); const kept = await tone();
  ok('pressed, it turns the page dark, and the page opened again is still dark', is(dark, 'dark', 'dark') && is(kept, 'dark', 'dark'), { dark, kept });
  await Promise.all([p.waitForNavigation(), p.click('.mi-bar a:text-is("Open the explorer")')]); await W(p, 2500);
  const ex = await tone(); await p.click('#btn-theme'); const ex2 = await tone(); await Promise.all([p.waitForNavigation(), p.click('#btn-warp')]); await W(p, 600); const again = await tone();
  ok('the explorer opens dark too, and turned light there the Warp page is light', is(ex, 'dark', 'dark') && is(ex2, 'light', 'light') && is(again, 'light', 'light'), { ex, ex2, again });
  await back('dark'); const w1 = await tone(); await p.goto(B); await W(p, 2500); await back('light'); const e1 = await tone(); await back('dark'); const e2 = await tone();
  ok('gone back to, a page the browser kept takes up the choice made since: the Warp page and the explorer', is(w1, 'dark', 'dark') && is(e1, 'light', 'light') && is(e2, 'dark', 'dark'), { w1, e1, e2 });
  const p2 = await p.context().newPage(); await p2.goto(B + 'warp/index.html'); await W(p2, 600);   // a second tab: here the explorer, dark; there the Warp page
  const theme = (x) => x.evaluate(() => document.documentElement.getAttribute('data-theme')), t0 = [await theme(p), await theme(p2)];
  await p2.click('.mi-theme'); await W(p, 300); const t1 = [await theme(p), await theme(p2)]; await p.bringToFront(); await p.click('#btn-theme'); await W(p, 300); const t2 = [await theme(p), await theme(p2)]; await p2.close();
  ok('with the two open in two tabs, a change in either is taken up by the other', JSON.stringify([t0, t1, t2]) === '[["dark","dark"],["light","light"],["dark","dark"]]', { t0, t1, t2 });
  const q = await open(vp, vp === PHONE, { js: false }); await q.emulateMedia({ colorScheme: 'dark' }); await q.goto(B + 'warp/index.html'); await W(q, 400);
  const off = await q.evaluate(() => ({ bg: getComputedStyle(document.body).backgroundColor, button: document.querySelector('.mi-theme').getClientRects().length }));
  ok('with scripting off it is light, and shows no button that would do nothing', off.bg.match(/[\d.]+/g).slice(0, 3).every((x) => x > 200) && off.button === 0, off);
});

// a web address or a number with no place to break pushed a paper's page sideways on a phone, and only with the web
// fonts, which are not loaded here: at 320 px it does so in any face, so this is held there, on every page and paper
const NARROW = { width: 320, height: 700 };
const sideways = (sel) => { const b = sel ? document.querySelector(sel) : document.scrollingElement; return b.scrollWidth - b.clientWidth; };
scenario('pages', 'every plain page at 320 px: no line pushes it sideways', async ({ open, ok }) => {
  const p = await open(NARROW, false, { js: false }), wide = [];
  const list = [...(await (await p.goto(B + 'sitemap.xml')).text()).matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]).filter((u) => u !== B && !u.endsWith('.pdf'));
  for (const u of list) { await p.goto(u, { waitUntil: 'load' }); const w = await p.evaluate(sideways, null); if (w > 1) wide.push([u.slice(B.length), w]); }
  ok('all of them are looked at, and none is wider than the screen', list.length === 81 && !wide.length, { looked: list.length, wide });
});
// what is written late (the path, the list of indexes, the plate) must have its place kept from the first paint, or it
// pushes down what a reader is already looking at; 0.1 is the most a search engine's page report calls good
scenario('pages', 'the front page keeps still while it loads', async ({ open, ok, W }) => {
  const moved = {};
  for (const [name, vp] of [['phone', PHONE], ['desk', DESK]]) {
    const p = await open(vp, vp === PHONE);
    await p.addInitScript(() => { window.__moved = 0; new PerformanceObserver((l) => l.getEntries().forEach((e) => { window.__moved += e.value; })).observe({ type: 'layout-shift', buffered: true }); });
    await p.goto(B); await p.waitForFunction(() => document.querySelectorAll('#index-pick option').length > 10); await W(p, 800);
    moved[name] = await p.evaluate(() => +window.__moved.toFixed(3));
  }
  ok('nothing in view is pushed about, on a phone or a desk', moved.phone < 0.1 && moved.desk < 0.1, moved);
});
scenario('papers', 'every paper in the explorer at 320 px: no line pushes it sideways', async ({ open, ok, W }) => {
  const p = await open(NARROW), wide = [], unread = []; await p.goto(B + '#paper=vaidya'); await W(p, 2500);
  const list = await p.evaluate(() => window.__mi.papers.filter((x) => x.held !== false).map((x) => x.slug));
  for (const u of [...list, 'vaidya/chapter-23', 'vaidya/chapter-46', 'vaidya/chapter-49', 'vaidya/chapter-55', 'vaidya/references']) {
    await p.evaluate((h) => { location.hash = '#paper=' + h; }, u); await W(p, 900);
    const w = await p.evaluate((sel) => { const a = document.querySelector('#paper-article'); return { at: location.hash, text: a ? a.textContent.length : 0, over: ((b) => b.scrollWidth - b.clientWidth)(document.querySelector(sel)) }; }, '#papers-body');
    if (w.at !== '#paper=' + u || w.text < 1000) unread.push([u, w]); if (w.over > 1) wide.push([u, w.over]);
  }
  ok('all of them are looked at, and none is wider than its frame', list.length === 18 && !unread.length && !wide.length, { looked: list.length, unread, wide });
});

// the reader's edition as plain pages: its own page is the one a scholarly index reads; each chapter's page is a
// page of its own with no bibliographic tag. Opened with scripting on, so a script error on either would be caught
for (const vp of [DESK, PHONE]) scenario('pages', `the reader's edition as plain pages, its own and a chapter's, at ${vp.width} px`, async ({ open, ok, W }) => {
  const p = await open(vp); const resp = await p.goto(B + PAPER_DIR + 'vaidya/index.html'); await W(p, 600);
  const r = await p.evaluate(async () => { const m = (n) => [...document.querySelectorAll(`meta[name="${n}"]`)].map((x) => x.content);
    const links = [...document.querySelectorAll('nav.ed-contents a')].map((x) => x.getAttribute('href'));
    return { canonical: (document.querySelector('link[rel=canonical]') || {}).href, og: (document.querySelector('meta[property="og:url"]') || {}).content, h1: (document.querySelector('article h1') || {}).textContent,
      title: m('citation_title'), author: m('citation_author'), date: m('citation_publication_date'), online: m('citation_online_date'), pdfUrl: m('citation_pdf_url'),
      ld: [...document.querySelectorAll('script[type="application/ld+json"]')].map((x) => { const j = JSON.parse(x.textContent); return [j['@type'], j.name, j.datePublished, j.author && j.author.name]; }),
      scripts: document.querySelectorAll('script:not([type="application/ld+json"])').length, abstract: /Huneau and Luk proved/.test(document.querySelector('article').textContent),
      links: links.length, distinct: new Set(links).size, status: await Promise.all([...new Set(links)].map((h) => fetch(h, { method: 'HEAD' }).then((x) => x.status))),
      pdf: m('citation_pdf_url').length ? await fetch(m('citation_pdf_url')[0], { method: 'HEAD' }).then((x) => x.status) : null,
      hscroll: document.documentElement.scrollWidth > document.documentElement.clientWidth }; });
  const here = B + PAPER_DIR + 'vaidya/';
  ok('its own page names itself as canonical and carries the tags a scholarly index reads: the title, the author, the year, and the PDF beside it',
    resp.status() === 200 && r.canonical === here + 'index.html' && r.og === r.canonical && r.h1 === VD && JSON.stringify(r.title) === JSON.stringify([VD]) && JSON.stringify(r.author) === '["Matthew Lach"]'
    && JSON.stringify(r.date) === '["2026"]' && r.online.length === 0 && JSON.stringify(r.pdfUrl) === JSON.stringify([here + 'FIVE-DIMENSIONAL-VAIDYA-READERS-EDITION.pdf']) && r.pdf === 200, r);
  ok('its JSON-LD names a ScholarlyArticle of December 2026, and it runs no script', JSON.stringify(r.ld) === JSON.stringify([['ScholarlyArticle', VD, '2026-12', 'Matthew Lach']]) && r.scripts === 0, { ld: r.ld, scripts: r.scripts });
  ok('its body is the title block, the abstract and the contents, every entry linked to a page that is served', r.abstract && r.links === 73 && r.distinct === 61 && r.status.every((x) => x === 200), { links: r.links, distinct: r.distinct, bad: r.status.filter((x) => x !== 200) });
  ok('no horizontal scroll', !r.hscroll, r.hscroll);
  await Promise.all([p.waitForNavigation(), p.click('nav.ed-contents a[href="chapter-12/index.html"]')]); await W(p, 800);
  const c = await p.evaluate(async () => { const a = document.querySelector('article'), lk = (rel) => [...document.querySelectorAll(`a[rel="${rel}"]`)].map((x) => x.getAttribute('href'));
    return { url: location.href, canonical: [...document.querySelectorAll('link[rel=canonical]')].map((x) => x.href), cites: document.querySelectorAll('meta[name^="citation_"]').length,
      scripts: document.scripts.length, h2: (a.querySelector('h2') || {}).textContent, up: lk('up'), prev: lk('prev'), next: lk('next'),
      h1: [...document.querySelectorAll('h1')].map((x) => x.textContent), desc: ((document.querySelector('meta[name="description"]') || {}).content || '').length,
      served: await Promise.all([...new Set([...lk('prev'), ...lk('next'), ...lk('up')])].map((h) => fetch(h, { method: 'HEAD' }).then((x) => x.status))),
      explorer: ([...document.querySelectorAll('.plain-head nav a')].find((x) => x.textContent === 'Open in the explorer') || {}).href,
      wide: [...a.querySelectorAll('pre, table')].filter((x) => x.getBoundingClientRect().right > document.documentElement.clientWidth + 1).length,
      hscroll: document.documentElement.scrollWidth > document.documentElement.clientWidth }; });
  ok('a chapter opens from the contents at an address of its own, which it names as canonical', c.url === here + 'chapter-12/index.html' && JSON.stringify(c.canonical) === JSON.stringify([c.url]) && /^12\. The spectral family/.test(c.h2 || ''), c);
  ok('it carries no bibliographic tag and no script at all: the paper is one article, and its page is the one an index reads', c.cites === 0 && c.scripts === 0, { cites: c.cites, scripts: c.scripts });
  ok('it carries one <h1>, the masthead naming the paper, and a description of 25 to 160 characters: what Bing counts as errors on a page', c.h1.length === 1 && c.h1[0] === VD && c.desc >= 25 && c.desc <= 160, { h1: c.h1, desc: c.desc });
  ok('it links up to the paper\'s page, back to Chapter 11 and on to Chapter 13, each served', c.up.every((h) => h === '../index.html') && c.up.length >= 1 && c.prev.every((h) => h === '../chapter-11/index.html') && c.next.every((h) => h === '../chapter-13/index.html')
    && c.prev.length >= 1 && c.next.length >= 1 && c.served.every((x) => x === 200), c);
  ok('no horizontal scroll: a display block or table wider than the text scrolls in its own frame', !c.hscroll && c.wide === 0, { hscroll: c.hscroll, wide: c.wide });
  await Promise.all([p.waitForNavigation(), p.click('a[rel="next"] >> nth=0')]); await W(p, 600);
  ok('the next link opens Chapter 13', await p.evaluate(() => location.pathname.endsWith('/vaidya/chapter-13/index.html') && /^13\./.test((document.querySelector('article h2') || {}).textContent || '')), null);
  await Promise.all([p.waitForNavigation(), p.click('.plain-head nav a:text-is("Open in the explorer")')]); await W(p, 4000);
  const e = await p.evaluate(() => ({ url: location.href, open: document.querySelector('#dlg-papers').open, h2: (document.querySelector('#paper-article h2') || {}).textContent }));
  ok('and its link to the explorer opens the paper there on the same chapter', e.url === B + 'index.html#paper=vaidya/chapter-13' && e.open && /^13\./.test(e.h2 || ''), e);
});
// ---------------------------------------------------------------- suites
const KNOWN = [...new Set(SCENARIOS.map((x) => x.suite))];
if (SUITES.has('all')) SUITES = new Set(KNOWN);
{ const bad = [...SUITES].filter((x) => !KNOWN.includes(x)); if (bad.length) die(`unknown --suite ${bad.join(',')}; the suites are ${KNOWN.join(', ')}`); }

// ---------------------------------------------------------------- listing
if (LIST) {
  for (const sc of SCENARIOS) if (SUITES.has(sc.suite)) console.log(`${sc.suite.padEnd(8)} ${sc.name}`);
  process.exit(0);
}

// ---------------------------------------------------------------- the files the site is served from
let ROOT = null, tmp = null;
const md5 = (b) => createHash('md5').update(b).digest('hex');
if (TARGET === 'worktree') ROOT = path.resolve(opt('--root', path.join(REPO, 'public')));
if (TARGET === 'worktree' && !existsSync(path.join(ROOT, 'index.html'))) { console.error(`no index.html in ${ROOT}`); process.exit(2); }
if (TARGET === 'commit') {
  let sha;
  try { sha = execFileSync('git', ['rev-parse', REV], { cwd: REPO }).toString().trim(); } catch (e) { console.error(`cannot resolve ${REV}`); process.exit(2); }
  tmp = mkdtempSync(path.join(tmpdir(), 'sitecheck-'));
  process.on('exit', () => { if (tmp) rmSync(tmp, { recursive: true, force: true }); });   // every exit path, a throw included
  try { execFileSync('sh', ['-c', `git archive ${sha} public | tar -x -C "${tmp}"`], { cwd: REPO, stdio: ['ignore', 'ignore', 'pipe'] }); }
  catch (e) { die(`cannot extract public/ from ${REV} (${sha.slice(0, 12)}): ${String(e.stderr || e.message).split('\n')[0]}`); }
  ROOT = path.join(tmp, 'public');
  if (!existsSync(path.join(ROOT, 'index.html'))) die(`no public/index.html in ${REV}`);
  console.log(`serving public/ of ${sha.slice(0, 12)} (${REV}) at ${SITE}`);
  // each key file against the copy GitHub serves for that commit (curl honours the session's proxy)
  let differs = 0, unreached = 0;
  for (const f of KEY_FILES) {
    const lp = path.join(ROOT, f);
    if (!existsSync(lp)) { console.log(`  ${f.padEnd(62)} not in this commit`); continue; }
    const local = md5(readFileSync(lp));
    const got = spawnSync('curl', ['-sSf', '-m', '90', RAW + sha + '/public/' + f], { maxBuffer: 64 << 20 });
    const remote = got.status === 0 ? md5(got.stdout) : null;
    if (!remote) unreached++; else if (remote !== local) differs++;
    console.log(`  ${f.padEnd(62)} ${local}  ${remote === null ? 'GitHub unreachable' : remote === local ? 'same as GitHub serves' : 'DIFFERS from GitHub: ' + remote}`);
  }
  if (differs) die('the commit\'s files differ from the copy GitHub serves; stopping');
  if (unreached) console.log('  (GitHub could not be reached for some files; served from the commit as held here)');
}
if (TARGET === 'worktree') console.log(`serving ${path.relative(REPO, ROOT) || ROOT} at ${SITE}`);
if (TARGET === 'live') console.log(`loading ${SITE} from the network`);
if (NONAV) console.log('the Navigation API removed: checks that need it are n/a');

// ---------------------------------------------------------------- the browser
const PW = process.env.PLAYWRIGHT_MODULE || '/opt/node22/lib/node_modules/playwright/index.mjs';
let chromium;
try { ({ chromium } = await import(existsSync(PW) ? PW : 'playwright')); } catch (e) { console.error('Playwright not found: set PLAYWRIGHT_MODULE to its index.mjs'); process.exit(2); }
const EXE = process.env.CHROMIUM || (existsSync('/opt/pw-browsers/chromium') ? '/opt/pw-browsers/chromium' : undefined);
// the session's proxy re-signs TLS with its own CA, which curl and Node are given: Chromium is told to
// trust the same keys (and nothing else is relaxed), so the live target can load where the proxy allows
const CA = process.env.SSL_CERT_FILE || process.env.NODE_EXTRA_CA_CERTS || '/root/.ccr/ca-bundle.crt';
let spki = [];
try { spki = existsSync(CA) ? [...new Set((readFileSync(CA, 'utf8').match(/-----BEGIN CERTIFICATE-----[\s\S]+?-----END CERTIFICATE-----/g) || [])
  .map((pem) => createHash('sha256').update(new X509Certificate(pem).publicKey.export({ type: 'spki', format: 'der' })).digest('base64')))] : []; } catch (e) { spki = []; }
let browser;
try { browser = await chromium.launch({ executablePath: EXE, headless: true, args: spki.length ? ['--ignore-certificate-errors-spki-list=' + spki.join(',')] : [] }); }
catch (e) { die(`Chromium could not be launched: ${e.message.split('\n')[0]} (set CHROMIUM to its executable)`); }

async function route(r) {
  try { return await serve(r); } catch (e) { return r.fulfill({ status: 500, body: String(e) }).catch(() => {}); }
}
async function serve(r) {
  const url = r.request().url();
  if (url.startsWith(ELSEWHERE)) return r.fulfill({ status: 200, body: '<!doctype html><title>elsewhere</title><p>a page before the site</p>', headers: { 'content-type': 'text/html' } });
  if (TARGET === 'live') return r.fallback();
  if (url.startsWith(SITE)) {
    let rel;
    try { rel = decodeURIComponent(new URL(url).pathname.slice('/Claude-Method-Works/'.length)) || 'index.html'; }
    catch (e) { return r.fulfill({ status: 400, body: 'bad path', headers: { 'content-type': 'text/plain' } }); }
    if (rel.endsWith('/')) rel += 'index.html';
    const file = path.join(ROOT, rel);
    if (!file.startsWith(ROOT + path.sep)) return r.fulfill({ status: 403, body: 'outside the site' });
    try { return r.fulfill({ status: 200, body: await readFile(file), headers: { 'content-type': TYPES[path.extname(rel)] || 'application/octet-stream' } }); }
    catch (e) { return r.fulfill({ status: 404, body: 'not found', headers: { 'content-type': 'text/plain' } }); }
  }
  return r.abort();   // fonts and other hosts: the site does not depend on them
}

// a live target that the network does not reach stops here, with what to do about it
if (TARGET === 'live') {
  const ctx = await browser.newContext(); const p = await ctx.newPage();
  const resp = await p.goto(SITE, { timeout: 30000 }).catch((e) => e);
  await ctx.close();
  if (!resp || resp instanceof Error || !resp.ok()) {
    const why = resp instanceof Error ? resp.message.split('\n')[0] : `HTTP ${resp && resp.status()}`;
    console.error(`${SITE} did not load from here: ${why}.`);
    if (/ERR_TUNNEL_CONNECTION_FAILED|HTTP 40[37]/.test(why)) console.error('The session\'s proxy refused the host: allow lach-matt.github.io in the environment\'s network access, or use --target commit to serve the deployed commit\'s own files.');
    else if (/ERR_CERT_/.test(why)) console.error(`The browser does not trust the certificate it was given: a trust-store problem, not the allowlist (the CA bundle read was ${CA}).`);
    await browser.close(); process.exit(2);
  }
}

// ---------------------------------------------------------------- the run
const results = [], pageErrors = [];
const W = (p, ms) => p.waitForTimeout(ms);
const st = (p) => p.evaluate(() => ({ open: document.querySelector('#dlg-papers').open, h1: (document.querySelector('#paper-article h1') || {}).textContent || null,
  note: [...document.querySelectorAll('#papers-body .note')].map((n) => n.textContent).join(' | '), cards: document.querySelectorAll('#papers-body .paper-card').length,
  crumbs: [...document.querySelectorAll('#crumbs button')].map((x) => x.textContent).join(' › '), hash: location.hash,
  active: document.activeElement && (document.activeElement.id || document.activeElement.tagName), scroll: document.querySelector('#papers-body').scrollTop,
  y: Math.round(scrollY), cam: (() => { if (!window.__mi_state) return 'no window.__mi_state'; const c = window.__mi_state.cam; return c ? [+c.k.toFixed(3), Math.round(c.tx), Math.round(c.ty)] : null; })() }));
const onSite = (p) => p.url().startsWith(SITE);
const SCENARIO_MS = 180000;   // the longest scenario takes well under a minute
for (const sc of SCENARIOS) {
  if (!SUITES.has(sc.suite)) continue;
  const contexts = [];
  // o.js === false opens the page as a reader without scripting gets it, which is how a crawler that runs none reads it
  const open = async (vp = DESK, mobile = false, o = {}) => {
    const ctx = await browser.newContext({ viewport: vp, isMobile: mobile, hasTouch: mobile, javaScriptEnabled: o.js !== false }); contexts.push(ctx);
    await ctx.route('**/*', route);
    if (NONAV) await ctx.addInitScript(() => { try { Object.defineProperty(window, 'navigation', { value: undefined, configurable: true }); } catch (e) { /* not definable */ } });
    ctx.setDefaultTimeout(30000);
    const p = await ctx.newPage(); p.on('pageerror', (e) => pageErrors.push(`${sc.name}: ${e.message}`));
    // the page reports a caught failure (a draw, the boot, an element load) on the console only; a
    // refused request to another host (the fonts route() turns away) is not the site's and is left out
    p.on('console', (m) => { if (m.type() !== 'error') return; const at = (m.location() || {}).url || '';
      if (/^Failed to load resource/.test(m.text()) && at && !at.startsWith(SITE)) return;
      pageErrors.push(`${sc.name}: console: ${m.text().split('\n')[0]}`); });
    return p;
  };
  let done = false, timer;
  const ok = (name, cond, got, o = {}) => { if (!done) results.push({ suite: sc.suite, scenario: sc.name, name, status: o.nav && NONAV ? 'n/a' : cond ? 'PASS' : 'FAIL', got: cond ? '' : String(JSON.stringify(got === undefined ? null : got)) }); };
  const deadline = new Promise((_, rej) => { timer = setTimeout(() => rej(new Error(`did not finish in ${SCENARIO_MS / 1000} s (the page stopped responding?)`)), SCENARIO_MS); });
  try { await Promise.race([sc.fn({ open, st, ok, W, onSite }), deadline]); }
  catch (e) { results.push({ suite: sc.suite, scenario: sc.name, name: 'ran to the end', status: 'FAIL', got: e.message.split('\n')[0] }); }
  finally { done = true; clearTimeout(timer); for (const c of contexts) await c.close().catch(() => {}); }
  const mine = results.filter((r) => r.scenario === sc.name);
  console.log(`\n${sc.suite} · ${sc.name}`);
  for (const r of mine) console.log(`  ${r.status.padEnd(4)}  ${r.name}${r.status === 'FAIL' ? '\n        got ' + r.got.slice(0, 600) : ''}`);
}
await browser.close();
const n = (s) => results.filter((r) => r.status === s).length;
if (!results.length) die('no checks ran');
console.log(`\n${n('PASS')} passed, ${n('FAIL')} failed${n('n/a') ? `, ${n('n/a')} n/a without the Navigation API` : ''}; page errors: ${pageErrors.length ? pageErrors.join(' | ') : 'none'}`);
process.exit(n('FAIL') || pageErrors.length ? 1 : 0);
