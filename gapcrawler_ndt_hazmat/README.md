# GAPcrawler — NDT, Hazmat & 30 kg Crane Interface Showcase

Public architectural scaffolding for **GAPcrawler** (`GAPCRAWLER_TRACKED_30KG`), Corax CoLAB's 18.5 kg tracked mobile manipulator.

## Capabilities Modeled
* **3-DOF Hydraulic/Electric Crane Arm:** 30.0 kg max lift capacity, 0.95 m articulated reach.
* **10 Hz Multi-Gas Hazmat (`GasDetectionEngine`):** CH4 (% LEL), CO (ppm), H2S (IDLH), and O2 hypoxia thresholds.
* **In-Situ Heavy Metal Spectrometry (`SpectrometryEngine`):** Arsenic (As), Lead (Pb), and Cadmium (Cd) classification against Swedish EPA **KM** (Sensitive Land Use) and **MKM** (Less Sensitive Land Use) limits.
* **Ultrasonic Pulse-Echo NDT (`UltrasonicNDTEngine`):** Wall-thinning and subsurface crack/delamination flagging.

> **Proprietary Notice:** Full Hilbert-transform DSP pipelines, `chemotactic_gas_navigator.py`, and 3D `VoxelContaminationMap` kernels reside in Corax CoLAB's private repositories.
