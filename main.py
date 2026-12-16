"""HỆ THỐNG QUẢN LÝ KOL/KOC VÀ INFLUENCER MARKETING
Tiểu luận cuối kỳ - Cấu trúc và Cơ sở dữ liệu
Giảng viên hướng dẫn: ThS. Hồ Thị Thanh Tuyến

Phân công (theo README của nhóm):
- Tấn Đạt : T00, T02, T04, T06, T08, T11, T13, T15, T17, T19
- Tiểu Diệp: T01, T03, T05, T07, T09, T10, T12, T14, T16, T18, T20

Cách chạy:
- Mở giao diện : python main.py
- Chạy kiểm thử: python -m unittest discover -s tests -v
"""
import os
import sys

try:
    import tkinter as tk
    from tkinter import messagebox
except ImportError:
    tk = None


# ============================================================
# T00 - Khung chương trình: đường dẫn file, hằng số | Đạt
# ============================================================
THU_MUC = os.path.dirname(os.path.abspath(__file__))
THU_MUC_DU_LIEU = os.path.join(THU_MUC, "data")
FILE_KOL = os.path.join(THU_MUC_DU_LIEU, "kol.txt")
FILE_HOP_DONG = os.path.join(THU_MUC_DU_LIEU, "hopdong.txt")
DANH_SACH_NEN_TANG = ["TikTok", "Facebook", "YouTube", "Instagram"]


# ============================================================
# T00 - Các hàm kiểm tra và định dạng dữ liệu dùng chung | Đạt
# (báo lỗi bằng ValueError giống bài giảng xử lý lỗi nhập liệu)
# ============================================================
def kiem_tra_chuoi(gia_tri, ten_truong):
    """Kiểm tra chuỗi không trống và không chứa dấu | (dấu phân cách trong file)."""
    gia_tri = str(gia_tri).strip()
    if gia_tri == "":
        raise ValueError(ten_truong + " không được để trống.")
    if "|" in gia_tri:
        raise ValueError(ten_truong + " không được chứa dấu |.")
    return gia_tri


def kiem_tra_so_nguyen(gia_tri, ten_truong, nho_nhat=0):
    """Chuyển sang số nguyên và kiểm tra giá trị nhỏ nhất."""
    gia_tri = str(gia_tri).strip()
    if gia_tri == "":
        raise ValueError(ten_truong + " không được để trống.")
    try:
        so = int(gia_tri)
    except ValueError:
        raise ValueError(ten_truong + " phải là số nguyên.")
    if so < nho_nhat:
        raise ValueError(ten_truong + " phải lớn hơn hoặc bằng " + str(nho_nhat) + ".")
    return so


def chuan_hoa_ma(ma):
    """' k01 ' -> 'K01'"""
    return str(ma).strip().upper()


def dinh_dang_tien(so_tien):
    """1500000 -> '1.500.000 đ'"""
    return f"{so_tien:,}".replace(",", ".") + " đ"


def dinh_dang_so(so):
    """850000 -> '850.000'"""
    return f"{so:,}".replace(",", ".")


def dinh_dang_phan_tram(gia_tri):
    if gia_tri is None:
        return "Không có"
    return f"{gia_tri:.2f}%"


def tao_thu_muc_neu_chua_co(ten_file):
    thu_muc = os.path.dirname(ten_file)
    if thu_muc != "" and not os.path.exists(thu_muc):
        os.makedirs(thu_muc)


# ============================================================
# T02 - Lớp KOL và phân hạng | Đạt
# ============================================================
class KOL:
    'Lớp lưu thông tin một người ảnh hưởng (KOL hoặc KOC)'

    def __init__(self, ma_kol, ten, loai, nen_tang, linh_vuc, so_nguoi_theo_doi, gia_booking):
        self.ma_kol = chuan_hoa_ma(kiem_tra_chuoi(ma_kol, "Mã KOL"))
        self.ten = kiem_tra_chuoi(ten, "Tên")

        self.loai = kiem_tra_chuoi(loai, "Loại").upper()
        if self.loai != "KOL" and self.loai != "KOC":
            raise ValueError("Loại phải là KOL hoặc KOC.")

        nen_tang = kiem_tra_chuoi(nen_tang, "Nền tảng")
        self.nen_tang = ""
        for nt in DANH_SACH_NEN_TANG:
            if nt.lower() == nen_tang.lower():
                self.nen_tang = nt
        if self.nen_tang == "":
            raise ValueError("Nền tảng phải là TikTok, Facebook, YouTube hoặc Instagram.")

        self.linh_vuc = kiem_tra_chuoi(linh_vuc, "Lĩnh vực")
        self.so_nguoi_theo_doi = kiem_tra_so_nguyen(so_nguoi_theo_doi, "Số người theo dõi", 0)
        self.gia_booking = kiem_tra_so_nguyen(gia_booking, "Giá booking", 1)

    def phan_hang(self):
        """Phân hạng theo số người theo dõi."""
        n = self.so_nguoi_theo_doi
        if n < 10000:
            return "Nano"
        elif n < 100000:
            return "Micro"
        elif n < 1000000:
            return "Macro"
        else:
            return "Mega"

    def to_line(self):
        """Chuyển đối tượng thành 1 dòng để ghi file."""
        return (self.ma_kol + "|" + self.ten + "|" + self.loai + "|" + self.nen_tang + "|"
                + self.linh_vuc + "|" + str(self.so_nguoi_theo_doi) + "|" + str(self.gia_booking))

    def __str__(self):
        return self.ma_kol + " - " + self.ten + " (" + self.loai + ", " + self.phan_hang() + ")"


# ============================================================
# T03 - Lớp HopDong (chiến dịch hợp tác với KOL) | Diệp
# ============================================================
class HopDong:
    'Lớp lưu thông tin một hợp đồng/chiến dịch với KOL'

    def __init__(self, ma_hd, ma_kol, ten_chien_dich, chi_phi, doanh_thu, so_don_hang, luot_tuong_tac):
        self.ma_hd = chuan_hoa_ma(kiem_tra_chuoi(ma_hd, "Mã hợp đồng"))
        self.ma_kol = chuan_hoa_ma(kiem_tra_chuoi(ma_kol, "Mã KOL"))
        self.ten_chien_dich = kiem_tra_chuoi(ten_chien_dich, "Tên chiến dịch")
        self.chi_phi = kiem_tra_so_nguyen(chi_phi, "Chi phí", 1)
        self.doanh_thu = kiem_tra_so_nguyen(doanh_thu, "Doanh thu", 0)
        self.so_don_hang = kiem_tra_so_nguyen(so_don_hang, "Số đơn hàng", 0)
        self.luot_tuong_tac = kiem_tra_so_nguyen(luot_tuong_tac, "Lượt tương tác", 0)

    # T10 - Các chỉ số của một hợp đồng | Diệp
    def loi_nhuan(self):
        return self.doanh_thu - self.chi_phi

    def tinh_roi(self):
        """ROI (%) = (doanh thu - chi phí) / chi phí x 100. Chi phí luôn >= 1 nên không chia cho 0."""
        return (self.doanh_thu - self.chi_phi) / self.chi_phi * 100

    def tinh_cpa(self):
        """CPA = chi phí / số đơn hàng. Không có đơn hàng thì trả về None."""
        if self.so_don_hang == 0:
            return None
        return self.chi_phi / self.so_don_hang

    def tinh_engagement(self, so_nguoi_theo_doi):
        """Engagement (%) = lượt tương tác / số người theo dõi x 100."""
        if so_nguoi_theo_doi == 0:
            return None
        return self.luot_tuong_tac / so_nguoi_theo_doi * 100

    def to_line(self):
        return (self.ma_hd + "|" + self.ma_kol + "|" + self.ten_chien_dich + "|" + str(self.chi_phi) + "|"
                + str(self.doanh_thu) + "|" + str(self.so_don_hang) + "|" + str(self.luot_tuong_tac))

    def __str__(self):
        return self.ma_hd + " - " + self.ten_chien_dich + " (" + self.ma_kol + ")"


# ============================================================
# T11 - Lớp một dòng trong bảng xếp hạng | Đạt
# ============================================================
class DongXepHang:
    'Một dòng trong bảng xếp hạng KOL theo ROI tổng hợp'

    def __init__(self, kol, roi_tong_hop, so_hop_dong):
        self.kol = kol
        self.roi_tong_hop = roi_tong_hop
        self.so_hop_dong = so_hop_dong


# ============================================================
# T09 - Thuật toán Linear Search (tìm kiếm tuyến tính) | Diệp
# ============================================================
def linear_search(danh_sach, ma, thuoc_tinh):
    """Duyệt lần lượt từng phần tử, trả về vị trí đầu tiên có mã trùng, không có thì trả về -1.
    thuoc_tinh = "ma_kol" (danh sách KOL) hoặc "ma_hd" (danh sách hợp đồng)."""
    for i in range(len(danh_sach)):
        if thuoc_tinh == "ma_kol":
            ma_phan_tu = danh_sach[i].ma_kol
        else:
            ma_phan_tu = danh_sach[i].ma_hd
        if ma_phan_tu == ma:
            return i
    return -1


