import unittest

def is_valid_serial(serial: str) -> bool:
    if not (7 <= len(serial) <= 10):
        return False
    if not serial[:4].isdigit():
        return False
    year = int(serial[:4])
    if year < 1990:
        return False
    if serial[4] != '_':
        return False
    return True


class TestSerialValidator(unittest.TestCase):

    # === HIGH PRIORITY ===
    def test_valid_min_length(self):
        self.assertTrue(is_valid_serial("1990_AB"))

    def test_valid_max_length(self):
        self.assertTrue(is_valid_serial("2024_ABCDEF"))

    def test_too_short(self):
        self.assertFalse(is_valid_serial("199_AB"))

    def test_too_long(self):
        self.assertFalse(is_valid_serial("2024_ABCDEFG"))

    def test_year_too_old(self):
        self.assertFalse(is_valid_serial("1989_ABC"))

    def test_no_underscore(self):
        self.assertFalse(is_valid_serial("1990AB12"))

    def test_invalid_year_format(self):
        self.assertFalse(is_valid_serial("ABCD_123"))

    # === MEDIUM PRIORITY ===
    def test_valid_year_boundary_min(self):
        self.assertTrue(is_valid_serial("1990_XYZ"))

    def test_valid_year_boundary_max(self):
        self.assertTrue(is_valid_serial("2099_1234"))

    def test_wrong_underscore_position(self):
        self.assertFalse(is_valid_serial("199_0ABC"))

if __name__ == "__main__":
    unittest.main()