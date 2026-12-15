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

def _atomic_write(path: Path, rows: Iterable[str]) -> None:
    """Ghi file tam roi thay the, tranh mat file cu neu ghi bi loi."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', newline='\n', delete=False, dir=str(path.parent), prefix='.tmp_', suffix='.txt') as output:
            temporary = Path(output.name)
            for row in rows:
                output.write(row + '\n')
            output.flush()
            os.fsync(output.fileno())
        os.replace(temporary, path)
    except OSError as exc:
        raise DuLieuLoi(f'Khong the ghi file {path.name}: {exc}') from exc
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()

def _load_lines(path: Path) -> list[str]:
    try:
        with path.open('r', encoding='utf-8-sig') as handle:
            return [(number, raw.strip()) for number, raw in enumerate(handle, 1) if raw.strip()]
    except FileNotFoundError:
        return []
    except (OSError, UnicodeError) as exc:
        raise DuLieuLoi(f'Khong the doc {path.name}: {exc}') from exc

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

    def to_line(self) -> str:
        return '|'.join(map(str, (self.ma_kol, self.ten, self.loai, self.nen_tang, self.linh_vuc, self.so_nguoi_theo_doi, self.gia_booking)))

    @staticmethod
    def from_line(line: str) -> 'KOL':
        f = line.split('|')
        if len(f) != 7:
            raise DuLieuLoi('Dong KOL phai co 7 truong.')
        return KOL(f[0], f[1], f[3], f[4], f[5], f[6], f[2])

    def __str__(self) -> str:
        return f'{self.ma_kol} - {self.ten} ({self.loai}, {self.phan_hang()})'

@dataclass
class HopDong:
    pass

class QuanLyKOL:

    def __init__(self, path: Path=KOL_FILE):
        self.path = Path(path)
        self.danh_sach: list[KOL] = []

    def doc_file(self):
        loaded = []
        ids = set()
        for number, line in _load_lines(self.path):
            try:
                kol = KOL.from_line(line)
                if kol.ma_kol in ids:
                    raise DuLieuLoi('Ma KOL trung.')
                ids.add(kol.ma_kol)
                loaded.append(kol)
            except DuLieuLoi as exc:
                raise DuLieuLoi(f'{self.path.name}, dong {number}: {exc}') from exc
        self.danh_sach = loaded
        return self.danh_sach

    def ghi_file(self, items: Optional[list[KOL]]=None):
        _atomic_write(self.path, [k.to_line() for k in (self.danh_sach if items is None else items)])

    def tim(self, ma_kol: str) -> Optional[KOL]:
        i = linear_search(self.danh_sach, ma_kol, 'ma_kol')
        return self.danh_sach[i] if i >= 0 else None

    def tim_kiem(self, keyword: str) -> list[KOL]:
        key = keyword.strip().casefold()
        return [k for k in self.danh_sach if any((key in v.casefold() for v in (k.ma_kol, k.ten, k.nen_tang, k.linh_vuc, k.loai)))]

    def them(self, kol: KOL):
        if self.tim(kol.ma_kol):
            raise DuLieuLoi('Ma KOL da ton tai.')
        new_items = self.danh_sach + [kol]
        self.ghi_file(new_items)
        self.danh_sach = new_items

    def sua(self, ma_kol: str, kol_moi: KOL):
        i = linear_search(self.danh_sach, ma_kol, 'ma_kol')
        if i == -1:
            raise DuLieuLoi('Khong tim thay KOL can sua.')
        if kol_moi.ma_kol != ma_kol:
            raise DuLieuLoi('Khong duoc doi ma KOL; hay sua cac truong khac.')
        new_items = self.danh_sach.copy()
        new_items[i] = kol_moi
        self.ghi_file(new_items)
        self.danh_sach = new_items

    def xoa(self, ma_kol: str, quan_ly_hd: Optional['QuanLyHopDong']=None):
        i = linear_search(self.danh_sach, ma_kol, 'ma_kol')
        if i == -1:
            raise DuLieuLoi('Khong tim thay KOL can xoa.')
        if quan_ly_hd and any((h.ma_kol == ma_kol for h in quan_ly_hd.danh_sach)):
            raise DuLieuLoi('KOL dang co hop dong. Hay xoa hop dong lien quan truoc.')
        new_items = self.danh_sach.copy()
        new_items.pop(i)
        self.ghi_file(new_items)
        self.danh_sach = new_items

    def sap_xep(self, tieu_chi: str='gia_booking', giam_dan: bool=False):
        new_items = self.danh_sach.copy()
        insertion_sort(new_items, tieu_chi, giam_dan)
        self.ghi_file(new_items)
        self.danh_sach = new_items
        return new_items

    def goi_y(self, ngan_sach, nen_tang: str='', linh_vuc: str='') -> list[KOL]:
        budget = _int(ngan_sach, 'Ngan sach')
        p = nen_tang.strip().casefold()
        category = linh_vuc.strip().casefold()
        matching = [k for k in self.danh_sach if k.gia_booking <= budget and (not p or p in k.nen_tang.casefold()) and (not category or category in k.linh_vuc.casefold())]
        insertion_sort(matching, 'gia_booking')
        return matching

    def roi_tong_hop(self, ma_kol: str, quan_ly_hd: 'QuanLyHopDong') -> Optional[float]:
        contracts = [h for h in quan_ly_hd.danh_sach if h.ma_kol == ma_kol]
        if not contracts:
            return None
        total_cost = sum((h.chi_phi for h in contracts))
        total_revenue = sum((h.doanh_thu for h in contracts))
        return (total_revenue - total_cost) / total_cost * 100 if total_cost else None

    def xep_hang(self, quan_ly_hd: 'QuanLyHopDong') -> list[tuple[KOL, Optional[float]]]:
        result = [(k, self.roi_tong_hop(k.ma_kol, quan_ly_hd)) for k in self.danh_sach]
        return sorted(result, key=lambda row: (row[1] is None, -(row[1] if row[1] is not None else 0)))

class QuanLyHopDong:
    pass

def insertion_sort(kols: list[KOL], tieu_chi: str='gia_booking', giam_dan: bool=False) -> list[KOL]:
    """Insertion Sort on dinh, sua truc tiep danh sach, tra ve chinh danh sach."""
    if tieu_chi not in ('gia_booking', 'so_nguoi_theo_doi'):
        raise DuLieuLoi('Tieu chi sap xep khong hop le.')
    for i in range(1, len(kols)):
        current = kols[i]
        key = getattr(current, tieu_chi)
        j = i - 1
        while j >= 0:
            prior = getattr(kols[j], tieu_chi)
            if not (prior < key if giam_dan else prior > key):
                break
            kols[j + 1] = kols[j]
            j -= 1
        kols[j + 1] = current
    return kols

class TroLyAo:
    pass

class GiaoDien:

    def __init__(self, root, quan_ly_kol: QuanLyKOL, quan_ly_hd: QuanLyHopDong, tro_ly: TroLyAo):
        import tkinter as tk
        from tkinter import ttk
        self.tk, self.ttk = (tk, ttk)
        self.root = root
        self.root.title('Quan ly KOL/KOC')

def main():
    import tkinter as tk
    root = tk.Tk()
    GiaoDien(root)
    root.mainloop()
if __name__ == '__main__':
    main()
