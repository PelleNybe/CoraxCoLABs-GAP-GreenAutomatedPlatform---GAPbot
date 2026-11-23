# GAPbot — Bill of Materials (BOM)

**GAPbot** (`GAPBOT_HEXAPOD_18DOF`) is a 3.8 kg, IP67-rated 18-DOF bionic hexapod (standing height: 0.22 m, footprint Ø: 0.62 m, 4.5 kg mission payload, 0.65 m/s max velocity) engineered for zero-compaction locomotion across forests, rubble, agricultural fields, and active minefields.

## Compute & Edge AI
* **Main Compute:** Raspberry Pi 5 (8GB/16GB RAM) running `robot_core.py`, `EdgeSystemWatchdog`, and ROS 2 Jazzy Jalisco.
* **AI Accelerator:** Hailo-15 / Hailo-8L NPU (26 TOPS via PCIe M.2 HAT+, <15 ms inference at 2.5W).
* **Storage:** Industrial NVMe SSD (1TB via PCIe) — zero SD cards.
* **Power Regulation:** Dedicated 5V/5A BEC with `usb_max_current_enable=1`.

## Locomotion & Safety
* **Actuators:** 18× High-Torque Metal-Gear Serial Bus Actuators (6 legs × 3-DOF coxa/femur/tibia) with real-time current/temperature feedback.
* **Kinematics:** 50 Hz Central Pattern Generator (CPG) + residual PPO RL (Gazebo Harmonic Sim2Real) with **Split-Belly** upside-down inversion recovery.
* **Functional Safety:** ISO 13849-1 Performance Level d (PL d) E-stop & ISO 10218 compliant GSL deterministic motion limits.

## Specialized Payloads & Sensors
* **C-IED Demining Head (NATO STANAG 4680):** 0.5–4.0 GHz Stepped-Frequency Continuous-Wave (SFCW) GPR (35 cm depth for PMN-2, VS-50, PFM-1) + Pulse-Induction EMI coil + `mine_marker_link` physical marker dispenser.
* **Perception Suite:** 360° 2D/3D LiDAR SLAM, Corax Vision Stereo Camera, 6-Axis IMU, Bioacoustic Array, RTK-GPS.
* **Agritech & Logistics Toolheads:** Soil moisture/pH/NPK probes, velocity-adaptive PWM VRA spot-sprayer, 8 m UHF EPC Gen2 RFID reader.

## Airlift, Power & Mesh
* **Aerial Airlift Latch:** Dorsal ferromagnetic grapple target (`docking_latch_link`) for GAPdrone's 5.5 kg Electro-Permanent Magnetic Winch.
* **Energy System:** Dual hot-swappable 4S LiFePO4/Li-Ion packs + dorsal MPPT solar arrays (`solar_seek.py` Sun Bathing Mode) + <45s GAPpod pneumatic swap.
* **Mesh & PQC:** B.A.T.M.A.N.-adv Layer-2 mesh (`bat0`) + NIST FIPS 203 (ML-KEM-768) & FIPS 204 (ML-DSA-65).
