# 🌐 Platform Architecture: 100% On-Premises, Local-First & Post-Quantum

<div align="center">
  <img src="../assets/coraxcolabloggarund.png" alt="Corax CoLAB Logo" width="100" />
</div>

The **Green Automated Platform (GAP)** is built on a sovereign, **100% on-premises, local-first** architecture engineered for air-gapped defense, critical infrastructure, and remote biological environments with zero cloud dependency.

<img src="../assets/dashboard-preview.png" alt="Mission Control Dashboard Preview" width="100%" />

## 1. Hybrid Backend Core & 4-Database Isolation

GAP is unified via `gap.backend_core.app_factory:create_app --factory` with over 153 API endpoint files, combining:
* **FastAPI (`main.py`):** High-frequency asynchronous telemetry, ROS 2 WebBridge streaming, `patrol_endpoints.py`, and `xai_endpoints.py` (EU AI Act Explainable AI).
* **Flask (`app.py`):** Transactional RBAC governance (`granular_rbac.py`), JWT/2FA (`auth.py`), and cryptographic audit logging (`audit_manager.py`).
* **38 Core Feature Modules & 200+ Plugins:** Including 165+ AI modules, 15+ industrial protocols (`protocol_manager.py` for OPC-UA / AAS v3.0, Modbus RTU/TCP, Ethernet/IP, BACnet, MQTT), and 50+ Zero-Trust security modules.

GAP runs out-of-the-box on thread-pooled local **SQLite in Write-Ahead Logging (WAL) mode** or scales to isolated **SQLite 3 (WAL)** schemas across four isolated schemas:
1. **`gap.db`:** Swarm state (GAPbot, GAPcrawler, GAPdrone, GAPpod), CBBA task bundles, and AAS v3.0 / RAMI 4.0 digital twin models.
2. **`gap_security.db`:** NIST FIPS 203 (ML-KEM-768) keys, FIPS 204 (ML-DSA-65 / Falcon-512) signatures, RBAC roles, and quantum-safe A/B OTA bootloader manifests.
3. **`technical_kb.db`:** Hailo HEF / YOLOv8m weights, Gazebo Harmonic PPO RL checkpoints, StanForD 2010 templates, and STANAG 4680 dielectric libraries.
4. **`telemetry.db`:** High-throughput time-series store for 50 Hz kinematics, 10 Hz Hazmat gas profiles, Hilbert NDT waveforms, and `bat0` mesh topology.

## 2. Decentralized Swarm Mesh (`bat0`) & CBBA Task Auctioning

* **B.A.T.M.A.N.-adv Layer-2 Mesh (`bat0`):** Kernel-level ad-hoc mesh operating below the IP layer (3.4 ms latency, seamless recovery from up to 40% packet loss, zero master node).
* **Universal Cross-Domain Capability Matrix & CBBA:** Every incoming mission is decomposed into physical and sensory capability requirements and auctioned in real time (<14.8 ms) via the decentralized **Consensus-Based Bundle Algorithm (CBBA)** across **GAPbot**, **GAPcrawler**, **GAPdrone**, and **GAPpod**.

## 3. Post-Quantum Zero-Trust Security & Compliance-as-Code

* **NIST FIPS 203 & 204 PQC:** ML-KEM-768 key encapsulation and ML-DSA-65 / Falcon-512 digital signatures via `liboqs-python` (`encryption.py`), protecting against "Harvest Now, Decrypt Later" attacks.
* **EU Data Act (Article 36):** `Terminatable` smart contract base class with multisignature `terminate()` kill switches.
* **Digital Battery Passport (DBP):** `DIN DKE SPEC 99100` JSON-LD / AAS Submodel continuous State of Health (SOH) and cycle tracking.
* **EUDR 2023/1115 & EU TRACES NT:** `eudr_validator.py` and `traces_soap_bridge.py` for automated Due Diligence Statements (DDS), plus **StanForD 2010 XML** and **Biometria VIOL 3** (papiNet).
* **CSRD / ESRS E1 & E4:** Automated iXBRL sustainability reporting and `biodiversity_index_generator.py`.
* **EU Cyber Resilience Act (CRA) & Functional Safety:** Live CycloneDX 1.6 SBOM (`/api/compliance/sbom`) and ISO 13849-1 Performance Level d (PL d) E-stops.

## 4. Mission Control & 4D Digital Twin Time-Slider

The Mission Control Desktop UI (Electron / React / Vite / Three.js) provides:
* **4D Digital Twin Time-Slider:** "DVR for Operations" allowing operators to rewind and fast-forward historical robot states, sensor streams, and CBBA decisions.
* **Live Telemetry & Diagnostics:** Battery SOH, PQC latency, `bat0` mesh topology, and structural integrity (`Telemetry.tsx`).
* **3D LiDAR & Voxel Heatmaps:** Real-time point clouds (`LidarMap.tsx`) and 3D `VoxelContaminationMap` overlays.
* **Edge Vision Stream:** Live camera feeds with <15 ms Hailo NPU bounding boxes (`VisionStream.tsx`).
