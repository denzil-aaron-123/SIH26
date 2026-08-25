 Amplitude Extraction

Purpose: Determine the strength of the CSI signal for each subcarrier.

The amplitude represents the magnitude of the complex CSI value and is calculated from its real and imaginary components:

Amplitude=
Real
2
+Imaginary
2
	​


Changes in amplitude can occur when objects interact with the Wi-Fi signal through reflection, absorption, scattering, or movement.

Input:

Complex CSI

Output:

Amplitude Matrix

Packets × Subcarriers


| Item        | Description                                       |
| ----------- | ------------------------------------------------- |
| **Input**   | Complex CSI                                       |
| **Process** | Calculate magnitude using `√(Real² + Imaginary²)` |
| **Library** | NumPy                                             |
| **Output**  | Amplitude matrix                                  |
| **Purpose** | Represent the strength of each CSI subcarrier     |
