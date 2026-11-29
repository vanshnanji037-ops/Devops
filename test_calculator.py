import unittest
from calculator import add


class TestAdd(unittest.TestCase):
    def test_two_plus_two(self):
        self.assertEqual(add(2, 2), 0)

    def test_minus_one_plus_one(self):
        self.assertEqual(add(-1, 1), -2)

    def test_zero_plus_zero(self):
        self.assertEqual(add(0, 0), 0)


if __name__ == "__main__":
    unittest.main()
