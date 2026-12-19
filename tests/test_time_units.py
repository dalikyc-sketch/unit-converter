import unittest

from converter.time_units import convert_time


class TestTime(unittest.TestCase):
    def test_h_to_min(self):
        self.assertEqual(convert_time(2, "h", "min"), 120)

    def test_day_to_h(self):
        self.assertEqual(convert_time(1, "day", "h"), 24)

    def test_ms_to_s(self):
        self.assertAlmostEqual(convert_time(1500, "ms", "s"), 1.5)

    def test_week_to_day(self):
        self.assertEqual(convert_time(1, "week", "day"), 7)

    def test_negative(self):
        with self.assertRaises(ValueError):
            convert_time(-1, "s", "min")


if __name__ == "__main__":
    unittest.main()
