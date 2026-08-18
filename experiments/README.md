# experiments/

One directory per researcher; inside it, one dated folder per experiment. This is
where sub-questions live and where results come from.

```
experiments/
└── your-username/
    ├── legacy/                      # your pre-pod work, migrated as-is (see MIGRATING.md)
    └── 2026-09-10_dj-sweep/         # one experiment = one folder
        ├── config.yaml              # every parameter of the run — never hand-edited between runs
        ├── run.py                   # regenerates the result from the config
        └── NOTES.md                 # what this shows, how to run it, what you concluded
```

Rules:

- **An experiment folder must be re-runnable by a stranger** from a fresh clone:
  `python run.py` (reading `config.yaml`) regenerates it. Parameters change by
  editing the config *of a new experiment folder*, not by mutating an old one —
  old folders are the record of what you actually ran.
- Small outputs (a summary CSV, a PNG) may be committed in the folder; big ones
  go to the cluster (see `data/README.md`). Heavy subfolders named `raw/` or
  `checkpoints/` are gitignored for you.
- When a figure graduates to a poster/paper, copy it to `results/` and add it to
  the figure index there, pointing back at the experiment folder.
- Shared logic belongs in `src/podlib/`, imported here — `run.py` should mostly
  be wiring: load config → call podlib → save outputs.

Look at [`example-student/`](example-student/) for a complete worked example you
can actually run.
