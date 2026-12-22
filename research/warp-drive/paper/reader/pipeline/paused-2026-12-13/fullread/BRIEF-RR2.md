# BRIEF-RR2 — second, adversarial reading of a batch of re-read units

## The paper and the re-read

- **Paper:** "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes", reader's edition.
- **Sources:** P/chapters/, where P = /home/user/Claude-Method-Works/research/warp-drive/paper/reader/.
- **Working directory:** S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad.
- **How the re-read was split:** before publication the whole paper is being re-read in units by independent referees.
  - The units are in S/fullread/UNITS.tsv.
  - The referees' brief is S/fullread/BRIEF-RR.md, which also defines the grades.
- **The grades:**
  - M breaks a proof or a statement.
  - m breaks no result but is wrong as written.
  - n is a slip.
- **What each referee left in S/fullread/<unit>/:**
  - FINDINGS.md, sometimes saved by the coordinator from the referee's hand-back;
  - HANDBACK.md (the hand-back itself, where saved);
  - patches.json: local repairs as {id, file, old, new};
  - checks/: the referee's scripts.

You are the second reader for the units named in your launch message. Your job is to try to break each referee's
findings and repairs before they go into the paper.

## Do, for each unit in your batch

1. **Every M and m finding.** Return CONFIRMED, REFUTED or MODIFIED, with evidence at file:line in P/chapters/.
   - Read the statement, its proof, and every statement it cites, yourself.
   - Decide whether the grade is right. An m that in fact breaks a result is an M. An M that the text itself already
     handles elsewhere is less.
   - Decide whether the repair is correct and complete. Check that it does not weaken a statement some later use
     relies on: search the paper for every use of the label involved.
2. **Every n finding.** Confirm that the patch is correct and changes nothing else. Give a short verdict for each.
3. **Every patch:**
   - its old text occurs exactly once in the named file;
   - its new lines are at most 120 characters;
   - no file or program names and no code appear in the text;
   - the label references [[...]] resolve.
   - Then apply all of the unit's patches to a temporary copy of P/. Run P/assemble.py --check and P/lint.py --chapters on
     that copy, never on P itself, and never run plain assemble.py.
4. **The referee's checks.** Run the scripts and read them. Does each test what the finding says it tests? Would it
   catch the error it claims to rule out? A check that cannot fail is not evidence.
5. **A local look for what the referee missed.** In the twenty lines around each M or m site, and in the statements
   those findings cite, look for anything the referee did not see. Grade it the same way.
6. **The final patch set.** Write S/fullread/<unit>/patches.final.json for every unit in your batch:
   - the referee's patches you keep, as they are or corrected;
   - your own patches;
   - nothing you refuted.
   - Each entry keeps the {id, file, old, new} form; give your own entries ids like RR39-r2-1.
   - For a repair longer than a few sentences, write REPAIR NEEDED in your review, with a sketch and how sure you are,
     and leave it out of the patch file.

## Write

- **Your review:** S/fullread/R2-<batch>/REVIEW.md. The batch name is in your launch message.
- **Head it, per unit, with the verdict:**
  - CONFIRMED: every finding stands and every patch is right;
  - CONFIRMED WITH CHANGES: patches.final.json differs from patches.json;
  - NOT CONFIRMED: a finding is wrong in a way that matters, or an M is left open.
- **Then for each unit:** the per-finding verdicts, your own findings, the checks you ran, and the tools you ran them
  with.
- **If a write is refused,** do not try another route: put the full text of the review in your final message, after a
  line reading "=== REVIEW.md ===". Do the same for any patches.final.json that could not be written, after a line
  reading "=== <unit>/patches.final.json ===".

## Limits

- **Reading:**
  - Read P/chapters/, P/PAPER.md, P/STYLE.md, the paper's own tools and the referees' files.
  - Do not read P/notes/, P/proofs/, P/STATUS.md, P/OPEN-WORK.md or P/pipeline/.
  - Do not read method/, drive/, extracted/ or recovered/.
- **Writing:**
  - Write only under S/fullread/R2-<batch>/ and S/fullread/<unit>/patches.final.json for your own units.
  - Never write in the repository.
  - Never commit, push or fetch.
- **Tools:** spawn no subagents. Never use the Workflow tool.
- **Jobs:**
  - Prefix every job with "echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj; ulimit -v 2500000;".
  - Run jobs at nice 19, with OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=1 and PYTHONDONTWRITEBYTECODE=1.
  - One job at a time, under 2 GB of memory.
- **The network:** never send the paper's text, or anything that names the author or this repository, to any service.
- **Writing style:** run "date -u" before writing a time. Refer to the author as they/them. Plain prose.
- **Budget:** about 2 hours.

## Hand back

At most 250 words:
- per unit: the verdict, and the per-finding verdicts in one line each;
- your own findings by grade;
- the paths and md5s of the review and of each patches.final.json.
