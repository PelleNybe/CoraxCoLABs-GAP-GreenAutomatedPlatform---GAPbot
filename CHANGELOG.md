# Changelog

All notable changes to the public architectural repository of the GAP ecosystem will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.2] - 2026-12-02

### Synchronized with GAP `v2.0.0-enterprise-rc1`
- **Native NIST PQC & MFA:** Updated architecture & security documentation to reflect native compiled C `pqcrypto` (**NIST FIPS 203 ML-KEM**, **FIPS 204 ML-DSA**, **FIPS 205 SLH-DSA**), Fernet-encrypted persistent keystores with rotation (`POST /auth/pqc/rotate-keys`), and **RFC 6238 TOTP MFA**.
- **Database Ground Truth:** Aligned all architecture, BOM, and LLM docs from `SQLite WAL / PostgreSQL` to **SQLite 3 (WAL Mode)** across the 4 isolated schemas (`gap.db`, `domain_telemetry.db`, `security_audit.db`, `integrity/offline_queue.db`), and updated backend entrypoint from legacy `gap_complete_system.py` to `gap.backend_core.app_factory:create_app --factory`.
- **9 Verified Industrial & IoT Protocols:** Expanded protocol documentation to all 9 verified protocols (`OPC-UA`, `Modbus TCP/RTU`, `EtherNet/IP`, `MQTT 5.0`, `BACnet/IP`, `KNXnet/IP`, `LoRaWAN 1.1`, `Matter 1.3`, `ISA-95/AAS` + Eclipse EDC) and updated CRA compliance references to **CycloneDX 1.6 SBOM**.
- **Repository Hygiene:** Removed temporary PR/commit text files from repository root (`commit_msg.txt`, `pr-body.md`, `pr_body.md`, `pr_description.txt`).
- **Security Patch (`mission-control`):** Added `cross-spawn >=7.1.0` override (resolving critical CVE `GHSA-ghv9-86vm-4v8m`, bringing `pnpm audit` to **0 vulnerabilities**).

## [2.0.1] - 2026-11-30

### Security & Dependencies
- Resolved all 9 `pnpm audit` / Dependabot vulnerabilities in `mission-control` (`0 known vulnerabilities found`):
  - Upgraded `vite` (`8.0.16` → `8.4.0`), `vitest` (`5.0.0` → `5.1.2`, resolving `@vitest/mocker` advisories), and `@vitejs/plugin-react` (`6.0.1` → `6.3.0`).
  - Added `zod >=4.6.6` override in `mission-control/pnpm-workspace.yaml` and updated `typescript-eslint` (`8.59.1` → `8.74.0`, resolving `minimatch` advisory).
- Upgraded `mission-control` runtime and dev dependencies to latest compatible versions: `react` & `react-dom` (`19.3.1`), `three` & `@types/three` (`0.187.0`), `@react-three/fiber` (`9.8.2`), `@react-three/drei` (`10.7.9`), `@react-three/postprocessing` (`3.2.2`), `postprocessing` (`6.39.6`), `recharts` (`3.11.3`, removed deprecated `@types/recharts`), `framer-motion` (`14.14.0`), `lucide-react` (`1.84.0`), `eslint` (`10.16.0`), `@eslint/js` (`10.0.1`), `@testing-library/jest-dom` (`8.0.0`), and pinned `jsdom` to `^29.1.1` for Vitest worker compatibility.
- Updated `mission-control/README.md` with the upgraded tech stack and component overview.

## [2.0.0] - 2026-11-23

### Added
- **5-Pillar GAP Ecosystem Documentation:** Aligned repository with `https://coraxcolab.com`, covering **GAP Platform**, **GAPbot** (18-DOF hexapod), **GAPcrawler** (18.5 kg tracked manipulator / 30 kg crane), **GAPdrone** (14.2 kg MTOW / 5.5 kg magnetic winch), and **GAPpod** (2.4 kW solar / 15 kWh LiFePO4 / <45s pneumatic swap / 1.2 kW inductive pad).
- **8 Operational Domains (`docs/04-operational-domains.md`):** Documented Industry 4.0 (AAS v3.0 / SAP S/4HANA PM), Urban Infrastructure (Smart BMS / ≥74 dB leak), Precision Agriculture (2D IDW / VRA), SAR (36.8°C LWIR / 50 Hz override), Defense C-IED (NATO STANAG 4680 / 2982), Commercial Forestry (EUDR 2023/1115 / EU TRACES / Biometria VIOL 3 / StanForD 2010), Mining & Hazmat (10 Hz multi-gas / Hilbert NDT / XRF KM/MKM), and Energy Microgrids.
- **Hardware BOMs:** Added [`hardware/gapcrawler/bom.md`](./hardware/gapcrawler/bom.md) and [`hardware/gappod/bom.md`](./hardware/gappod/bom.md), and updated `gapbot` and `gapdrone` BOMs.
- **ROS 2 Public Interfaces:** Added `SwarmCapabilityBid.msg`, `HazmatTelemetry.msg`, `MicrogridStatus.msg`, and `BatterySwapRequest.srv` to `public_interfaces`.

### Changed
- Updated `README.md`, `ARCHITECTURE.md`, `BOM.md`, `SECURITY.md`, `SIMULATION.md`, and `docs/*` to reflect ROS 2 Jazzy, Gazebo Harmonic Sim2Real, NIST FIPS 203/204 Post-Quantum Cryptography, B.A.T.M.A.N.-adv `bat0` mesh, Hailo-15/8L 26 TOPS benchmarks, and the Master System Audit 2026 (1.245 MSEK IP Valuation).

## [1.1.0] - 2024-04-18

### Added
- Comprehensive Enterprise/Deep Tech README.md showcasing the GAP vision and EUDR use case.
- `ARCHITECTURE.md` with Mermaid.js diagrams detailing the B.A.T.M.A.N.-adv mesh and ROS2-PX4 interface.
- Complete hardware Bill of Materials (`BOM.md`) featuring Holybro X650, Pixhawk 6C, Raspberry Pi 5, and Hailo-8.
- CI/CD pipelines via GitHub Actions for building and linting `public_interfaces` on ROS 2 Humble.
- Containerization support with `Dockerfile`, `docker-compose.yml`, and `.devcontainer`.
- `SIMULATION.md` and stub Gazebo world files to document SITL/HITL testing procedures.
- Developer ergonomics via root `Makefile`.

### Changed
- Refactored `public_interfaces` into a strictly compliant `ament_cmake` ROS 2 package.
- Updated `CONTRIBUTING.md` and `SECURITY.md` to reflect Zero-Trust mesh network paradigms.

## [1.0.0] - 2023-11-05

### Added
- Initial public release of the GAPbot / GAPdrone architecture.
- Structural stubs for proprietary modules (`gapdrone_edge_ai`, `gap_zero_trust`, `core_slam`).
- Basic dual-license framework defining the boundary between public interfaces and closed-source IP.

### Changed
- Migrated internal core middleware standard from ROS 2 Foxy to ROS 2 Humble.
- Transitioned flight-controller bridge architecture from legacy MAVProxy to native MicroXRCE-DDS over UART.
