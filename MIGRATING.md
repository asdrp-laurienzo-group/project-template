# Bringing your existing work into this repo

You already have research — code, notebooks, plots, maybe a draft. This page moves
it in **without losing anything**, in one or a few pull requests, during your first
two weeks. Your work stays *yours*: your name on your sub-question, your directory,
your authorship. What changes is that it now lives somewhere it can survive laptop
deaths, graduations, and time.

**The golden rule: land it messy, then improve it.** Do not spend a week polishing
old code before migrating. Move it as-is into a `legacy/` folder first; clean it up
gradually afterwards through normal PRs. Perfect-before-merge is how migrations die.

## Step 0 — Inventory (5 minutes)

List what you have and where it lives:

- [ ] Code (scripts, a personal GitHub repo, files on your laptop?)
- [ ] Notebooks (Colab? local Jupyter?)
- [ ] Data (downloads, simulation outputs — how big?)
- [ ] Writing (Google Doc? Overleaf? PDF?)
- [ ] Plots/results you might reuse

Then follow the paths that apply. **Everything below happens on a branch and lands
by PR** (see CONTRIBUTING.md) — your lead reviews it, which is also how they learn
what you've been working on.

## Path A — Your work is in a personal GitHub repo

Recommended: **copy a snapshot in, link the original.**

```bash
# in your clone of the pod repo, on a branch:
mkdir -p experiments/<you>/legacy
# copy your old repo's contents in (everything except its .git folder and big data):
rsync -av --exclude .git --exclude data ~/path/to/old-repo/ experiments/<you>/legacy/
git add -A && git commit -m "Migrate my prior work from <old-repo>"
```

In the PR description and in `experiments/<you>/legacy/README.md`, link the old
repo: `Migrated from https://github.com/<you>/<old-repo> (history lives there).`
Then archive the old repo (Settings → Archive) so there's one living copy. Your
commit history isn't lost — it stays readable in the archived repo forever.

*Want the full history physically inside this repo?* That's possible with
`git subtree add` — ask your lead; it's optional and usually not worth it.

### If your old repo came from the solo `student-project-template`

Your folders map straight across — this is a sort, not a rewrite:

| In your solo repo | Goes to |
|---|---|
| `LOG.md` | paste your entries into `notebook/<you>.md` (keep newest-on-top) |
| `reading/papers.md` | merge into the pod's `reading/papers.md` (core refs up top, your queue under your name) |
| `notes/` | `notes/` (they're pod property now — that's a promotion, not a loss) |
| `src/`, `notebooks/` | `experiments/<you>/legacy/` first; promote shared pieces to `src/podlib/` over time |
| `results/` | `results/` (add your figures to the index) or your experiments folders |
| `writeup/` | `writeup/` |
| `data/` table | merge rows into the pod's `data/README.md` |

## Path B — Your work is in Colab notebooks

1. In each Colab: **File → Download → Download .ipynb**
2. Rename to the convention: `YYYY-MM-DD_yourname_topic.ipynb` (use today's date)
3. Put them in `notebooks/`, commit, PR.
4. If a notebook downloads data from your Drive, don't commit the data — note the
   source in the notebook's first cell and see the data rule below.

## Path C — Loose scripts on your laptop / Google Drive

Same as Path A without the old repo: copy everything into
`experiments/<you>/legacy/`, add a one-paragraph `README.md` there saying what it
is, commit, PR. Done. You've just become un-losable.

## Data — every path

Files over ~5 MB **never** go in git, no exceptions:

1. Copy them to the cluster: `/data/<pod>/<you>/` (ask your lead for access).
2. Add a line to `data/README.md`: what it is, where it came from, where it now lives.
3. Small sample files (< 1 MB) that make code runnable are fine in the repo.

## Writing — every path

Draft in Google Docs/Overleaf if that's your flow, but the manuscript of record
lives in `writeup/` once real writing starts. For now, just link any existing
draft from your row in the pod `README.md`.

## After migrating — make it official

- [ ] Migration PR(s) merged
- [ ] Big data on the cluster + listed in `data/README.md`
- [ ] Your row added to the pod `README.md` sub-questions table
- [ ] Old locations archived or clearly marked as dead ends
- [ ] First lab-notebook entry written (`notebook/<you>.md`) — say where things now live

**Afterwards, follow the promotion habit** (CONTRIBUTING.md): when you touch a
piece of `legacy/` code, move it to its proper home — reusable functions to
`src/podlib/`, runs to dated experiment folders. A semester of normal work
gradually empties `legacy/` without a single dedicated cleanup day.
