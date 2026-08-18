# example-student/ (delete this directory after week 2)

This is what your own `experiments/<username>/` directory looks like in practice.
The one experiment inside is real and runnable:

```bash
cd experiments/example-student/2026-08-18_ising-sweep
python run.py        # ~30 seconds; writes results.csv + magnetization.png here
```

It sweeps temperature for a small 2D Ising model and shows the phase transition —
magnetized below $T_c \approx 2.27$, disordered above. Note the shape of it: the
physics lives in a config + script pair, the reusable function
(`magnetization`) lives in `src/podlib/`, and `NOTES.md` says what it all means.
