import unittest
from string_utils import to_title_case, reverse


class TestStringUtils(unittest.TestCase):
    def test_title_case(self):
        self.assertEqual(to_title_case("data science"), "Data Science")
        self.assertEqual(to_title_case("UNIT TESTS"), "Unit Tests")

    def test_reverse(self):
        self.assertEqual(reverse("abc"), "cba")


if __name__ == "__main__":
    unittest.main(verbosity=2)