# ============================================================
# T08 - Thuật toán Insertion Sort (sắp xếp chèn) | Đạt
# ============================================================
def lay_gia_tri(doi_tuong, tieu_chi):
    """Lấy giá trị dùng để so sánh khi sắp xếp."""
    if tieu_chi == "gia_booking":
        return doi_tuong.gia_booking
    elif tieu_chi == "so_nguoi_theo_doi":
        return doi_tuong.so_nguoi_theo_doi
    elif tieu_chi == "roi":
        return doi_tuong.tinh_roi()
    elif tieu_chi == "roi_tong_hop":
        return doi_tuong.roi_tong_hop
    else:
        raise ValueError("Tiêu chí sắp xếp không hợp lệ.")


def insertion_sort(danh_sach, tieu_chi, giam_dan=False):
    """Sắp xếp trực tiếp trên danh sách, giữ nguyên thứ tự các phần tử bằng nhau (ổn định)."""
    for i in range(1, len(danh_sach)):
        key_item = danh_sach[i]
        gia_tri_key = lay_gia_tri(key_item, tieu_chi)
        j = i - 1
        while j >= 0:
            gia_tri_truoc = lay_gia_tri(danh_sach[j], tieu_chi)
            if giam_dan:
                can_doi_cho = gia_tri_truoc < gia_tri_key
            else:
                can_doi_cho = gia_tri_truoc > gia_tri_key
            if not can_doi_cho:
                break
            danh_sach[j + 1] = danh_sach[j]
            j -= 1
        danh_sach[j + 1] = key_item
    return danh_sach


# ============================================================
# T01 - Khởi tạo dữ liệu TXT và dữ liệu mẫu | Diệp
# ============================================================
DU_LIEU_KOL_MAU = [
    "K01|Linh Beauty|KOL|TikTok|Làm đẹp|850000|25000000",
    "K02|Minh Tech Review|KOL|YouTube|Công nghệ|1200000|40000000",
    "K03|Hà Food Tour|KOL|TikTok|Ẩm thực|430000|12000000",
    "K04|Quân Fitness|KOL|Instagram|Thể thao|95000|5000000",
    "K05|Thảo Fashion|KOL|Instagram|Thời trang|320000|9000000",
    "K06|Đức Gaming|KOL|YouTube|Game|2100000|60000000",
    "K07|Mai Mẹ Bỉm|KOL|Facebook|Mẹ và bé|150000|6000000",
    "C01|An Nguyễn|KOC|TikTok|Làm đẹp|8500|1500000",
    "C02|Bảo Trần|KOC|Facebook|Đồ gia dụng|12000|2000000",
    "C03|Chi Lê|KOC|TikTok|Thời trang|45000|3000000",
    "C04|Dũng Phạm|KOC|Instagram|Ẩm thực|6000|800000",
    "C05|Giang Võ|KOC|YouTube|Công nghệ|28000|2500000",
]

DU_LIEU_HOP_DONG_MAU = [
    "H01|K01|Son môi Tết|25000000|78000000|520|64000",
    "H02|K02|Ra mắt tai nghe|40000000|52000000|180|150000",
    "H03|K03|Review quán mới|12000000|9500000|95|38000",
    "H04|K04|Whey protein|5000000|14000000|160|7200",
    "H05|K05|Bộ sưu tập hè|9000000|26000000|310|21000",
    "H06|K06|Gaming gear|60000000|48000000|240|310000",
    "H07|K07|Sữa bột trẻ em|6000000|19500000|210|9800",
    "H08|C01|Kem chống nắng|1500000|6200000|88|1900",
    "H09|C02|Nồi chiên không dầu|2000000|1600000|12|950",
    "H10|C03|Áo khoác|3000000|11000000|140|5200",
    "H11|K01|Serum Black Friday|25000000|91000000|610|72000",
    "H12|C04|Bánh tráng trộn|800000|2400000|60|540",
]


def file_rong_hoac_chua_co(ten_file):
    if not os.path.exists(ten_file):
        return True
    return os.path.getsize(ten_file) == 0


def tao_file_mau(ten_file, cac_dong):
    """Chỉ tạo dữ liệu mẫu khi file chưa có hoặc đang rỗng, không ghi đè dữ liệu cũ."""
    if not file_rong_hoac_chua_co(ten_file):
        return False
    tao_thu_muc_neu_chua_co(ten_file)
    file = open(ten_file, "w", encoding="utf-8")
    for dong in cac_dong:
        file.write(dong + "\n")
    file.close()
    return True


def tao_du_lieu_mau(file_kol=FILE_KOL, file_hop_dong=FILE_HOP_DONG):
    """Trả về danh sách tên file vừa được tạo dữ liệu mẫu."""
    da_tao = []
    try:
        if tao_file_mau(file_kol, DU_LIEU_KOL_MAU):
            da_tao.append(os.path.basename(file_kol))
        if tao_file_mau(file_hop_dong, DU_LIEU_HOP_DONG_MAU):
            da_tao.append(os.path.basename(file_hop_dong))
    except OSError:
        print("Không thể tạo file dữ liệu mẫu.")
    return da_tao


# ============================================================
# T04/T06/T11 - Lớp QuanLyKOL | Đạt
# ============================================================
class QuanLyKOL:
    'Quản lý danh sách KOL/KOC và file kol.txt'

    def __init__(self, ten_file=FILE_KOL):
        self.ten_file = ten_file
        self.danh_sach = []

    # ---------------- T04 - Đọc/ghi kol.txt | Đạt ----------------
    def doc_file(self):
        """Đọc file, bỏ qua dòng lỗi. Trả về danh sách thông báo lỗi (rỗng nếu không có lỗi)."""
        self.danh_sach = []
        thong_bao_loi = []
        ten = os.path.basename(self.ten_file)
        try:
            file = open(self.ten_file, "r", encoding="utf-8")
        except FileNotFoundError:
            thong_bao_loi.append("Không tìm thấy file " + ten + ".")
            return thong_bao_loi
        except OSError:
            thong_bao_loi.append("Không thể mở file " + ten + ".")
            return thong_bao_loi

        so_dong = 0
        try:
            for dong in file:
                so_dong += 1
                dong = dong.strip()
                if dong == "":
                    continue
                truong = dong.split("|")
                try:
                    if len(truong) != 7:
                        raise ValueError("phải có đúng 7 thông tin.")
                    kol = KOL(truong[0], truong[1], truong[2], truong[3], truong[4], truong[5], truong[6])
                    if linear_search(self.danh_sach, kol.ma_kol, "ma_kol") != -1:
                        raise ValueError("mã " + kol.ma_kol + " bị trùng.")
                    self.danh_sach.append(kol)
                except ValueError as loi:
                    thong_bao_loi.append(ten + " dòng " + str(so_dong) + ": " + str(loi))
        except UnicodeDecodeError:
            thong_bao_loi.append("File " + ten + " không đúng định dạng UTF-8, không đọc được.")
        file.close()
        return thong_bao_loi

    def ghi_file(self):
        try:
            tao_thu_muc_neu_chua_co(self.ten_file)
            file = open(self.ten_file, "w", encoding="utf-8")
            for kol in self.danh_sach:
                file.write(kol.to_line() + "\n")
            file.close()
        except OSError:
            raise ValueError("Không thể ghi file " + os.path.basename(self.ten_file) + ".")

    # ---------------- T06 - CRUD KOL/KOC | Đạt ----------------
    def tim_theo_ma(self, ma_kol):
        vi_tri = linear_search(self.danh_sach, chuan_hoa_ma(ma_kol), "ma_kol")
        if vi_tri == -1:
            return None
        return self.danh_sach[vi_tri]

    def them(self, kol):
        if linear_search(self.danh_sach, kol.ma_kol, "ma_kol") != -1:
            raise ValueError("Mã KOL " + kol.ma_kol + " đã tồn tại.")
        self.danh_sach.append(kol)
        self.ghi_file()

    def sua(self, kol_moi):
        """Sửa theo mã KOL (không cho đổi mã)."""
        vi_tri = linear_search(self.danh_sach, kol_moi.ma_kol, "ma_kol")
        if vi_tri == -1:
            raise ValueError("Không tìm thấy KOL có mã " + kol_moi.ma_kol + " để sửa.")
        self.danh_sach[vi_tri] = kol_moi
        self.ghi_file()

    def xoa(self, ma_kol, ql_hop_dong):
        ma_kol = chuan_hoa_ma(ma_kol)
        if ma_kol == "":
            raise ValueError("Vui lòng nhập mã KOL cần xóa.")
        vi_tri = linear_search(self.danh_sach, ma_kol, "ma_kol")
        if vi_tri == -1:
            raise ValueError("Không tìm thấy KOL có mã " + ma_kol + " để xóa.")
        if len(ql_hop_dong.loc_theo_kol(ma_kol)) > 0:
            raise ValueError("KOL " + ma_kol + " đang có hợp đồng. Hãy xóa hợp đồng liên quan trước.")
        self.danh_sach.pop(vi_tri)
        self.ghi_file()

    def tim_kiem(self, tu_khoa, nen_tang=""):
        """Tìm tuyến tính theo nhiều tiêu chí: từ khóa (mã, tên, loại, lĩnh vực) và nền tảng."""
        tu_khoa = bo_dau(tu_khoa.strip())
        nen_tang = nen_tang.strip().lower()
        ket_qua = []
        for kol in self.danh_sach:
            khop_tu_khoa = (tu_khoa == "" or tu_khoa in bo_dau(kol.ma_kol) or tu_khoa in bo_dau(kol.ten)
                            or tu_khoa in bo_dau(kol.loai) or tu_khoa in bo_dau(kol.linh_vuc))
            khop_nen_tang = (nen_tang == "" or nen_tang == kol.nen_tang.lower())
            if khop_tu_khoa and khop_nen_tang:
                ket_qua.append(kol)
        return ket_qua

    # ---------------- T08 - Sắp xếp KOL | Đạt ----------------
    def sap_xep(self, tieu_chi, giam_dan=False):
        insertion_sort(self.danh_sach, tieu_chi, giam_dan)
        return self.danh_sach

    # ---------------- T11 - Gợi ý và xếp hạng KOL/KOC | Đạt ----------------
    def goi_y(self, ngan_sach, nen_tang="", linh_vuc=""):
        """Gợi ý KOL có giá booking trong ngân sách, ưu tiên nhiều người theo dõi."""
        ngan_sach = kiem_tra_so_nguyen(ngan_sach, "Ngân sách", 1)
        nen_tang = nen_tang.strip().lower()
        linh_vuc = bo_dau(linh_vuc.strip())
        ket_qua = []
        for kol in self.danh_sach:
            if kol.gia_booking > ngan_sach:
                continue
            if nen_tang != "" and nen_tang != kol.nen_tang.lower():
                continue
            if linh_vuc != "" and linh_vuc not in bo_dau(kol.linh_vuc):
                continue
            ket_qua.append(kol)
        insertion_sort(ket_qua, "so_nguoi_theo_doi", True)
        return ket_qua

    def xep_hang_theo_roi(self, ql_hop_dong):
        """Xếp hạng KOL theo ROI tổng hợp giảm dần. KOL chưa có hợp đồng đứng cuối."""
        co_roi = []
        chua_co = []
        for kol in self.danh_sach:
            cac_hop_dong = ql_hop_dong.loc_theo_kol(kol.ma_kol)
            roi = ql_hop_dong.roi_tong_hop(kol.ma_kol)
            dong = DongXepHang(kol, roi, len(cac_hop_dong))
            if roi is None:
                chua_co.append(dong)
            else:
                co_roi.append(dong)
        insertion_sort(co_roi, "roi_tong_hop", True)
        return co_roi + chua_co


