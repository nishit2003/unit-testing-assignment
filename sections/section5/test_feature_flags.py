import unittest
from unittest import skip, expectedFailure
from feature_flags import new_feature_enabled


class TestFeatureFlags(unittest.TestCase):
    @skip("Feature not rolled out yet")
    def test_new_feature_behavior(self):
        self.assertTrue(new_feature_enabled())

    @expectedFailure
    def test_known_bug(self):
        # Deliberately failing assertion to demonstrate expectedFailure
        self.assertEqual(1, 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)


