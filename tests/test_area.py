import unittest

from converter.area import convert_area


class TestArea(unittest.TestCase):
    def test_ha_to_m2(self):
        self.assertEqual(convert_area(1, "ha", "m2"), 10000)

    def test_sotka_to_m2(self):
        self.assertEqual(convert_area(6, "a", "m2"), 600)

    def test_km2_to_ha(self):
        self.assertEqual(convert_area(1, "km2", "ha"), 100)

    def test_negative(self):
        with self.assertRaises(ValueError):
            convert_area(-1, "m2", "ha")


if __name__ == "__main__":
    unittest.main()
