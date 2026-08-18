"""Tests are often just: call the function where you already know the answer."""

import numpy as np

from podlib.example import magnetization


def test_all_up_is_fully_magnetized():
    assert magnetization(np.ones((8, 8))) == 1.0


def test_random_large_lattice_is_nearly_unmagnetized():
    rng = np.random.default_rng(0)
    spins = rng.choice([-1, 1], size=(200, 200))
    assert magnetization(spins) < 0.05
