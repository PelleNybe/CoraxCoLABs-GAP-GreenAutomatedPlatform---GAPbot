# GAPcrawler — Bill of Materials (BOM)

**GAPcrawler** (`GAPCRAWLER_TRACKED_30KG`) is an 18.5 kg heavy-duty tracked mobile manipulator (0.18 m ground clearance, up to 6h continuous runtime) built for 30 kg heavy lifting, Ultrasonic Pulse-Echo NDT, and 10 Hz Hazmat plume tracing.

## Drivetrain & Chassis
* **Drivetrain:** Dual continuous rubber caterpillar tracks driven by high-torque brushless gear motors with regenerative braking.
* **Chassis:** Low-center-of-gravity armored frame (18.5 kg dry mass, 0.18 m clearance) for steep talus, logging slash, and flooded underground drifts.

## Heavy Manipulation
* **Crane Arm:** Articulated **3-DOF Hydraulic/Electric Crane Arm** with parallel high-grip claw.
* **Capacity & Reach:** **30.0 kg max lift capacity**, **0.95 m articulated reach** (windthrow timber clearance, SAR rubble extraction, industrial valve actuation, pheromone trap deployment).

## NDT, Hazmat & Spectrometry Sensors
* **Ultrasonic NDT:** Contact ultrasonic pulse-echo transducer (`UltrasonicNDTEngine`) performing A-scan time-of-flight and Hilbert transform envelope analysis on pipelines, pressure vessels, and rock bolts.
* **10 Hz Multi-Gas Array:** `GasDetectionEngine` sampling CH4 (% LEL), CO (ppm), H2S (IDLH), and O2 hypoxia at 10 Hz, paired with ultrasonic anemometry (`chemotactic_gas_navigator.py`).
* **Heavy Metal Spectrometry:** In-situ XRF/optical `SpectrometryEngine` measuring Arsenic (As), Lead (Pb), and Cadmium (Cd) against Swedish EPA KM/MKM limits, fused into 3D `VoxelContaminationMap` heatmaps.

## Compute, Energy & Mesh
* **Edge Compute & AI:** Industrial Edge Compute + Hailo-15 / Hailo-8L NPU (26 TOPS).
* **Energy & Docking:** Up to 6h runtime, drive-in GAPpod Ground Bay direct DC fast charging, and **<45-second** pneumatic battery swap compatibility.
* **Mesh & PQC:** B.A.T.M.A.N.-adv Layer-2 mesh (`bat0`) + NIST FIPS 203/204 Post-Quantum Cryptography.
