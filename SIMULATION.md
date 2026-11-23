# 🎮 GAP Ecosystem Simulation & Sim2Real Environment

Before any software or reinforcement learning policy is deployed to physical hardware in sensitive biological, industrial, or defense environments, Corax CoLAB validates all changes through a multi-tiered **ROS 2 Jazzy + Gazebo Harmonic Sim2Real** pipeline.

## 1. Software-In-The-Loop (SITL) & Sim2Real RL

Our primary testing ground utilizes **Gazebo Harmonic** integrated with **ROS 2 Jazzy Jalisco** and **PX4 Autopilot SITL**:
* **CPG + PPO Locomotion Training:** GAPbot's 50 Hz Central Pattern Generator (CPG) + residual PPO reinforcement learning gait policy (including Split-Belly upside-down recovery) is trained across millions of unstructured terrain iterations in Gazebo Harmonic before OTA deployment.
* **5-Stage Airlift & Manipulation:** Simulates GAPdrone's 5.5 kg Electro-Permanent Magnetic Airlift Winch rendezvous over `docking_latch_link` and GAPcrawler's 3-DOF hydraulic/electric crane kinematics.
* **World Models & Sensor Simulation:** High-fidelity 3D environments simulate dense forest canopies, underground mine drifts, and C-IED test lanes, generating synthetic 3D LiDAR point clouds (FAST-LIO2), RGB/LWIR thermal frames, and SFCW GPR signatures.

### Running the SITL Environment
*(Note: Full proprietary physics models and RL checkpoints reside in Corax CoLAB's private registry).*

```bash
# Launch the simulated environment and PX4 SITL
make px4_sitl gz_x500_depth

# In a separate terminal, launch the MicroXRCE-DDS Agent bridging to the simulation
MicroXRCEAgent udp4 -p 8888
```

## 2. Hardware-In-The-Loop (HITL)

To validate timing, latency, and physical hardware interfaces (UART, I2C, PCIe), we utilize HITL testing:
* **Setup:** A physical **Pixhawk 6X / 6C** and **Raspberry Pi 5 + Hailo-15/8L NPU** are connected on the bench.
* **Execution:** The flight controller executes real PX4 firmware while Gazebo Harmonic feeds synthetic IMU, RTK-GPS, and optical streams. The Raspberry Pi 5 executes the ROS 2 Jazzy stack and Hailo NPU inference (<15 ms) over `MicroXRCE-DDS`.

> **Technical Guideline**: Drone communication must strictly use **MicroXRCE-DDS** over UART (`TELEM2`) to the PX4 Autopilot. Do **NOT** use MAVProxy in this stack. Use C++ for hardware interfaces and Python for high-level wrappers.

## 3. 4D Digital Twin Time-Slider

Mission Control synchronizes with Gazebo and live field telemetry to provide a **4D Digital Twin Time-Slider** ("DVR for Operations"), allowing operators to rewind and fast-forward historical robot states, sensor streams, and CBBA auction decisions for forensic analysis and workflow optimization.

## 📁 /simulation_stubs

The `/simulation_stubs` directory contains structural examples of Gazebo world files (`.sdf`) and ROS 2 launch configurations (`.launch.py`) used to construct synthetic testing environments.
