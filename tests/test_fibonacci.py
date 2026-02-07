import unittest

from src.samples.fibonacci import fibonacci


class FibonacciTest(unittest.TestCase):
    def test_fibonacci(self):
        cases = [
            (0, 0),
            (1, 1),
            (2, 1),
            (3, 2),
            (4, 3),
            (5, 5),
            (6, 8),
            (7, 13),
        ]
        for n, expected in cases:
            with self.subTest(n = n, expected = expected):
                self.assertEqual(expected, fibonacci(n))


if __name__ == '__main__':
    unittest.main()
