# Security Policy

## Supported Versions

The following versions of the Corax CoLAB GAP ecosystem are currently supported with security updates.

| Version | Supported |
| :--- | :--- |
| v2.x (PQC FIPS 203/204) | :white_check_mark: |
| v1.x | :white_check_mark: |
| < v1.0 | :x: |

## Security Architecture Highlights

The GAP ecosystem is built on a **100% On-Premises, Zero-Trust & Post-Quantum Cryptography (PQC)** foundation:
* **Post-Quantum Cryptography:** NIST FIPS 203 (**ML-KEM-768**) key encapsulation and NIST FIPS 204 (**ML-DSA-65** / **Falcon-512**) digital signatures via `liboqs-python` (`encryption.py`), protecting against "Harvest Now, Decrypt Later" attacks.
* **Kernel-Level Mesh (`bat0`):** Decentralized B.A.T.M.A.N.-adv Layer-2 ad-hoc mesh operating below the IP layer with mTLS and `mqtt_command_authorizer.py`.
* **Quantum-Safe A/B OTA:** Atomic A/B partition bootloader verification for signed firmware and Hailo HEF model updates.
* **EU Cyber Resilience Act (CRA) & Functional Safety:** Continuous CycloneDX 1.6 SBOM generation (`/api/compliance/sbom`), `granular_rbac.py`, `ai_threat_detection_advanced.py`, and ISO 13849-1 Performance Level d (PL d) E-stops.

## Reporting a Vulnerability

We take the security of our architecture and software very seriously, especially concerning our decentralized autonomous swarms, B.A.T.M.A.N.-adv mesh network configurations, and Mission Control dashboard. Please **do not** report security vulnerabilities by creating a public GitHub issue.

Instead, report vulnerabilities via one of the following methods:

1. **Email:** Reach out securely to `info@coraxcolab.com` or via [coraxcolab.com](https://coraxcolab.com).
2. **Direct Message:** Contact Pelle Nyberg directly via [LinkedIn](https://www.linkedin.com/in/pellenyberg/).

Please include:
* The type of vulnerability (e.g., cryptographic flaw in Zero-Trust handshake, RCE, mesh spoofing).
* Steps required to reproduce the vulnerability.
* Any applicable code snippets or proof-of-concept (PoC).
* Potential impact if exploited on an autonomous cyber-physical system.

We endeavor to respond within 48 hours and provide an estimated timeline for remediation.
