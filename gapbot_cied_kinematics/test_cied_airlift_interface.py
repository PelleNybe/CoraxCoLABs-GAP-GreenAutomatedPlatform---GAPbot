import unittest

from gapbot_cied_kinematics.cied_airlift_interface import (
    AirliftStage,
    CiedScanSample,
    GAPbotCiedAirliftStub,
)


class TestGAPbotCiedAirlift(unittest.TestCase):
    def test_split_belly_inversion(self):
        bot = GAPbotCiedAirliftStub()
        self.assertEqual(bot.update_orientation(5.0), "UPRIGHT_NOMINAL")
        self.assertFalse(bot.inverted_mode)
        self.assertEqual(bot.update_orientation(172.0), "SPLIT_BELLY_INVERTED")
        self.assertTrue(bot.inverted_mode)

    def test_stanag_4680_detection_and_marker_drop(self):
        bot = GAPbotCiedAirliftStub()
        res = bot.evaluate_stanag_4680(
            CiedScanSample(
                gpr_depth_cm=18.5,
                gpr_dielectric_score=0.92,
                emi_pulse_score=0.85,
                ordnance_hint="PMN-2",
            )
        )
        self.assertTrue(res["detected"])
        self.assertTrue(res["physical_marker_dropped"])
        self.assertEqual(res["ordnance_class"], "PMN-2")
        self.assertEqual(res["markers_remaining"], 11)

    def test_five_stage_airlift_envelope_and_transitions(self):
        bot = GAPbotCiedAirliftStub()
        rejected = bot.request_aerial_airlift(attached_payload_kg=2.5)
        self.assertFalse(rejected["accepted"])

        accepted = bot.request_aerial_airlift(attached_payload_kg=1.2)
        self.assertTrue(accepted["accepted"])
        self.assertEqual(accepted["stage"], AirliftStage.VISUAL_RENDEZVOUS)

        expected = [
            AirliftStage.MAGNETIC_LATCH,
            AirliftStage.DOWNWASH_LIFT,
            AirliftStage.OBSTACLE_TRAVERSE,
            AirliftStage.SOFT_TOUCHDOWN_RELEASE,
            AirliftStage.IDLE,
        ]
        for stage in expected:
            self.assertEqual(bot.advance_airlift_stage(), stage)


if __name__ == "__main__":
    unittest.main()
