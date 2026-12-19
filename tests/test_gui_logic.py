import unittest

from converter.gui_logic import (category_names, convert_text, default_pair, format_number,
                                 label_to_unit, unit_label, units_of)


class TestGuiLogic(unittest.TestCase):
    def test_categories(self):
        self.assertEqual(len(category_names()), 6)
        self.assertIn("Длина", category_names())

    def test_every_unit_has_name(self):
        for cat in category_names():
            for unit in units_of(cat):
                self.assertNotEqual(unit_label(unit), f"{unit} ({unit})", unit)

    def test_label_roundtrip(self):
        for unit in ["km", "m/s", "C", "cm2"]:
            self.assertEqual(label_to_unit(unit_label(unit)), unit)

    def test_convert_ok(self):
        self.assertEqual(convert_text("Длина", "2,5", "km", "m"), (True, "2.5 km = 2500 m"))

    def test_convert_temperature(self):
        ok, text = convert_text("Температура", "100", "C", "F")
        self.assertTrue(ok)
        self.assertEqual(text, "100 C = 212 F")

    def test_empty(self):
        self.assertEqual(convert_text("Длина", "  ", "km", "m"), (False, "Введите число"))

    def test_not_a_number(self):
        self.assertEqual(convert_text("Длина", "abc", "km", "m"), (False, "Это не число"))

    def test_negative(self):
        ok, text = convert_text("Масса", "-5", "kg", "g")
        self.assertFalse(ok)
        self.assertIn("отрицательной", text)

    def test_default_pairs(self):
        self.assertEqual(default_pair("Длина"), ("km", "m"))
        for cat in category_names():
            src, dst = default_pair(cat)
            self.assertIn(src, units_of(cat))
            self.assertIn(dst, units_of(cat))

    def test_format_number(self):
        self.assertEqual(format_number(2500.0), "2500")
        self.assertEqual(format_number(0.5), "0.5")


if __name__ == "__main__":
    unittest.main()
