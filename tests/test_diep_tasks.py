"""Kiểm thử nghiệp vụ các task của Diệp (không cần GUI hoặc microphone)."""
import tempfile
import unittest
from pathlib import Path
from main import KOL, HopDong, QuanLyKOL, QuanLyHopDong, DuLieuLoi, linear_search

class TestDiepTasks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        root = Path(self.temp.name)
        self.kols = QuanLyKOL(root / 'kol.txt')
        self.kols.them(KOL('K1', 'An', 'TikTok', 'Làm đẹp', 5000, 900000, 'KOC'))
        self.hds = QuanLyHopDong(self.kols, root / 'hopdong.txt')

    def tearDown(self): self.temp.cleanup()

    def test_linear_search(self):
        self.assertEqual(linear_search([HopDong('H1','K1','C1',100,150,5,20)],'H1'),0)
        self.assertEqual(linear_search([], 'NONE'),-1)

    def test_roi_and_cpa(self):
        h = HopDong('H1','K1','C1',100,150,5,20)
        self.assertEqual(h.roi(),50.0)
        self.assertEqual(h.cpa(),20.0)
        self.assertIsNone(HopDong('H2','K1','C2',100,50,0,1).cpa())

    def test_contract_crud_and_persistence(self):
        self.hds.them(HopDong('H1','K1','C1',100,150,5,20))
        self.assertEqual(len(self.hds.doc_file()),1)
        self.hds.sua('H1',HopDong('H1','K1','C2',100,50,5,20))
        self.assertEqual(len(self.hds.hop_dong_lo()),1)
        self.assertEqual(self.hds.thong_ke()['so_hop_dong_lo'],1)
        self.hds.xoa('H1')
        self.assertEqual(self.hds.doc_file(),[])

    def test_orphan_contract_rejected(self):
        with self.assertRaises(DuLieuLoi):
            self.hds.them(HopDong('H2','K99','C1',100,50,1,1))

if __name__ == '__main__': unittest.main()
