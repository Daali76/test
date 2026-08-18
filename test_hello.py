"""Sample tests for hello.py."""

import unittest

from hello import add, greet


class TestGreet(unittest.TestCase):
    def test_greets_name(self) -> None:
        self.assertEqual(greet("Dany"), "Hello, Dany!")

    def test_strips_whitespace(self) -> None:
        self.assertEqual(greet("  world  "), "Hello, world!")

    def test_rejects_empty_name(self) -> None:
        with self.assertRaises(ValueError):
            greet("   ")


class TestAdd(unittest.TestCase):
    def test_adds_positive_numbers(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_adds_negative_numbers(self) -> None:
        self.assertEqual(add(-1, 4), 3)


if __name__ == "__main__":
    unittest.main()
