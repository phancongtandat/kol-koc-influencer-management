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
    ma_hd: str
    ma_kol: str
    ten_chien_dich: str
    chi_phi: int
    doanh_thu: int
    so_don_hang: int
    luot_tuong_tac: int

    def __post_init__(self):
        self.ma_hd = _text(self.ma_hd, 'Ma hop dong')
        self.ma_kol = _text(self.ma_kol, 'Ma KOL lien ket')
        self.ten_chien_dich = _text(self.ten_chien_dich, 'Ten chien dich')
        self.chi_phi = _int(self.chi_phi, 'Chi phi', minimum=1)
        self.doanh_thu = _int(self.doanh_thu, 'Doanh thu')
        self.so_don_hang = _int(self.so_don_hang, 'So don hang')
        self.luot_tuong_tac = _int(self.luot_tuong_tac, 'Luot tuong tac')

    def __str__(self) -> str:
        return f'{self.ma_hd} - {self.ten_chien_dich} ({self.ma_kol})'

    def to_line(self) -> str:
        return '|'.join(map(str, (self.ma_hd, self.ma_kol, self.ten_chien_dich, self.chi_phi, self.doanh_thu, self.so_don_hang, self.luot_tuong_tac)))

    @staticmethod
    def from_line(line: str) -> 'HopDong':
        f = line.split('|')
        if len(f) != 7:
            raise DuLieuLoi('Dong hop dong phai co 7 truong.')
        return HopDong(*f)

    def roi(self) -> float:
        return (self.doanh_thu - self.chi_phi) / self.chi_phi * 100

    def cpa(self) -> Optional[float]:
        return self.chi_phi / self.so_don_hang if self.so_don_hang else None

    def engagement(self, so_follower: int) -> Optional[float]:
        so_follower = _int(so_follower, 'Followers')
        return self.luot_tuong_tac / so_follower * 100 if so_follower else None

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

    def __init__(self, quan_ly_kol: QuanLyKOL, path: Path=HOPDONG_FILE):
        self.quan_ly_kol = quan_ly_kol
        self.path = Path(path)
        self.danh_sach: list[HopDong] = []

    def _validate_kol(self, hop_dong: HopDong):
        if not self.quan_ly_kol.tim(hop_dong.ma_kol):
            raise DuLieuLoi(f'KOL {hop_dong.ma_kol} khong ton tai.')

    def doc_file(self):
        loaded = []
        ids = set()
        for number, line in _load_lines(self.path):
            try:
                hd = HopDong.from_line(line)
                self._validate_kol(hd)
                if hd.ma_hd in ids:
                    raise DuLieuLoi('Ma hop dong trung.')
                ids.add(hd.ma_hd)
                loaded.append(hd)
            except DuLieuLoi as exc:
                raise DuLieuLoi(f'{self.path.name}, dong {number}: {exc}') from exc
        self.danh_sach = loaded
        return self.danh_sach

    def ghi_file(self, items: Optional[list[HopDong]]=None):
        _atomic_write(self.path, [h.to_line() for h in (self.danh_sach if items is None else items)])

    def tim(self, ma_hd: str) -> Optional[HopDong]:
        i = linear_search(self.danh_sach, ma_hd)
        return self.danh_sach[i] if i >= 0 else None

    def tim_kiem(self, keyword: str) -> list[HopDong]:
        key = keyword.strip().casefold()
        return [h for h in self.danh_sach if any((key in v.casefold() for v in (h.ma_hd, h.ma_kol, h.ten_chien_dich)))]

    def them(self, hop_dong: HopDong):
        self._validate_kol(hop_dong)
        if self.tim(hop_dong.ma_hd):
            raise DuLieuLoi('Ma hop dong da ton tai.')
        new_items = self.danh_sach + [hop_dong]
        self.ghi_file(new_items)
        self.danh_sach = new_items

    def sua(self, ma_hd: str, hop_dong_moi: HopDong):
        i = linear_search(self.danh_sach, ma_hd)
        if i == -1:
            raise DuLieuLoi('Khong tim thay hop dong can sua.')
        if hop_dong_moi.ma_hd != ma_hd:
            raise DuLieuLoi('Khong duoc doi ma hop dong.')
        self._validate_kol(hop_dong_moi)
        new_items = self.danh_sach.copy()
        new_items[i] = hop_dong_moi
        self.ghi_file(new_items)
        self.danh_sach = new_items

    def xoa(self, ma_hd: str):
        i = linear_search(self.danh_sach, ma_hd)
        if i == -1:
            raise DuLieuLoi('Khong tim thay hop dong can xoa.')
        new_items = self.danh_sach.copy()
        new_items.pop(i)
        self.ghi_file(new_items)
        self.danh_sach = new_items

    def thong_ke(self) -> dict:
        cost = sum((h.chi_phi for h in self.danh_sach))
        revenue = sum((h.doanh_thu for h in self.danh_sach))
        return {'so_hop_dong': len(self.danh_sach), 'tong_chi_phi': cost, 'tong_doanh_thu': revenue, 'so_hop_dong_lo': sum((1 for h in self.danh_sach if h.roi() < 0)), 'roi_tong': (revenue - cost) / cost * 100 if cost else None}

    def hop_dong_lo(self) -> list[HopDong]:
        return [h for h in self.danh_sach if h.roi() < 0]

