<div align="center">
  <h1 style="color: #10b981;">🏗️ GAP Ecosystem Architecture: Archival Index</h1>

  [![Edge AI](https://img.shields.io/badge/Edge_AI-Hailo--15%20%7C%208L_(26_TOPS)-FF4F00?style=for-the-badge&logo=linux&logoColor=white)](https://hailo.ai/)
  [![ROS 2](https://img.shields.io/badge/ROS_2-Jazzy%20%7C%20Humble-22314E?style=for-the-badge&logo=ros&logoColor=white)](https://docs.ros.org/)
  [![B.A.T.M.A.N.](https://img.shields.io/badge/Mesh-B.A.T.M.A.N.--adv_(bat0)-0099cc?style=for-the-badge)](https://www.open-mesh.org/projects/batman-adv/wiki)
  [![PQC](https://img.shields.io/badge/NIST_PQC-FIPS_203%2F204-0ea5e9?style=for-the-badge)](https://coraxcolab.com/en/tjanster/security)
</div>

This document provides a structured overview of the Corax CoLAB **Green Automated Platform (GAP)** architecture. It details the 100% on-premises orchestration engine, the 4-unit cyber-physical fleet (**GAPbot**, **GAPcrawler**, **GAPdrone**, **GAPpod**), and the post-quantum Zero-Trust B.A.T.M.A.N.-adv Layer-2 mesh topology.

<details open>
<summary><b>🏢 Architectural Alignment Across 8 Operational Domains</b></summary>
<br>
Driven by the <strong>Universal Cross-Domain Capability Matrix</strong> and decentralized <strong>Consensus-Based Bundle Algorithm (CBBA)</strong>, the architecture scales horizontally across eight domains:
<ul>
  <li><b>1. Industry 4.0 & Logistics:</b> RAMI 4.0 / AAS v3.0 digital twins (<code>AASScadaBridge</code>), OPC-UA/Modbus/EtherNet-IP/MQTT/BACnet/KNX/LoRaWAN/Matter/ISA-95, automated SAP S/4HANA PM & IBM Maximo work orders, 8 m UHF EPC Gen2 RFID.</li>
  <li><b>2. Urban Infrastructure & Smart BMS:</b> District heating substation thermal + ≥74 dB acoustic leak patrols (<code>UrbanFacilityManager</code>), Matter/Thread/Zigbee/BACnet/IP, non-chemical landscaping.</li>
  <li><b>3. Precision Agriculture:</b> 2D IDW soil moisture grids, VRA spot-spraying (up to 85% chemical reduction), YOLOv8m leaf pathology (&lt;15 ms), Bayesian GDD + NDVI yield forecasting.</li>
  <li><b>4. Search & Rescue (SAR):</b> Instant <code>bat0</code> mesh deployment, 4K RGB + 36.8°C LWIR + bioacoustic verification, 50 Hz life-critical emergency override, breadcrumb mesh relays.</li>
  <li><b>5. Defense & Humanitarian Demining (C-IED):</b> NATO STANAG 4680 (0.5–4.0 GHz SFCW GPR 35 cm + Pulse-Induction EMI), GAPdrone 5.5 kg airlift insertion, FIPS 204 signed STANAG 2982 / UNMAS export.</li>
  <li><b>6. Commercial Forestry (GAP ForestFlow):</b> EUDR 2023/1115 GeoJSON + EU TRACES SOAP (<code>traces_soap_bridge.py</code>), Biometria VIOL 3 (papiNet), StanForD 2010 XML, ESRS E4 biodiversity, 30 kg windthrow clearance.</li>
  <li><b>7. Mining, Hazmat & Remediation:</b> 10 Hz CH4/CO/H2S/O2 <code>GasDetectionEngine</code>, <code>chemotactic_gas_navigator.py</code>, XRF As/Pb/Cd spectrometry (KM/MKM), Hilbert Ultrasonic NDT, 3D <code>VoxelContaminationMap</code>.</li>
  <li><b>8. Energy Infrastructure & Microgrids:</b> GAPpod 2.4 kW dual-axis solar + 15 kWh LiFePO4 + &lt;45s swap + 1.2 kW inductive pad, HV corridor thermal/corona patrol, wind turbine NDT.</li>
</ul>
</details>

---

## 🌐 System Context: Sovereign 5-Pillar Swarm Topology

The GAP ecosystem runs **100% on-premises** (air-gapped ready) with zero mandatory cloud dependency. All four field units communicate over a kernel-level **B.A.T.M.A.N.-adv Layer-2 mesh (`bat0`)** (3.4 ms latency, resilient to 40% packet loss) encrypted with **NIST FIPS 203 (ML-KEM-768)**, **FIPS 204 (ML-DSA-65)**, and **FIPS 205 (SLH-DSA)** via native C `pqcrypto` + RFC 6238 TOTP MFA**.

```mermaid
flowchart TD
    subgraph "100% On-Premises GAP Platform"
        UI["Mission Control UI<br/>(Electron / React / Vite / 4D Twin)"]
        Core["Hybrid Core (gap.backend_core.app_factory:create_app --factory)<br/>FastAPI (main.py) + Flask (app.py)"]
        DB[("4 Isolated Schemas (SQLite 3 (WAL))<br/>gap.db | domain_telemetry.db | security_audit.db | integrity/offline_queue.db")]
        UI <--> Core
        Core <--> DB
    end

    subgraph "B.A.T.M.A.N.-adv Layer-2 Mesh (bat0) + NIST FIPS 203/204 PQC"
        Mesh(("Decentralized Mesh<br/>CBBA Task Auctioning"))
    end

    Core <-->|"PQC mTLS / MQTT"| Mesh

    subgraph "Hardware Triad + Base Station"
        Bot["GAPbot (3.8 kg, 18-DOF)<br/>Hailo 26 TOPS | CPG+PPO | STANAG 4680 GPR/EMI"]
        Crawler["GAPcrawler (18.5 kg, Tracked)<br/>30 kg 3-DOF Crane | Hilbert NDT | 10 Hz Hazmat"]
        Drone["GAPdrone (14.2 kg MTOW)<br/>5.5 kg Magnetic Winch | FAST-LIO2 | FLIR LWIR"]
        Pod["GAPpod (Off-Grid Base Station)<br/>2.4 kW Solar | 15 kWh LiFePO4 | 45s Swap | 1.2 kW Pad"]
    end

    Bot <--> Mesh
    Crawler <--> Mesh
    Drone <--> Mesh
    Pod <--> Mesh
    Drone <-->|"5.5 kg Magnetic Airlift<br/>(docking_latch_link)"| Bot
    Bot <-->|"<45s Pneumatic Swap"| Pod
    Crawler <-->|"<45s Swap / DC Dock"| Pod
    Drone <-->|"1.2 kW Inductive Pad"| Pod
```

---

## 🧠 Hybrid Backend Core & 4-Database Isolation

To minimize attack surface while maximizing real-time throughput, GAP separates transactional governance from high-frequency telemetry:
* **FastAPI (`main.py`):** Asynchronous high-frequency telemetry, ROS 2 WebBridge streaming, `patrol_endpoints.py`, and `xai_endpoints.py` (EU AI Act Explainable AI).
* **Flask (`app.py`):** Transactional RBAC (`granular_rbac.py`), JWT/2FA (`auth.py`), and cryptographic audit ledgers (`audit_manager.py`).
* **38 Core Feature Modules & 200+ Plugins:** Including 165+ AI modules, 15+ industrial protocols (`protocol_manager.py` for OPC-UA, Modbus RTU/TCP, Ethernet/IP, BACnet, MQTT), and 50+ Zero-Trust security modules (`encryption.py`, `ai_threat_detection_advanced.py`, `mqtt_command_authorizer.py`).
* **Four Isolated Databases (SQLite 3 (WAL)):**
  1. `gap.db`: Swarm state (GAPbot, GAPcrawler, GAPdrone, GAPpod), CBBA task bundles, and AAS v3.0 digital twin models.
  2. `gap_security.db`: NIST FIPS 203/204 keys, RBAC roles, JWTs, audit trails, and quantum-safe A/B OTA manifests.
  3. `technical_kb.db`: Hailo HEF / YOLOv8m weights, Gazebo Harmonic PPO RL checkpoints, StanForD 2010 templates, and STANAG 4680 dielectric libraries.
  4. `telemetry.db`: 50 Hz kinematics, 10 Hz Hazmat gas profiles, Hilbert NDT waveforms, and `bat0` mesh topology.

---

## 🔄 5-Stage Automated Aerial Airlift & Pit-Stop Loop

```mermaid
sequenceDiagram
    participant Drone as GAPdrone (14.2 kg MTOW)
    participant Bot as GAPbot (3.8 kg Hexapod)
    participant Pod as GAPpod (2.4 kW Microgrid)

    Drone->>Bot: 1. Visual Rendezvous & ±2 cm Hover (Fiducial Beacon)
    Drone->>Bot: 2. Engage 5.5 kg Electro-Permanent Magnetic Winch (docking_latch_link)
    Bot->>Drone: 3. Fold 18-DOF Legs into Aerodynamic Transport Posture
    Note over Drone,Bot: 4. Downwash-Compensated Traverse over River / Rubble / Minefield
    Drone->>Bot: 5. Soft Touchdown & Zero-Power Magnet Disengage
    Bot->>Bot: Execute STANAG 4680 GPR/EMI Sweep or VRA
    Bot->>Pod: Autonomous Ground Bay Entry (<45s Pneumatic Battery Swap)
    Drone->>Pod: Autonomous Aerial Bay Landing (1.2 kW Inductive Charging)
    Pod-->>Drone: Sync FIPS 204 Signed Logs via B.A.T.M.A.N.-adv / Starlink
```

---

## 🦅 GAPdrone: Hardware & Software Interface

The GAPdrone bridges its Companion Computer (running ROS 2 Jazzy + Hailo NPU) directly to the **Pixhawk 6X / 6C** flight controller via **MicroXRCE-DDS** over dedicated UART (`TELEM2`), eliminating legacy MAVProxy overhead.

```mermaid
sequenceDiagram
    participant Sensors as 4K Vision / FLIR LWIR / 3D LiDAR
    participant NPU as Hailo-15 / 8L NPU (26 TOPS)
    participant ROS2 as ROS 2 Jazzy Brain Node
    participant DDS as MicroXRCE-DDS Agent
    participant PX4 as Pixhawk 6X (PX4)
    participant Actuator as Magnetic Winch / Payload

    Sensors->>NPU: Raw Video / Point Cloud
    NPU->>ROS2: Inference Results (<15 ms)
    ROS2->>DDS: Publish Offboard / Actuator Command
    DDS->>PX4: RTPS / uORB Bridge
    PX4->>Actuator: Actuate 5.5 kg Magnetic Winch / Payload
```

> ⚠️ **Note:** Public ROS 2 message (`.msg`) and service (`.srv`) definitions are located in [`public_interfaces/`](./public_interfaces). Proprietary SLAM, RL policies, and cryptographic implementations reside in Corax CoLAB's private repositories.
