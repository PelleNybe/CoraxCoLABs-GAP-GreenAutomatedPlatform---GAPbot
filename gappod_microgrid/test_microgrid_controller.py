import unittest

from gappod_microgrid.microgrid_controller_stub import GAPpodMicrogridStub


class TestGAPpodMicrogrid(unittest.TestCase):
    def test_wind_and_rain_flight_interlock(self):
        pod = GAPpodMicrogridStub()
        self.assertFalse(pod.evaluate_flight_interlock(wind_speed_ms=9.5, heavy_rain=False))
        self.assertTrue(pod.evaluate_flight_interlock(wind_speed_ms=14.0, heavy_rain=False))
        self.assertTrue(pod.evaluate_flight_interlock(wind_speed_ms=5.0, heavy_rain=True))

    def test_pneumatic_battery_swap_under_45s(self):
        pod = GAPpodMicrogridStub()
        resp = pod.request_pneumatic_swap("gapbot_01", "GAPbot", incoming_soc_pct=18.0)
        self.assertTrue(resp["accepted"])
        self.assertLess(resp["estimated_swap_time_sec"], 45.0)
        self.assertEqual(resp["dispensed_soc_pct"], 100.0)

        bad = pod.request_pneumatic_swap("gapdrone_01", "GAPdrone", incoming_soc_pct=20.0)
        self.assertFalse(bad["accepted"])

    def test_aerial_inductive_charging_power(self):
        pod = GAPpodMicrogridStub(lifepo4_soc_pct=90.0)
        self.assertEqual(pod.aerial_inductive_charge_watts(True, 50.0), 1200.0)
        self.assertEqual(pod.aerial_inductive_charge_watts(True, 92.0), 600.0)
        self.assertEqual(pod.aerial_inductive_charge_watts(False, 50.0), 0.0)


if __name__ == "__main__":
    unittest.main()
