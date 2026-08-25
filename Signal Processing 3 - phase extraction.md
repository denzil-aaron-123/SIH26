 Phase Extraction

Purpose: Extract the phase information contained in the CSI signal.

The phase represents the phase shift introduced into the Wi-Fi signal as it propagates through the environment. It is calculated using the real and imaginary components:

Phase=atan2(Imaginary,Real)

Phase information can provide additional information about changes in object position, distance, and movement that may not be clearly visible from amplitude alone.

The extracted phase can subsequently be unwrapped and corrected to reduce phase discontinuities and hardware-related distortions.

Input:

Complex CSI

Output:

Phase Matrix

Packets × Subcarriers


| Item        | Description                                    |
| ----------- | ---------------------------------------------- |
| **Input**   | Complex CSI                                    |
| **Process** | Calculate phase using `atan2(Imaginary, Real)` |
| **Library** | NumPy                                          |
| **Output**  | Raw phase matrix                               |
| **Purpose** | Capture phase information of each subcarrier   |
