#!/usr/bin/env python3
"""
crawler_diagnostics_stub.py

Public interface scaffolding for GAPcrawler (18.5 kg tracked manipulator):
- 3-DOF hydraulic/electric crane arm (30.0 kg lift, 0.95 m reach)
- 10 Hz multi-gas Hazmat threshold monitoring (CH4 % LEL, CO, H2S, O2)
- In-situ heavy metal spectrometry (As, Pb, Cd vs Swedish EPA KM/MKM)
- Ultrasonic Pulse-Echo NDT wall-thickness & anomaly flagging

Author: Corax CoLAB AB (https://coraxcolab.com)
"""

from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class GasReading:
    ch4_lel_pct: float
    co_ppm: float
    h2s_ppm: float
    o2_pct: float


@dataclass(frozen=True)
class SoilMetalSample:
    arsenic_mg_kg: float
    lead_mg_kg: float
    cadmium_mg_kg: float


@dataclass(frozen=True)
class UltrasonicNdtReading:
    nominal_thickness_mm: float
    measured_thickness_mm: float
    hilbert_echo_anomaly: bool


class CraneArmControllerStub:
    """Enforces physical envelope limits for GAPcrawler's 3-DOF crane arm."""

    MAX_LIFT_KG = 30.0
    MAX_REACH_M = 0.95

    def validate_lift(self, mass_kg: float, reach_m: float) -> Dict[str, object]:
        if mass_kg <= 0 or reach_m <= 0:
            raise ValueError("mass_kg and reach_m must be positive")
        accepted = mass_kg <= self.MAX_LIFT_KG and reach_m <= self.MAX_REACH_M
        return {
            "accepted": accepted,
            "mass_kg": mass_kg,
            "reach_m": reach_m,
            "max_lift_kg": self.MAX_LIFT_KG,
            "max_reach_m": self.MAX_REACH_M,
        }


class HazmatDiagnosticsStub:
    """Public contract for GAPcrawler's Hazmat, XRF Spectrometry, and NDT engines."""

    # Swedish EPA guideline values (mg/kg dry weight)
    KM_LIMITS = {"arsenic": 10.0, "lead": 50.0, "cadmium": 0.8}
    MKM_LIMITS = {"arsenic": 25.0, "lead": 400.0, "cadmium": 12.0}

    def evaluate_gas_hazards(self, reading: GasReading) -> List[str]:
        alerts: List[str] = []
        if reading.ch4_lel_pct >= 10.0:
            alerts.append("CH4_EXPLOSIVE_WARNING")
        if reading.co_ppm >= 35.0:
            alerts.append("CO_TOXIC_EXPOSURE")
        if reading.h2s_ppm >= 10.0:
            alerts.append("H2S_IDLH_HAZARD")
        if reading.o2_pct < 19.5:
            alerts.append("O2_HYPOXIA_ALERT")
        return alerts

    def classify_soil_epa(self, sample: SoilMetalSample) -> str:
        if (
            sample.arsenic_mg_kg > self.MKM_LIMITS["arsenic"]
            or sample.lead_mg_kg > self.MKM_LIMITS["lead"]
            or sample.cadmium_mg_kg > self.MKM_LIMITS["cadmium"]
        ):
            return "EXCEEDS_MKM_REMEDIATION_REQUIRED"
        if (
            sample.arsenic_mg_kg > self.KM_LIMITS["arsenic"]
            or sample.lead_mg_kg > self.KM_LIMITS["lead"]
            or sample.cadmium_mg_kg > self.KM_LIMITS["cadmium"]
        ):
            return "EXCEEDS_KM_INDUSTRIAL_ONLY"
        return "WITHIN_KM_SAFE"

    def evaluate_ndt(self, ndt: UltrasonicNdtReading) -> Dict[str, object]:
        wall_loss_pct = (
            (ndt.nominal_thickness_mm - ndt.measured_thickness_mm)
            / ndt.nominal_thickness_mm
            * 100.0
        )
        critical = ndt.hilbert_echo_anomaly or wall_loss_pct >= 20.0
        return {
            "wall_loss_pct": round(wall_loss_pct, 2),
            "critical_flaw": critical,
            "dispatch_sap_pm_order": critical,
        }