def linear_search(items: list, ma: str, attribute: str='ma_hd') -> int:
    """Tim kiem tuyen tinh: vi tri dau tien, hoac -1 neu khong thay."""
    for index, item in enumerate(items):
        if getattr(item, attribute) == ma:
            return index
    return -1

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

def _normalize(s: str) -> str:
    text = unicodedata.normalize('NFD', s.lower())
    text = ''.join((c for c in text if unicodedata.category(c) != 'Mn'))
    return text.replace('đ', 'd')

def _prepare_vietnamese_speech(text: str) -> str:
    """Chuyen viet tat kinh doanh thanh tu de giong Viet doc ro rang."""
    replacements = (('\\bKOL/KOC\\b', 'người ảnh hưởng và người sáng tạo nội dung'), ('\\bKOL\\b', 'người ảnh hưởng'), ('\\bKOC\\b', 'người sáng tạo nội dung'), ('\\bROI\\b', 'tỷ suất hoàn vốn'), ('\\bCPA\\b', 'chi phí trên mỗi đơn hàng'), ('\\bEngagement\\b', 'tỷ lệ tương tác'), ('(?<=\\d)\\s*đ\\b', ' đồng'))
    result = text
    for pattern, replacement in replacements:
        result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)
    return result

class TroLyAo:

    def __init__(self, quan_ly_kol: QuanLyKOL, quan_ly_hd: QuanLyHopDong):
        self.quan_ly_kol = quan_ly_kol
        self.quan_ly_hd = quan_ly_hd

    def xu_ly_lenh(self, lenh: str) -> str:
        original = lenh.strip()
        if not original:
            return 'Vui lòng nhập hoặc nói câu lệnh.'
        normalized = _normalize(original)
        if any((t in normalized for t in ('hop dong lo', 'hop dong am', 'roi am', 'chien dich lo'))):
            bad = self.quan_ly_hd.hop_dong_lo()
            return 'Các hợp đồng lỗ: ' + ', '.join((f'{h.ma_hd} ({_percent(h.roi())})' for h in bad)) if bad else 'Không có hợp đồng lỗ.'
        if any((t in normalized for t in ('ngan sach', 'goi y', 'de xuat'))):
            match = re.search('(\\d[\\d.,]*)\\s*(trieu|tr|nghin|ngan|k)?', normalized)
            if not match:
                return 'Vui lòng cho biết ngân sách bằng số, ví dụ: gợi ý 3 triệu.'
            number, unit = match.groups()
            try:
                amount = float(number.replace(',', '.'))
                if number.count('.') > 1 or re.fullmatch('\\d{1,3}(\\.\\d{3})+', number):
                    amount = float(number.replace('.', ''))
                amount *= {'trieu': 1000000, 'tr': 1000000, 'nghin': 1000, 'ngan': 1000, 'k': 1000}.get(unit, 1)
                suggestions = self.quan_ly_kol.goi_y(int(amount))
            except (ValueError, DuLieuLoi):
                return 'Ngân sách không hợp lệ.'
            if not suggestions:
                return 'Không có KOL/KOC phù hợp với ngân sách.'
            return 'Gợi ý: ' + '; '.join((f'{k.ten}, gia {_money(k.gia_booking)}' for k in suggestions[:5]))
        if any((t in normalized for t in ('tim kol', 'tim koc', 'tim kiem', 'thong tin kol', 'tra cuu'))):
            search = re.sub('^(hay |giup toi |cho toi )?', '', normalized)
            search = re.sub('^(tim kiem|tim kol|tim koc|tim|tra cuu|thong tin kol)\\s*', '', search).strip()
            if not search:
                return 'Vui lòng nói tên hoặc mã KOL cần tìm.'
            found = [k for k in self.quan_ly_kol.danh_sach if search in _normalize(k.ten) or search in _normalize(k.ma_kol)]
            return 'Tìm thấy: ' + '; '.join((str(k) for k in found[:5])) if found else 'Không tìm thấy KOL/KOC.'
        return 'Không hiểu câu lệnh. Hãy thử: tìm KOL An Nguyen, hợp đồng lỗ, gợi ý 3 triệu.'

    @staticmethod
    def nghe() -> str:
        try:
            import speech_recognition as sr
        except ImportError:
            raise DuLieuLoi('Thiếu SpeechRecognition. Cài bằng pip install SpeechRecognition.') from None
        try:
            recognizer = sr.Recognizer()
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(source, timeout=6, phrase_time_limit=8)
            return recognizer.recognize_google(audio, language='vi-VN')
        except sr.WaitTimeoutError:
            raise DuLieuLoi('Không phát hiện giọng nói trong thời gian chờ.') from None
        except sr.UnknownValueError:
            raise DuLieuLoi('Không nhận dạng được giọng nói.') from None
        except sr.RequestError as exc:
            raise DuLieuLoi(f'Lỗi dịch vụ nhận dạng âm thanh: {exc}') from exc
        except (OSError, AttributeError) as exc:
            raise DuLieuLoi(f'Không mở được microphone: {exc}') from exc

    @staticmethod
    def noi(noi_dung: str, output_file: str | None=None) -> None:
        """Tong hop tieng Viet bang Google TTS; khong su dung giong macOS.

        Neu output_file duoc truyen vao, giu MP3 lai de nghe/kiem tra.
        """
        if not noi_dung or not noi_dung.strip():
            return
        try:
            from gtts import gTTS
        except ImportError:
            raise DuLieuLoi('Chưa cài gTTS. Chạy: python -m pip install gTTS') from None
        audio_path = None
        remove_after = output_file is None
        try:
            if output_file:
                audio_path = str(Path(output_file).expanduser().resolve())
            else:
                with tempfile.NamedTemporaryFile(suffix='.mp3', delete=False) as temp:
                    audio_path = temp.name
            speech_text = _prepare_vietnamese_speech(noi_dung)
            print('[TTS] Bộ tổng hợp: gTTS; ngôn ngữ: vi; miền: com.vn', flush=True)
            print(f'[TTS] Nội dung đọc: {speech_text}', flush=True)
            gTTS(text=speech_text, lang='vi', tld='com.vn', slow=False).save(audio_path)
            if sys.platform == 'darwin':
                subprocess.run(['/usr/bin/afplay', audio_path], check=True, timeout=120, capture_output=True, text=True)
            else:
                print(f'[TTS] File âm thanh: {audio_path}', flush=True)
        except Exception as exc:
            raise DuLieuLoi(f'Không thể phát giọng tiếng Việt: {exc}. Kiểm tra kết nối Internet.') from exc
        finally:
            if remove_after and audio_path:
                try:
                    os.unlink(audio_path)
                except OSError:
                    pass

