import unittest

from converter.mass import convert_mass


class TestMass(unittest.TestCase):
    def test_kg_to_g(self):
        self.assertEqual(convert_mass(2, "kg", "g"), 2000)

    def test_t_to_kg(self):
        self.assertEqual(convert_mass(1.5, "t", "kg"), 1500)

    def test_lb_to_kg(self):
        self.assertAlmostEqual(convert_mass(1, "lb", "kg"), 0.45359237)

    def test_negative(self):
        with self.assertRaises(ValueError):
            convert_mass(-5, "kg", "g")

    def test_not_a_number(self):
        with self.assertRaises(TypeError):
            convert_mass("10", "kg", "g")


if __name__ == "__main__":
    unittest.main()
