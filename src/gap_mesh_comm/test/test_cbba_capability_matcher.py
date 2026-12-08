import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from gap_mesh_comm.cbba_capability_matcher import run_cbba_auction


class TestCBBACapabilityMatcher(unittest.TestCase):
    def test_cied_demining_auction_selects_bot_drone_pod(self):
        reqs = {
            "zero_compaction_18dof",
            "stanag_4680_gpr_emi",
            "mine_marker_drop",
            "magnetic_winch_5_5kg",
            "pneumatic_swap_45s",
        }
        bids = run_cbba_auction(reqs)
        self.assertEqual(bids[0]["unit_type"], "GAPbot")
        assigned_types = {b["unit_type"] for b in bids if b["assigned"]}
        self.assertEqual(assigned_types, {"GAPbot", "GAPdrone", "GAPpod"})

    def test_mining_hazmat_auction_selects_crawler_first(self):
        reqs = {
            "hazmat_10hz_gas",
            "ultrasonic_ndt_hilbert",
            "xrf_spectrometry_km_mkm",
            "crane_3dof_30kg",
        }
        bids = run_cbba_auction(reqs)
        self.assertEqual(bids[0]["unit_type"], "GAPcrawler")
        self.assertGreater(bids[0]["score"], 0.8)


if __name__ == "__main__":
    unittest.main()