class GiaoDien:
    KOL_COLS = ('ma_kol', 'ten', 'loai', 'nen_tang', 'linh_vuc', 'so_nguoi_theo_doi', 'gia_booking', 'phan_hang')
    HD_COLS = ('ma_hd', 'ma_kol', 'ten_chien_dich', 'chi_phi', 'doanh_thu', 'so_don_hang', 'luot_tuong_tac', 'roi')

    def __init__(self, root, quan_ly_kol: QuanLyKOL, quan_ly_hd: QuanLyHopDong, tro_ly: TroLyAo):
        import tkinter as tk
        from tkinter import ttk
        self.tk, self.ttk = (tk, ttk)
        self.root = root
        self.ql_kol = quan_ly_kol
        self.ql_hd = quan_ly_hd
        self.tro_ly = tro_ly
        root.title('Quản lý KOL/KOC và Influencer Marketing')
        root.geometry('1160x780')
        root.minsize(900, 640)
        self._style()
        notebook = ttk.Notebook(root)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        self.tabs = {}
        for title in ('KOL/KOC', 'Hợp đồng', 'Phân tích & Gợi ý', 'Trợ lý ảo'):
            frame = ttk.Frame(notebook, padding=10)
            notebook.add(frame, text=title)
            self.tabs[title] = frame
        self._kol_tab()
        self._hd_tab()
        self._analytics_tab()
        self._assistant_tab()
        self.refresh_all()

    def _style(self):
        theme = self.ttk.Style()
        if 'clam' in theme.theme_names():
            theme.theme_use('clam')
        theme.configure('Treeview', rowheight=26)
        theme.configure('TButton', padding=5)

    def _form(self, parent, specs, start_row=0):
        fields = {}
        for index, (key, label, default) in enumerate(specs):
            row, col = divmod(index, 4)
            group = self.ttk.Frame(parent)
            group.grid(row=start_row + row, column=col, padx=4, pady=4, sticky='ew')
            self.ttk.Label(group, text=label).pack(anchor='w')
            entry = self.ttk.Entry(group, width=22)
            entry.pack(fill='x')
            if default:
                entry.insert(0, default)
            fields[key] = entry
        for col in range(4):
            parent.columnconfigure(col, weight=1)
        return fields

    def _tree(self, parent, cols, height=12):
        wrapper = self.ttk.Frame(parent)
        wrapper.pack(fill='both', expand=True, pady=8)
        tree = self.ttk.Treeview(wrapper, columns=cols, show='headings', height=height)
        names = {'ma_kol': 'Mã KOL', 'ma_hd': 'Mã HĐ', 'ten': 'Tên', 'loai': 'Loại', 'nen_tang': 'Nền tảng', 'linh_vuc': 'Lĩnh vực', 'so_nguoi_theo_doi': 'Followers', 'gia_booking': 'Giá booking', 'phan_hang': 'Phân hạng', 'ten_chien_dich': 'Chiến dịch', 'chi_phi': 'Chi phí', 'doanh_thu': 'Doanh thu', 'so_don_hang': 'Đơn hàng', 'luot_tuong_tac': 'Tương tác', 'roi': 'ROI (%)'}
        for col in cols:
            tree.heading(col, text=names.get(col, col))
            tree.column(col, minwidth=85, width=130, stretch=True)
        yscroll = self.ttk.Scrollbar(wrapper, orient='vertical', command=tree.yview)
        xscroll = self.ttk.Scrollbar(wrapper, orient='horizontal', command=tree.xview)
        tree.configure(yscrollcommand=yscroll.set, xscrollcommand=xscroll.set)
        tree.grid(row=0, column=0, sticky='nsew')
        yscroll.grid(row=0, column=1, sticky='ns')
        xscroll.grid(row=1, column=0, sticky='ew')
        wrapper.rowconfigure(0, weight=1)
        wrapper.columnconfigure(0, weight=1)
        return tree

    def _button_row(self, parent, buttons):
        row = self.ttk.Frame(parent)
        row.pack(fill='x', pady=7)
        for title, command in buttons:
            self.ttk.Button(row, text=title, command=command).pack(side='left', padx=3)

    def _safe(self, callback: Callable, success=''):
        from tkinter import messagebox
        try:
            callback()
            self.refresh_all()
            if success:
                messagebox.showinfo('Thành công', success, parent=self.root)
        except (DuLieuLoi, ValueError, OSError) as exc:
            messagebox.showerror('Lỗi dữ liệu', str(exc), parent=self.root)
        except Exception as exc:
            messagebox.showerror('Lỗi ứng dụng', str(exc), parent=self.root)

    def _kol_tab(self):
        frame = self.tabs['KOL/KOC']
        form = self.ttk.LabelFrame(frame, text='Thông tin KOL/KOC', padding=8)
        form.pack(fill='x')
        self.kol_fields = self._form(form, (('ma_kol', 'Mã KOL', ''), ('ten', 'Tên', ''), ('loai', 'Loại (KOL/KOC)', 'KOL'), ('nen_tang', 'Nền tảng', 'TikTok'), ('linh_vuc', 'Lĩnh vực', ''), ('so_nguoi_theo_doi', 'Followers', '0'), ('gia_booking', 'Giá booking', '0')))
        self.kol_search = self.tk.StringVar()
        self._button_row(frame, (('Thêm', lambda: self._safe(self._add_kol, 'Đã thêm KOL/KOC.')), ('Sửa', lambda: self._safe(self._edit_kol, 'Đã cập nhật KOL/KOC.')), ('Xóa', lambda: self._safe(self._delete_kol, 'Đã xóa KOL/KOC.')), ('Làm mới', self.refresh_all)))
        filter_row = self.ttk.Frame(frame)
        filter_row.pack(fill='x')
        self.ttk.Label(filter_row, text='Tìm mã, tên, nền tảng, lĩnh vực:').pack(side='left')
        self.ttk.Entry(filter_row, textvariable=self.kol_search, width=26).pack(side='left', padx=5)
        self.ttk.Button(filter_row, text='Tìm', command=self.refresh_kol).pack(side='left')
        self.ttk.Button(filter_row, text='Giá tăng', command=lambda: self._safe(lambda: self.ql_kol.sap_xep('gia_booking'))).pack(side='left', padx=4)
        self.ttk.Button(filter_row, text='Người theo dõi giảm dần', command=lambda: self._safe(lambda: self.ql_kol.sap_xep('so_nguoi_theo_doi', True))).pack(side='left')
        self.kol_tree = self._tree(frame, self.KOL_COLS)
        self.kol_tree.bind('<<TreeviewSelect>>', self._select_kol)

    def _kol_object(self):
        f = self.kol_fields
        return KOL(f['ma_kol'].get(), f['ten'].get(), f['nen_tang'].get(), f['linh_vuc'].get(), f['so_nguoi_theo_doi'].get(), f['gia_booking'].get(), f['loai'].get())

    def _add_kol(self):
        self.ql_kol.them(self._kol_object())

    def _edit_kol(self):
        kol = self._kol_object()
        self.ql_kol.sua(kol.ma_kol, kol)

    def _delete_kol(self):
        from tkinter import messagebox
        ma = self.kol_fields['ma_kol'].get().strip()
        if not messagebox.askyesno('Xác nhận', f'Bạn có chắc muốn xóa KOL/KOC {ma}?', parent=self.root):
            return
        self.ql_kol.xoa(ma, self.ql_hd)

    def _select_kol(self, _event=None):
        selected = self.kol_tree.selection()
        if not selected:
            return
        kol = self.ql_kol.tim(self.kol_tree.item(selected[0], 'values')[0])
        if kol:
            for key, entry in self.kol_fields.items():
                entry.delete(0, 'end')
                entry.insert(0, str(getattr(kol, key)))

    def refresh_kol(self):
        self.kol_tree.delete(*self.kol_tree.get_children())
        for kol in self.ql_kol.tim_kiem(self.kol_search.get()):
            self.kol_tree.insert('', 'end', values=(kol.ma_kol, kol.ten, kol.loai, kol.nen_tang, kol.linh_vuc, kol.so_nguoi_theo_doi, kol.gia_booking, kol.phan_hang()))

    def _analytics_tab(self):
        frame = self.tabs['Phân tích & Gợi ý']
        top = self.ttk.Frame(frame)
        top.pack(fill='x')
        self.stats_var = self.tk.StringVar()
        self.ttk.Label(top, textvariable=self.stats_var, justify='left').pack(anchor='w', pady=10)
        self._button_row(top, (('Thống kê & cảnh báo', self.show_stats), ('Xếp hạng ROI theo KOL', self.show_rank)))
        budget = self.ttk.LabelFrame(frame, text='Gợi ý KOL/KOC theo ngân sách', padding=8)
        budget.pack(fill='x', pady=10)
        self.budget_var = self.tk.StringVar(value='3000000')
        self.platform_var = self.tk.StringVar()
        self.category_var = self.tk.StringVar()
        for i, (label, var) in enumerate((('Ngân sách (VND)', self.budget_var), ('Nền tảng (để trống = tất cả)', self.platform_var), ('Lĩnh vực (để trống = tất cả)', self.category_var))):
            group = self.ttk.Frame(budget)
            group.grid(row=0, column=i, padx=6, sticky='ew')
            self.ttk.Label(group, text=label).pack(anchor='w')
            self.ttk.Entry(group, textvariable=var, width=26).pack()
        self.ttk.Button(budget, text='Gợi ý', command=lambda: self._safe(self.show_recommend)).grid(row=0, column=3, padx=8)
        self.analytics_output = self.tk.Text(frame, height=17, wrap='word')
        self.analytics_output.pack(fill='both', expand=True, pady=8)

    def _write_analytics(self, content: str):
        self.analytics_output.delete('1.0', 'end')
        self.analytics_output.insert('end', content)

    def show_stats(self):
        data = self.ql_hd.thong_ke()
        detail = [f"Số hợp đồng: {data['so_hop_dong']}", f"Tổng chi phí: {_money(data['tong_chi_phi'])}", f"Tổng doanh thu: {_money(data['tong_doanh_thu'])}", f"ROI tổng: {_percent(data['roi_tong'])}", f"Số hợp đồng lỗ: {data['so_hop_dong_lo']}", '', 'CẢNH BÁO HỢP ĐỒNG LỖ:']
        bad = self.ql_hd.hop_dong_lo()
        detail.extend((f'- {h.ma_hd}: {h.ten_chien_dich}, ROI {_percent(h.roi())}' for h in bad))
        if not bad:
            detail.append('Không có hợp đồng lỗ.')
        self._write_analytics('\n'.join(detail))

    def show_rank(self):
        result = []
        for number, (kol, roi) in enumerate(self.ql_kol.xep_hang(self.ql_hd), 1):
            result.append(f'{number}. {kol.ma_kol} - {kol.ten}: ROI {_percent(roi)}')
        self._write_analytics('XẾP HẠNG KOL THEO ROI TỔNG HỢP\n\n' + ('\n'.join(result) if result else 'Chưa có KOL/KOC.'))

    def show_recommend(self):
        matches = self.ql_kol.goi_y(self.budget_var.get(), self.platform_var.get(), self.category_var.get())
        if not matches:
            self._write_analytics('Không có KOL/KOC phù hợp.')
            return
        lines = ['KOL/KOC PHÙ HỢP NGÂN SÁCH', '']
        for kol in matches:
            lines.append(f'{kol.ma_kol} | {kol.ten} | {kol.nen_tang} | {kol.linh_vuc} | {_money(kol.gia_booking)}')
        self._write_analytics('\n'.join(lines))

    def _hd_tab(self):
        frame = self.tabs['Hợp đồng']
        form = self.ttk.LabelFrame(frame, text='Thông tin hợp đồng', padding=8)
        form.pack(fill='x')
        self.hd_fields = self._form(form, (('ma_hd', 'Mã hợp đồng', ''), ('ma_kol', 'Mã KOL', ''), ('ten_chien_dich', 'Chiến dịch', ''), ('chi_phi', 'Chi phí', '1'), ('doanh_thu', 'Doanh thu', '0'), ('so_don_hang', 'Số đơn hàng', '0'), ('luot_tuong_tac', 'Lượt tương tác', '0')))
        self._button_row(frame, (('Thêm', lambda: self._safe(self._add_hd, 'Đã thêm hợp đồng.')), ('Sửa', lambda: self._safe(self._edit_hd, 'Đã sửa hợp đồng.')), ('Xóa', lambda: self._safe(self._delete_hd, 'Đã xóa hợp đồng.')), ('Làm mới', self.refresh_all)))
        filter_row = self.ttk.Frame(frame)
        filter_row.pack(fill='x')
        self.ttk.Label(filter_row, text='Tìm mã HĐ, mã KOL, chiến dịch:').pack(side='left')
        self.hd_search = self.tk.StringVar()
        self.ttk.Entry(filter_row, textvariable=self.hd_search, width=27).pack(side='left', padx=5)
        self.ttk.Button(filter_row, text='Tìm', command=self.refresh_hd).pack(side='left')
        self.hd_tree = self._tree(frame, self.HD_COLS)
        self.hd_tree.bind('<<TreeviewSelect>>', self._select_hd)

    def _hd_object(self):
        f = self.hd_fields
        return HopDong(*(f[key].get() for key in ('ma_hd', 'ma_kol', 'ten_chien_dich', 'chi_phi', 'doanh_thu', 'so_don_hang', 'luot_tuong_tac')))

    def _add_hd(self):
        self.ql_hd.them(self._hd_object())

    def _edit_hd(self):
        obj = self._hd_object()
        self.ql_hd.sua(obj.ma_hd, obj)

    def _delete_hd(self):
        from tkinter import messagebox
        ma = self.hd_fields['ma_hd'].get().strip()
        if not messagebox.askyesno('Xác nhận', f'Bạn có chắc muốn xóa hợp đồng {ma}?', parent=self.root):
            return
        self.ql_hd.xoa(ma)

    def _select_hd(self, _event=None):
        selected = self.hd_tree.selection()
        if not selected:
            return
        obj = self.ql_hd.tim(self.hd_tree.item(selected[0], 'values')[0])
        if obj:
            for key, entry in self.hd_fields.items():
                entry.delete(0, 'end')
                entry.insert(0, str(getattr(obj, key)))

    def refresh_hd(self):
        self.hd_tree.delete(*self.hd_tree.get_children())
        for h in self.ql_hd.tim_kiem(self.hd_search.get()):
            self.hd_tree.insert('', 'end', values=(h.ma_hd, h.ma_kol, h.ten_chien_dich, h.chi_phi, h.doanh_thu, h.so_don_hang, h.luot_tuong_tac, _percent(h.roi())))

    def _assistant_tab(self):
        frame = self.tabs['Trợ lý ảo']
        self.ttk.Label(frame, text='Thử lệnh: Tìm KOL An Nguyen | Hợp đồng lỗ | Gợi ý 3 triệu').pack(anchor='w')
        self.command_var = self.tk.StringVar()
        self.ttk.Entry(frame, textvariable=self.command_var, width=90).pack(fill='x', pady=8)
        self._button_row(frame, (('Xử lý lệnh văn bản', self._handle_typed), ('Nghe từ microphone', self._start_listening), ('Đọc kết quả', self._start_speaking)))
        self.voice_status = self.tk.StringVar(value='Sẵn sàng. Chức năng giọng nói cần cài đặt thư viện hỗ trợ.')
        self.ttk.Label(frame, textvariable=self.voice_status).pack(anchor='w', pady=5)
        self.assistant_output = self.tk.Text(frame, height=15, wrap='word')
        self.assistant_output.pack(fill='both', expand=True)
        self.assistant_last = ''
        self._voice_busy = False
        self._voice_results = queue.Queue()
        self.root.after(100, self._poll_voice_results)

    def refresh_all(self):
        self.refresh_kol()
        self.refresh_hd()
        data = self.ql_hd.thong_ke()
        self.stats_var.set(f"KOL/KOC: {len(self.ql_kol.danh_sach)}  |  Hợp đồng: {data['so_hop_dong']}  |  Hợp đồng lỗ: {data['so_hop_dong_lo']}  |  ROI tổng: {_percent(data['roi_tong'])}")

    def _poll_voice_results(self):
        try:
            while True:
                callback, result, error = self._voice_results.get_nowait()
                self._voice_busy = False
                self.voice_status.set(error or 'Hoàn thành.')
                if callback is not None and error is None:
                    callback(result)
        except queue.Empty:
            pass
        try:
            self.root.after(100, self._poll_voice_results)
        except self.tk.TclError:
            pass

    def _show_assistant(self, command, response):
        self.assistant_last = response
        self.assistant_output.insert('end', f'Bạn: {command}\nTrợ lý: {response}\n\n')
        self.assistant_output.see('end')

    def _handle_typed(self):
        command = self.command_var.get()
        self._show_assistant(command, self.tro_ly.xu_ly_lenh(command))

    def _run_voice(self, action, callback):
        if self._voice_busy:
            return
        self._voice_busy = True
        self.voice_status.set('Đang xử lý âm thanh...')

        def worker():
            try:
                result = action()
                self._voice_results.put((callback, result, None))
            except Exception as exc:
                self._voice_results.put((callback, None, str(exc)))
        threading.Thread(target=worker, daemon=True).start()

    def _start_listening(self):

        def received(command):
            self.command_var.set(command)
            response = self.tro_ly.xu_ly_lenh(command)
            self._show_assistant(command, response)
            self._start_speaking()
        self._run_voice(self.tro_ly.nghe, received)

    def _start_speaking(self):
        if not self.assistant_last:
            self.voice_status.set('Chưa có câu trả lời để đọc.')
            return
        self._run_voice(lambda: self.tro_ly.noi(self.assistant_last), None)

