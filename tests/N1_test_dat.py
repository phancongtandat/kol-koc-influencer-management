"""T19 - Kiểm thử các phần của Đạt: khung OOP, lớp KOL, đọc/ghi kol.txt, CRUD KOL,
Insertion Sort, gợi ý KOL và xử lý lệnh NLP (không cần giao diện hoặc micro).

Chạy: python -m unittest discover -s tests -v
"""
import os
import shutil
import tempfile
import unittest

import N1_code as main
from N1_code import KOL, QuanLyKOL, QuanLyHopDong, TroLyAo, insertion_sort, bo_dau, doc_so_tien


def tao_kol(ma, gia=1000000, followers=5000, ten="Test", loai="KOL", nen_tang="TikTok", linh_vuc="Làm đẹp"):
    return KOL(ma, ten, loai, nen_tang, linh_vuc, followers, gia)


class TestKhungChuongTrinh(unittest.TestCase):
    """T00 - Khung OOP và hàm main."""

    def test_co_ham_main(self):
        self.assertTrue(callable(main.main))

    def test_co_du_cac_lop(self):
        for ten in ("KOL", "HopDong", "QuanLyKOL", "QuanLyHopDong", "GiaoDien", "TroLyAo"):
            self.assertTrue(isinstance(getattr(main, ten), type))


class TestLopKOL(unittest.TestCase):
    """T02 - Lớp KOL, phân hạng và kiểm tra dữ liệu."""

    def test_phan_hang_dung_nguong(self):
        ket_qua = []
        for so in (9999, 10000, 99999, 100000, 999999, 1000000):
            ket_qua.append(tao_kol("K1", followers=so).phan_hang())
        self.assertEqual(ket_qua, ["Nano", "Micro", "Micro", "Macro", "Macro", "Mega"])

    def test_chuan_hoa_du_lieu(self):
        kol = KOL(" k01 ", " An ", "koc", "tiktok", "Làm đẹp", " 5000 ", "900000")
        self.assertEqual(kol.ma_kol, "K01")
        self.assertEqual(kol.ten, "An")
        self.assertEqual(kol.loai, "KOC")
        self.assertEqual(kol.nen_tang, "TikTok")
        self.assertEqual(kol.so_nguoi_theo_doi, 5000)

    def test_du_lieu_khong_hop_le(self):
        cac_truong_hop = [
            ("K1", "   ", "KOL", "TikTok", "X", 1, 1),      # tên trống
            ("", "A", "KOL", "TikTok", "X", 1, 1),          # mã trống
            ("K1", "A", "KOL", "TikTok", "X", "abc", 1),    # followers không phải số
            ("K1", "A", "KOL", "TikTok", "X", "1.5", 1),    # followers số thực
            ("K1", "A", "KOL", "TikTok", "X", -1, 1),       # followers âm
            ("K1", "A", "KOL", "TikTok", "X", 1, 0),        # giá booking = 0
            ("K1", "A", "KOL", "Zalo", "X", 1, 1),          # nền tảng sai
            ("K1", "A", "ABC", "TikTok", "X", 1, 1),        # loại sai
            ("K1", "A|B", "KOL", "TikTok", "X", 1, 1),      # chứa dấu |
        ]
        for tham_so in cac_truong_hop:
            with self.assertRaises(ValueError):
                KOL(*tham_so)

    def test_to_line(self):
        self.assertEqual(tao_kol("K1").to_line(), "K1|Test|KOL|TikTok|Làm đẹp|5000|1000000")


