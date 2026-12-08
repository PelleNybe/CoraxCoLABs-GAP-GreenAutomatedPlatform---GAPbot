import React, { useState } from 'react';
import { Cpu, Shield, Zap, Radio, CheckCircle2, Layers } from 'lucide-react';

interface FleetUnit {
  id: string;
  name: string;
  role: string;
  massSpec: string;
  highlight: string;
  compute: string;
  energy: string;
  status: 'ACTIVE' | 'STANDBY' | 'CHARGING';
}

interface CbbaScenario {
  id: string;
  domain: string;
  title: string;
  summary: string;
  bids: {
    unit: string;
    role: string;
    score: number;
    assigned: boolean;
  }[];
  sequence: string[];
}

const FLEET_UNITS: FleetUnit[] = [
  {
    id: 'gapbot_01',
    name: 'GAPbot',
    role: '18-DOF Bionic Hexapod (IP67)',
    massSpec: '3.8 kg dry | 4.5 kg payload | 0.65 m/s',
    highlight: '50 Hz CPG + PPO RL, Split-Belly, STANAG 4680 GPR (35 cm) + EMI',
    compute: 'RPi 5 + Hailo-15/8L (26 TOPS, <15 ms)',
    energy: 'Dual 4S LiFePO4 + Dorsal MPPT + <45s GAPpod Swap',
    status: 'ACTIVE',
  },
  {
    id: 'gapcrawler_01',
    name: 'GAPcrawler',
    role: 'Tracked Heavy Manipulator',
    massSpec: '18.5 kg | 0.18 m clearance | 6h runtime',
    highlight: '30.0 kg 3-DOF Crane (0.95 m), Hilbert Ultrasonic NDT, 10 Hz Hazmat & XRF',
    compute: 'Industrial Edge + Hailo-15/8L (26 TOPS)',
    energy: 'Regen Braking + GAPpod DC Contact & <45s Swap',
    status: 'ACTIVE',
  },
  {
    id: 'gapdrone_01',
    name: 'GAPdrone',
    role: 'Heavy-Lift UAV & Airlift Carrier',
    massSpec: '14.2 kg MTOW | 12 km range | 14 m/s wind',
    highlight: '5.5 kg Electro-Permanent Magnetic Winch, FAST-LIO2 SLAM, 4K + FLIR LWIR + NDVI',
    compute: 'Pixhawk 6X (MicroXRCE-DDS) + ROS 2 Jazzy + Hailo NPU',
    energy: '1.2 kW Qi/WPC Resonant Wireless Inductive Pad',
    status: 'ACTIVE',
  },
  {
    id: 'gappod_01',
    name: 'GAPpod',
    role: 'Autonomous Off-Grid Base Station',
    massSpec: 'IP67 Tactical Shelter | Dual UAV Deck',
    highlight: '2.4 kW Dual-Axis Solar, 15 kWh LiFePO4, 6-Slot <45s Pneumatic Swap',
    compute: 'On-Premises SQLite WAL / PostgreSQL + Starlink & bat0 Mast',
    energy: '14 m/s Ultrasonic Flight Interlock + 1.2 kW Inductive Pad',
    status: 'CHARGING',
  },
];

