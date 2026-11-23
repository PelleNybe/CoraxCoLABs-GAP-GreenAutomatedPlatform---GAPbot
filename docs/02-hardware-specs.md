# ⚙️ Hardware Specifications: The 4-Unit GAP Fleet

<div align="center">
  <img src="../assets/gap-logo.jpg" alt="GAP Logo" width="150" style="border-radius: 15px;" />
</div>

The GAP ecosystem unites four specialized cyber-physical units—**GAPbot**, **GAPcrawler**, **GAPdrone**, and **GAPpod**—built on modular, repairable industrial hardware ("Right to Repair") with **26 TOPS Hailo-15/8L Edge AI** and **IP67** environmental protection.

## Fleet Comparison Matrix

| Parameter | GAPbot (Hexapod) | GAPcrawler (Tracked) | GAPdrone (UAV) | GAPpod (Base Station) |
| :--- | :--- | :--- | :--- | :--- |
| **Primary Role** | Agile C-IED Demining, Agritech VRA & Micro-Terrain Inspection | Heavy Manipulation (30 kg), Hazmat Plume Tracing & Ultrasonic NDT | 3D Canopy SLAM, Multispectral/Thermal Recon & 5.5 kg Airlift | Off-Grid Solar Microgrid, 45s Battery Swap & 1.2 kW Inductive Hub |
| **Mass / MTOW** | 3.8 kg (H: 0.22 m, Ø: 0.62 m) | 18.5 kg (Clearance: 0.18 m) | 14.2 kg MTOW | Modular IP67 Field Enclosure |
| **Payload / Lift** | 4.5 kg Mission Payload | 30.0 kg Crane Lift (0.95 m Reach) | 5.5 kg Magnetic Winch Lift | 6-Slot Battery Carousel + Dual UAV Deck |
| **Locomotion / Actuation** | 18-DOF (6×3-DOF), 50 Hz CPG + PPO RL, 0.65 m/s, Split-Belly | Dual Tracks + Regenerative Braking + 3-DOF Crane Arm | Quadrotor (150 rad/s Props), 12 km Range, 14 m/s Wind, 300 m AGL | Dual-Axis Astronomical Solar Tracker + Pneumatic Swap Gantry |
| **Edge Compute & AI** | RPi 5 (8GB) + Hailo-15/8L NPU (26 TOPS) | Industrial Edge Compute + Hailo-15/8L NPU (26 TOPS) | Pixhawk 6X + Companion Computer + Hailo NPU (ROS 2 Jazzy) | On-Premises Fleet Edge Server + Starlink & B.A.T.M.A.N.-adv Mast |
| **Specialized Sensors** | STANAG 4680 SFCW GPR (0.5–4.0 GHz, 35 cm) + EMI, 360° LiDAR | Ultrasonic Pulse-Echo NDT, 10 Hz CH4/CO/H2S/O2, XRF As/Pb/Cd | FAST-LIO2 3D LiDAR, 4K Corax Vision, FLIR LWIR Thermal, NDVI/NDRE | Ultrasonic Anemometer, Barometric/Rain Interlock, BMS Telemetry |
| **Energy & Charging** | Dual Hot-Swap 4S LiFePO4/Li-Ion + Dorsal MPPT (`solar_seek.py`) | Up to 6h Runtime + Direct DC Contact Charging | 1.2 kW Resonant Wireless Inductive Charging on GAPpod | 2.4 kW Bifacial Solar + 15 kWh LiFePO4 + <45s Swap Carousel |

---

## 1. GAPbot: 18-DOF Bionic Hexapod
* **Kinematics:** 6 × 3-DOF legs (coxa, femur, tibia) driven by a 50 Hz Central Pattern Generator (CPG) + residual PPO RL policy trained in Gazebo Harmonic. **Split-Belly** invertible chassis continues operating if overturned.
* **C-IED Demining:** Articulated front head fusing 0.5–4.0 GHz SFCW GPR (35 cm depth for PMN-2, VS-50, PFM-1) + Pulse-Induction EMI coil + `mine_marker_link` physical marker dispenser.
* **Aerial Integration:** Dorsal ferromagnetic grapple target (`docking_latch_link`) for GAPdrone's 5.5 kg magnetic airlift winch.
* **Energy:** Dual hot-swappable 4S packs, dorsal MPPT (`solar_seek.py` Sun Bathing Mode), and <45s GAPpod swap.

## 2. GAPcrawler: 18.5 kg Tracked Heavy Manipulator
* **Drivetrain:** Dual continuous rubber caterpillar tracks with brushless gear motors and regenerative braking (0.18 m clearance, up to 6h runtime).
* **Manipulation:** 3-DOF hydraulic/electric crane arm (30.0 kg lift capacity, 0.95 m reach) with parallel high-grip claw.
* **NDT & Hazmat:** `UltrasonicNDTEngine` (contact pulse-echo A-scan with Hilbert envelope crack/corrosion analysis), 10 Hz `GasDetectionEngine` (CH4 % LEL, CO, H2S IDLH, O2) + `chemotactic_gas_navigator.py`, in-situ XRF `SpectrometryEngine` (As, Pb, Cd vs Swedish EPA KM/MKM), and 3D `VoxelContaminationMap`.

## 3. GAPdrone: 14.2 kg MTOW Heavy-Lift UAV
* **Flight Stack:** Pixhawk 6X + ROS 2 Jazzy over MicroXRCE-DDS (`TELEM2` UART), 150 rad/s carbon props, 12 km radius, 14 m/s wind tolerance, 300 m AGL ceiling.
* **5.5 kg Electro-Permanent Magnetic Airlift Winch:** Executes the 5-stage autonomous airlift protocol (visual rendezvous ±2 cm, zero-power magnetic latch, downwash-compensated lift, obstacle/minefield traverse, soft touchdown release).
* **Sensing:** FAST-LIO2 3D LiDAR SLAM (Ouster OS0 / Livox Mid-360), Corax Vision 4K RGB + FLIR radiometric LWIR thermal (36.8°C SAR) + 5-band multispectral (NDVI, NDRE, VARI, GLI).

## 4. GAPpod: Autonomous Off-Grid Base Station & Microgrid
* **Power Generation & Storage:** 2.4 kW dual-axis astronomical sun-tracking bifacial solar array + MPPT + 15 kWh LiFePO4 buffer (>6,000 cycles to 80% DoD).
* **Rapid Turnaround:** 6-cartridge pneumatic revolver magazine and Cartesian gantry swapping GAPbot/GAPcrawler batteries in **<45 seconds**; top dual Aerial Bay with **1.2 kW Qi/WPC resonant wireless inductive charging** for GAPdrone; enclosed drive-in Ground Bay with brass DC pins.
* **Safety & Backhaul:** Ultrasonic anemometer (14 m/s flight cutoff interlock), high-gain B.A.T.M.A.N.-adv mast, and Starlink edge gateway.
