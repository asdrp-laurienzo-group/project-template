"""Example module showing the shape of shared code: small, documented, tested.

Delete this file once the pod has real shared code (and delete its test too).
"""

import numpy as np


def magnetization(spins: np.ndarray) -> float:
    """Mean magnetization per site of a spin configuration.

    Args:
        spins: array of +1/-1 values, any shape.

    Returns:
        The absolute value of the mean spin, in [0, 1].
    """
    return float(abs(np.mean(spins)))
