import unittest

from converter.common import convert_by_factor

FACTORS = {"a": 1.0, "b": 10.0}


class TestCommon(unittest.TestCase):
    def test_convert(self):
        self.assertEqual(convert_by_factor(5, "b", "a", FACTORS), 50)

    def test_same_unit(self):
        self.assertEqual(convert_by_factor(3, "a", "a", FACTORS), 3)

    def test_unknown_unit(self):
        with self.assertRaises(ValueError):
            convert_by_factor(1, "x", "a", FACTORS)

    def test_not_a_number(self):
        with self.assertRaises(TypeError):
            convert_by_factor("1", "a", "b", FACTORS)


if __name__ == "__main__":
    unittest.main()
