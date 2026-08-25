7. Dataset Creation

Purpose: Create the final structured dataset for machine-learning applications.

The processed amplitude and phase signals are stored together with the corresponding labels and experimental metadata.

Example metadata:

Object
Distance
Position
Orientation
Movement
Timestamp
Antenna
Environment

Example:

Window 001 → Chair → 1.0 m → Static
Window 002 → Chair → 1.5 m → Static
Window 003 → Chair → 1.5 m → Moving
Window 004 → Bottle → 1.0 m → Static


| Item        | Description                                        |
| ----------- | -------------------------------------------------- |
| **Input**   | CSI windows                                        |
| **Process** | Organize signal values across time and subcarriers |
| **Data**    | Amplitude + Phase                                  |
| **Output**  | Numerical CSI waveform                             |
| **Purpose** | Provide time-series data to the ML model           |
