import unittest

from converter.temperature import convert_temperature


class TestTemperature(unittest.TestCase):
    def test_c_to_f(self):
        self.assertAlmostEqual(convert_temperature(100, "C", "F"), 212)

    def test_f_to_c(self):
        self.assertAlmostEqual(convert_temperature(32, "F", "C"), 0)

    def test_c_to_k(self):
        self.assertAlmostEqual(convert_temperature(0, "C", "K"), 273.15)

    def test_minus_40(self):
        self.assertAlmostEqual(convert_temperature(-40, "C", "F"), -40)

    def test_below_absolute_zero(self):
        with self.assertRaises(ValueError):
            convert_temperature(-300, "C", "K")

    def test_unknown_unit(self):
        with self.assertRaises(ValueError):
            convert_temperature(10, "X", "C")


if __name__ == "__main__":
    unittest.main()
