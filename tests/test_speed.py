import unittest

from converter.speed import convert_speed


class TestSpeed(unittest.TestCase):
    def test_ms_to_kmh(self):
        self.assertAlmostEqual(convert_speed(10, "m/s", "km/h"), 36)

    def test_kmh_to_ms(self):
        self.assertAlmostEqual(convert_speed(72, "km/h", "m/s"), 20)

    def test_knot_to_kmh(self):
        self.assertAlmostEqual(convert_speed(1, "knot", "km/h"), 1.852)

    def test_negative(self):
        with self.assertRaises(ValueError):
            convert_speed(-3, "m/s", "km/h")


if __name__ == "__main__":
    unittest.main()
