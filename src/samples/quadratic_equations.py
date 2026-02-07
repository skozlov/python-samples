from math import sqrt
from typing import Tuple


def solve_quadratic_equation(a: float, b: float, c: float) -> (None | float | Tuple[float, float]):
    if a == 0:
        if b == 0:
            return None
        else:
            return -c / b
    else:
        d = (b ** 2) - (4 * a * c)
        if d < 0:
            return None
        elif d == 0:
            return -b / (2 * a)
        else:
            d_root = sqrt(d)
            factor = 1 / (2 * a)
            return factor * (-b - d_root), factor * (-b + d_root)
