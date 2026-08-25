CSI Parsing

Purpose: Convert raw CSI records into a structured numerical format.

The parser reads the raw CSI file and extracts the required fields such as timestamps, antenna information, subcarrier values, and the real and imaginary components of the CSI measurements.

The real and imaginary components are combined to represent each CSI measurement as a complex number:

CSI=Real+j(Imaginary)

This creates a consistent structure that can be processed by the subsequent signal-processing stages.

Input:

Raw CSI file

Output:

Structured CSI array

Packets × Subcarriers × Antennas


| Item            | Description                                              |
| --------------- | -------------------------------------------------------- |
| **Input**       | Raw CSI records                                          |
| **Process**     | Extract CSI fields and organize Real/Imaginary values    |
| **Data Format** | Complex CSI values                                       |
| **Output**      | Structured CSI array                                     |
| **Purpose**     | Convert raw device data into a format Python can process |
