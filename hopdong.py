# T03: lớp HopDong (constructor, to_dict, from_dict)

class HopDong:
    def __init__(self, ma_hd, ma_kol, ten_chien_dich, chi_phi,
                 luot_tuong_tac, so_don_hang, doanh_thu):

        if type(ma_hd) is not str or ma_hd.strip() == '':
            raise ValueError('Mã hợp đồng không được để trống.')

        if type(ma_kol) is not str or ma_kol.strip() == '':
            raise ValueError('Mã KOL của hợp đồng không được để trống.')

        if type(ten_chien_dich) is not str or ten_chien_dich.strip() == '':
            raise ValueError('Tên chiến dịch không được để trống.')

        if type(chi_phi) not in (int, float) or chi_phi <= 0:
            raise ValueError('Chi phí phải là số lớn hơn 0.')

        if type(luot_tuong_tac) is not int or luot_tuong_tac < 0:
            raise ValueError('Lượt tương tác phải là số nguyên không âm.')

        if type(so_don_hang) is not int or so_don_hang < 0:
            raise ValueError('Số đơn hàng phải là số nguyên không âm.')

        if type(doanh_thu) not in (int, float) or doanh_thu < 0:
            raise ValueError('Doanh thu phải là số không âm.')

        self.ma_hd = ma_hd.strip()
        self.ma_kol = ma_kol.strip()
        self.ten_chien_dich = ten_chien_dich.strip()
        self.chi_phi = float(chi_phi)
        self.luot_tuong_tac = luot_tuong_tac
        self.so_don_hang = so_don_hang
        self.doanh_thu = float(doanh_thu)

    # Chuyển đối tượng thành dictionary để ghi vào file JSON.
    def to_dict(self):
        return {
            'ma_hd': self.ma_hd,
            'ma_kol': self.ma_kol,
            'ten_chien_dich': self.ten_chien_dich,
            'chi_phi': self.chi_phi,
            'luot_tuong_tac': self.luot_tuong_tac,
            'so_don_hang': self.so_don_hang,
            'doanh_thu': self.doanh_thu
        }

    # Chuyển dictionary (đọc từ file JSON) thành đối tượng HopDong.
    @staticmethod
    def from_dict(data):
        if type(data) is not dict:
            raise ValueError('Dữ liệu hợp đồng đọc vào phải có dạng dictionary.')

        cac_truong = [
            'ma_hd', 'ma_kol', 'ten_chien_dich', 'chi_phi',
            'luot_tuong_tac', 'so_don_hang', 'doanh_thu'
        ]
        for truong in cac_truong:
            if truong not in data:
                raise ValueError('Hợp đồng thiếu thông tin bắt buộc: ' + truong)

        return HopDong(
            data['ma_hd'],
            data['ma_kol'],
            data['ten_chien_dich'],
            data['chi_phi'],
            data['luot_tuong_tac'],
            data['so_don_hang'],
            data['doanh_thu']
        )

    def __str__(self):
        return (
            f'[{self.ma_hd}] {self.ten_chien_dich} | KOL: {self.ma_kol} | '
            f'Chi phí: {self.chi_phi:.0f} VND | '
            f'Doanh thu: {self.doanh_thu:.0f} VND | '
            f'{self.so_don_hang} đơn | {self.luot_tuong_tac} tương tác'
        )


# Kiểm thử T03: lớp HopDong
def chay_kiem_thu():
    print('===== KIỂM THỬ T03: lớp HopDong =====')
    hd1 = HopDong('HD01', 'KOL01', 'Review son dưỡng', 500000, 1200, 15, 2100000)
    hd2 = HopDong('HD02', 'KOL02', 'Giới thiệu quán mới', 1200000.0, 3400, 0, 0)
    print(hd1)
    print(hd2)

    du_lieu_dict = hd1.to_dict()
    print(du_lieu_dict)
    hd_moi = HopDong.from_dict(du_lieu_dict)
    print(hd_moi)
    print('to_dict -> from_dict giống ban đầu:', hd_moi.to_dict() == du_lieu_dict)

    cac_truong_hop_loi = [
        ('Mã HD rỗng', lambda: HopDong('', 'KOL01', 'A', 1000, 1, 1, 1)),
        ('Mã KOL rỗng', lambda: HopDong('HD01', '  ', 'A', 1000, 1, 1, 1)),
        ('Chi phí bằng 0', lambda: HopDong('HD01', 'KOL01', 'A', 0, 1, 1, 1)),
        ('Chi phí âm', lambda: HopDong('HD01', 'KOL01', 'A', -500, 1, 1, 1)),
        ('Số đơn âm', lambda: HopDong('HD01', 'KOL01', 'A', 1000, 1, -3, 1)),
        ('Tương tác sai kiểu', lambda: HopDong('HD01', 'KOL01', 'A', 1000, '120', 1, 1)),
        ('Doanh thu âm', lambda: HopDong('HD01', 'KOL01', 'A', 1000, 1, 1, -1)),
        ('Thiếu trường dict', lambda: HopDong.from_dict({'ma_hd': 'HD01'})),
        ('Không phải dict', lambda: HopDong.from_dict([1, 2, 3])),
    ]
    for ten_test, ham_test in cac_truong_hop_loi:
        try:
            ham_test()
            print(ten_test, '-> Không bắt được lỗi!')
        except ValueError as loi:
            print(ten_test, '-> Đã bắt lỗi:', loi)


if __name__ == '__main__':
    chay_kiem_thu()
