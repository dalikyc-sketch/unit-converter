import unittest

from converter.length import convert_length


class TestLength(unittest.TestCase):
    def test_km_to_m(self):
        self.assertEqual(convert_length(1, "km", "m"), 1000)

    def test_cm_to_m(self):
        self.assertAlmostEqual(convert_length(250, "cm", "m"), 2.5)

    def test_mile_to_km(self):
        self.assertAlmostEqual(convert_length(1, "mi", "km"), 1.609344)

    def test_same_unit(self):
        self.assertEqual(convert_length(7, "m", "m"), 7)

    def test_negative(self):
        with self.assertRaises(ValueError):
            convert_length(-1, "m", "km")

    def test_unknown_unit(self):
        with self.assertRaises(ValueError):
            convert_length(1, "parsec", "m")


if __name__ == "__main__":
    unittest.main()