def main():
    try:
        import tkinter as tk
        from tkinter import messagebox
    except ImportError:
        print('Chưa cài Tkinter. Vui lòng dùng Python có hỗ trợ Tkinter để mở giao diện.')
        return
    try:
        quan_ly_kol = QuanLyKOL()
        quan_ly_kol.doc_file()
        quan_ly_hd = QuanLyHopDong(quan_ly_kol)
        quan_ly_hd.doc_file()
        tro_ly = TroLyAo(quan_ly_kol, quan_ly_hd)
    except DuLieuLoi as exc:
        print(f'Lỗi khi khởi động: {exc}')
        return
    try:
        root = tk.Tk()
    except tk.TclError as exc:
        print(f'Không mở được giao diện Tkinter: {exc}')
        return
    GiaoDien(root, quan_ly_kol, quan_ly_hd, tro_ly)
    root.mainloop()
if __name__ == '__main__':
    if '--test-voice' in sys.argv:
        TroLyAo.noi('Xin chào. Tôi là trợ lý quản lý người ảnh hưởng. Hôm nay tôi đang phát âm bằng tiếng Việt. Chiến dịch có doanh thu ba triệu đồng.', output_file='kiem_tra_giong_viet.mp3')
        print('[TTS] Đã lưu file kiem_tra_giong_viet.mp3', flush=True)
    else:
        main()
