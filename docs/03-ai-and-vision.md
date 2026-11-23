# 👁️ AI, Edge Compute & Sensor Fusion

<div align="center">
  <img src="../assets/ai-concept.png" alt="AI & Vision Concept" width="100%" style="border-radius: 10px; margin-bottom: 20px;" />
</div>

The GAP ecosystem executes perception, reasoning, and control **100% locally on-device** using **Hailo-15 / Hailo-8L NPUs (26 TOPS)**—eliminating cloud latency, cellular dependency, and recurring GPU compute costs.

## 1. Empirical Edge AI vs. Cloud Benchmarks

| Metric | GAP Edge Inference (RPi 5 + Hailo-8L/15) | Standard Cloud Robotics (Cloud T4 GPU) |
| :--- | :--- | :--- |
| **Performance** | **35 FPS (YOLOv8m)** | Network-bound (20–30 FPS) |
| **Power Draw** | **2.5 Watts** | 70W – 250W+ (Data Center GPU) |
| **Latency** | **8 ms (<15 ms end-to-end)** | 80 ms – 200 ms+ |
| **Energy Impact** | **Up to 80% energy reduction** | High continuous uplink + cloud overhead |

## 2. Deterministic Safety & Sim2Real RL

* **GSL Translator (Deterministic LLM-to-Motion):** Converts high-level natural language mission goals into rigid, deterministic motor and velocity limits, enforcing **ISO 10218** and **ISO 13849-1 Performance Level d (PL d)** human-robot safety (<10 ms collision avoidance).
* **CPG + PPO Sim2Real Locomotion:** GAPbot's 50 Hz Central Pattern Generator (CPG) + residual PPO reinforcement learning policy is trained in **Gazebo Harmonic** with **ROS 2 Jazzy** for dynamic foot placement and Split-Belly upside-down recovery.
* **Explainable AI (`xai_endpoints.py`):** Provides transparent decision narratives and audit trails required for **EU AI Act** compliance.

## 3. Domain-Specific Edge AI & Signal Processing Pipelines

* **Multimodal SAR Verification:** Hailo NPU fuses 4K RGB silhouettes, radiometric FLIR LWIR thermal (calibrated around **36.8°C** human core temperature), and bioacoustic voice detection, triggering a **50 Hz life-critical emergency override** across the mesh.
* **STANAG 4680 Subsurface GPR/EMI:** Classifies dielectric radargrams (0.5–4.0 GHz SFCW GPR down to 35 cm) fused with Pulse-Induction EMI signatures for plastic/minimum-metal ordnance (PMN-2, VS-50, PFM-1).
* **Hilbert Ultrasonic NDT (`UltrasonicNDTEngine`):** Applies Hilbert transform envelope detection and time-of-flight A-scan analysis to isolate internal cracks, delaminations, and wall thinning in pipelines and rock bolts.
* **Chemotactic Plume Tracing (`chemotactic_gas_navigator.py`):** Fuses 10 Hz CH4/CO/H2S/O2 concentration gradients (`GasDetectionEngine`) with ultrasonic anemometry to trace leaks upstream into 3D `VoxelContaminationMap` heatmaps.
* **Precision Agritech & Forestry:** YOLOv8m leaf pathology & weed identification (<15 ms, up to 85% chemical reduction), Bayesian GDD + NDVI/NDRE yield forecasting (`CropYieldForecaster`), FAST-LIO2 3D volumetric biomass estimation, and spruce bark beetle (*Ips typographus*) bioacoustic/NDRE early detection.