# ============================================================
# T05/T07/T10/T12 - Lớp QuanLyHopDong | Diệp
# ============================================================
class QuanLyHopDong:
    'Quản lý danh sách hợp đồng và file hopdong.txt'

    def __init__(self, ql_kol, ten_file=FILE_HOP_DONG):
        self.ql_kol = ql_kol
        self.ten_file = ten_file
        self.danh_sach = []

    def kiem_tra_kol_ton_tai(self, ma_kol):
        if self.ql_kol.tim_theo_ma(ma_kol) is None:
            raise ValueError("KOL có mã " + ma_kol + " không tồn tại.")

    # ---------------- T05 - Đọc/ghi hopdong.txt | Diệp ----------------
    def doc_file(self):
        """Đọc file, bỏ qua dòng lỗi. Trả về danh sách thông báo lỗi (rỗng nếu không có lỗi)."""
        self.danh_sach = []
        thong_bao_loi = []
        ten = os.path.basename(self.ten_file)
        try:
            file = open(self.ten_file, "r", encoding="utf-8")
        except FileNotFoundError:
            thong_bao_loi.append("Không tìm thấy file " + ten + ".")
            return thong_bao_loi
        except OSError:
            thong_bao_loi.append("Không thể mở file " + ten + ".")
            return thong_bao_loi

        so_dong = 0
        try:
            for dong in file:
                so_dong += 1
                dong = dong.strip()
                if dong == "":
                    continue
                truong = dong.split("|")
                try:
                    if len(truong) != 7:
                        raise ValueError("phải có đúng 7 thông tin.")
                    hd = HopDong(truong[0], truong[1], truong[2], truong[3], truong[4], truong[5], truong[6])
                    self.kiem_tra_kol_ton_tai(hd.ma_kol)
                    if linear_search(self.danh_sach, hd.ma_hd, "ma_hd") != -1:
                        raise ValueError("mã " + hd.ma_hd + " bị trùng.")
                    self.danh_sach.append(hd)
                except ValueError as loi:
                    thong_bao_loi.append(ten + " dòng " + str(so_dong) + ": " + str(loi))
        except UnicodeDecodeError:
            thong_bao_loi.append("File " + ten + " không đúng định dạng UTF-8, không đọc được.")
        file.close()
        return thong_bao_loi

    def ghi_file(self):
        try:
            tao_thu_muc_neu_chua_co(self.ten_file)
            file = open(self.ten_file, "w", encoding="utf-8")
            for hd in self.danh_sach:
                file.write(hd.to_line() + "\n")
            file.close()
        except OSError:
            raise ValueError("Không thể ghi file " + os.path.basename(self.ten_file) + ".")

    # ---------------- T07 - CRUD hợp đồng | Diệp ----------------
    def tim_theo_ma(self, ma_hd):
        vi_tri = linear_search(self.danh_sach, chuan_hoa_ma(ma_hd), "ma_hd")
        if vi_tri == -1:
            return None
        return self.danh_sach[vi_tri]

    def them(self, hop_dong):
        self.kiem_tra_kol_ton_tai(hop_dong.ma_kol)
        if linear_search(self.danh_sach, hop_dong.ma_hd, "ma_hd") != -1:
            raise ValueError("Mã hợp đồng " + hop_dong.ma_hd + " đã tồn tại.")
        self.danh_sach.append(hop_dong)
        self.ghi_file()

    def sua(self, hop_dong_moi):
        """Sửa theo mã hợp đồng (không cho đổi mã)."""
        vi_tri = linear_search(self.danh_sach, hop_dong_moi.ma_hd, "ma_hd")
        if vi_tri == -1:
            raise ValueError("Không tìm thấy hợp đồng có mã " + hop_dong_moi.ma_hd + " để sửa.")
        self.kiem_tra_kol_ton_tai(hop_dong_moi.ma_kol)
        self.danh_sach[vi_tri] = hop_dong_moi
        self.ghi_file()

    def xoa(self, ma_hd):
        ma_hd = chuan_hoa_ma(ma_hd)
        if ma_hd == "":
            raise ValueError("Vui lòng nhập mã hợp đồng cần xóa.")
        vi_tri = linear_search(self.danh_sach, ma_hd, "ma_hd")
        if vi_tri == -1:
            raise ValueError("Không tìm thấy hợp đồng có mã " + ma_hd + " để xóa.")
        self.danh_sach.pop(vi_tri)
        self.ghi_file()

    def tim_kiem(self, tu_khoa):
        """Tìm tuyến tính theo mã hợp đồng, mã KOL hoặc tên chiến dịch."""
        tu_khoa = bo_dau(tu_khoa.strip())
        ket_qua = []
        for hd in self.danh_sach:
            if (tu_khoa == "" or tu_khoa in bo_dau(hd.ma_hd) or tu_khoa in bo_dau(hd.ma_kol)
                    or tu_khoa in bo_dau(hd.ten_chien_dich)):
                ket_qua.append(hd)
        return ket_qua

    def loc_theo_kol(self, ma_kol):
        ket_qua = []
        for hd in self.danh_sach:
            if hd.ma_kol == ma_kol:
                ket_qua.append(hd)
        return ket_qua

    def sap_xep(self, tieu_chi, giam_dan=False):
        insertion_sort(self.danh_sach, tieu_chi, giam_dan)
        return self.danh_sach

    # ---------------- T10 - ROI, CPA, Engagement và thống kê | Diệp ----------------
    def engagement_cua(self, hop_dong):
        kol = self.ql_kol.tim_theo_ma(hop_dong.ma_kol)
        if kol is None:
            return None
        return hop_dong.tinh_engagement(kol.so_nguoi_theo_doi)

    def roi_tong_hop(self, ma_kol):
        """ROI tính trên tổng chi phí và tổng doanh thu của mọi hợp đồng của 1 KOL."""
        tong_chi_phi = 0
        tong_doanh_thu = 0
        for hd in self.loc_theo_kol(ma_kol):
            tong_chi_phi += hd.chi_phi
            tong_doanh_thu += hd.doanh_thu
        if tong_chi_phi == 0:
            return None
        return (tong_doanh_thu - tong_chi_phi) / tong_chi_phi * 100

    def thong_ke(self):
        tong_chi_phi = 0
        tong_doanh_thu = 0
        tong_don_hang = 0
        so_hop_dong_lo = 0
        tong_engagement = 0
        so_co_engagement = 0
        for hd in self.danh_sach:
            tong_chi_phi += hd.chi_phi
            tong_doanh_thu += hd.doanh_thu
            tong_don_hang += hd.so_don_hang
            if hd.tinh_roi() < 0:
                so_hop_dong_lo += 1
            eng = self.engagement_cua(hd)
            if eng is not None:
                tong_engagement += eng
                so_co_engagement += 1

        ket_qua = {}
        ket_qua["so_hop_dong"] = len(self.danh_sach)
        ket_qua["tong_chi_phi"] = tong_chi_phi
        ket_qua["tong_doanh_thu"] = tong_doanh_thu
        ket_qua["loi_nhuan"] = tong_doanh_thu - tong_chi_phi
        ket_qua["tong_don_hang"] = tong_don_hang
        ket_qua["so_hop_dong_lo"] = so_hop_dong_lo
        if tong_chi_phi > 0:
            ket_qua["roi_tong"] = (tong_doanh_thu - tong_chi_phi) / tong_chi_phi * 100
        else:
            ket_qua["roi_tong"] = None
        if tong_don_hang > 0:
            ket_qua["cpa_trung_binh"] = tong_chi_phi / tong_don_hang
        else:
            ket_qua["cpa_trung_binh"] = None
        if so_co_engagement > 0:
            ket_qua["engagement_trung_binh"] = tong_engagement / so_co_engagement
        else:
            ket_qua["engagement_trung_binh"] = None
        return ket_qua

    # ---------------- T12 - Cảnh báo hợp đồng có ROI âm | Diệp ----------------
    def hop_dong_lo(self):
        ket_qua = []
        for hd in self.danh_sach:
            if hd.tinh_roi() < 0:
                ket_qua.append(hd)
        return ket_qua


