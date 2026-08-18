# Research log — example-student (delete this file after week 2)

## 2026-01-15 (example entry)

**Did:**
- Reproduced Fig. 2 of [Wang 2021](https://arxiv.org/abs/xxxx.xxxxx) — see [`notebooks/2026-01-14_example_fig2-repro.ipynb`](../notebooks/)
- Read Secs. 1–3 of the Nagaosa review, notes in [`notes/skyrmion-basics.md`](../notes/)

**Learned / decided:**
- Our energy discrepancy was a units issue ($\mu_0$ factor), not a solver bug
- Decided on a $256^2$ grid for the sweep — converged and 4× faster than $512^2$

**Blocked on:**
- Simulation diverges for $D/J > 0.3$ — opened #7 with a minimal example

**Next week:**
- Run the parameter sweep, first draft of the phase-diagram figure
