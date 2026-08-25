import pandas as pd
import numpy as np

from src.parser import parse_csi
from src.amplitude import get_amplitude
from src.phase import get_phase, correct_phase
from src.filtering import lowpass_filter
from src.windowing import create_windows


# Load CSI
data = pd.read_csv("data/raw/example_csi.csv")


# Store each packet separately
packets = []

for _, row in data.iterrows():

    packet = [
        row["sc1_real"], row["sc1_imag"],
        row["sc2_real"], row["sc2_imag"],
        row["sc3_real"], row["sc3_imag"],
        row["sc4_real"], row["sc4_imag"]
    ]

    packets.append(packet)


# Convert to array
packets = np.array(packets)

print("\nRaw packet structure:")
print(packets.shape)


# Process each packet separately
complex_csi = []

for packet in packets:
    complex_csi.append(
        parse_csi(packet)
    )

complex_csi = np.array(complex_csi)


print("\n===== COMPLEX CSI =====")
print(complex_csi)
print("Shape:", complex_csi.shape)


# Amplitude
amplitude = np.abs(complex_csi)

print("\n===== AMPLITUDE =====")
print(amplitude)
print("Shape:", amplitude.shape)


# Phase
phase = np.angle(complex_csi)

print("\n===== RAW PHASE =====")
print(phase)
print("Shape:", phase.shape)


# Phase correction
corrected_phase = np.zeros_like(phase)

for i in range(phase.shape[1]):
    corrected_phase[:, i] = correct_phase(
        phase[:, i]
    )


print("\n===== CORRECTED PHASE =====")
print(corrected_phase)
print("Shape:", corrected_phase.shape)


# Filter amplitude across time
filtered_amplitude = lowpass_filter(
    amplitude,
    sampling_rate=20,
    cutoff=5
)

print("\n===== FILTERED AMPLITUDE =====")
print(filtered_amplitude)
print("Shape:", filtered_amplitude.shape)


# Windowing
amplitude_windows = create_windows(
    filtered_amplitude,
    window_size=10,
    step=5
)

phase_windows = create_windows(
    corrected_phase,
    window_size=10,
    step=5
)


print("\n===== WINDOWS =====")

print(
    "Amplitude windows:",
    amplitude_windows.shape
)

print(
    "Phase windows:",
    phase_windows.shape
)