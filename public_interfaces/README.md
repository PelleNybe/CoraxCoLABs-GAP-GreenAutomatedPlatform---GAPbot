# 📡 Public Interfaces: ROS 2 Custom Messages & Services

This directory contains the public definitions for the custom ROS 2 messages (`.msg`) and services (`.srv`) utilized within the **Green Automated Platform (GAP)** ecosystem across **GAPbot**, **GAPcrawler**, **GAPdrone**, and **GAPpod**.

These files serve as the architectural contract between Edge AI perception (Hailo-15/8L 26 TOPS), decentralized CBBA swarm bidding over B.A.T.M.A.N.-adv (`bat0`), and flight/ground control actuation (MicroXRCE-DDS to Pixhawk 6X/6C).

> ⚠️ **Proprietary Notice:** These definitions represent the public interfaces of our system. Proprietary SLAM, RL policies, and post-quantum security handshakes are maintained in Corax CoLAB's private enterprise repositories.

## Contents

### Messages (`/msg`)
* **`AIInferenceResult.msg`**: Structured output from the Hailo Edge AI pipeline (class ID, label, confidence, bounding box, 3D spatial coordinates).
* **`SwarmCapabilityBid.msg`**: Decentralized Consensus-Based Bundle Algorithm (CBBA) capability bid broadcast over the `bat0` mesh.
* **`HazmatTelemetry.msg`**: 10 Hz multi-gas profiling (CH4 LEL%, CO, H2S, O2) and Ultrasonic Pulse-Echo NDT telemetry from GAPcrawler.
* **`MicrogridStatus.msg`**: Off-grid solar microgrid, 15 kWh LiFePO4 SOC, 6-slot carousel availability, 1.2 kW inductive pad, and 14 m/s flight interlock status from GAPpod.

### Services (`/srv`)
* **`PayloadDrop.srv`**: Actuates ecological payload release or marker deployment (`mine_marker_link` / aerial winch).
* **`BatterySwapRequest.srv`**: Coordinates <45-second pneumatic battery swap and Ground Bay docking at GAPpod.