# ============================================================
# T17 - Chuẩn hóa câu tiếng Việt (bỏ dấu) và đọc số tiền | Đạt
# ============================================================
CHU_CO_DAU = "àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ"
CHU_KHONG_DAU = "a" * 17 + "e" * 11 + "i" * 5 + "o" * 17 + "u" * 11 + "y" * 5 + "d"


def bo_dau(chuoi):
    """Chuyển về chữ thường không dấu: 'Gợi Ý' -> 'goi y'."""
    chuoi = chuoi.lower()
    ket_qua = ""
    for ky_tu in chuoi:
        vi_tri = CHU_CO_DAU.find(ky_tu)
        if vi_tri >= 0:
            ket_qua += CHU_KHONG_DAU[vi_tri]
        else:
            ket_qua += ky_tu
    return ket_qua


def doc_so_tien(cac_tu):
    """Tìm số tiền trong câu: '3 triệu', '3tr', '500k', '2,5 triệu', '3.000.000'."""
    for i in range(len(cac_tu)):
        tu = cac_tu[i]
        he_so = 1
        if tu.endswith("trieu"):
            he_so = 1000000
            tu = tu[:-5]
        elif tu.endswith("tr"):
            he_so = 1000000
            tu = tu[:-2]
        elif tu.endswith("k"):
            he_so = 1000
            tu = tu[:-1]
        if tu == "" or not tu[0].isdigit():
            continue

        # Đơn vị viết tách rời: "3 triệu", "500 nghìn"
        if he_so == 1 and i + 1 < len(cac_tu):
            tu_sau = cac_tu[i + 1]
            if tu_sau == "trieu" or tu_sau == "tr" or tu_sau == "cu":
                he_so = 1000000
            elif tu_sau == "nghin" or tu_sau == "ngan" or tu_sau == "k":
                he_so = 1000

        # Phân biệt dấu ngăn cách hàng nghìn (3.000.000) và số thập phân (2,5)
        cac_phan = tu.replace(",", ".").split(".")
        la_hang_nghin = len(cac_phan) > 1
        for phan in cac_phan[1:]:
            if len(phan) != 3:
                la_hang_nghin = False
        if la_hang_nghin:
            so_chuoi = "".join(cac_phan)
        else:
            so_chuoi = tu.replace(",", ".")
        try:
            return int(float(so_chuoi) * he_so)
        except ValueError:
            continue
    return None


# ============================================================
# T18 - Chuẩn bị câu để đọc bằng giọng tiếng Việt | Diệp
# ============================================================
def chuan_bi_cau_noi(cau):
    cau = cau.replace("KOL/KOC", "người ảnh hưởng và người sáng tạo nội dung")
    cau = cau.replace("KOL", "người ảnh hưởng")
    cau = cau.replace("KOC", "người sáng tạo nội dung")
    cau = cau.replace("ROI", "tỷ suất hoàn vốn")
    cau = cau.replace("CPA", "chi phí mỗi đơn")
    # Chỉ đổi chữ "đ" đứng sau số tiền (tránh đổi nhầm chữ "đồng" trong "hợp đồng")
    for dau in [",", ".", ";", ")"]:
        cau = cau.replace(" đ" + dau, " đồng" + dau)
    if cau.endswith(" đ"):
        cau = cau[:-2] + " đồng"
    cau = cau.replace("%", " phần trăm")
    return cau


def phat_file_am_thanh(ten_file):
    """Phát file mp3 bằng trình phát mặc định của hệ điều hành."""
    if sys.platform == "win32":
        os.startfile(ten_file)
    elif sys.platform == "darwin":
        os.system('afplay "' + ten_file + '"')
    else:
        os.system('xdg-open "' + ten_file + '"')


