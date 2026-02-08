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
                    case Some(value):
                        actual = str(value * 2)
                    case _:
                        actual = ""
                self.assertEqual(expected, actual)

    def test_map(self):
        cases: list[Tuple[Option[int], Option[str]]] = [
            (empty_option, empty_option),
            (Some(2), Some("2")),
        ]
        for opt, expected in cases:
            with self.subTest(opt = opt, expected = expected):
                self.assertEqual(expected, opt.map(lambda value: str(value)))

    def test_filter(self):
        cases: list[Tuple[Option[int], Option[int]]] = [
            (empty_option, empty_option),
            (Some(1), empty_option),
            (Some(2), Some(2)),
        ]
        for opt, expected in cases:
            with self.subTest(opt = opt, expected = expected):
                self.assertEqual(expected, opt.filter(lambda value: value % 2 == 0))

if __name__ == '__main__':
    unittest.main()
