# 2026-08-18 — Ising temperature sweep (worked example)

**Question:** does the workflow work end-to-end — config in, physics out?

**What it does:** Metropolis Monte Carlo on a 16×16 Ising lattice, sweeping
temperature across the phase transition. Plots ⟨|m|⟩ vs T; the drop near
$T_c \approx 2.269$ (dashed line) is the ferromagnet → paramagnet transition.

**Run it:** `python run.py` from this directory (~30 s). Outputs land here:
`results.csv`, `magnetization.png`.

**Things to notice about the *shape* of this experiment:**
- All parameters live in `config.yaml`; the script reads them — nothing is
  hardcoded or hand-edited between runs.
- The reusable function (`magnetization`) is imported from `src/podlib/`, not
  defined here. That's the promotion habit in action.
- The finite lattice rounds the transition and leaves ⟨|m|⟩ > 0 above $T_c$ —
  a good first exercise: rerun at L = 8, 32 and watch the curve sharpen.
