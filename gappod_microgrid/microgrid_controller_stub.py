#!/usr/bin/env python3
"""
microgrid_controller_stub.py

Public interface scaffolding for GAPpod (Autonomous Off-Grid Base Station):
- 2.4 kW dual-axis sun-tracking solar array + 15.0 kWh LiFePO4 buffer
- 6-cartridge <45-second pneumatic battery swap carousel (GAPbot / GAPcrawler)
- 1.2 kW Qi/WPC resonant wireless inductive Aerial Bay (GAPdrone)
- Ultrasonic anemometer 14.0 m/s UAV flight safety interlock

Author: Corax CoLAB AB (https://coraxcolab.com)
"""

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class BatteryCartridge:
    slot_id: int
    soc_pct: float
    soh_pct: float = 98.0


class GAPpodMicrogridStub:
    """Public contract for GAPpod energy logistics, battery swapping, and weather interlocks."""

    MAX_SOLAR_W = 2400.0
    BUFFER_CAPACITY_KWH = 15.0
    INDUCTIVE_PAD_MAX_W = 1200.0
    WIND_FLIGHT_CUTOFF_MS = 14.0
    NOMINAL_SWAP_SEC = 42.0

    def __init__(self, lifepo4_soc_pct: float = 85.0):
        self.lifepo4_soc_pct = lifepo4_soc_pct
        self.carousel: List[BatteryCartridge] = [
            BatteryCartridge(slot_id=i, soc_pct=100.0) for i in range(1, 7)
        ]

    def evaluate_flight_interlock(self, wind_speed_ms: float, heavy_rain: bool = False) -> bool:
        """Returns True when UAV takeoff/landing must be interlocked for safety."""
        return wind_speed_ms >= self.WIND_FLIGHT_CUTOFF_MS or heavy_rain

    def request_pneumatic_swap(
        self, unit_id: str, unit_type: str, incoming_soc_pct: float
    ) -> Dict[str, object]:
        """Allocates the highest-SOC cartridge in the 6-slot carousel for a <45s swap."""
        if unit_type not in {"GAPbot", "GAPcrawler"}:
            return {
                "accepted": False,
                "assigned_carousel_slot": 0,
                "estimated_swap_time_sec": 0.0,
                "status_message": f"Unsupported ground bay unit_type: {unit_type}",
            }

        best_slot = max(self.carousel, key=lambda c: c.soc_pct)
        if best_slot.soc_pct < 80.0:
            return {
                "accepted": False,
                "assigned_carousel_slot": 0,
                "estimated_swap_time_sec": 0.0,
                "status_message": "No charged cartridge (>=80% SOC) available in carousel",
            }

        dispensed_soc = best_slot.soc_pct
        best_slot.soc_pct = incoming_soc_pct
        return {
            "accepted": True,
            "unit_id": unit_id,
            "assigned_carousel_slot": best_slot.slot_id,
            "dispensed_soc_pct": dispensed_soc,
            "estimated_swap_time_sec": self.NOMINAL_SWAP_SEC,
            "status_message": f"Pneumatic swap queued in slot {best_slot.slot_id} (<45s)",
        }

    def aerial_inductive_charge_watts(self, drone_docked: bool, drone_soc_pct: float) -> float:
        """Returns active 1.2 kW wireless inductive charging power for GAPdrone."""
        if not drone_docked or drone_soc_pct >= 100.0 or self.lifepo4_soc_pct < 15.0:
            return 0.0
        return self.INDUCTIVE_PAD_MAX_W if drone_soc_pct < 85.0 else 600.0
