# How we work in this repo

The 5-minute read that makes everything else make sense. When in doubt, ask in
the pod channel — asking early is the professional move, not the newbie one.

## The 60-second version

1. `main` is protected. Everything lands through **pull requests**, reviewed by
   the lead (the PI reviews the lead's). This is where most of the mentoring happens.
2. Your sub-question lives in `experiments/<your-username>/`. That directory is yours.
3. Code used by more than one person — or more than twice by you — gets promoted
   to `src/podlib/` with a test.
4. Big files never go in git. `data/README.md` says where they live instead.
5. Every result you show must be regenerable from a script + config in this repo.
6. Your weekly log entry (`notebook/<you>.md`) is due **the night before pod
   meeting**. The log is the unit of progress — not commits.

## The workflow

```bash
git switch main && git pull            # start of every work session
git switch -c yourname/short-topic     # branch name: yourname/what-it-does
# ... work, commit as you go ...
git add -A && git commit -m "fix sign error in DMI term"   # say why when it isn't obvious
git push -u origin yourname/short-topic
# open a Pull Request on GitHub and fill in the template
```

- **Push at the end of every work session.** Unpushed work doesn't exist —
  laptops die during symposium week, always.
- Your lead reviews within ~48 h. Review comments are questions, not judgments —
  reply, push fixes to the same branch, and the PR updates itself. When approved,
  *you* press merge. Small single-purpose PRs merge fast; giant ones sit.
- When you review a pod-mate: be curious, be kind, run their code if you can.
- **Made a mess?** Don't force-push, don't delete anything — post in the pod
  channel. Everything in git is recoverable; panic-fixes are how work actually
  gets lost.

## Where does my stuff go?

| What you made | Where it goes |
|---|---|
| Quick exploration / plot to think with | `notebooks/YYYY-MM-DD_yourname_topic.ipynb` |
| A function you (or a pod-mate) will reuse | `src/podlib/` + a small test in `tests/` |
| A real run for your sub-question | `experiments/yourname/YYYY-MM-DD_short-name/` |
| Figures headed for a poster/paper | `results/` (with its figure index) |
| A derivation or method writeup | `notes/` (GitHub renders LaTeX) |
| A paper worth the pod knowing about | `reading/papers.md`, with a one-line *why* |
| What you did this week | your entry in `notebook/yourname.md` |
| A dataset or big output | the cluster — see `data/README.md`, **never git** |
| Abstract / poster / paper draft | `writeup/` |

**The promotion habit:** code is born messy in a notebook, and that's fine. The
moment it's used twice, move the function into `src/podlib/`, add a test, and
import it back. That's how the pod's shared library grows out of real work.

**The reproducibility rule:** a figure that only exists inside a notebook you ran
last Tuesday is a rumor, not a result. Anything headed for a talk or the paper
needs an `experiments/` folder a stranger could re-run — config file + script +
`NOTES.md` (see `experiments/example-student/`). Parameters live in the config,
never hand-edited between runs.

## What counts as progress

Commits are **not** the metric. A week of reading, a derivation on paper, or a
clean negative result ("method X fails because Y") are all real progress — the
log entry is what counts. Never push junk code to look busy.

## Getting unstuck

- Stuck for more than ~an hour after one real attempt? Open a **🚧 Blocker
  issue** *now* and drop the link in the pod channel. Don't sit on blockers
  until the meeting — that wastes a week, and the written answer helps the next
  person who hits it.
- Non-urgent conceptual questions → a **❓ Question issue**. Async answers keep
  meetings for discussion, not status.
- The ladder: pod-mate → blocker issue + channel → lead → PI.

## Milestones

When something lands — baseline reproduced, first novel result, symposium
submission — **tag a release** (e.g. `symposium-2027-spring`) so the exact code
and figures behind it stay findable forever.

## Hard rules

- **No data files, no secrets.** Nothing over ~5 MB, never tokens or keys. If
  git warns about file size, stop and read `data/README.md` before doing anything.
- **AI assistance is welcome, with ownership.** Copilot and friends are allowed
  under the group's AI policy: you must understand and be able to defend every
  line you commit, and the PR template asks you to note substantial AI help.
  "The model wrote it" is never an answer in a talk or a review.
- Notebooks: restart-&-run-all before committing anything you reference in your
  log, so committed outputs match committed code.

*Tip: press `.` (period) on the repo page for a browser editor — logs, notes,
and reading-list edits need no clone. The GitHub mobile app works for issues
and log entries too.*
