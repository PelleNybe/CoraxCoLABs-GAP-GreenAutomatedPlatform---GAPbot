# GAP Mission Control Dashboard

Interactive 3D Digital Twin, live telemetry, Edge AI vision stream, LiDAR point cloud, and Post-Quantum Web3 Audit Ledger frontend for the **Corax CoLAB Green Automated Platform (GAP)**.

## Tech Stack

* **UI & Animation:** React `19.3`, TypeScript `5.9`, Tailwind CSS `3.4`, Framer Motion `14.14`, Lucide React `1.84`
* **3D & Visualization:** Three.js `0.187`, `@react-three/fiber` `9.8`, `@react-three/drei` `10.7`, `@react-three/postprocessing` `3.2`, Recharts `3.11`
* **Build, Lint & Test:** Vite `8.4`, Vitest `5.1`, `@testing-library/react` `16.3`, `@testing-library/jest-dom` `8.0`, ESLint `10.16`, `typescript-eslint` `8.74`

## Key Components (`src/`)

* `App.tsx`: Main Mission Control layout and navigation.
* `DigitalTwin.tsx`: Synchronized 3D representation of the autonomous unit kinematics.
* `SwarmFleet.tsx`: 4-unit autonomous fleet overview (**GAPbot**, **GAPcrawler**, **GAPdrone**, **GAPpod**), `bat0` / NIST FIPS 203/204 status, and interactive CBBA Capability Matcher.
* `LidarMap.tsx`: WebGL / Three.js 2D/3D LiDAR point cloud visualization.
* `VisionStream.tsx`: Live video feed with Hailo NPU YOLOv8m bounding box overlays.
* `Telemetry.tsx`: Real-time battery SOH, compute, network, and structural metrics.
* `AuditLedger.tsx`: Web3 / PQC cryptographically signed event log viewer.
* `Settings.tsx`: Operator preferences and system configuration.

## Scripts

```bash
pnpm install        # Install dependencies
pnpm dev            # Start Vite dev server
pnpm run lint       # Run ESLint
pnpm run build      # Type-check (tsc -b) and build production bundle
pnpm test           # Run Vitest unit tests
```
