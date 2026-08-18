# `src/podlib` — the pod's shared library

This is the code the whole pod stands on. Every pod in the group calls its library
`podlib`, so `import podlib` means the same kind of thing everywhere.

**What belongs here:** anything used by two people, or used twice by you — lattice
builders, solvers, measurement functions, plotting helpers. **What doesn't:**
one-off exploration (notebooks) and run-specific scripts (`experiments/`).

## Using it

```bash
pip install -e .        # once, from the repo root, inside the conda env
```

Then from any notebook or script, anywhere in the repo:

```python
from podlib.example import magnetization
```

The `-e` means "editable" — edits to `src/podlib/` apply immediately, no reinstall.

## Adding to it

1. Move the function out of your notebook into a sensible module here.
2. Add a small test in `tests/` (look at `tests/test_example.py` — a test is often
   just "call it on a case where I know the answer").
3. PR it. Shared code gets slightly more careful review than experiment code,
   because everyone downstream inherits its bugs.

Docstrings: one sentence saying what it does + what the arguments mean. Future-you
in November is the audience.

*Julia users:* same idea, same folder — a `Project.toml` at the repo root and your
modules here. The convention is the contract, not the language.
