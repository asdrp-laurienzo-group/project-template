# Template setup — for the PI and pod leads (delete this file after setup)

This repo is the master template every pod repo is stamped from. Students never
see this file — it's the instruction sheet for publishing the template and
creating pods.

**Lineage note:** this template supersedes the solo
[`student-project-template`](https://github.com/josephlaurienzo-sudo/student-project-template)
(built for the one-repo-per-student era). Its best parts — the LOG format,
annotated reading list, notes/results conventions, blocker/question issue forms —
are merged in here, adapted for shared pod repos with PR review. Archive the old
repo once migration is done (Settings → Archive); `MIGRATING.md` tells students
who started from it exactly where their folders map.

## 1. Publish the template to the org (once)

```bash
cd project-template
git init -b main
git add -A
git commit -m "Pod repository template"
gh repo create asdrp-laurienzo-group/project-template --public --source=. --push
gh repo edit asdrp-laurienzo-group/project-template --template
```

## 2. Stamp a pod repo (once per pod)

```bash
gh repo create asdrp-laurienzo-group/pod-spin-textures     --template asdrp-laurienzo-group/project-template --public
gh repo create asdrp-laurienzo-group/pod-quantum-magnetism --template asdrp-laurienzo-group/project-template --public
gh repo create asdrp-laurienzo-group/pod-emergence         --template asdrp-laurienzo-group/project-template --public
gh repo create asdrp-laurienzo-group/pod-ml-experiments    --template asdrp-laurienzo-group/project-template --public
```

Public is recommended: open science, and branch protection works on public repos
on the free org plan. A pod that must be private pre-publication needs the
nonprofit Team upgrade for branch protection.

## 3. Per-pod checklist (the lead does this, ~15 minutes)

- [ ] Fill in every `{{PLACEHOLDER}}` in `README.md` (pod name, theme paragraph, people & sub-question tables).
- [ ] Edit `.github/CODEOWNERS`: uncomment and set the lead's GitHub handle.
- [ ] Create the pod's team in the org, give it **Write** on this repo; lead gets **Maintain**.
- [ ] Branch protection on `main`: Settings → Branches → Add rule → `main` →
      require a pull request before merging + require 1 approval.
- [ ] Each member creates `notebook/<username>.md` (copy the header from `example-student.md`).
- [ ] Post the repo link + `MIGRATING.md` in the pod channel; every member's
      week-1–2 task is a migration PR.
- [ ] After week 2, delete the teaching aids: `experiments/example-student/`,
      `notebook/example-student.md`, this file.

## 4. What's in this template

| Path | Purpose |
|---|---|
| `README.md` | Pod front page: theme, people, sub-questions |
| `CONTRIBUTING.md` | How we work: PR workflow, where things go, what counts as progress |
| `MIGRATING.md` | How each student brings their existing work in |
| `STATUS.md` | Semester-end handoff document |
| `src/podlib/` | The pod's shared, importable library (same name in every pod) |
| `notebooks/` | Exploration notebooks |
| `experiments/<user>/` | Each student's runs: dated config + script + NOTES folders |
| `results/` | Poster/paper figures with a figure index |
| `notes/` | Derivations & method writeups (LaTeX renders on GitHub) |
| `reading/papers.md` | Pod-wide annotated reading list |
| `notebook/` | Research logs: one running file per researcher, weekly entries |
| `writeup/` | Abstracts, posters, paper drafts; tag releases at submissions |
| `data/` | Policy + provenance only — big files never live in git |
| `.github/` | PR template, blocker/question/task issue forms, CODEOWNERS, CI |
| `tests/` | Tests for `src/podlib` (CI runs them on every PR) |

Julia-leaning pods (DMRG/ITensor work): keep this layout, add a `Project.toml`
at the root next to `pyproject.toml`, and put Julia code in `src/` the same way.
The folder conventions, not the language, are the contract.
