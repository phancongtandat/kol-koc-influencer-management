"""Kiem thu T00: import duoc khung ung dung."""
import unittest

import main


class TestSkeleton(unittest.TestCase):
    def test_has_entry_point(self):
        self.assertTrue(callable(main.main))

    def test_has_oop_classes(self):
        for name in ("KOL", "HopDong", "QuanLyKOL", "QuanLyHopDong", "GiaoDien", "TroLyAo"):
            self.assertTrue(isinstance(getattr(main, name), type))


if __name__ == "__main__":
    unittest.main()
