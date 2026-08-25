 Windowing

Purpose: Divide continuous CSI measurements into fixed-length samples for analysis.

CSI is collected continuously over time. Instead of processing the entire recording as a single signal, it is divided into smaller time windows.

For example:

1000 CSI packets
        ↓
Window size = 100 packets
        ↓
Window 1 → Packets 1–100
Window 2 → Packets 101–200
Window 3 → Packets 201–300
...

Overlapping windows can also be used to increase the number of training samples.

Each window represents a short segment of the wireless environment and can later be associated with an object, position, distance, or movement label.

Input:

Continuous filtered CSI

Output:

CSI Windows

Number of Windows ×
Window Size ×
Number of Subcarriers



| Item        | Description                                       |
| ----------- | ------------------------------------------------- |
| **Input**   | Continuous filtered CSI                           |
| **Process** | Divide packets into fixed-size windows            |
| **Example** | 10 packets per window                             |
| **Output**  | CSI windows                                       |
| **Purpose** | Convert continuous CSI into individual ML samples |
