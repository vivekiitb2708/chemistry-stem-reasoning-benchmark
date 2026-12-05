import unittest

from quantity_evaluation import diagnose, evaluate_quantities


def case(unit="kPa", expected=100):
    return dict(id="x", category="test", unit=unit, expected=expected, rtol=0.005, atol=1e-8)


class QuantityTests(unittest.TestCase):
    def test_pressure(self):
        for value, unit in [(100000, "Pa"), (1, "bar"), (0.1, "MPa"), (100, "kPa")]:
            with self.subTest(unit=unit):
                self.assertEqual(diagnose(case(), dict(value=value, unit=unit))["result"], "pass")

    def test_concentration(self):
        result = diagnose(case("mol/L", 0.2), dict(value=200, unit="mmol/L"))
        self.assertAlmostEqual(result["converted_value"], 0.2)
        self.assertTrue(result["unit_conversion"])

    def test_dimension_mismatch(self):
        self.assertEqual(diagnose(case(), dict(value=100, unit="V"))["result"], "dimension_mismatch")
        self.assertEqual(diagnose(case("pH", 3), dict(value=3, unit="1"))["result"], "dimension_mismatch")

    def test_molar_energy_not_particle_energy(self):
        self.assertEqual(diagnose(case("kJ/mol", 1), dict(value=1, unit="eV"))["result"], "dimension_mismatch")

    def test_unknown_unit(self):
        for unit in (None, [], "psi"):
            self.assertEqual(diagnose(case(), dict(value=100, unit=unit))["result"], "unknown_unit")

    def test_nonfinite_and_boolean(self):
        for value in (True, float("nan"), float("inf"), 10**400, "100"):
            self.assertEqual(diagnose(case(), dict(value=value, unit="kPa"))["result"], "invalid_number")

    def test_overflow(self):
        self.assertEqual(diagnose(case("Pa"), dict(value=1e308, unit="MPa"))["result"], "conversion_overflow")

    def test_wrong_value(self):
        self.assertEqual(diagnose(case(), dict(value=2, unit="bar"))["result"], "wrong_value")

    def test_missing_and_unknown_ids(self):
        self.assertEqual(evaluate_quantities([case()], {})["overall"]["outcomes"], {"missing_response": 1})
        with self.assertRaises(ValueError):
            evaluate_quantities([case()], {"extra": {}})

    def test_duplicate_dataset_ids(self):
        with self.assertRaises(ValueError):
            evaluate_quantities([case(), case()], {})

    def test_empty(self):
        self.assertIsNone(evaluate_quantities([], {})["overall"]["accuracy"])
