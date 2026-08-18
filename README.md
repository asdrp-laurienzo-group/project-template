# {{POD NAME}} — ASDRP Computational Physics & Math

> {{One paragraph: what is this pod's research theme, and what's the big question
> behind it? Written for a new member who knows some physics but not this project.
> GitHub renders math: $E = -J \sum_{\langle i,j \rangle} \mathbf{S}_i \cdot \mathbf{S}_j$.}}

## People

| Role | Name | GitHub |
|---|---|---|
| Advisor / PI | J. Laurienzo | @josephlaurienzo-sudo |
| Pod lead | {{name}} | {{@handle}} |
| Researcher | {{name}} | {{@handle}} |

## Sub-questions

Every researcher owns one sub-question: your name, your question, your directory,
your log.

| Researcher | Sub-question | Work | Log | Status |
|---|---|---|---|---|
| {{name}} | {{one-sentence question}} | [`experiments/{{user}}/`](experiments/) | [`notebook/{{user}}.md`](notebook/) | 🟢 active |

## Quick start

```bash
git clone https://github.com/asdrp-laurienzo-group/{{REPO}}.git
cd {{REPO}}
conda env create -f environment.yml
conda activate pod
pip install -e .            # makes `import podlib` work everywhere
pytest -q                   # everything green? you're set up
```

**New to the pod?** Read [`CONTRIBUTING.md`](CONTRIBUTING.md) (5 minutes — how we
work), then [`MIGRATING.md`](MIGRATING.md) to bring in your existing work. Try
running the worked example in
[`experiments/example-student/`](experiments/example-student/).

## Where things live

| What | Where |
|---|---|
| How this repo works | [`CONTRIBUTING.md`](CONTRIBUTING.md) |
| Bringing in your old code/notebooks | [`MIGRATING.md`](MIGRATING.md) |
| Research logs (weekly, per person) | [`notebook/`](notebook/) |
| Annotated reading list | [`reading/papers.md`](reading/papers.md) |
| Derivations & method notes | [`notes/`](notes/) |
| Shared library | [`src/podlib/`](src/) |
| Exploratory notebooks | [`notebooks/`](notebooks/) |
| Each person's runs & results | [`experiments/`](experiments/) |
| Poster/paper figures | [`results/`](results/) |
| Abstracts, posters, paper drafts | [`writeup/`](writeup/) |
| Raw data | **Not in this repo** — see [`data/README.md`](data/README.md) |
| Group-wide policies & how-tos | the [handbook]({{HANDBOOK_URL}}) |

## Milestones & status

Milestones (baseline reproduced, first result, each submission) are frozen as
[releases](../../releases). Semester-end state and handoff live in
[`STATUS.md`](STATUS.md) — that file is how this project outlives all of us.
