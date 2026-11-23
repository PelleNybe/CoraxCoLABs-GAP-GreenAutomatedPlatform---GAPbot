# GAPdrone — Bill of Materials (BOM)

**GAPdrone** (`GAPDRONE_MK1`) is a 14.2 kg MTOW heavy-lift autonomous quadrotor (12 km mission radius, 14 m/s sustained wind rating, 300 m AGL ceiling) engineered for under-canopy 3D SLAM, multispectral/thermal reconnaissance, and 5.5 kg multi-modal airlift.

## Flight Control & Propulsion
* **Flight Controller (FCU):** Holybro Pixhawk 6X executing PX4 Autopilot, bridged to ROS 2 Jazzy via **MicroXRCE-DDS** over UART (`TELEM2`).
* **Airframe & Propulsion:** Heavy-Lift Quadrotor frame with 150 rad/s high-efficiency carbon propellers, BLDC motors, and smart ESCs.
* **Positioning & Altitude:** Dual RTK-GPS modules, precision barometer, and laser altimeter.

## Compute & Edge AI
* **Companion Computer:** Raspberry Pi 5 (8GB/16GB) + dedicated 5V/5A BEC (`usb_max_current_enable=1`).
* **AI Accelerator:** Hailo-15 / Hailo-8L NPU (26 TOPS via PCIe M.2 HAT+) for real-time YOLOv8m and thermal/multispectral classification.

## Airlift Winch & Sensor Suite
* **Airlift Winch:** **5.5 kg Electro-Permanent Magnetic Airlift Winch** (fail-safe zero-power magnetic retention) engaging GAPbot's `docking_latch_link`.
* **3D SLAM:** Ouster OS0 / Livox Mid-360 3D LiDAR + 6-axis IMU running **FAST-LIO2** for GPS-denied under-canopy flight.
* **Optical & Spectral:** Corax Vision 4K RGB + FLIR Radiometric LWIR Thermal (36.8°C SAR human core & substation hotspot detection) + 5-band downward multispectral array (NDVI, NDRE, VARI, GLI).

## Power & Mesh
* **Wireless Recharging:** **1.2 kW Resonant Wireless Inductive Receiver** for autonomous landing and charging on GAPpod's Aerial Bay.
* **Mesh & PQC:** B.A.T.M.A.N.-adv Layer-2 mesh (`bat0`) airborne relay + NIST FIPS 203 (ML-KEM-768) & FIPS 204 (ML-DSA-65).
