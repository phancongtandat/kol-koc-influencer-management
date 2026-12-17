"""T20 - Kiểm thử các phần của Diệp: dữ liệu mẫu, lớp HopDong, đọc/ghi hopdong.txt,
CRUD hợp đồng, Linear Search, ROI/CPA/Engagement, thống kê, cảnh báo ROI âm,
lệnh NLP liên quan hợp đồng và chuẩn bị câu đọc (không cần giao diện hoặc micro).

Chạy: python -m unittest discover -s tests -v
"""
import os
import shutil
import tempfile
import unittest

from N1_code import (KOL, HopDong, QuanLyKOL, QuanLyHopDong, TroLyAo, linear_search,
                  tao_du_lieu_mau, chuan_bi_cau_noi)


class TestDiepTasks(unittest.TestCase):
    def setUp(self):
        self.thu_muc = tempfile.mkdtemp()
        self.file_kol = os.path.join(self.thu_muc, "kol.txt")
        self.file_hd = os.path.join(self.thu_muc, "hopdong.txt")
        self.kols = QuanLyKOL(self.file_kol)
        self.kols.them(KOL("K1", "An", "KOC", "TikTok", "Làm đẹp", 5000, 900000))
        self.hds = QuanLyHopDong(self.kols, self.file_hd)

    def tearDown(self):
        shutil.rmtree(self.thu_muc)

    # ---------------- T01 - Dữ liệu mẫu ----------------
    def test_tao_du_lieu_mau_it_nhat_10_ban_ghi(self):
        file_kol = os.path.join(self.thu_muc, "mau", "kol.txt")
        file_hd = os.path.join(self.thu_muc, "mau", "hopdong.txt")
        self.assertEqual(tao_du_lieu_mau(file_kol, file_hd), ["kol.txt", "hopdong.txt"])
        ql_kol = QuanLyKOL(file_kol)
        self.assertEqual(ql_kol.doc_file(), [])
        ql_hd = QuanLyHopDong(ql_kol, file_hd)
        self.assertEqual(ql_hd.doc_file(), [])
        self.assertGreaterEqual(len(ql_kol.danh_sach), 10)
        self.assertGreaterEqual(len(ql_hd.danh_sach), 10)
        # Lần sau không ghi đè dữ liệu đã có
        self.assertEqual(tao_du_lieu_mau(file_kol, file_hd), [])

    # ---------------- T03 - Lớp HopDong ----------------
    def test_hop_dong_khong_hop_le(self):
        cac_truong_hop = [
            ("H1", "K1", "C1", 0, 1, 1, 1),        # chi phí = 0
            ("H1", "K1", "C1", "abc", 1, 1, 1),    # chi phí không phải số
            ("H1", "K1", "C1", 100, -1, 1, 1),     # doanh thu âm
            ("", "K1", "C1", 100, 1, 1, 1),        # mã trống
            ("H1", "K1", "  ", 100, 1, 1, 1),      # tên chiến dịch trống
        ]
        for tham_so in cac_truong_hop:
            with self.assertRaises(ValueError):
                HopDong(*tham_so)

    # ---------------- T09 - Linear Search ----------------
    def test_linear_search(self):
        ds = [HopDong("H1", "K1", "C1", 100, 150, 5, 20), HopDong("H2", "K1", "C2", 100, 150, 5, 20)]
        self.assertEqual(linear_search(ds, "H2", "ma_hd"), 1)
        self.assertEqual(linear_search(ds, "NONE", "ma_hd"), -1)
        self.assertEqual(linear_search([], "NONE", "ma_hd"), -1)
        self.assertEqual(linear_search(self.kols.danh_sach, "K1", "ma_kol"), 0)

    # ---------------- T10 - ROI, CPA, Engagement ----------------
    def test_roi_cpa_engagement(self):
        h = HopDong("H1", "K1", "C1", 1000000, 1500000, 20, 100)
        self.assertEqual(h.tinh_roi(), 50.0)
        self.assertEqual(h.tinh_cpa(), 50000.0)
        self.assertEqual(h.tinh_engagement(5000), 2.0)
        self.assertIsNone(HopDong("H2", "K1", "C2", 100, 50, 0, 1).tinh_cpa())
        self.assertIsNone(h.tinh_engagement(0))

    # ---------------- T05/T07/T10/T12 - CRUD, lưu file, thống kê, cảnh báo ----------------
    def test_crud_hop_dong_va_luu_file(self):
        self.hds.them(HopDong("H1", "K1", "C1", 100, 150, 5, 20))
        self.assertEqual(self.hds.doc_file(), [])
        self.assertEqual(len(self.hds.danh_sach), 1)

        self.hds.sua(HopDong("h1", "K1", "C2", 100, 50, 5, 20))
        self.assertEqual(len(self.hds.hop_dong_lo()), 1)
        self.assertEqual(self.hds.thong_ke()["so_hop_dong_lo"], 1)

        with self.assertRaises(ValueError):
            self.hds.them(HopDong("H1", "K1", "C3", 100, 50, 5, 20))   # trùng mã
        with self.assertRaises(ValueError):
            self.hds.sua(HopDong("H9", "K1", "C3", 100, 50, 5, 20))    # sửa mã không tồn tại

        self.hds.xoa("H1")
        self.assertEqual(self.hds.doc_file(), [])
        self.assertEqual(self.hds.danh_sach, [])
        with self.assertRaises(ValueError):
            self.hds.xoa("H1")                                         # xóa mã không tồn tại

    def test_hop_dong_cua_kol_khong_ton_tai(self):
        with self.assertRaises(ValueError):
            self.hds.them(HopDong("H2", "K99", "C1", 100, 50, 1, 1))

    def test_khong_xoa_kol_dang_co_hop_dong(self):
        self.hds.them(HopDong("H1", "K1", "C1", 100, 150, 5, 20))
        with self.assertRaises(ValueError):
            self.kols.xoa("K1", self.hds)

    def test_file_hop_dong_co_dong_hong(self):
        file = open(self.file_hd, "w", encoding="utf-8")
        file.write("H1|K1|C1|100|150|5|20\n")      # đúng
        file.write("H2|K99|C2|100|150|5|20\n")     # KOL không tồn tại
        file.write("H3|K1|C3|0|150|5|20\n")        # chi phí = 0
        file.write("H1|K1|C4|100|150|5|20\n")      # trùng mã
        file.close()
        self.assertEqual(len(self.hds.doc_file()), 3)
        self.assertEqual(len(self.hds.danh_sach), 1)

    def test_thong_ke_va_xep_hang(self):
        self.kols.them(KOL("K2", "Bình", "KOL", "YouTube", "Game", 100000, 5000000))
        self.hds.them(HopDong("H1", "K1", "C1", 1000, 3000, 10, 500))
        self.hds.them(HopDong("H2", "K2", "C2", 1000, 500, 0, 2000))
        tk = self.hds.thong_ke()
        self.assertEqual(tk["so_hop_dong"], 2)
        self.assertEqual(tk["tong_chi_phi"], 2000)
        self.assertEqual(tk["tong_doanh_thu"], 3500)
        self.assertEqual(tk["roi_tong"], 75.0)
        self.assertEqual(tk["cpa_trung_binh"], 200.0)
        self.assertEqual(tk["engagement_trung_binh"], 6.0)   # (10% + 2%) / 2
        bang = self.kols.xep_hang_theo_roi(self.hds)
        self.assertEqual(bang[0].kol.ma_kol, "K1")
        self.assertEqual(bang[1].roi_tong_hop, -50.0)

    def test_thong_ke_khi_chua_co_hop_dong(self):
        tk = self.hds.thong_ke()
        self.assertIsNone(tk["roi_tong"])
        self.assertIsNone(tk["cpa_trung_binh"])

    # ---------------- T17/T18 - Lệnh liên quan hợp đồng và câu đọc ----------------
    def test_lenh_hop_dong_lo_va_thong_ke(self):
        tro_ly = TroLyAo(self.kols, self.hds)
        self.assertEqual(tro_ly.xu_ly_lenh("hợp đồng nào lỗ"), "Không có hợp đồng nào bị lỗ.")
        self.hds.them(HopDong("H1", "K1", "Kem", 1000, 500, 1, 1))
        self.assertTrue(tro_ly.xu_ly_lenh("Chiến dịch nào đang lỗ vậy?").startswith("Có 1 hợp đồng lỗ"))
        self.assertTrue(tro_ly.xu_ly_lenh("có hợp đồng nào ROI âm không").startswith("Có 1 hợp đồng lỗ"))
        self.assertTrue(tro_ly.xu_ly_lenh("thống kê").startswith("Hiện có 1 KOL/KOC và 1 hợp đồng"))
        self.assertTrue(tro_ly.xu_ly_lenh("xếp hạng KOL").startswith("Top KOL"))

    def test_chuan_bi_cau_noi(self):
        self.assertEqual(chuan_bi_cau_noi("2 hợp đồng, giá 1.500.000 đ."), "2 hợp đồng, giá 1.500.000 đồng.")
        self.assertEqual(chuan_bi_cau_noi("ROI 50.00%"), "tỷ suất hoàn vốn 50.00 phần trăm")


if __name__ == "__main__":
    unittest.main()
