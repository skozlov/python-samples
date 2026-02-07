import unittest

from src.samples.quadratic_equations import solve_quadratic_equation


class QuadraticEquationsTest(unittest.TestCase):
    def test_solve_quadratic_equation(self):
        cases = [
            (0, 0, 0, None),
            (0, 0, 1, None),
            (0, 2, 0, 0),
            (0, 2, 5, -2.5),
            (2, 0, 0, 0),
            (1, 0, 0, 0),
            (1, 0, -4, (-2, 2)),
            (1, 0, 4, None),
            (1, 2, 1, -1),
            (1, 2, 2, None),
            (1, 2, 0, (-2, 0)),
            (2, 4, 2, -1),
        ]
        for a, b, c, expected in cases:
            with self.subTest(a = a, b = b, c = c, expected = expected):
                self.assertEqual(expected, solve_quadratic_equation(a, b, c))


if __name__ == '__main__':
    unittest.main()
