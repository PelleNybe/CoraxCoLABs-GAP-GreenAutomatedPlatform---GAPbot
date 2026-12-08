<div align="center">
  <img src="./assets/GAP_logotype.png" alt="Green Automated Platform (GAP)" width="60%" style="border-radius: 12px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); margin: 20px 0;"/>
</div>

<div align="center">

# Green Automated Platform (GAP)

[![Build Status](https://img.shields.io/badge/Build-Passing-brightgreen?style=for-the-badge&logo=githubactions&logoColor=white)](https://github.com/PelleNybe/gap)
[![ROS 2](https://img.shields.io/badge/ROS_2-Jazzy%20%7C%20Humble-22314E?style=for-the-badge&logo=ros&logoColor=white)](https://docs.ros.org/en/jazzy/index.html)
[![Edge AI](https://img.shields.io/badge/Edge_AI-Hailo--15%20%7C%208L%20(26_TOPS)-FF4F00?style=for-the-badge&logo=linux&logoColor=white)](https://hailo.ai/)
[![PQC](https://img.shields.io/badge/Security-NIST_FIPS_203%2F204_PQC-0ea5e9?style=for-the-badge)](https://coraxcolab.com/en/tjanster/security)
[![Mesh](https://img.shields.io/badge/Mesh-B.A.T.M.A.N.--adv_(bat0)-0099cc?style=for-the-badge)](https://www.open-mesh.org/projects/batman-adv/wiki)
[![License: Dual](https://img.shields.io/badge/License-Dual_License-blue?style=for-the-badge)](./LICENSE)

**Autonomous Swarm Robotics, Local-First Edge AI & Post-Quantum Ecosystems.**  
*Enabling a high degree of autonomy (hög grad av autonomi) for a safer society (ett säkrare samhälle).*

</div>

<br/>

## 💎 Project Philosophy: Open Core & Commercial Licensing

This repository serves as a **public 'Source-Available' architectural showcase** intended for research, integration, and education.

The **Commercial Enterprise Edition** of the Green Automated Platform (GAP) is a 100% on-premises, sovereign cyber-physical platform developed by **Corax CoLAB AB** uniting our 4-unit robotic fleet—**GAPbot**, **GAPcrawler**, **GAPdrone**, and **GAPpod**—across **8 operational domains** with zero cloud dependency.

<details open>
<summary><b>Licensing Notice</b></summary>
<br>
This project utilizes a <strong>Dual-License structure</strong>:
<ul>
  <li><strong>Proprietary Components:</strong> Core SLAM pipelines, CPG + PPO reinforcement learning policies, Zero-Trust PQC security handshakes, trained ML weights (Hailo HEF / YOLOv8m), and proprietary business logic are strictly protected under <strong>Copyright (c) 2026 Corax CoLAB AB</strong>.</li>
  <li><strong>Public Interfaces:</strong> Documentation, hardware Bills of Materials (BOMs), simulation stubs, and ROS 2 interface definitions (<code>public_interfaces</code>) in this repository are licensed under a permissive <strong>MIT License</strong>.</li>
</ul>
</details>

<br/>

<div align="center" style="background-color: #1a1a1a; padding: 20px; border-radius: 8px; border: 1px solid #333;">
  <h3>🚀 Ready for Enterprise or Defense Deployment?</h3>
  <p>Commercial entities, enterprise partners, defense integrators, and investors looking for licensing, deep-tech consulting, or pilot deployments are encouraged to contact <a href="mailto:info@coraxcolab.com">info@coraxcolab.com</a>.</p>
  <a href="mailto:info@coraxcolab.com"><img src="https://img.shields.io/badge/Contact-info@coraxcolab.com-0078D4?style=for-the-badge&logo=microsoftoutlook&logoColor=white" alt="Email Us"></a>
  <a href="https://coraxcolab.com"><img src="https://img.shields.io/badge/Website-coraxcolab.com-22314E?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Website"></a>
</div>

---

## 🌐 The 5-Pillar GAP Cyber-Physical Ecosystem

Corax CoLAB unites the **GAP (Green Automated Platform)** local-first orchestration engine with four specialized cyber-physical units operating as a single self-healing organism over a kernel-level **B.A.T.M.A.N.-adv Layer-2 mesh (`bat0`)** secured by **NIST FIPS 203 (ML-KEM-768)**, **FIPS 204 (ML-DSA-65)**, and **FIPS 205 (SLH-DSA)** via native C `pqcrypto` + RFC 6238 TOTP MFA** Post-Quantum Cryptography:

1. **GAP Platform (100% On-Premises Brain):** Hybrid FastAPI (`main.py`) + Flask (`app.py`) core (`gap.backend_core.app_factory:create_app --factory`) backed by SQLite 3 (WAL) across four isolated schemas (`gap.db`, `gap_security.db`, `technical_kb.db`, `telemetry.db`), Universal Cross-Domain Capability Matrix, decentralized CBBA task auctioning, AAS v3.0 / RAMI 4.0 digital twins with 4D Time-Slider, and ROS 2 Jazzy + Gazebo Harmonic Sim2Real.
2. **GAPbot (18-DOF Bionic Hexapod):** 3.8 kg agile walker (4.5 kg payload, IP67) with 50 Hz CPG + PPO reinforcement learning gait, Split-Belly invertible kinematics, Raspberry Pi 5 + Hailo-15/8L NPU (26 TOPS, <15 ms), NATO STANAG 4680 SFCW GPR + EMI demining head, VRA/soil probes, and dorsal magnetic airlift latch (`docking_latch_link`).
3. **GAPcrawler (18.5 kg Tracked Heavy Manipulator):** Dual caterpillar tracks with regenerative braking (0.18 m clearance, 6h runtime), 3-DOF hydraulic/electric crane arm (30.0 kg lift, 0.95 m reach), Ultrasonic Pulse-Echo NDT (`UltrasonicNDTEngine`), 10 Hz `GasDetectionEngine` (CH4/CO/H2S/O2) + `chemotactic_gas_navigator.py`, XRF heavy metal spectrometer (As/Pb/Cd vs EPA KM/MKM), and `VoxelContaminationMap`.
4. **GAPdrone (14.2 kg MTOW Heavy-Lift UAV):** Quadrotor (12 km range, 14 m/s wind rating, 300 m AGL) with Pixhawk 6X + MicroXRCE-DDS, 5.5 kg Electro-Permanent Magnetic Airlift Winch, Corax Vision 4K RGB + FLIR radiometric LWIR thermal + 5-band multispectral (NDVI/NDRE/VARI/GLI), FAST-LIO2 3D LiDAR SLAM (Ouster OS0 / Livox Mid-360), and 1.2 kW wireless inductive charging.
5. **GAPpod (Autonomous Off-Grid Base Station & Microgrid):** IP67 field microgrid with 2.4 kW dual-axis astronomical sun-tracking bifacial solar array, 15 kWh LiFePO4 buffer (>6,000 cycles), 1.2 kW Qi/WPC resonant inductive drone landing bay, drive-in ground bay, 6-cartridge **<45-second pneumatic battery swap carousel**, ultrasonic anemometer (14 m/s flight interlock), B.A.T.M.A.N.-adv mast, and Starlink edge gateway.

### Hardware Triad & GAPpod Technical Specifications

| Parameter | GAPbot (Hexapod) | GAPcrawler (Tracked) | GAPdrone (UAV) | GAPpod (Base Station) |
| :--- | :--- | :--- | :--- | :--- |
| **Primary Role** | Agile C-IED Demining, Agritech VRA & Micro-Terrain Inspection | Heavy Manipulation (30 kg), Hazmat Plume Tracing & Ultrasonic NDT | 3D Canopy SLAM, Multispectral/Thermal Recon & 5.5 kg Airlift | Off-Grid Solar Microgrid, 45s Battery Swap & 1.2 kW Inductive Hub |
| **Mass / MTOW** | 3.8 kg (H: 0.22 m, Ø: 0.62 m) | 18.5 kg (Clearance: 0.18 m) | 14.2 kg MTOW | Modular IP67 Field Enclosure |
| **Payload / Lift** | 4.5 kg Mission Payload | 30.0 kg Crane Lift (0.95 m Reach) | 5.5 kg Magnetic Winch Lift | 6-Slot Battery Carousel + Dual UAV Deck |
| **Locomotion / Actuation** | 18-DOF (6×3-DOF), 50 Hz CPG + PPO RL, 0.65 m/s, Split-Belly | Dual Tracks + Regenerative Braking + 3-DOF Crane Arm | Quadrotor (150 rad/s Props), 12 km Range, 14 m/s Wind, 300 m AGL | Dual-Axis Astronomical Solar Tracker + Pneumatic Swap Gantry |
| **Edge Compute & AI** | RPi 5 (8GB) + Hailo-15/8L NPU (26 TOPS) | Industrial Edge Compute + Hailo-15/8L NPU (26 TOPS) | Pixhawk 6X + Companion Computer + Hailo NPU (ROS 2 Jazzy) | On-Premises Fleet Edge Server + Starlink & B.A.T.M.A.N.-adv Mast |
| **Specialized Sensors** | STANAG 4680 SFCW GPR (0.5–4.0 GHz, 35 cm) + EMI, 360° LiDAR, Soil Probes | Ultrasonic Pulse-Echo NDT, 10 Hz CH4/CO/H2S/O2, XRF As/Pb/Cd | FAST-LIO2 3D LiDAR, 4K Corax Vision, FLIR LWIR Thermal, NDVI/NDRE | Ultrasonic Anemometer, Barometric/Rain Interlock, BMS Telemetry |
| **Energy & Charging** | Dual Hot-Swap 4S LiFePO4/Li-Ion + Dorsal MPPT (`solar_seek.py`) | Up to 6h Runtime + Direct DC Contact Charging | 1.2 kW Resonant Wireless Inductive Charging on GAPpod | 2.4 kW Bifacial Solar + 15 kWh LiFePO4 + <45s Swap Carousel |

---

## 🏛️ 8 Operational Domains & Universal Capability Matrix

GAP eliminates rigid industry silos. Every incoming mission is decomposed into physical and sensory capability requirements and auctioned in real time via our decentralized **Consensus-Based Bundle Algorithm (CBBA)** to whichever unit holds the highest capability score:

1. **🏭 Industry 4.0, Smart Warehousing & Logistics:** RAMI 4.0 / Asset Administration Shell (AAS v3.0) digital twins via `AASScadaBridge` (OPC-UA, Modbus TCP/RTU, EtherNet/IP, MQTT 5.0, BACnet/IP, KNXnet/IP, LoRaWAN 1.1, Matter 1.3, ISA-95/AAS), automated SAP S/4HANA PM & IBM Maximo work orders from 3-axis FFT vibration/thermal SHM, GPS-denied LiDAR SLAM, and 8 m UHF EPC Gen2 RFID inventory.
2. **🌉 Urban Infrastructure, Smart BMS & Facilities:** District heating substation patrol (`UrbanFacilityManager`) with radiometric LWIR thermal + ≥74 dB ultrasonic steam leak detection, emergency valve shutoff, Matter/Thread/Zigbee/BACnet/IP BMS bridge, and precision non-chemical urban park landscaping (`LandscapingOrchestrator`).
3. **🌾 Precision Agriculture & Smart Farming:** 2D IDW soil moisture grid mapping (`SoilMoistureGridMapper`), Variable-Rate Application (`VariableRateApplicationEngine`) with drought throttling and velocity-adaptive PWM spot-spraying (up to 85% agrochemical reduction), YOLOv8m leaf pathology (<15 ms), and Bayesian GDD + NDVI yield forecasting (`CropYieldForecaster`).
4. **🚨 Search & Rescue (SAR) & Disaster Response:** Instant off-grid B.A.T.M.A.N.-adv (`bat0`) deployment, multimodal 4K RGB + 36.8°C radiometric LWIR + bioacoustic survivor verification, **50 Hz life-critical emergency override**, dynamic CBBA rescue re-tasking (GAPdrone spotlight + GAPcrawler 30 kg rubble lift), and subsurface breadcrumb mesh relays.
5. **🛡️ Defense & Humanitarian Demining (C-IED):** NATO STANAG 4680 dual-sensor SFCW GPR (0.5–4.0 GHz, 35 cm depth for PMN-2, VS-50, PFM-1) + Pulse-Induction EMI coil, GAPdrone 5.5 kg magnetic winch airlift insertion, `mine_marker_link` physical marker dispenser, and FIPS 204 signed STANAG 2982 / UNMAS IMSMA hazard polygons.
6. **🌲 Commercial Forestry (GAP ForestFlow):** EUDR 2023/1115 first-mile RTK GeoJSON polygons & automated EU TRACES NT SOAP submission (`traces_soap_bridge.py`), StanForD 2010 XML (`ProductInstruction`, `HarvestedProduction`) for Komatsu/Ponsse/John Deere, Biometria VIOL 3 timber scaling, spruce bark beetle (*Ips typographus*) NDRE/bioacoustic AI, ESRS E4 biodiversity indexing, and GAPcrawler 30 kg windthrow clearance.
7. **⛏️ Mining, Hazmat & Chemical Remediation:** 10 Hz `GasDetectionEngine` (CH4 % LEL, CO, H2S IDLH, O2) + `chemotactic_gas_navigator.py`, in-situ XRF heavy metal spectrometry (As, Pb, Cd vs Swedish EPA KM/MKM), `UltrasonicNDTEngine` Hilbert envelope A-scan for rock bolts & pipelines, and 3D `VoxelContaminationMap` heatmaps.
8. **⚡ Energy Infrastructure & Off-Grid Microgrids:** 24/7 off-grid autonomy anchored by GAPpod (2.4 kW solar, 15 kWh LiFePO4, <45s swap, 1.2 kW inductive pad), HV transmission corridor LWIR thermal & corona patrol, and wind turbine / substation NDT.

---

## 🔄 5-Stage Multi-Modal Swarm & Airlift Loop

```mermaid
flowchart LR
    S1["1. Aerial Recon & Canopy SLAM<br/>(GAPdrone: FAST-LIO2, NDVI, LWIR)"] --> S2["2. Edge AI & CBBA Auction<br/>(Hailo 26 TOPS <15ms, P2P Bidding)"]
    S2 --> S3["3. Magnetic Winch Airlift<br/>(GAPdrone 5.5 kg Winch -> GAPbot)"]
    S3 --> S4["4. Ground Intervention<br/>(GAPbot C-IED/VRA & GAPcrawler 30 kg NDT)"]
    S4 --> S5["5. GAPpod 45s Pit-Stop & PQC<br/>(45s Swap, 1.2 kW Pad, FIPS 204 Sync)"]
    S5 --> S1
```

<div align="center" style="border-radius: 12px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); overflow: hidden; margin: 20px 0;">
  <img src="./assets/GAPbot_and_GAPdrone_forest.webp" alt="GAPbot and GAPdrone in the forest" style="width: 100%; display: block;" />
  <p><i>GAPbot and GAPdrone operating synergistically in a forest environment.</i></p>
</div>

<div align="center" style="border-radius: 12px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); overflow: hidden; margin: 20px 0;">
  <img src="./assets/hero-gapbot.png" alt="GAPbot in action" style="width: 100%; display: block;" />
  <p><i>GAPbot (18-DOF bionic hexapod) surveying unstructured biological terrain.</i></p>
</div>

<div align="center" style="border-radius: 12px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); overflow: hidden; margin: 20px 0;">
  <img src="./assets/GAPdrone_swarm.webp" alt="GAPdrone Swarm" style="width: 100%; display: block;" />
  <p><i>GAPdrone swarm coordinating via B.A.T.M.A.N.-adv Layer-2 mesh network.</i></p>
</div>

<div align="center" style="border-radius: 12px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); overflow: hidden; margin: 20px 0;">
  <img src="https://coraxcolab.com/images/GAPbot_photos/industrial-gapbot-catwalk-reaching-side-view.webp" alt="GAPcrawler" style="width: 100%; display: block;" />
  <p><i>Heavy-duty edge intervention and industrial manipulation in rugged environments.</i></p>
</div>

<div align="center" style="border-radius: 12px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); overflow: hidden; margin: 20px 0;">
  <img src="./assets/dashboard-preview.png" alt="GAP Mission Control Dashboard" style="width: 100%; display: block;" />
  <p><i>The React/Vite/Electron Mission Control dashboard displaying live telemetry and 3D digital twin visualization.</i></p>
</div>

---

## ⚡ Edge AI Benchmarks & Hardware Critical Notes

| Metric | GAP Edge Inference (RPi 5 + Hailo-8L/15) | Standard Cloud Robotics (Cloud T4 GPU) |
| :--- | :--- | :--- |
| **Inference Performance** | **35 FPS (YOLOv8m)**, 26 TOPS | Network-bound (20–30 FPS) |
| **Power Draw** | **2.5 Watts** | 70W – 250W+ (Data Center GPU) |
| **Latency** | **8 ms (<15 ms end-to-end)** | 80 ms – 200 ms+ |
| **Connectivity & TCO** | **100% Offline**, up to **80% energy reduction** | Requires continuous high-bandwidth uplink |

> **Hardware Critical Note:** To prevent system brownouts during intensive Hailo-8/15 NPU inference spikes, the Raspberry Pi 5 **MUST** use a dedicated 5V/5A BEC and have `usb_max_current_enable=1` set in `/boot/firmware/config.txt`.

---

## 🛡️ Quality Assurance, Security & 2026 Regulatory Readiness

* **Master System Audit 2026:** Technical due diligence resulting in a **1.245 MSEK IP Valuation** (830h @ 1,500 SEK/h), verifying hardware-software parity, DVC reproducibility, and [Inclusive Design Guidelines](./INCLUSIVE_DESIGN_GUIDELINES.md).
* **Post-Quantum Zero-Trust Security:** Kernel-level B.A.T.M.A.N.-adv Layer-2 mesh (`bat0`, 3.4 ms latency, up to 40% packet loss recovery) secured by **NIST FIPS 203 (ML-KEM-768)**, **FIPS 204 (ML-DSA-65)**, and **FIPS 205 (SLH-DSA)** via native C `pqcrypto` + RFC 6238 TOTP MFA** via `liboqs-python`, Quantum-Safe A/B OTA bootloaders, `granular_rbac.py`, `mqtt_command_authorizer.py`, and `ai_threat_detection_advanced.py`.
* **EU AI Act & Functional Safety:** Transparent decision-making via `xai_endpoints.py`, deterministic GSL LLM-to-motor safety translation, **ISO 13849-1 Performance Level d (PL d)** E-stops, and **ISO 10218** / EU Machinery Regulation (EU 2023/1230) compliance.
* **Compliance-as-Code:**
  * **EUDR 2023/1115 & EU TRACES NT:** Automated GeoJSON validation (`eudr_validator.py`) & SOAP DDS submission (`traces_soap_bridge.py`).
  * **Swedish Forestry:** Biometria VIOL 3 (papiNet) & StanForD 2010 XML (`ProductInstruction`, `HarvestedProduction`).
  * **EU Data Act (Article 36):** `Terminatable` multisig smart contract kill switches.
  * **Digital Battery Passport (DBP):** `DIN DKE SPEC 99100` JSON-LD / AAS Submodel continuous SOH & cycle tracking.
  * **CSRD / ESRS E1 & E4:** Automated iXBRL sustainability reporting & `biodiversity_index_generator.py`.
  * **EU Cyber Resilience Act (CRA):** Live CycloneDX 1.6 SBOM generation (`/api/compliance/sbom`).

---

## 🔬 Technical Showcases & Public Interfaces

Explore the architectural stubs, BOMs, and ROS 2 interfaces in this repository:
* [`public_interfaces/`](./public_interfaces): `ament_cmake` ROS 2 package (`AIInferenceResult.msg`, `CiedDetection.msg`, `SwarmCapabilityBid.msg`, `HazmatTelemetry.msg`, `MicrogridStatus.msg`, `AirliftCommand.srv`, `PayloadDrop.srv`, `BatterySwapRequest.srv`).
* [`gapbot_cied_kinematics/`](./gapbot_cied_kinematics): 18-DOF Split-Belly kinematics, NATO STANAG 4680 C-IED GPR/EMI, and 5-stage aerial airlift interface stubs & tests.
* [`gapcrawler_ndt_hazmat/`](./gapcrawler_ndt_hazmat): 30 kg 3-DOF crane envelope, 10 Hz multi-gas Hazmat, Swedish EPA KM/MKM spectrometry, and Ultrasonic NDT stubs & tests.
* [`gappod_microgrid/`](./gappod_microgrid): 2.4 kW solar microgrid, `<45s` 6-slot pneumatic battery swap carousel, 1.2 kW inductive pad, and 14 m/s flight interlock stubs & tests.
* [`gapdrone_edge_ai/`](./gapdrone_edge_ai): Hailo NPU airborne inference pipeline & unit tests.
* [`gap_zero_trust/`](./gap_zero_trust): Zero-Trust PQC handshake showcase & unit tests.
* [`src/gap_mesh_comm/`](./src/gap_mesh_comm): 4-unit ROS 2 B.A.T.M.A.N.-adv swarm communicator & CBBA capability matcher.
* [`mission-control/`](./mission-control): React/Vite/Three.js Mission Control dashboard with 4-unit `SwarmFleet` & interactive CBBA Capability Matcher.
* [`simulation_stubs/`](./simulation_stubs): Gazebo Harmonic world (`gap_forest_world.sdf`) and 4-unit swarm bringup (`gap_swarm_bringup.launch.py`).
* [`hardware/`](./hardware): Bills of Materials for `gapbot`, `gapcrawler`, `gapdrone`, and `gappod`.
* [`docs/`](./docs): Platform architecture, hardware specs, AI & vision, 8 operational domains, and `llms.txt`.

---

## 👨‍💻 Meet the Developer

<div align="center">
<img src="./assets/coraxcolabloggarund.png" alt="Corax CoLAB Logo" width="180" style="margin-bottom: 15px;" />

### **Pelle Nyberg**
**Deep Tech Developer | AI & Robotics Innovator | Master Gardener**

[![GitHub](https://img.shields.io/badge/GitHub-PelleNybe-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/PelleNybe)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Pelle_Nyberg-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/pellenyberg/)
[![Portfolio](https://img.shields.io/badge/Portfolio-pellenybe.github.io-FF5722?style=for-the-badge&logo=dev.to&logoColor=white)](https://pellenybe.github.io)
[![CryptoP](https://img.shields.io/badge/CryptoP-Project-8A2BE2?style=for-the-badge&logo=bitcoin&logoColor=white)](https://cryptop.coraxcolab.com)
[![Corax CoLAB](https://img.shields.io/badge/Company-coraxcolab.com-22314E?style=for-the-badge&logo=googlechrome&logoColor=white)](https://coraxcolab.com)

</div>

<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=129532&height=120&section=footer" width="100%"/>
</div>
