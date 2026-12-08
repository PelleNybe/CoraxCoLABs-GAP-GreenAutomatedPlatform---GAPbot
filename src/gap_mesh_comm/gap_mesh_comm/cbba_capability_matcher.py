#!/usr/bin/env python3
"""
cbba_capability_matcher.py

Public architectural stub for GAP's Universal Cross-Domain Capability Matrix
and decentralized Consensus-Based Bundle Algorithm (CBBA) task auctioning
across GAPbot, GAPcrawler, GAPdrone, and GAPpod over B.A.T.M.A.N.-adv (bat0).

Author: Corax CoLAB AB (https://coraxcolab.com)
"""

from dataclasses import dataclass
from typing import Dict, List, Set


@dataclass(frozen=True)
class SwarmUnitProfile:
    unit_id: str
    unit_type: str
    capabilities: Set[str]
    battery_soc_pct: float = 95.0


DEFAULT_FLEET_PROFILES: List[SwarmUnitProfile] = [
    SwarmUnitProfile(
        unit_id="gapbot_01",
        unit_type="GAPbot",
        capabilities={
            "zero_compaction_18dof",
            "stanag_4680_gpr_emi",
            "mine_marker_drop",
            "vra_spot_spray",
            "soil_probes",
            "uhf_rfid_8m",
            "acoustic_leak_74db",
            "airlift_latch",
        },
    ),
    SwarmUnitProfile(
        unit_id="gapcrawler_01",
        unit_type="GAPcrawler",
        capabilities={
            "tracked_heavy_traction",
            "crane_3dof_30kg",
            "ultrasonic_ndt_hilbert",
            "hazmat_10hz_gas",
            "xrf_spectrometry_km_mkm",
            "valve_actuation",
            "rubble_clearance",
        },
    ),
    SwarmUnitProfile(
        unit_id="gapdrone_01",
        unit_type="GAPdrone",
        capabilities={
            "aerial_recon_12km",
            "fast_lio2_canopy_slam",
            "magnetic_winch_5_5kg",
            "flir_lwir_36_8c",
            "multispectral_ndvi_ndre",
            "airborne_mesh_relay",
        },
    ),
    SwarmUnitProfile(
        unit_id="gappod_01",
        unit_type="GAPpod",
        capabilities={
            "solar_microgrid_2_4kw",
            "lifepo4_15kwh",
            "pneumatic_swap_45s",
            "inductive_pad_1_2kw",
            "starlink_batman_mast",
            "weather_interlock_14ms",
        },
    ),
]


def run_cbba_auction(
    required_capabilities: Set[str],
    fleet: List[SwarmUnitProfile] = DEFAULT_FLEET_PROFILES,
) -> List[Dict[str, object]]:
    """Scores each unit against required mission capabilities and ranks CBBA bids."""
    if not required_capabilities:
        raise ValueError("required_capabilities must not be empty")

    bids: List[Dict[str, object]] = []
    for unit in fleet:
        matched = required_capabilities.intersection(unit.capabilities)
        coverage = len(matched) / len(required_capabilities)
        soc_factor = max(0.2, min(1.0, unit.battery_soc_pct / 100.0))
        score = round(coverage * soc_factor, 3)
        bids.append(
            {
                "unit_id": unit.unit_id,
                "unit_type": unit.unit_type,
                "score": score,
                "matched_capabilities": sorted(matched),
                "assigned": score > 0.0,
            }
        )

    bids.sort(key=lambda b: b["score"], reverse=True)
    return bids
