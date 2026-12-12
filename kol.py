# t02
class KOL:
    def __init__(self, ma_kol, ten, nen_tang, linh_vuc,
                 so_nguoi_theo_doi, gia_booking, loai='KOL'):
        if type(ma_kol) is not str or ma_kol.strip() == '':
            raise ValueError('Mã KOL không được để trống.')
        if type(ten) is not str or ten.strip() == '':
            raise ValueError('Tên KOL/KOC không được để trống.')
        if type(nen_tang) is not str or nen_tang.strip() == '':
            raise ValueError('Nền tảng không được để trống.')
        if type(linh_vuc) is not str or linh_vuc.strip() == '':
            raise ValueError('Lĩnh vực không được để trống.')
        if type(so_nguoi_theo_doi) is not int or so_nguoi_theo_doi < 0:
            raise ValueError('Số người theo dõi phải là số nguyên không âm.')
        if type(gia_booking) not in (int, float) or gia_booking < 0:
            raise ValueError('Giá booking phải là số không âm.')
        if type(loai) is not str:
            raise ValueError('Loại phải là chuỗi KOL hoặc KOC.')
        loai_chuan = loai.strip().upper()
        if loai_chuan not in ('KOL', 'KOC'):
            raise ValueError('Loại chỉ được là KOL hoặc KOC.')

        self.ma_kol = ma_kol.strip()
        self.ten = ten.strip()
        self.nen_tang = nen_tang.strip()
        self.linh_vuc = linh_vuc.strip()
        self.so_nguoi_theo_doi = so_nguoi_theo_doi
        self.gia_booking = float(gia_booking)
        self.loai = loai_chuan

    def phan_hang(self):
        if self.so_nguoi_theo_doi < 10000:
            return 'Nano'
        elif self.so_nguoi_theo_doi < 100000:
            return 'Micro'
        elif self.so_nguoi_theo_doi < 1000000:
            return 'Macro'
        else:
            return 'Mega'

    def to_dict(self):
        return {
            'ma_kol': self.ma_kol,
            'ten': self.ten,
            'loai': self.loai,
            'nen_tang': self.nen_tang,
            'linh_vuc': self.linh_vuc,
            'so_nguoi_theo_doi': self.so_nguoi_theo_doi,
            'gia_booking': self.gia_booking
        }

    @staticmethod
    def from_dict(data):
        if type(data) is not dict:
            raise ValueError('Dữ liệu đọc vào phải có dạng dictionary.')

        cac_truong = [
            'ma_kol', 'ten', 'nen_tang', 'linh_vuc',
            'so_nguoi_theo_doi', 'gia_booking'
        ]
        for truong in cac_truong:
            if truong not in data:
                raise ValueError('Thiếu thông tin bắt buộc: ' + truong)

        loai = data.get('loai', 'KOL')
        return KOL(
            data['ma_kol'],
            data['ten'],
            data['nen_tang'],
            data['linh_vuc'],
            data['so_nguoi_theo_doi'],
            data['gia_booking'],
            loai
        )

    def __str__(self):
        return (
            f'[{self.ma_kol}] {self.ten} ({self.loai} - {self.phan_hang()}) | '
            f'{self.nen_tang} | {self.linh_vuc} | '
            f'{self.so_nguoi_theo_doi} followers | {self.gia_booking:.0f} VND'
        )


def chay_kiem_thu():
    ds_mau = [
        KOL('KOL01', 'An Nguyen', 'TikTok', 'Làm đẹp', 0, 500000, 'KOC'),
        KOL('KOL02', 'Binh Tran', 'Instagram', 'Ẩm thực', 9999, 1200000, 'KOC'),
        KOL('KOL03', 'Chi Le', 'TikTok', 'Thời trang', 10000, 3000000, 'KOL'),
        KOL('KOL04', 'Dung Pham', 'YouTube', 'Công nghệ', 150000, 15000000, 'KOL'),
        KOL('KOL05', 'Em Vo', 'Facebook', 'Giải trí', 1200000, 50000000, 'KOL'),
    ]
    for k in ds_mau:
        print(k)

    du_lieu_dict = ds_mau[2].to_dict()
    print(du_lieu_dict)
    kol_moi = KOL.from_dict(du_lieu_dict)
    print(kol_moi)

    cac_truong_hop_loi = [
        ('Mã rỗng', lambda: KOL('', 'An', 'TikTok', 'Ẩm thực', 1000, 500000)),
        ('Followers âm', lambda: KOL('K01', 'An', 'TikTok', 'Ẩm thực', -50, 500000)),
        ('Followers sai kiểu', lambda: KOL('K01', 'An', 'TikTok', 'Ẩm thực', '1000', 500000)),
        ('Giá booking âm', lambda: KOL('K01', 'An', 'TikTok', 'Ẩm thực', 1000, -10000)),
        ('Thiếu trường dict', lambda: KOL.from_dict({'ma_kol': 'K01', 'ten': 'An'})),
    ]

    for ten_test, ham_test in cac_truong_hop_loi:
        try:
            ham_test()
            print(ten_test, '-> Không bắt được lỗi!')
        except ValueError as loi:
            print(ten_test, '-> Đã bắt lỗi:', loi)


if __name__ == '__main__':
    chay_kiem_thu()
