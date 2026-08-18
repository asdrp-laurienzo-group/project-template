"""2D Ising model temperature sweep (checkerboard Metropolis).

Reproduces the magnetization curve across the phase transition.
Run from this directory:  python run.py
Outputs: results.csv, magnetization.png (written here, small enough to commit).
"""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import yaml

from podlib.example import magnetization

HERE = Path(__file__).parent
T_CRIT = 2.0 / np.log(1.0 + np.sqrt(2.0))  # exact Onsager T_c ≈ 2.269


def sweep(spins: np.ndarray, T: float, rng: np.random.Generator) -> None:
    """One Metropolis sweep: update the two checkerboard sublattices in turn.

    Updating one color at a time is valid because same-color sites are never
    neighbors on the square lattice, so their moves are independent.
    """
    L = spins.shape[0]
    ii, jj = np.indices((L, L))
    for color in (0, 1):
        mask = (ii + jj) % 2 == color
        neighbors = (
            np.roll(spins, 1, 0) + np.roll(spins, -1, 0)
            + np.roll(spins, 1, 1) + np.roll(spins, -1, 1)
        )
        dE = 2.0 * spins * neighbors  # energy cost of flipping each site (J = 1)
        accept = (dE <= 0) | (rng.random((L, L)) < np.exp(-dE / T))
        spins[mask & accept] *= -1


def main() -> None:
    cfg = yaml.safe_load((HERE / "config.yaml").read_text())
    rng = np.random.default_rng(cfg["seed"])
    temps = np.linspace(cfg["temps"]["start"], cfg["temps"]["stop"], cfg["temps"]["num"])

    results = []
    for T in temps:
        spins = rng.choice([-1, 1], size=(cfg["L"], cfg["L"]))
        for _ in range(cfg["burn_in"]):
            sweep(spins, T, rng)
        m_samples = []
        for _ in range(cfg["sweeps"]):
            sweep(spins, T, rng)
            m_samples.append(magnetization(spins))
        results.append((T, float(np.mean(m_samples))))
        print(f"T = {T:5.2f}   <|m|> = {results[-1][1]:.3f}")

    with open(HERE / "results.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["T", "mean_abs_m"])
        writer.writerows(results)

    Ts, ms = zip(*results)
    fig, ax = plt.subplots(figsize=(5, 3.5))
    ax.plot(Ts, ms, "o-")
    ax.axvline(T_CRIT, ls="--", c="gray", label=rf"$T_c \approx {T_CRIT:.3f}$")
    ax.set_xlabel("temperature  $T$")
    ax.set_ylabel(r"$\langle |m| \rangle$")
    ax.set_title(f"2D Ising, {cfg['L']}×{cfg['L']} lattice")
    ax.legend()
    fig.tight_layout()
    fig.savefig(HERE / "magnetization.png", dpi=150)
    print(f"Wrote {HERE / 'results.csv'} and {HERE / 'magnetization.png'}")


if __name__ == "__main__":
    main()
