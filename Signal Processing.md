| Step             | What you do                                                                                    | Output                          |
| ---------------- | ---------------------------------------------------------------------------------------------- | ------------------------------- |
| Raw CSI          | Receive CSI records from the ESP32 or Wi-Fi device                                             | Raw files containing CSI values |
| Parsing          | Read the file and extract timestamps, antennas, subcarriers, real values, and imaginary values | Structured CSI arrays           |
| Amplitude        | Convert real and imaginary values into signal strength                                         | Amplitude matrix                |
| Phase            | Calculate the phase of each CSI value                                                          | Phase matrix                    |
| Filtering        | Remove noise, outliers, missing data, and unstable measurements                                | Smoothed CSI signals            |
| Windowing        | Divide continuous data into fixed time sections                                                | Individual CSI samples          |
| Dataset creation | Save processed signals with labels and metadata                                                | Clean CSI dataset               |