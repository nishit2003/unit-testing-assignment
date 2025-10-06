import unittest
from counter import Counter


class TestCounter(unittest.TestCase):
    def setUp(self):
        self.counter = Counter()

    def tearDown(self):
        # Ensure reset is callable and leaves a known state
        self.counter.reset()

    def test_initial_value(self):
        self.assertEqual(self.counter.value, 0)

    def test_increment(self):
        self.counter.increment()
        self.assertEqual(self.counter.value, 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)


