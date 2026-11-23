# 📋 GAP Ecosystem Bill of Materials (BOM)

This document summarizes the baseline hardware components across the **4-unit GAP cyber-physical fleet** (**GAPbot**, **GAPcrawler**, **GAPdrone**, and **GAPpod**). Detailed unit-level BOMs are available in [`hardware/`](./hardware).

---

## 1. GAPbot — 18-DOF Bionic Hexapod (3.8 kg, 4.5 kg Payload, IP67)

| Subsystem | Component | Specification / Purpose |
| :--- | :--- | :--- |
| **Compute & AI** | Raspberry Pi 5 (8/16 GB) + Hailo-15 / Hailo-8L NPU | 26 TOPS Edge AI (<15 ms YOLOv8m, GPR, bioacoustics) + NVMe SSD |
| **Locomotion** | 18× Metal-Gear Serial Bus Actuators (6×3-DOF) | 50 Hz CPG + PPO RL gait, 0.65 m/s, Split-Belly invertible kinematics |
| **Demining (C-IED)** | STANAG 4680 SFCW GPR (0.5–4.0 GHz) + Pulse-Induction EMI | 35 cm subsurface detection (PMN-2, VS-50, PFM-1) + `mine_marker_link` |
| **Perception** | 360° 2D/3D LiDAR + Corax Vision Stereo + 6-Axis IMU | GPS-denied SLAM (`map_points.json`), acoustic array, soil probes |
| **Airlift & Power** | Dorsal `docking_latch_link` + Dual Hot-Swap 4S LiFePO4/Li-Ion | GAPdrone 5.5 kg winch target + dorsal MPPT (`solar_seek.py`) + <45s swap |

*Full breakdown: [`hardware/gapbot/bom.md`](./hardware/gapbot/bom.md)*

---

## 2. GAPcrawler — Heavy-Duty Tracked Mobile Manipulator (18.5 kg)

| Subsystem | Component | Specification / Purpose |
| :--- | :--- | :--- |
| **Drivetrain** | Dual Continuous Rubber Caterpillar Tracks | Brushless gear motors + regenerative braking, 0.18 m clearance, 6h runtime |
| **Manipulation** | 3-DOF Hydraulic/Electric Crane Arm + Parallel Claw | 30.0 kg max lift capacity, 0.95 m reach (windthrow logs, rubble, valves) |
| **NDT Diagnostics** | Contact Ultrasonic Pulse-Echo Transducer | `UltrasonicNDTEngine` Hilbert envelope A-scan for pipelines & rock bolts |
| **Hazmat & Soil** | 10 Hz Multi-Gas Array + XRF/Optical Spectrometer | CH4 (% LEL), CO, H2S (IDLH), O2 + As/Pb/Cd vs Swedish EPA KM/MKM |
| **Compute & Mesh** | Industrial Edge Compute + Hailo-15/8L NPU (26 TOPS) | B.A.T.M.A.N.-adv `bat0` mesh, NIST FIPS 203/204 PQC, GAPpod DC dock |

*Full breakdown: [`hardware/gapcrawler/bom.md`](./hardware/gapcrawler/bom.md)*

---

## 3. GAPdrone — Heavy-Lift Aerial Scout & Winch Carrier (14.2 kg MTOW)

| Subsystem | Component | Specification / Purpose |
| :--- | :--- | :--- |
| **Airframe & FCU** | Heavy-Lift Quadrotor + Pixhawk 6X (PX4) | 150 rad/s carbon props, 12 km range, 14 m/s wind rating, 300 m AGL |
| **Airlift Winch** | 5.5 kg Electro-Permanent Magnetic Winch | Fail-safe zero-power magnetic retention for 5-stage GAPbot airlift |
| **Compute & AI** | Companion Computer (RPi 5) + Hailo-15/8L NPU | ROS 2 Jazzy via MicroXRCE-DDS (UART TELEM2), dedicated 5V/5A BEC |
| **SLAM & Optics** | Ouster OS0 / Livox Mid-360 + Corax Vision 4K + FLIR LWIR | FAST-LIO2 under-canopy SLAM, 36.8°C SAR thermal, 5-band NDVI/NDRE |
| **Recharging** | 1.2 kW Resonant Wireless Inductive Receiver | Autonomous landing & weather-interlocked charging on GAPpod Aerial Bay |

*Full breakdown: [`hardware/gapdrone/bom.md`](./hardware/gapdrone/bom.md)*

---

## 4. GAPpod — Autonomous Off-Grid Base Station & Microgrid (IP67)

| Subsystem | Component | Specification / Purpose |
| :--- | :--- | :--- |
| **Solar Microgrid** | 2.4 kW Dual-Axis Astronomical Sun-Tracking Bifacial Array | MPPT solar harvesting + 15 kWh LiFePO4 buffer (>6,000 cycles to 80% DoD) |
| **Battery Swap** | 6-Cartridge Pneumatic Revolver Magazine & Cartesian Gantry | Extracts depleted packs and locks 100% charged packs in **<45 seconds** |
| **Docking Bays** | Top Dual Aerial Bay (1.2 kW Qi/WPC) + Drive-In Ground Bay | Optical beacon + centering cones for UAV; brass DC contact pins for UGVs |
| **Comms & Safety** | High-Gain B.A.T.M.A.N.-adv Mast + Starlink + Ultrasonic Weather | 14 m/s flight cutoff interlock, on-premises SQLite WAL / PostgreSQL server |

*Full breakdown: [`hardware/gappod/bom.md`](./hardware/gappod/bom.md)*