class TestQuanLyKOL(unittest.TestCase):
    """T04/T06 - Đọc/ghi kol.txt và CRUD KOL/KOC."""

    def setUp(self):
        self.thu_muc = tempfile.mkdtemp()
        self.ten_file = os.path.join(self.thu_muc, "kol.txt")
        self.ql = QuanLyKOL(self.ten_file)
        self.ql_hd = QuanLyHopDong(self.ql, os.path.join(self.thu_muc, "hopdong.txt"))

    def tearDown(self):
        shutil.rmtree(self.thu_muc)

    def test_file_khong_ton_tai_khong_lam_dung_chuong_trinh(self):
        loi = self.ql.doc_file()
        self.assertEqual(len(loi), 1)
        self.assertEqual(self.ql.danh_sach, [])

    def test_them_roi_doc_lai_tu_file(self):
        self.ql.them(tao_kol("K1"))
        self.ql.them(tao_kol("K2", ten="Bình Trần"))
        ql_moi = QuanLyKOL(self.ten_file)
        self.assertEqual(ql_moi.doc_file(), [])
        self.assertEqual(len(ql_moi.danh_sach), 2)
        self.assertEqual(ql_moi.tim_theo_ma("k2").ten, "Bình Trần")

    def test_them_trung_ma(self):
        self.ql.them(tao_kol("K1"))
        with self.assertRaises(ValueError):
            self.ql.them(tao_kol("k1"))

    def test_sua(self):
        self.ql.them(tao_kol("K1", gia=1000000))
        self.ql.sua(tao_kol("K1", gia=2000000))
        self.assertEqual(self.ql.tim_theo_ma("K1").gia_booking, 2000000)
        with self.assertRaises(ValueError):
            self.ql.sua(tao_kol("K9"))

    def test_xoa(self):
        self.ql.them(tao_kol("K1"))
        self.ql.xoa("k1", self.ql_hd)
        self.assertIsNone(self.ql.tim_theo_ma("K1"))
        with self.assertRaises(ValueError):
            self.ql.xoa("K1", self.ql_hd)
        with self.assertRaises(ValueError):
            self.ql.xoa("", self.ql_hd)

    def test_file_co_dong_hong_van_doc_duoc_dong_dung(self):
        file = open(self.ten_file, "w", encoding="utf-8")
        file.write("K1|A|KOL|TikTok|X|abc|100\n")      # followers sai
        file.write("K2|B|KOL|Zalo|X|10|100\n")         # nền tảng sai
        file.write("K3|C|KOL|TikTok|X|10\n")           # thiếu trường
        file.write("\n")                               # dòng trống được bỏ qua
        file.write("K4|D|KOC|Facebook|X|500|1000\n")   # đúng
        file.write("K4|E|KOC|Facebook|X|500|1000\n")   # trùng mã
        file.close()
        loi = self.ql.doc_file()
        self.assertEqual(len(loi), 4)
        self.assertEqual(len(self.ql.danh_sach), 1)
        self.assertEqual(self.ql.danh_sach[0].ma_kol, "K4")

    def test_tim_kiem_nhieu_tieu_chi(self):
        self.ql.them(tao_kol("K1", ten="Linh Beauty", linh_vuc="Làm đẹp", nen_tang="TikTok"))
        self.ql.them(tao_kol("K2", ten="Minh Tech", linh_vuc="Công nghệ", nen_tang="YouTube"))
        self.ql.them(tao_kol("K3", ten="An Nguyễn", linh_vuc="Làm đẹp", nen_tang="Instagram"))
        ket_qua = []
        for kol in self.ql.tim_kiem("lam dep", "TikTok"):
            ket_qua.append(kol.ma_kol)
        self.assertEqual(ket_qua, ["K1"])
        self.assertEqual(len(self.ql.tim_kiem("nguyen")), 1)
        self.assertEqual(self.ql.tim_kiem("khongco"), [])


class TestInsertionSort(unittest.TestCase):
    """T08 - Thuật toán Insertion Sort."""

    def ma_cua(self, danh_sach):
        ket_qua = []
        for kol in danh_sach:
            ket_qua.append(kol.ma_kol)
        return ket_qua

    def test_danh_sach_rong_va_mot_phan_tu(self):
        self.assertEqual(insertion_sort([], "gia_booking"), [])
        self.assertEqual(self.ma_cua(insertion_sort([tao_kol("A")], "gia_booking")), ["A"])

    def test_tang_dan_on_dinh(self):
        ds = [tao_kol("A", 300), tao_kol("B", 100), tao_kol("C", 300), tao_kol("D", 200)]
        insertion_sort(ds, "gia_booking")
        self.assertEqual(self.ma_cua(ds), ["B", "D", "A", "C"])

    def test_giam_dan_on_dinh(self):
        ds = [tao_kol("A", 300), tao_kol("B", 100), tao_kol("C", 300), tao_kol("D", 200)]
        insertion_sort(ds, "gia_booking", True)
        self.assertEqual(self.ma_cua(ds), ["A", "C", "D", "B"])

    def test_theo_followers(self):
        ds = [tao_kol("A", followers=10), tao_kol("B", followers=30), tao_kol("C", followers=20)]
        insertion_sort(ds, "so_nguoi_theo_doi", True)
        self.assertEqual(self.ma_cua(ds), ["B", "C", "A"])

    def test_tieu_chi_sai(self):
        with self.assertRaises(ValueError):
            insertion_sort([tao_kol("A"), tao_kol("B")], "khong_co")


