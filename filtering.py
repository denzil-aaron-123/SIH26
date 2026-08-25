# src/filtering.py

from scipy.signal import butter, sosfiltfilt


def lowpass_filter(
    signal,
    sampling_rate,
    cutoff=5,
    order=4
):

    sos = butter(
        order,
        cutoff,
        btype="lowpass",
        fs=sampling_rate,
        output="sos"
    )

    filtered = sosfiltfilt(
        sos,
        signal,
        axis=0
    )

    return filtered