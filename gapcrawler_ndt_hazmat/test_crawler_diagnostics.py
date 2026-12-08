import unittest

from gapcrawler_ndt_hazmat.crawler_diagnostics_stub import (
    CraneArmControllerStub,
    GasReading,
    HazmatDiagnosticsStub,
    SoilMetalSample,
    UltrasonicNdtReading,
)


class TestGAPcrawlerDiagnostics(unittest.TestCase):
    def test_crane_envelope_limits(self):
        crane = CraneArmControllerStub()
        ok = crane.validate_lift(mass_kg=28.5, reach_m=0.90)
        self.assertTrue(ok["accepted"])

        over_mass = crane.validate_lift(mass_kg=31.0, reach_m=0.80)
        self.assertFalse(over_mass["accepted"])

        over_reach = crane.validate_lift(mass_kg=15.0, reach_m=1.10)
        self.assertFalse(over_reach["accepted"])

    def test_gas_hazard_alerts(self):
        diag = HazmatDiagnosticsStub()
        safe = GasReading(ch4_lel_pct=0.5, co_ppm=2.0, h2s_ppm=0.0, o2_pct=20.9)
        self.assertEqual(diag.evaluate_gas_hazards(safe), [])

        hazard = GasReading(ch4_lel_pct=12.5, co_ppm=40.0, h2s_ppm=15.0, o2_pct=18.2)
        alerts = diag.evaluate_gas_hazards(hazard)
        self.assertEqual(
            set(alerts),
            {
                "CH4_EXPLOSIVE_WARNING",
                "CO_TOXIC_EXPOSURE",
                "H2S_IDLH_HAZARD",
                "O2_HYPOXIA_ALERT",
            },
        )

    def test_soil_epa_km_mkm_classification(self):
        diag = HazmatDiagnosticsStub()
        self.assertEqual(
            diag.classify_soil_epa(SoilMetalSample(5.0, 20.0, 0.2)),
            "WITHIN_KM_SAFE",
        )
        self.assertEqual(
            diag.classify_soil_epa(SoilMetalSample(15.0, 80.0, 1.0)),
            "EXCEEDS_KM_INDUSTRIAL_ONLY",
        )
        self.assertEqual(
            diag.classify_soil_epa(SoilMetalSample(30.0, 50.0, 0.5)),
            "EXCEEDS_MKM_REMEDIATION_REQUIRED",
        )

    def test_ultrasonic_ndt_evaluation(self):
        diag = HazmatDiagnosticsStub()
        healthy = diag.evaluate_ndt(UltrasonicNdtReading(10.0, 9.5, False))
        self.assertFalse(healthy["critical_flaw"])

        flawed = diag.evaluate_ndt(UltrasonicNdtReading(10.0, 7.5, True))
        self.assertTrue(flawed["critical_flaw"])
        self.assertTrue(flawed["dispatch_sap_pm_order"])


if __name__ == "__main__":
    unittest.main()
