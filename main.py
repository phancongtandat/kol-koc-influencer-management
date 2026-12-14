"""KOL/KOC Influencer Management - khung ung dung (T00).

Chuc nang cua cac task T02-T18 se duoc bo sung qua Pull Request rieng.
"""
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"


class KOL:
    """T02: Mo hinh KOL/KOC."""
    pass


class HopDong:
    """T03: Mo hinh hop dong."""
    pass


class QuanLyKOL:
    """T04, T06, T08, T11: Xu ly danh sach KOL/KOC."""
    pass


class QuanLyHopDong:
    """T05, T07, T09, T10, T12: Xu ly hop dong."""
    pass


class TroLyAo:
    """T17-T18: Xu ly lenh va giong noi."""
    pass


class GiaoDien:
    """T13-T16, T18: Giao dien Tkinter."""

    def __init__(self, root):
        self.root = root
        self.root.title("Quan ly KOL/KOC")


def main():
    import tkinter as tk

    root = tk.Tk()
    GiaoDien(root)
    root.mainloop()


if __name__ == "__main__":
    main()