class TestGoiY(unittest.TestCase):
    """T11 - Gợi ý KOL/KOC theo ngân sách."""

    def setUp(self):
        self.ql = QuanLyKOL("khong_dung.txt")
        self.ql.danh_sach = [
            tao_kol("K1", gia=25000000, followers=850000, nen_tang="TikTok"),
            tao_kol("C1", gia=1500000, followers=8500, nen_tang="TikTok"),
            tao_kol("C2", gia=3000000, followers=45000, nen_tang="TikTok", linh_vuc="Thời trang"),
            tao_kol("C3", gia=2000000, followers=12000, nen_tang="Facebook"),
        ]

    def ma_cua(self, danh_sach):
        ket_qua = []
        for kol in danh_sach:
            ket_qua.append(kol.ma_kol)
        return ket_qua

    def test_loc_ngan_sach_uu_tien_nhieu_followers(self):
        self.assertEqual(self.ma_cua(self.ql.goi_y(3000000)), ["C2", "C3", "C1"])

    def test_loc_nen_tang_va_linh_vuc(self):
        self.assertEqual(self.ma_cua(self.ql.goi_y(3000000, "tiktok")), ["C2", "C1"])
        self.assertEqual(self.ma_cua(self.ql.goi_y(3000000, "", "thoi trang")), ["C2"])

    def test_ngan_sach_khong_hop_le(self):
        for ngan_sach in ("", "abc", "0", "-5"):
            with self.assertRaises(ValueError):
                self.ql.goi_y(ngan_sach)


class TestXuLyLenh(unittest.TestCase):
    """T17 - Xử lý lệnh NLP: bỏ dấu, đọc số tiền, tìm KOL, gợi ý."""

    def setUp(self):
        self.ql = QuanLyKOL("khong_dung.txt")
        self.ql.danh_sach = [
            tao_kol("K01", ten="Linh Beauty", gia=25000000),
            tao_kol("C01", ten="An Nguyễn", loai="KOC", gia=1500000),
            tao_kol("C03", ten="Chi Lê", loai="KOC", gia=3000000, nen_tang="Facebook"),
            tao_kol("K02", ten="Bình Trần", gia=4000000),
        ]
        self.tro_ly = TroLyAo(self.ql, QuanLyHopDong(self.ql, "khong_dung.txt"))

    def test_bo_dau(self):
        self.assertEqual(bo_dau("Gợi Ý Đẹp"), "goi y dep")
        self.assertEqual(len(main.CHU_CO_DAU), len(main.CHU_KHONG_DAU))

    def test_doc_so_tien(self):
        self.assertEqual(doc_so_tien(["goi", "y", "3", "trieu"]), 3000000)
        self.assertEqual(doc_so_tien(["3tr"]), 3000000)
        self.assertEqual(doc_so_tien(["500k"]), 500000)
        self.assertEqual(doc_so_tien(["2,5", "trieu"]), 2500000)
        self.assertEqual(doc_so_tien(["3.000.000"]), 3000000)
        self.assertEqual(doc_so_tien(["3,000,000"]), 3000000)
        self.assertEqual(doc_so_tien(["tiktok"]), None)

    def test_lenh_tim_kol(self):
        self.assertIn("K01", self.tro_ly.xu_ly_lenh("Tìm KOL Linh Beauty"))
        self.assertIn("C03", self.tro_ly.xu_ly_lenh("tìm KOC chi"))
        self.assertIn("C01", self.tro_ly.xu_ly_lenh("tra cứu C01"))
        # "an" không được khớp nhầm với "Trần"
        tra_loi = self.tro_ly.xu_ly_lenh("hãy tìm an")
        self.assertIn("C01", tra_loi)
        self.assertNotIn("K02", tra_loi)
        self.assertTrue(self.tro_ly.xu_ly_lenh("tìm KOL Lò Văn").startswith("Không tìm thấy"))

    def test_lenh_goi_y(self):
        tra_loi = self.tro_ly.xu_ly_lenh("gợi ý KOL TikTok 5 triệu")
        self.assertIn("nền tảng TikTok", tra_loi)
        self.assertIn("Bình Trần", tra_loi)
        self.assertNotIn("Chi Lê", tra_loi)
        self.assertIn("Vui lòng cho biết ngân sách", self.tro_ly.xu_ly_lenh("gợi ý KOL"))

    def test_lenh_rong_va_khong_hieu(self):
        self.assertEqual(self.tro_ly.xu_ly_lenh("   "), "Vui lòng nhập hoặc nói câu lệnh.")
        self.assertTrue(self.tro_ly.xu_ly_lenh("hôm nay trời đẹp").startswith("Xin lỗi"))
        self.assertEqual(self.tro_ly.cau_tra_loi_cuoi, self.tro_ly.xu_ly_lenh("hôm nay trời đẹp"))


if __name__ == "__main__":
    unittest.main()