const CBBA_SCENARIOS: CbbaScenario[] = [
  {
    id: 'demining',
    domain: 'Defense & C-IED',
    title: 'STANAG 4680 Subsurface Minefield Clearing',
    summary: 'GPS-denied high-threat minefield (PMN-2, VS-50, PFM-1) behind anti-vehicle trenches.',
    bids: [
      { unit: 'GAPbot', role: 'Primary SFCW GPR + EMI Scanner', score: 99, assigned: true },
      { unit: 'GAPdrone', role: '5.5 kg Magnetic Winch Airlift Ingress', score: 98, assigned: true },
      { unit: 'GAPpod', role: 'Tactical Microgrid & <45s Swap Hub', score: 95, assigned: true },
      { unit: 'GAPcrawler', role: 'Heavy Perimeter Breaching (Standby)', score: 42, assigned: false },
    ],
    sequence: [
      '01 Ingress: GAPdrone airlifts GAPbot via 5.5 kg magnetic winch (docking_latch_link).',
      '02 Scan: GAPbot executes 18-DOF zero-compaction sweep (0.5-4.0 GHz GPR + EMI).',
      '03 Mark: Drops token via mine_marker_link & broadcasts FIPS 204 STANAG 2982 polygon.',
      '04 Turnaround: GAPbot <45s pneumatic swap & GAPdrone 1.2 kW inductive recharge at GAPpod.',
    ],
  },
  {
    id: 'forestry',
    domain: 'Commercial Forestry',
    title: 'GAP ForestFlow: Windthrow Clearance & EUDR TRACES',
    summary: 'Under-canopy FAST-LIO2 biomass scan, bark beetle AI, and 30 kg fallen log clearance.',
    bids: [
      { unit: 'GAPcrawler', role: '30 kg Windthrow Log Clearance & Traps', score: 97, assigned: true },
      { unit: 'GAPdrone', role: 'Under-Canopy FAST-LIO2 & NDRE Scan', score: 96, assigned: true },
      { unit: 'GAPbot', role: 'Bioacoustic Bark Beetle & Soil Sampling', score: 91, assigned: true },
      { unit: 'GAPpod', role: 'Off-Grid Solar Microgrid & TRACES Sync', score: 94, assigned: true },
    ],
    sequence: [
      '01 Recon: GAPdrone captures RTK GeoJSON polygons & standing biomass.',
      '02 Detect: Hailo NPU flags spruce bark beetle (Ips typographus) & windthrow.',
      '03 Clear: GAPcrawler lifts 30 kg logs and deploys ROS 2 pheromone traps.',
      '04 Comply: Automated EUDR DDS via traces_soap_bridge.py & StanForD 2010 XML.',
    ],
  },
  {
    id: 'hazmat',
    domain: 'Mining & Hazmat',
    title: 'Underground Gas Plume Tracing & Rock Bolt NDT',
    summary: '10 Hz CH4/CO/H2S/O2 chemotactic leak localization and Hilbert A-scan structural NDT.',
    bids: [
      { unit: 'GAPcrawler', role: '10 Hz Plume Tracing, XRF KM/MKM & NDT', score: 99, assigned: true },
      { unit: 'GAPpod', role: 'Surface Microgrid & bat0 Relay Gateway', score: 92, assigned: true },
      { unit: 'GAPbot', role: 'Confined Drift Scout & Breadcrumb Relay', score: 84, assigned: true },
      { unit: 'GAPdrone', role: 'Portal Thermal Recon (Standby)', score: 38, assigned: false },
    ],
    sequence: [
      '01 Trace: GAPcrawler follows 10 Hz gas gradients with chemotactic_gas_navigator.py.',
      '02 Inspect: UltrasonicNDTEngine runs Hilbert A-scan on rock bolts & pipelines.',
      '03 Map: Builds 3D VoxelContaminationMap & checks As/Pb/Cd against EPA KM/MKM.',
      '04 Work Order: Dispatches automated SAP S/4HANA PM / IBM Maximo alert.',
    ],
  },
  {
    id: 'urban',
    domain: 'Urban Infrastructure',
    title: 'District Heating Substation Acoustic & Thermal Patrol',
    summary: 'Radiometric LWIR thermal inspection and >=74 dB pressurized steam leak detection.',
    bids: [
      { unit: 'GAPbot', role: 'Substation >=74 dB Acoustic & Thermal Patrol', score: 96, assigned: true },
      { unit: 'GAPdrone', role: 'Roof & Corridor Radiometric LWIR Sweep', score: 93, assigned: true },
      { unit: 'GAPcrawler', role: 'Emergency Manual Isolation Valve Shutoff', score: 89, assigned: true },
      { unit: 'GAPpod', role: 'Campus Charging & BACnet/IP Telemetry Hub', score: 88, assigned: true },
    ],
    sequence: [
      '01 Patrol: UrbanFacilityManager scans pipes with LWIR + acoustic array.',
      '02 Verify: Detects >=74 dB pressurized steam leak anomaly in <15 ms.',
      '03 Actuate: GAPcrawler closes isolation valve while BACnet/IP triggers relay.',
      '04 Audit: Logs signed AAS v3.0 / RAMI 4.0 event to on-premises telemetry.db.',
    ],
  },
];

