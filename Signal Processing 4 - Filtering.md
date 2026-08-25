 Filtering and Signal Cleaning

Purpose: Remove unwanted noise and unreliable measurements from the CSI signals.

Raw CSI measurements can contain noise caused by hardware limitations, wireless interference, multipath propagation, packet loss, and environmental changes.

The filtering stage performs operations such as:

Removing invalid or missing samples
Detecting abnormal/outlier measurements
Applying low-pass filtering to reduce high-frequency noise
Smoothing signal variations while preserving meaningful changes

The objective is not to remove all signal variation, but to reduce unwanted noise while retaining changes caused by objects and their movement.

Input:

Amplitude + Phase signals

Output:

Cleaned / filtered CSI signals


| Item        | Description                             |
| ----------- | --------------------------------------- |
| **Input**   | Amplitude and corrected phase           |
| **Process** | Remove high-frequency noise             |
| **Method**  | Butterworth low-pass filter             |
| **Library** | SciPy                                   |
| **Output**  | Filtered amplitude and phase            |
| **Purpose** | Produce cleaner CSI signals for sensing |
