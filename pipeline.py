# src/pipeline.py

import numpy as np

from .parser import parse_csi
from .amplitude import get_amplitude
from .phase import get_phase, correct_phase
from .filtering import lowpass_filter
from .windowing import create_windows


def process_csi(
    raw_csi,
    sampling_rate=100
):

    # -------------------------
    # 1. Parse CSI
    # -------------------------

    csi = parse_csi(raw_csi)

    # -------------------------
    # 2. Amplitude
    # -------------------------

    amplitude = get_amplitude(csi)

    # -------------------------
    # 3. Phase
    # -------------------------

    phase = get_phase(csi)

    corrected_phase = correct_phase(phase)

    # -------------------------
    # 4. Filtering
    # -------------------------

    filtered_amplitude = lowpass_filter(
        amplitude,
        sampling_rate=sampling_rate
    )

    # -------------------------
    # 5. Windowing
    # -------------------------

    amplitude_windows = create_windows(
        filtered_amplitude
    )

    phase_windows = create_windows(
        corrected_phase
    )

    return {
        "csi": csi,
        "amplitude": amplitude,
        "phase": phase,
        "corrected_phase": corrected_phase,
        "filtered_amplitude": filtered_amplitude,
        "amplitude_windows": amplitude_windows,
        "phase_windows": phase_windows
    }