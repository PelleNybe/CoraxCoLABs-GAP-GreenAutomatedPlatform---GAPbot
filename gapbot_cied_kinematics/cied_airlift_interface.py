#!/usr/bin/env python3
"""
cied_airlift_interface.py

Public interface scaffolding for GAPbot (18-DOF Bionic Hexapod):
- Split-Belly invertible kinematics state
- NATO STANAG 4680 dual-sensor SFCW GPR (0.5-4.0 GHz, 35 cm) + EMI evaluation
- Physical marker drop via mine_marker_link
- 5-stage aerial airlift protocol with GAPdrone (5.5 kg magnetic winch)

Author: Corax CoLAB AB (https://coraxcolab.com)
"""

from dataclasses import dataclass
from enum import IntEnum
from typing import Dict


class AirliftStage(IntEnum):
    IDLE = 0
    VISUAL_RENDEZVOUS = 1
    MAGNETIC_LATCH = 2
    DOWNWASH_LIFT = 3
    OBSTACLE_TRAVERSE = 4
    SOFT_TOUCHDOWN_RELEASE = 5


@dataclass(frozen=True)
class CiedScanSample:
    gpr_depth_cm: float
    gpr_dielectric_score: float
    emi_pulse_score: float
    ordnance_hint: str = "minimum_metal_anomaly"


class GAPbotCiedAirliftStub:
    """Public contract for GAPbot C-IED scanning, Split-Belly recovery, and airlift."""

    DRY_MASS_KG = 3.8
    MAX_GROUND_PAYLOAD_KG = 4.5
    MAX_DRONE_WINCH_KG = 5.5
    MAX_GPR_DEPTH_CM = 35.0

    def __init__(self) -> None:
        self.inverted_mode: bool = False
        self.airlift_stage: AirliftStage = AirliftStage.IDLE
        self.markers_remaining: int = 12

    def update_orientation(self, roll_deg: float) -> str:
        """Engages Split-Belly invertible leg mapping when chassis is overturned."""
        self.inverted_mode = abs(roll_deg) > 120.0
        return "SPLIT_BELLY_INVERTED" if self.inverted_mode else "UPRIGHT_NOMINAL"

    def evaluate_stanag_4680(self, sample: CiedScanSample) -> Dict[str, object]:
        """Fuses SFCW GPR and Pulse-Induction EMI scores and drops a physical marker."""
        if sample.gpr_depth_cm < 0 or sample.gpr_depth_cm > self.MAX_GPR_DEPTH_CM:
            raise ValueError(f"GPR depth must be within 0..{self.MAX_GPR_DEPTH_CM} cm")
        fused_confidence = round(
            0.6 * sample.gpr_dielectric_score + 0.4 * sample.emi_pulse_score, 3
        )
        detected = fused_confidence >= 0.75
        marker_dropped = False
        if detected and self.markers_remaining > 0:
            self.markers_remaining -= 1
            marker_dropped = True
        return {
            "detected": detected,
            "ordnance_class": sample.ordnance_hint if detected else "none",
            "fused_confidence": fused_confidence,
            "depth_cm": sample.gpr_depth_cm,
            "physical_marker_dropped": marker_dropped,
            "markers_remaining": self.markers_remaining,
        }

    def request_aerial_airlift(self, attached_payload_kg: float) -> Dict[str, object]:
        """Verifies total airlift mass <= 5.5 kg GAPdrone winch limit and enters Stage 1."""
        total_mass_kg = round(self.DRY_MASS_KG + attached_payload_kg, 2)
        if total_mass_kg > self.MAX_DRONE_WINCH_KG:
            return {
                "accepted": False,
                "total_mass_kg": total_mass_kg,
                "stage": int(AirliftStage.IDLE),
                "reason": "Exceeds 5.5 kg GAPdrone Electro-Permanent Magnetic Winch limit",
            }
        self.airlift_stage = AirliftStage.VISUAL_RENDEZVOUS
        return {
            "accepted": True,
            "total_mass_kg": total_mass_kg,
            "stage": int(self.airlift_stage),
            "latch_frame": "docking_latch_link",
        }

    def advance_airlift_stage(self) -> AirliftStage:
        """Advances through the 5-stage automated aerial airlift state machine."""
        if self.airlift_stage == AirliftStage.IDLE:
            return AirliftStage.IDLE
        if self.airlift_stage == AirliftStage.SOFT_TOUCHDOWN_RELEASE:
            self.airlift_stage = AirliftStage.IDLE
        else:
            self.airlift_stage = AirliftStage(int(self.airlift_stage) + 1)
        return self.airlift_stage