const SwarmFleet: React.FC = () => {
  const [selectedScenarioId, setSelectedScenarioId] = useState<string>(CBBA_SCENARIOS[0].id);
  const activeScenario =
    CBBA_SCENARIOS.find((s) => s.id === selectedScenarioId) ?? CBBA_SCENARIOS[0];

  return (
    <div className="h-full w-full overflow-y-auto p-6 space-y-6 text-textMain">
      {/* Mesh & PQC Status Banner */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
        <div className="bg-surfaceHighlight/40 border border-surfaceHighlight rounded-xl p-3 flex items-center gap-3">
          <Radio className="w-5 h-5 text-primary-400 shrink-0" />
          <div>
            <div className="text-[10px] uppercase tracking-widest text-textFaint">Swarm Mesh</div>
            <div className="text-xs font-bold text-textMain">B.A.T.M.A.N.-adv (`bat0`) • 3.4 ms</div>
          </div>
        </div>
        <div className="bg-surfaceHighlight/40 border border-surfaceHighlight rounded-xl p-3 flex items-center gap-3">
          <Shield className="w-5 h-5 text-primary-400 shrink-0" />
          <div>
            <div className="text-[10px] uppercase tracking-widest text-textFaint">Post-Quantum Security</div>
            <div className="text-xs font-bold text-textMain">NIST FIPS 203 ML-KEM &amp; 204 ML-DSA</div>
          </div>
        </div>
        <div className="bg-surfaceHighlight/40 border border-surfaceHighlight rounded-xl p-3 flex items-center gap-3">
          <Zap className="w-5 h-5 text-primary-400 shrink-0" />
          <div>
            <div className="text-[10px] uppercase tracking-widest text-textFaint">GAPpod Microgrid</div>
            <div className="text-xs font-bold text-textMain">2.4 kW Solar • 15 kWh LiFePO4 • &lt;45s Swap</div>
          </div>
        </div>
      </div>

      {/* 4-Unit Hardware Fleet */}
      <div>
        <h3 className="text-sm uppercase tracking-widest text-textMuted font-bold mb-3 flex items-center gap-2">
          <Cpu className="w-4 h-4 text-primary-400" />
          4-Unit Autonomous Swarm Fleet
        </h3>
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
          {FLEET_UNITS.map((unit) => (
            <div
              key={unit.id}
              className="bg-background/60 border border-surfaceHighlight rounded-xl p-4 space-y-2"
            >
              <div className="flex items-center justify-between">
                <div>
                  <span className="text-base font-bold text-primary-400">{unit.name}</span>
                  <span className="ml-2 text-xs text-textMuted">{unit.role}</span>
                </div>
                <span className="text-[10px] px-2 py-0.5 rounded-full bg-primary-500/15 text-primary-400 border border-primary-500/30 font-bold">
                  {unit.status}
                </span>
              </div>
              <p className="text-xs text-textFaint">{unit.massSpec}</p>
              <p className="text-xs text-textMain">{unit.highlight}</p>
              <div className="pt-2 border-t border-surfaceHighlight/60 text-[11px] text-textMuted space-y-0.5">
                <div><span className="text-textFaint">Compute:</span> {unit.compute}</div>
                <div><span className="text-textFaint">Energy:</span> {unit.energy}</div>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Interactive CBBA Capability Matcher */}
      <div className="bg-background/60 border border-surfaceHighlight rounded-xl p-5 space-y-4">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <h3 className="text-sm uppercase tracking-widest text-textMuted font-bold flex items-center gap-2">
            <Layers className="w-4 h-4 text-primary-400" />
            Universal Cross-Domain CBBA Capability Matcher
          </h3>
          <span className="text-[11px] text-primary-400 font-semibold">
            AUCTION LATENCY: &lt;14.8 ms • 8 DOMAINS
          </span>
        </div>

        <div className="flex flex-wrap gap-2">
          {CBBA_SCENARIOS.map((sc) => (
            <button
              key={sc.id}
              type="button"
              onClick={() => setSelectedScenarioId(sc.id)}
              className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition-colors border ${
                sc.id === activeScenario.id
                  ? 'bg-primary-500/20 text-primary-400 border-primary-500/40'
                  : 'bg-surfaceHighlight/30 text-textMuted border-surfaceHighlight hover:text-textMain'
              }`}
            >
              {sc.domain}
            </button>
          ))}
        </div>

        <div>
          <h4 className="text-sm font-bold text-textMain">{activeScenario.title}</h4>
          <p className="text-xs text-textMuted mt-0.5">{activeScenario.summary}</p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
          {activeScenario.bids.map((bid) => (
            <div
              key={bid.unit}
              className="p-3 rounded-lg bg-surfaceHighlight/30 border border-surfaceHighlight flex items-center justify-between"
            >
              <div>
                <div className="text-xs font-bold text-textMain flex items-center gap-1.5">
                  <CheckCircle2
                    className={`w-3.5 h-3.5 ${bid.assigned ? 'text-primary-400' : 'text-textFaint'}`}
                  />
                  {bid.unit}
                </div>
                <div className="text-[11px] text-textMuted">{bid.role}</div>
              </div>
              <div className="text-right">
                <div className="text-sm font-bold text-primary-400">{bid.score}%</div>
                <div className="text-[10px] uppercase text-textFaint">
                  {bid.assigned ? 'ASSIGNED' : 'STANDBY'}
                </div>
              </div>
            </div>
          ))}
        </div>

        <div className="pt-2 border-t border-surfaceHighlight/60 space-y-1">
          <div className="text-[10px] uppercase tracking-widest text-textFaint font-bold">
            Multi-Modal Execution Sequence
          </div>
          {activeScenario.sequence.map((step) => (
            <div key={step} className="text-xs text-textMuted">
              {step}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default SwarmFleet;
