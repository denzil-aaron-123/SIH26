# src/windowing.py

import numpy as np


def create_windows(
    data,
    window_size=100,
    step=50
):

    windows = []

    for start in range(
        0,
        len(data) - window_size + 1,
        step
    ):

        end = start + window_size

        windows.append(
            data[start:end]
        )

    return np.array(windows)