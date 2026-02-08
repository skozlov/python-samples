import unittest
from typing import Tuple

from src.samples.option import Option, empty_option, Some


class OptionTest(unittest.TestCase):
    def test_match(self):
        cases: list[Tuple[Option[int], str]] = [
            (empty_option, ""),
            (Some(3), "6")
        ]
        for opt, expected in cases:
            with self.subTest(opt = opt, expected = expected):
                match opt:
                    case Some(value=value):
                        actual = str(value * 2)
                    case _:
                        actual = ""
                self.assertEqual(expected, actual)


if __name__ == '__main__':
    unittest.main()
