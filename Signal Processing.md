| Step             | What you do                                                                                    | Output                          |
| ---------------- | ---------------------------------------------------------------------------------------------- | ------------------------------- |
| Raw CSI          | Receive CSI records from the ESP32 or Wi-Fi device                                             | Raw files containing CSI values |
| Parsing          | Read the file and extract timestamps, antennas, subcarriers, real values, and imaginary values | Structured CSI arrays           |
| Amplitude        | Calculate the magnitude of each CSI value as `sqrt(real^2 + imaginary^2)`                       | Amplitude matrix                |
| Phase            | Calculate the phase of each CSI value using `atan2(imaginary, real)`                            | Phase matrix                    |
| Filtering        | Remove noise, outliers, missing data, and unstable measurements                                | Smoothed CSI signals            |
| Windowing        | Divide continuous data into fixed-length time sections                                         | CSI windows                     |
| Dataset creation | Save processed signals with labels and metadata                                                | Clean CSI dataset               |


                                    Workflow

                                                    
              SIGNAL PROCESSING
                     │
                     ▼
             ┌───────────────┐
             │ Raw CSI       │
             └───────┬───────┘
                     ▼
                Parse I/Q
                     ▼
             Complex CSI H
                 ┌───┴───┐
                 ▼       ▼
             Amplitude  Phase
                 │       │
                 │   Unwrap
                 │       ↓
                 │   Detrend
                 │       │
                 └───┬───┘
                     ▼
                Filtering
                     ▼
                Normalize
                     ▼
                 Window
                     ▼
              Quality Check
                     ▼
           ┌──────────────────┐
           │ CLEAN CSI DATASET│
           └────────┬─────────┘
              