# ============================================================
# T17/T18 - Lớp TroLyAo: xử lý lệnh, nghe và nói | Đạt / Diệp
# ============================================================
class TroLyAo:
    'Trợ lý ảo nhận lệnh bằng văn bản hoặc giọng nói'
    so_lan_noi = 0    # T18: đếm số lần phát âm, dùng đặt tên file mp3

    def __init__(self, ql_kol, ql_hop_dong):
        self.ql_kol = ql_kol
        self.ql_hop_dong = ql_hop_dong
        self.cau_tra_loi_cuoi = ""

    # ---------------- T17 - Xử lý lệnh NLP (dựa trên từ khóa) | Đạt ----------------
    def xu_ly_lenh(self, cau_lenh):
        tra_loi = self.phan_tich_lenh(cau_lenh)
        self.cau_tra_loi_cuoi = tra_loi
        return tra_loi

    def phan_tich_lenh(self, cau_lenh):
        cau_lenh = cau_lenh.strip()
        if cau_lenh == "":
            return "Vui lòng nhập hoặc nói câu lệnh."
        cau = bo_dau(cau_lenh)
        for dau in "?!;:":
            cau = cau.replace(dau, " ")
        cac_tu = cau.split()
        cau = " " + " ".join(cac_tu) + " "

        # Lệnh 1: Cảnh báo hợp đồng lỗ
        if ("lo" in cac_tu or " roi am " in cau) and (" hop dong " in cau or " chien dich " in cau or "roi" in cac_tu):
            return self.lenh_hop_dong_lo()
        # Lệnh 2: Gợi ý KOL theo ngân sách
        if " goi y " in cau or " de xuat " in cau or " ngan sach " in cau:
            return self.lenh_goi_y(cac_tu, cau)
        # Lệnh 3: Thống kê tổng quan
        if " thong ke " in cau or " tong quan " in cau or " doanh thu " in cau or " roi tong " in cau:
            return self.lenh_thong_ke()
        # Lệnh 4: Xếp hạng KOL theo ROI
        if " xep hang " in cau or " top " in cau or " hieu qua nhat " in cau or " tot nhat " in cau:
            return self.lenh_xep_hang()
        # Lệnh 5: Tìm KOL/KOC
        if "tim" in cac_tu or " tra cuu " in cau or " thong tin " in cau:
            return self.lenh_tim_kol(cac_tu)
        # Chào hỏi, hướng dẫn
        if " xin chao " in cau or " chao " in cau or " hello " in cau or " huong dan " in cau:
            return ("Xin chào! Tôi có thể: tìm KOL, gợi ý KOL theo ngân sách, "
                    "cảnh báo hợp đồng lỗ, thống kê, xếp hạng KOL theo ROI.")
        return ("Xin lỗi, tôi chưa hiểu câu lệnh. Hãy thử: tìm KOL Linh Beauty, "
                "gợi ý TikTok 5 triệu, hợp đồng nào lỗ, thống kê, xếp hạng KOL.")

    def lenh_hop_dong_lo(self):
        ds_lo = self.ql_hop_dong.hop_dong_lo()
        if len(ds_lo) == 0:
            return "Không có hợp đồng nào bị lỗ."
        cac_phan = []
        for hd in ds_lo:
            cac_phan.append(hd.ma_hd + " " + hd.ten_chien_dich + " (ROI " + dinh_dang_phan_tram(hd.tinh_roi()) + ")")
        return "Có " + str(len(ds_lo)) + " hợp đồng lỗ: " + "; ".join(cac_phan) + "."

    def lenh_goi_y(self, cac_tu, cau):
        ngan_sach = doc_so_tien(cac_tu)
        if ngan_sach is None or ngan_sach <= 0:
            return "Vui lòng cho biết ngân sách bằng số, ví dụ: gợi ý KOL 5 triệu."
        nen_tang = ""
        for nt in DANH_SACH_NEN_TANG:
            if nt.lower() in cac_tu:
                nen_tang = nt
        linh_vuc = ""
        for kol in self.ql_kol.danh_sach:
            if " " + bo_dau(kol.linh_vuc) + " " in cau:
                linh_vuc = kol.linh_vuc
        ket_qua = self.ql_kol.goi_y(ngan_sach, nen_tang, linh_vuc)
        mo_ta = "ngân sách " + dinh_dang_tien(ngan_sach)
        if nen_tang != "":
            mo_ta += ", nền tảng " + nen_tang
        if linh_vuc != "":
            mo_ta += ", lĩnh vực " + linh_vuc
        if len(ket_qua) == 0:
            return "Không có KOL/KOC phù hợp với " + mo_ta + "."
        cac_phan = []
        for kol in ket_qua[:5]:
            cac_phan.append(kol.ten + " (" + kol.nen_tang + ", giá " + dinh_dang_tien(kol.gia_booking) + ")")
        return "Gợi ý với " + mo_ta + ": " + "; ".join(cac_phan) + "."

    def lenh_thong_ke(self):
        tk_so = self.ql_hop_dong.thong_ke()
        return ("Hiện có " + str(len(self.ql_kol.danh_sach)) + " KOL/KOC và " + str(tk_so["so_hop_dong"])
                + " hợp đồng. Tổng chi phí " + dinh_dang_tien(tk_so["tong_chi_phi"])
                + ", tổng doanh thu " + dinh_dang_tien(tk_so["tong_doanh_thu"])
                + ", ROI tổng " + dinh_dang_phan_tram(tk_so["roi_tong"])
                + ", có " + str(tk_so["so_hop_dong_lo"]) + " hợp đồng lỗ.")

    def lenh_xep_hang(self):
        bang = self.ql_kol.xep_hang_theo_roi(self.ql_hop_dong)
        cac_phan = []
        for dong in bang[:3]:
            if dong.roi_tong_hop is not None:
                cac_phan.append(dong.kol.ten + " (ROI " + dinh_dang_phan_tram(dong.roi_tong_hop) + ")")
        if len(cac_phan) == 0:
            return "Chưa có hợp đồng nào để xếp hạng."
        return "Top KOL hiệu quả nhất: " + "; ".join(cac_phan) + "."

    def lenh_tim_kol(self, cac_tu):
        loai = ""
        if "koc" in cac_tu:
            loai = "KOC"
        elif "kol" in cac_tu:
            loai = "KOL"
        tu_bo_qua = ["hay", "giup", "toi", "cho", "tim", "kiem", "tra", "cuu", "thong", "tin",
                     "kol", "koc", "xem", "ve", "cua", "ten", "ma", "la", "nguoi"]
        cac_tu_tim = []
        for tu in cac_tu:
            if tu not in tu_bo_qua:
                cac_tu_tim.append(tu)
        if len(cac_tu_tim) == 0:
            return "Vui lòng nói tên hoặc mã KOL/KOC cần tìm, ví dụ: tìm KOL Linh Beauty."

        ket_qua = self.tim_kol_theo_tu(cac_tu_tim, loai)
        if len(ket_qua) == 0 and loai != "":
            ket_qua = self.tim_kol_theo_tu(cac_tu_tim, "")
        if len(ket_qua) == 0:
            return "Không tìm thấy KOL/KOC nào có tên hoặc mã '" + " ".join(cac_tu_tim) + "'."
        cac_phan = []
        for kol in ket_qua[:5]:
            cac_phan.append(str(kol) + ", " + kol.nen_tang + ", " + kol.linh_vuc
                            + ", giá " + dinh_dang_tien(kol.gia_booking))
        return "Tìm thấy " + str(len(ket_qua)) + " kết quả: " + "; ".join(cac_phan) + "."

    def tim_kol_theo_tu(self, cac_tu_tim, loai):
        """Tìm tuyến tính: mọi từ cần tìm phải xuất hiện trong tên (hoặc là mã KOL)."""
        ket_qua = []
        for kol in self.ql_kol.danh_sach:
            if loai != "" and kol.loai != loai:
                continue
            tu_trong_ten = bo_dau(kol.ten).split()
            khop = True
            for tu in cac_tu_tim:
                if tu not in tu_trong_ten and tu != bo_dau(kol.ma_kol):
                    khop = False
            if khop:
                ket_qua.append(kol)
        return ket_qua

    # ---------------- T18 - Speech to Text | Diệp ----------------
    def nghe(self):
        """Ghi âm từ micro và chuyển thành văn bản tiếng Việt."""
        try:
            import speech_recognition
        except ImportError:
            raise ValueError("Chưa cài thư viện. Chạy: pip install SpeechRecognition PyAudio")

        voice = speech_recognition.Recognizer()
        try:
            with speech_recognition.Microphone() as mic:
                voice.adjust_for_ambient_noise(mic, duration=0.5)
                audio = voice.listen(mic, timeout=6, phrase_time_limit=8)
        except speech_recognition.WaitTimeoutError:
            raise ValueError("Không nghe thấy giọng nói. Vui lòng thử lại.")
        except (OSError, AttributeError):
            raise ValueError("Không mở được micro. Kiểm tra micro hoặc cài PyAudio.")

        try:
            return voice.recognize_google(audio, language="vi-VN")
        except speech_recognition.UnknownValueError:
            raise ValueError("Không nhận dạng được giọng nói. Vui lòng nói rõ hơn.")
        except speech_recognition.RequestError:
            raise ValueError("Lỗi kết nối dịch vụ nhận dạng giọng nói (cần Internet).")

    # ---------------- T18 - Text to Speech | Diệp ----------------
    def noi(self, noi_dung):
        """Đọc câu trả lời bằng gTTS (cần Internet). Nếu lỗi thì thử pyttsx3 (không cần Internet)."""
        if noi_dung.strip() == "":
            raise ValueError("Chưa có câu trả lời để đọc.")
        cau_noi = chuan_bi_cau_noi(noi_dung)
        try:
            from gtts import gTTS
            TroLyAo.so_lan_noi += 1
            ten_file = os.path.join(THU_MUC_DU_LIEU, "tra_loi_" + str(TroLyAo.so_lan_noi % 5) + ".mp3")
            tao_thu_muc_neu_chua_co(ten_file)
            tts = gTTS(text=cau_noi, lang="vi")
            tts.save(ten_file)
            phat_file_am_thanh(ten_file)
        except Exception:
            try:
                import pyttsx3
                engine = pyttsx3.init()
                engine.say(cau_noi)
                engine.runAndWait()
            except Exception:
                raise ValueError("Không phát được giọng nói. Kiểm tra Internet hoặc cài: pip install gTTS")


