# GAPpod — Bill of Materials (BOM)

**GAPpod** (`GAPPOD_OFF_GRID_MICROGRID`) is an IP67 weather-sealed autonomous off-grid base station and solar microgrid that enables 24/7 zero-intervention swarm endurance in remote forests, mines, disaster zones, and defense perimeters.

## Solar Microgrid & Energy Storage
* **Solar Array:** **2.4 kW Dual-Axis Astronomical Sun-Tracking Bifacial Solar Array** + high-efficiency MPPT controller.
* **Energy Buffer:** **15 kWh LiFePO4 Battery Bank** (>6,000 cycles to 80% DoD) with climate-controlled thermal management for sub-zero Arctic operation.

## Autonomous Docking & Rapid Battery Swap
* **Rapid Battery Swap Carousel:** **6-Cartridge Pneumatic Revolver Magazine & Cartesian Gantry** that extracts depleted packs from GAPbot or GAPcrawler and locks in a 100% charged pack in **<45 seconds**.
* **Aerial Bay:** Top-mounted dual UAV landing deck with precision optical beacon, mechanical centering cones, and **1.2 kW Qi/WPC resonant wireless inductive charging pad** for GAPdrone.
* **Ground Bay:** Enclosed, weather-sealed drive-in docking tunnel with self-centering guide rails and high-current brass contact pins for direct DC fast charging.
* **Fleet BMS:** Cell-level impedance, temperature, and cycle-life diagnostics integrated into CBBA energy bidding.

## Communications, Weather Interlocks & Edge Server
* **Comms Mast:** High-gain **B.A.T.M.A.N.-adv Layer-2 mesh (`bat0`)** mast (15+ km range) + **Starlink** high-performance satellite edge gateway.
* **Weather Safety Interlocks:** Ultrasonic anemometer (**14 m/s flight cutoff interlock**), barometric, and precipitation sensors.
* **On-Premises Server:** Local-first SQLite WAL / PostgreSQL fleet edge controller secured with NIST FIPS 203 (ML-KEM-768) & FIPS 204 (ML-DSA-65).
