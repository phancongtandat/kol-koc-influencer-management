"""Quan ly KOL/KOC - cac thay doi PR theo task. Cac task khac chua duoc tich hop."""
from __future__ import annotations
import os
import argparse
import queue
import re
import subprocess
import sys
import tempfile
import threading
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Iterable, Optional
DATA_DIR = Path(__file__).resolve().parent / 'data'
KOL_FILE = DATA_DIR / 'kol.txt'
HOPDONG_FILE = DATA_DIR / 'hopdong.txt'
PLATFORMS = ('TikTok', 'Facebook', 'YouTube', 'Instagram')

class DuLieuLoi(ValueError):
    """Du lieu khong hop le, can hien thi thong bao cho nguoi dung."""

def _text(value, name: str) -> str:
    if not isinstance(value, str):
        raise DuLieuLoi(f'{name} phai la chuoi.')
    cleaned = value.strip()
    if not cleaned:
        raise DuLieuLoi(f'{name} khong duoc de trong.')
    if '|' in cleaned or '\n' in cleaned or '\r' in cleaned:
        raise DuLieuLoi(f'{name} khong duoc chua dau | hoac xuong dong.')
    return cleaned

def _int(value, name: str, minimum: int=0) -> int:
    if isinstance(value, bool):
        raise DuLieuLoi(f'{name} phai la so nguyen.')
    if isinstance(value, str):
        value = value.strip()
    try:
        if isinstance(value, float) and (not value.is_integer()):
            raise ValueError
        if isinstance(value, str) and (not re.fullmatch('[+-]?\\d+', value)):
            raise ValueError
        n = int(value)
    except (ValueError, TypeError, OverflowError):
        raise DuLieuLoi(f'{name} phai la so nguyen.') from None
    if n < minimum:
        raise DuLieuLoi(f'{name} phai >= {minimum}.')
    return n

def _money(n: Optional[float]) -> str:
    if n is None:
        return 'Khong xac dinh'
    return f'{n:,.0f}'.replace(',', '.') + ' đ'

def _percent(n: Optional[float]) -> str:
    return 'Khong xac dinh' if n is None else f'{n:.2f}%'

@dataclass
class KOL:
    ma_kol: str
    ten: str
    nen_tang: str
    linh_vuc: str
    so_nguoi_theo_doi: int
    gia_booking: int
    loai: str = 'KOL'

    def __post_init__(self):
        self.ma_kol = _text(self.ma_kol, 'Ma KOL')
        self.ten = _text(self.ten, 'Ten')
        self.nen_tang = _text(self.nen_tang, 'Nen tang')
        if self.nen_tang.casefold() not in [p.casefold() for p in PLATFORMS]:
            raise DuLieuLoi('Nen tang phai la TikTok, Facebook, YouTube hoac Instagram.')
        self.nen_tang = next((p for p in PLATFORMS if p.casefold() == self.nen_tang.casefold()))
        self.linh_vuc = _text(self.linh_vuc, 'Linh vuc')
        self.so_nguoi_theo_doi = _int(self.so_nguoi_theo_doi, 'Followers')
        self.gia_booking = _int(self.gia_booking, 'Gia booking')
        self.loai = _text(self.loai, 'Loai').upper()
        if self.loai not in ('KOL', 'KOC'):
            raise DuLieuLoi('Loai phai la KOL hoac KOC.')

    def phan_hang(self) -> str:
        n = self.so_nguoi_theo_doi
        if n < 10000:
            return 'Nano'
        if n < 100000:
            return 'Micro'
        if n < 1000000:
            return 'Macro'
        return 'Mega'

    def to_dict(self) -> dict:
        return vars(self).copy()

    @staticmethod
    def from_dict(data: dict) -> 'KOL':
        if not isinstance(data, dict):
            raise DuLieuLoi('Du lieu KOL phai la dictionary.')
        try:
            return KOL(**{key: data[key] for key in ('ma_kol', 'ten', 'nen_tang', 'linh_vuc', 'so_nguoi_theo_doi', 'gia_booking', 'loai')})
        except KeyError as exc:
            raise DuLieuLoi(f'Thieu truong {exc.args[0]}.') from exc

    def __str__(self) -> str:
        return f'{self.ma_kol} - {self.ten} ({self.loai}, {self.phan_hang()})'

@dataclass
class HopDong:
    pass

class QuanLyKOL:
    pass

class QuanLyHopDong:
    pass

class TroLyAo:
    pass

class GiaoDien:

    def __init__(self, root):
        self.root = root
        self.root.title('Quan ly KOL/KOC')

def main():
    import tkinter as tk
    root = tk.Tk()
    GiaoDien(root)
    root.mainloop()
if __name__ == '__main__':
    main()