# ============================================================
# T00/T13/T14/T15/T16 - Lớp GiaoDien (Tkinter) | Đạt / Diệp
# ============================================================
class GiaoDien:
    'Giao diện chính của chương trình'

    # ---------------- T00 - Khung cửa sổ và khu vực kết quả | Đạt ----------------
    def __init__(self, window, ql_kol, ql_hop_dong, tro_ly):
        self.window = window
        self.ql_kol = ql_kol
        self.ql_hop_dong = ql_hop_dong
        self.tro_ly = tro_ly

        window.title("Quản lý KOL/KOC và Influencer Marketing")
        window.geometry("1180x780")
        window.resizable(False, False)

        self.tao_tieu_de("KẾT QUẢ", 10, 438, 300)
        self.txt_ket_qua = tk.Text(window, font=("Courier New", 10), wrap="word", relief="solid", bd=1)
        self.txt_ket_qua.place(x=10, y=465, width=1160, height=305)

        self.tao_khu_kol()          # T13 - Đạt
        self.tao_khu_hop_dong()     # T14 - Diệp
        self.tao_khu_phan_tich()    # T15 - Đạt
        self.tao_khu_tro_ly()       # T16/T18 - Diệp
        self.hien_thi_kol()

    # ---------------- Hàm hỗ trợ giao diện | Đạt ----------------
    def tao_tieu_de(self, noi_dung, x, y, rong):
        tk.Label(self.window, text=noi_dung, font=("Arial", 11, "bold"), anchor="w").place(
            x=x, y=y, width=rong, height=26)

    def tao_o_nhap(self, nhan, x, y, rong_nhan=120, rong_o=180):
        tk.Label(self.window, text=nhan, anchor="w").place(x=x, y=y, width=rong_nhan, height=26)
        txt = tk.Text(self.window, height=1, relief="solid", bd=1)
        txt.place(x=x + rong_nhan, y=y, width=rong_o, height=26)
        return txt

    def tao_nut(self, chu, lenh, x, y, rong, cao=30):
        tk.Button(self.window, text=chu, command=lenh).place(x=x, y=y, width=rong, height=cao)

    def lay(self, txt):
        return txt.get("1.0", "end").strip()

    def dat(self, txt, gia_tri):
        txt.delete("1.0", "end")
        txt.insert("1.0", str(gia_tri))

    def hien_thi(self, noi_dung):
        self.txt_ket_qua.delete("1.0", "end")
        self.txt_ket_qua.insert("1.0", noi_dung)

    def bao_loi(self, loi):
        messagebox.showerror("Lỗi dữ liệu", str(loi))

    # ============================================================
    # T13 - Giao diện quản lý KOL/KOC | Đạt
    # ============================================================
    def tao_khu_kol(self):
        self.tao_tieu_de("THÔNG TIN KOL/KOC", 10, 8, 300)
        self.txt_ma_kol = self.tao_o_nhap("Mã KOL:", 10, 40)
        self.txt_ten = self.tao_o_nhap("Tên:", 10, 72)
        self.txt_loai = self.tao_o_nhap("Loại (KOL/KOC):", 10, 104)
        self.txt_nen_tang = self.tao_o_nhap("Nền tảng:", 10, 136)
        self.txt_linh_vuc = self.tao_o_nhap("Lĩnh vực:", 10, 168)
        self.txt_followers = self.tao_o_nhap("Người theo dõi:", 10, 200)
        self.txt_gia = self.tao_o_nhap("Giá booking:", 10, 232)
        self.dat(self.txt_loai, "KOL")
        self.dat(self.txt_nen_tang, "TikTok")

        self.tao_nut("Thêm", self.them_kol, 10, 270, 95)
        self.tao_nut("Sửa", self.sua_kol, 110, 270, 95)
        self.tao_nut("Xóa", self.xoa_kol, 210, 270, 95)
        self.tao_nut("Xem chi tiết theo mã", self.xem_chi_tiet_kol, 10, 305, 145)
        self.tao_nut("Xóa trắng form", self.xoa_trang_form_kol, 160, 305, 145)

    def tao_kol_tu_form(self):
        return KOL(self.lay(self.txt_ma_kol), self.lay(self.txt_ten), self.lay(self.txt_loai),
                   self.lay(self.txt_nen_tang), self.lay(self.txt_linh_vuc),
                   self.lay(self.txt_followers), self.lay(self.txt_gia))

    def bang_kol(self, danh_sach, tieu_de):
        dong = [tieu_de, ""]
        dong.append("Mã".ljust(6) + "Tên".ljust(20) + "Loại".ljust(6) + "Nền tảng".ljust(11)
                    + "Lĩnh vực".ljust(14) + "Followers".rjust(11) + "Giá booking".rjust(16) + "  Hạng")
        dong.append("-" * 92)
        for kol in danh_sach:
            dong.append(kol.ma_kol.ljust(6) + kol.ten[:19].ljust(20) + kol.loai.ljust(6)
                        + kol.nen_tang.ljust(11) + kol.linh_vuc[:13].ljust(14)
                        + dinh_dang_so(kol.so_nguoi_theo_doi).rjust(11)
                        + dinh_dang_tien(kol.gia_booking).rjust(16) + "  " + kol.phan_hang())
        if len(danh_sach) == 0:
            dong.append("(Không có dữ liệu)")
        dong.append("")
        dong.append("Tổng: " + str(len(danh_sach)) + " KOL/KOC")
        return "\n".join(dong)

    def hien_thi_kol(self):
        self.hien_thi(self.bang_kol(self.ql_kol.danh_sach, "DANH SÁCH KOL/KOC"))

    def them_kol(self):
        try:
            kol = self.tao_kol_tu_form()
            self.ql_kol.them(kol)
        except ValueError as loi:
            self.bao_loi(loi)
            return
        self.hien_thi_kol()
        messagebox.showinfo("Thành công", "Đã thêm " + str(kol) + ".")

    def sua_kol(self):
        try:
            kol = self.tao_kol_tu_form()
            self.ql_kol.sua(kol)
        except ValueError as loi:
            self.bao_loi(loi)
            return
        self.hien_thi_kol()
        messagebox.showinfo("Thành công", "Đã cập nhật " + str(kol) + ".")

    def xoa_kol(self):
        ma = chuan_hoa_ma(self.lay(self.txt_ma_kol))
        if ma == "":
            self.bao_loi("Vui lòng nhập mã KOL cần xóa.")
            return
        if not messagebox.askyesno("Xác nhận", "Bạn có chắc muốn xóa KOL/KOC " + ma + "?"):
            return
        try:
            self.ql_kol.xoa(ma, self.ql_hop_dong)
        except ValueError as loi:
            self.bao_loi(loi)
            return
        self.xoa_trang_form_kol()
        self.hien_thi_kol()
        messagebox.showinfo("Thành công", "Đã xóa KOL/KOC " + ma + ".")

    def xem_chi_tiet_kol(self):
        """Tìm theo mã bằng Linear Search, đưa thông tin lên form và hiển thị chi tiết."""
        ma = self.lay(self.txt_ma_kol)
        if ma == "":
            self.bao_loi("Vui lòng nhập mã KOL cần xem.")
            return
        kol = self.ql_kol.tim_theo_ma(ma)
        if kol is None:
            messagebox.showwarning("Không tìm thấy", "Không có KOL/KOC mã " + chuan_hoa_ma(ma) + ".")
            return
        self.dat(self.txt_ma_kol, kol.ma_kol)
        self.dat(self.txt_ten, kol.ten)
        self.dat(self.txt_loai, kol.loai)
        self.dat(self.txt_nen_tang, kol.nen_tang)
        self.dat(self.txt_linh_vuc, kol.linh_vuc)
        self.dat(self.txt_followers, kol.so_nguoi_theo_doi)
        self.dat(self.txt_gia, kol.gia_booking)
        dong = ["CHI TIẾT KOL/KOC " + kol.ma_kol, "",
                "Tên            : " + kol.ten,
                "Loại           : " + kol.loai,
                "Nền tảng       : " + kol.nen_tang,
                "Lĩnh vực       : " + kol.linh_vuc,
                "Người theo dõi : " + dinh_dang_so(kol.so_nguoi_theo_doi),
                "Phân hạng      : " + kol.phan_hang(),
                "Giá booking    : " + dinh_dang_tien(kol.gia_booking),
                "ROI tổng hợp   : " + dinh_dang_phan_tram(self.ql_hop_dong.roi_tong_hop(kol.ma_kol)),
                "", "Các hợp đồng:"]
        cac_hd = self.ql_hop_dong.loc_theo_kol(kol.ma_kol)
        for hd in cac_hd:
            dong.append("  - " + str(hd) + ": ROI " + dinh_dang_phan_tram(hd.tinh_roi()))
        if len(cac_hd) == 0:
            dong.append("  (Chưa có hợp đồng)")
        self.hien_thi("\n".join(dong))

    def xoa_trang_form_kol(self):
        for txt in [self.txt_ma_kol, self.txt_ten, self.txt_linh_vuc, self.txt_followers, self.txt_gia]:
            self.dat(txt, "")
        self.dat(self.txt_loai, "KOL")
        self.dat(self.txt_nen_tang, "TikTok")

    # ============================================================
    # T14 - Giao diện quản lý hợp đồng (kèm thống kê T10, cảnh báo T12) | Diệp
    # ============================================================
    def tao_khu_hop_dong(self):
        self.tao_tieu_de("THÔNG TIN HỢP ĐỒNG", 330, 8, 300)
        self.txt_ma_hd = self.tao_o_nhap("Mã hợp đồng:", 330, 40)
        self.txt_hd_ma_kol = self.tao_o_nhap("Mã KOL:", 330, 72)
        self.txt_chien_dich = self.tao_o_nhap("Chiến dịch:", 330, 104)
        self.txt_chi_phi = self.tao_o_nhap("Chi phí:", 330, 136)
        self.txt_doanh_thu = self.tao_o_nhap("Doanh thu:", 330, 168)
        self.txt_don_hang = self.tao_o_nhap("Số đơn hàng:", 330, 200)
        self.txt_tuong_tac = self.tao_o_nhap("Lượt tương tác:", 330, 232)

        self.tao_nut("Thêm", self.them_hop_dong, 330, 270, 95)
        self.tao_nut("Sửa", self.sua_hop_dong, 430, 270, 95)
        self.tao_nut("Xóa", self.xoa_hop_dong, 530, 270, 95)
        self.tao_nut("Xem chi tiết theo mã", self.xem_chi_tiet_hop_dong, 330, 305, 145)
        self.tao_nut("Xóa trắng form", self.xoa_trang_form_hop_dong, 480, 305, 145)

        # Các nút về hợp đồng trong khu phân tích
        self.tao_nut("Tìm hợp đồng", self.tim_hop_dong, 780, 75, 120)
        self.tao_nut("Danh sách HĐ", self.hien_thi_hop_dong, 1040, 75, 120)
        self.tao_nut("HĐ theo ROI", self.sap_xep_hop_dong_roi, 910, 110, 120)
        self.tao_nut("Thống kê", self.thong_ke, 650, 145, 250)
        self.tao_nut("Cảnh báo hợp đồng lỗ", self.canh_bao_lo, 910, 145, 250)

    def tao_hop_dong_tu_form(self):
        return HopDong(self.lay(self.txt_ma_hd), self.lay(self.txt_hd_ma_kol), self.lay(self.txt_chien_dich),
                       self.lay(self.txt_chi_phi), self.lay(self.txt_doanh_thu),
                       self.lay(self.txt_don_hang), self.lay(self.txt_tuong_tac))

    def bang_hop_dong(self, danh_sach, tieu_de):
        dong = [tieu_de, ""]
        dong.append("Mã".ljust(6) + "KOL".ljust(6) + "Chiến dịch".ljust(22) + "Chi phí".rjust(15)
                    + "Doanh thu".rjust(15) + "Đơn".rjust(6) + "ROI".rjust(10) + "CPA".rjust(14)
                    + "Engage".rjust(9))
        dong.append("-" * 103)
        for hd in danh_sach:
            cpa = hd.tinh_cpa()
            if cpa is None:
                chuoi_cpa = "Không có"
            else:
                chuoi_cpa = dinh_dang_tien(int(cpa))
            dong.append(hd.ma_hd.ljust(6) + hd.ma_kol.ljust(6) + hd.ten_chien_dich[:21].ljust(22)
                        + dinh_dang_tien(hd.chi_phi).rjust(15) + dinh_dang_tien(hd.doanh_thu).rjust(15)
                        + str(hd.so_don_hang).rjust(6) + dinh_dang_phan_tram(hd.tinh_roi()).rjust(10)
                        + chuoi_cpa.rjust(14)
                        + dinh_dang_phan_tram(self.ql_hop_dong.engagement_cua(hd)).rjust(9))
        if len(danh_sach) == 0:
            dong.append("(Không có dữ liệu)")
        dong.append("")
        dong.append("Tổng: " + str(len(danh_sach)) + " hợp đồng")
        return "\n".join(dong)

    def hien_thi_hop_dong(self):
        self.hien_thi(self.bang_hop_dong(self.ql_hop_dong.danh_sach, "DANH SÁCH HỢP ĐỒNG"))

    def them_hop_dong(self):
        try:
            hd = self.tao_hop_dong_tu_form()
            self.ql_hop_dong.them(hd)
        except ValueError as loi:
            self.bao_loi(loi)
            return
        self.hien_thi_hop_dong()
        messagebox.showinfo("Thành công", "Đã thêm hợp đồng " + hd.ma_hd + ".")
        if hd.tinh_roi() < 0:
            messagebox.showwarning("Cảnh báo", "Hợp đồng " + hd.ma_hd + " có ROI âm: "
                                   + dinh_dang_phan_tram(hd.tinh_roi()))

    def sua_hop_dong(self):
        try:
            hd = self.tao_hop_dong_tu_form()
            self.ql_hop_dong.sua(hd)
        except ValueError as loi:
            self.bao_loi(loi)
            return
        self.hien_thi_hop_dong()
        messagebox.showinfo("Thành công", "Đã cập nhật hợp đồng " + hd.ma_hd + ".")

    def xoa_hop_dong(self):
        ma = chuan_hoa_ma(self.lay(self.txt_ma_hd))
        if ma == "":
            self.bao_loi("Vui lòng nhập mã hợp đồng cần xóa.")
            return
        if not messagebox.askyesno("Xác nhận", "Bạn có chắc muốn xóa hợp đồng " + ma + "?"):
            return
        try:
            self.ql_hop_dong.xoa(ma)
        except ValueError as loi:
            self.bao_loi(loi)
            return
        self.xoa_trang_form_hop_dong()
        self.hien_thi_hop_dong()
        messagebox.showinfo("Thành công", "Đã xóa hợp đồng " + ma + ".")

    def xem_chi_tiet_hop_dong(self):
        ma = self.lay(self.txt_ma_hd)
        if ma == "":
            self.bao_loi("Vui lòng nhập mã hợp đồng cần xem.")
            return
        hd = self.ql_hop_dong.tim_theo_ma(ma)
        if hd is None:
            messagebox.showwarning("Không tìm thấy", "Không có hợp đồng mã " + chuan_hoa_ma(ma) + ".")
            return
        self.dat(self.txt_ma_hd, hd.ma_hd)
        self.dat(self.txt_hd_ma_kol, hd.ma_kol)
        self.dat(self.txt_chien_dich, hd.ten_chien_dich)
        self.dat(self.txt_chi_phi, hd.chi_phi)
        self.dat(self.txt_doanh_thu, hd.doanh_thu)
        self.dat(self.txt_don_hang, hd.so_don_hang)
        self.dat(self.txt_tuong_tac, hd.luot_tuong_tac)
        kol = self.ql_kol.tim_theo_ma(hd.ma_kol)
        cpa = hd.tinh_cpa()
        if cpa is None:
            chuoi_cpa = "Không có"
        else:
            chuoi_cpa = dinh_dang_tien(int(cpa))
        dong = ["CHI TIẾT HỢP ĐỒNG " + hd.ma_hd, "",
                "KOL            : " + str(kol),
                "Chiến dịch     : " + hd.ten_chien_dich,
                "Chi phí        : " + dinh_dang_tien(hd.chi_phi),
                "Doanh thu      : " + dinh_dang_tien(hd.doanh_thu),
                "Lợi nhuận      : " + dinh_dang_tien(hd.loi_nhuan()),
                "ROI            : " + dinh_dang_phan_tram(hd.tinh_roi()),
                "Số đơn hàng    : " + str(hd.so_don_hang),
                "CPA            : " + chuoi_cpa,
                "Lượt tương tác : " + str(hd.luot_tuong_tac),
                "Engagement     : " + dinh_dang_phan_tram(self.ql_hop_dong.engagement_cua(hd))]
        if hd.tinh_roi() < 0:
            dong.append("")
            dong.append("CẢNH BÁO: Hợp đồng đang lỗ!")
        self.hien_thi("\n".join(dong))

    def xoa_trang_form_hop_dong(self):
        for txt in [self.txt_ma_hd, self.txt_hd_ma_kol, self.txt_chien_dich, self.txt_chi_phi,
                    self.txt_doanh_thu, self.txt_don_hang, self.txt_tuong_tac]:
            self.dat(txt, "")

    def tim_hop_dong(self):
        ket_qua = self.ql_hop_dong.tim_kiem(self.lay(self.txt_tu_khoa))
        if len(ket_qua) == 0:
            messagebox.showinfo("Kết quả tìm kiếm", "Không tìm thấy hợp đồng phù hợp.")
        self.hien_thi(self.bang_hop_dong(ket_qua, "KẾT QUẢ TÌM HỢP ĐỒNG: '" + self.lay(self.txt_tu_khoa) + "'"))

    def sap_xep_hop_dong_roi(self):
        self.ql_hop_dong.sap_xep("roi", True)
        self.hien_thi(self.bang_hop_dong(self.ql_hop_dong.danh_sach, "HỢP ĐỒNG THEO ROI GIẢM DẦN (Insertion Sort)"))

    # T10 - Thống kê trên giao diện | Diệp
    def thong_ke(self):
        tk_so = self.ql_hop_dong.thong_ke()
        cpa = tk_so["cpa_trung_binh"]
        if cpa is None:
            chuoi_cpa = "Không có"
        else:
            chuoi_cpa = dinh_dang_tien(int(cpa))
        dong = ["THỐNG KÊ HIỆU QUẢ CHIẾN DỊCH", "",
                "Số KOL/KOC          : " + str(len(self.ql_kol.danh_sach)),
                "Số hợp đồng         : " + str(tk_so["so_hop_dong"]),
                "Tổng chi phí        : " + dinh_dang_tien(tk_so["tong_chi_phi"]),
                "Tổng doanh thu      : " + dinh_dang_tien(tk_so["tong_doanh_thu"]),
                "Lợi nhuận           : " + dinh_dang_tien(tk_so["loi_nhuan"]),
                "ROI tổng            : " + dinh_dang_phan_tram(tk_so["roi_tong"]),
                "Tổng đơn hàng       : " + str(tk_so["tong_don_hang"]),
                "CPA trung bình      : " + chuoi_cpa,
                "Engagement TB       : " + dinh_dang_phan_tram(tk_so["engagement_trung_binh"]),
                "Số hợp đồng lỗ      : " + str(tk_so["so_hop_dong_lo"])]
        dem_hang = {"Nano": 0, "Micro": 0, "Macro": 0, "Mega": 0}
        for kol in self.ql_kol.danh_sach:
            dem_hang[kol.phan_hang()] += 1
        dong.append("")
        dong.append("Phân hạng KOL/KOC   : Nano " + str(dem_hang["Nano"]) + " | Micro " + str(dem_hang["Micro"])
                    + " | Macro " + str(dem_hang["Macro"]) + " | Mega " + str(dem_hang["Mega"]))
        self.hien_thi("\n".join(dong))

    # T12 - Cảnh báo hợp đồng ROI âm trên giao diện | Diệp
    def canh_bao_lo(self):
        ds_lo = self.ql_hop_dong.hop_dong_lo()
        if len(ds_lo) == 0:
            self.hien_thi("CẢNH BÁO HỢP ĐỒNG LỖ\n\nKhông có hợp đồng nào bị lỗ.")
            return
        self.hien_thi(self.bang_hop_dong(ds_lo, "CẢNH BÁO: " + str(len(ds_lo)) + " HỢP ĐỒNG CÓ ROI ÂM"))
        messagebox.showwarning("Cảnh báo", "Có " + str(len(ds_lo)) + " hợp đồng đang lỗ!")

    # ============================================================
    # T15 - Giao diện tìm kiếm, sắp xếp, xếp hạng và gợi ý | Đạt
    # ============================================================
    def tao_khu_phan_tich(self):
        self.tao_tieu_de("TÌM KIẾM - SẮP XẾP - PHÂN TÍCH", 650, 8, 500)
        self.txt_tu_khoa = self.tao_o_nhap("Từ khóa:", 650, 40, 85, 145)
        self.txt_loc_nen_tang = self.tao_o_nhap("Nền tảng:", 890, 40, 80, 200)
        self.tao_nut("Tìm KOL/KOC", self.tim_kol, 650, 75, 120)
        self.tao_nut("Danh sách KOL", self.hien_thi_kol, 910, 75, 120)
        self.tao_nut("Giá tăng dần", self.sap_xep_gia_tang, 650, 110, 120)
        self.tao_nut("Followers giảm", self.sap_xep_followers_giam, 780, 110, 120)
        self.tao_nut("Xếp hạng ROI", self.xep_hang_roi, 1040, 110, 120)

        self.tao_tieu_de("GỢI Ý KOL/KOC THEO NGÂN SÁCH", 650, 182, 500)
        self.txt_ngan_sach = self.tao_o_nhap("Ngân sách:", 650, 212, 85, 145)
        self.txt_goi_y_nen_tang = self.tao_o_nhap("Nền tảng:", 890, 212, 80, 200)
        self.txt_goi_y_linh_vuc = self.tao_o_nhap("Lĩnh vực:", 650, 244, 85, 145)
        self.dat(self.txt_ngan_sach, "5000000")
        self.tao_nut("Gợi ý", self.goi_y, 890, 244, 280, 28)

    def tim_kol(self):
        ket_qua = self.ql_kol.tim_kiem(self.lay(self.txt_tu_khoa), self.lay(self.txt_loc_nen_tang))
        if len(ket_qua) == 0:
            messagebox.showinfo("Kết quả tìm kiếm", "Không tìm thấy KOL/KOC phù hợp.")
        self.hien_thi(self.bang_kol(ket_qua, "KẾT QUẢ TÌM KOL/KOC: '" + self.lay(self.txt_tu_khoa) + "'"))

    def sap_xep_gia_tang(self):
        self.ql_kol.sap_xep("gia_booking", False)
        self.hien_thi(self.bang_kol(self.ql_kol.danh_sach, "KOL/KOC THEO GIÁ BOOKING TĂNG DẦN (Insertion Sort)"))

    def sap_xep_followers_giam(self):
        self.ql_kol.sap_xep("so_nguoi_theo_doi", True)
        self.hien_thi(self.bang_kol(self.ql_kol.danh_sach, "KOL/KOC THEO SỐ NGƯỜI THEO DÕI GIẢM DẦN (Insertion Sort)"))

    def xep_hang_roi(self):
        dong = ["XẾP HẠNG KOL/KOC THEO ROI TỔNG HỢP", "",
                "Hạng".ljust(6) + "Mã".ljust(6) + "Tên".ljust(20) + "Số HĐ".rjust(7) + "ROI tổng hợp".rjust(15),
                "-" * 54]
        hang = 0
        for dong_xh in self.ql_kol.xep_hang_theo_roi(self.ql_hop_dong):
            if dong_xh.roi_tong_hop is None:
                chuoi_hang = "-"
            else:
                hang += 1
                chuoi_hang = str(hang)
            dong.append(chuoi_hang.ljust(6) + dong_xh.kol.ma_kol.ljust(6) + dong_xh.kol.ten[:19].ljust(20)
                        + str(dong_xh.so_hop_dong).rjust(7)
                        + dinh_dang_phan_tram(dong_xh.roi_tong_hop).rjust(15))
        self.hien_thi("\n".join(dong))

    def goi_y(self):
        try:
            ngan_sach = kiem_tra_so_nguyen(self.lay(self.txt_ngan_sach), "Ngân sách", 1)
            ket_qua = self.ql_kol.goi_y(ngan_sach, self.lay(self.txt_goi_y_nen_tang),
                                        self.lay(self.txt_goi_y_linh_vuc))
        except ValueError as loi:
            self.bao_loi(loi)
            return
        tieu_de = "GỢI Ý KOL/KOC TRONG NGÂN SÁCH " + dinh_dang_tien(ngan_sach) + " (ưu tiên nhiều người theo dõi)"
        self.hien_thi(self.bang_kol(ket_qua, tieu_de))
        if len(ket_qua) == 0:
            messagebox.showinfo("Gợi ý", "Không có KOL/KOC phù hợp với ngân sách.")

    # ============================================================
    # T16/T18 - Giao diện trợ lý ảo và tích hợp giọng nói | Diệp
    # ============================================================
    def tao_khu_tro_ly(self):
        self.tao_tieu_de("TRỢ LÝ ẢO", 10, 345, 100)
        tk.Label(self.window, text="Ví dụ: tìm KOL Linh Beauty | gợi ý TikTok 5 triệu | hợp đồng nào lỗ | thống kê | xếp hạng KOL",
                 anchor="w", fg="gray").place(x=110, y=345, width=760, height=26)
        self.txt_lenh = tk.Text(self.window, height=1, relief="solid", bd=1)
        self.txt_lenh.place(x=10, y=375, width=640, height=28)
        self.lbl_trang_thai = tk.Label(self.window, text="Sẵn sàng.", anchor="w", fg="blue")
        self.lbl_trang_thai.place(x=10, y=408, width=1160, height=24)
        self.tao_nut("Gửi lệnh", self.gui_lenh, 660, 375, 160, 28)
        self.tao_nut("Nói (micro)", self.nghe_giong_noi, 830, 375, 160, 28)
        self.tao_nut("Đọc kết quả", self.doc_ket_qua, 1000, 375, 170, 28)

    def gui_lenh(self, cau_lenh=None):
        if cau_lenh is None:
            cau_lenh = self.lay(self.txt_lenh)
        tra_loi = self.tro_ly.xu_ly_lenh(cau_lenh)
        self.hien_thi("TRỢ LÝ ẢO\n\nBạn    : " + cau_lenh + "\nTrợ lý : " + tra_loi)
        self.lbl_trang_thai.config(text="Đã xử lý lệnh.")
        return tra_loi

    def nghe_giong_noi(self):
        self.lbl_trang_thai.config(text="Đang nghe... hãy nói câu lệnh (tối đa 8 giây).")
        self.window.update()
        try:
            cau_lenh = self.tro_ly.nghe()
        except ValueError as loi:
            self.lbl_trang_thai.config(text=str(loi))
            messagebox.showwarning("Nhận dạng giọng nói", str(loi))
            return
        self.dat(self.txt_lenh, cau_lenh)
        self.gui_lenh(cau_lenh)
        self.doc_ket_qua()

    def doc_ket_qua(self):
        if self.tro_ly.cau_tra_loi_cuoi == "":
            self.lbl_trang_thai.config(text="Chưa có câu trả lời để đọc.")
            return
        self.lbl_trang_thai.config(text="Đang đọc câu trả lời...")
        self.window.update()
        try:
            self.tro_ly.noi(self.tro_ly.cau_tra_loi_cuoi)
        except ValueError as loi:
            self.lbl_trang_thai.config(text=str(loi))
            messagebox.showwarning("Phát giọng nói", str(loi))
            return
        self.lbl_trang_thai.config(text="Đã đọc xong.")


# ============================================================
# T00/T16 - Hàm main: khởi động hệ thống | Đạt / Diệp
# ============================================================
def main():
    thong_bao = []
    da_tao = tao_du_lieu_mau()
    if len(da_tao) > 0:
        thong_bao.append("Đã tạo dữ liệu mẫu: " + ", ".join(da_tao))

    ql_kol = QuanLyKOL(FILE_KOL)
    thong_bao += ql_kol.doc_file()
    ql_hop_dong = QuanLyHopDong(ql_kol, FILE_HOP_DONG)
    thong_bao += ql_hop_dong.doc_file()
    tro_ly = TroLyAo(ql_kol, ql_hop_dong)

    if tk is None:
        print("Chưa có thư viện tkinter. Vui lòng dùng Python có hỗ trợ tkinter.")
        return
    window = tk.Tk()
    GiaoDien(window, ql_kol, ql_hop_dong, tro_ly)
    if len(thong_bao) > 0:
        messagebox.showwarning("Thông báo khi đọc dữ liệu", "\n".join(thong_bao))
    window.mainloop()


if __name__ == "__main__":
    main()
