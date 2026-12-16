# HỆ THỐNG QUẢN LÝ KOL/KOC VÀ CHIẾN DỊCH INFLUENCER MARKETING

Ứng dụng Python hỗ trợ quản lý KOL/KOC, hợp đồng Influencer Marketing, phân tích hiệu quả chiến dịch và tích hợp trợ lý ảo tiếng Việt.

**Học phần:** Cấu trúc và Cơ sở dữ liệu  
**Giảng viên hướng dẫn:** ThS. Hồ Thị Thanh Tuyến

## 1. Thành viên

| Thành viên | GitHub | Vai trò |
|---|---|---|
| Phan Công Tấn Đạt | [@phancongtandat](https://github.com/phancongtandat) | Phát triển / Review |
| Tiểu Diệp | [@diepnguyen31251025296-cmd](https://github.com/diepnguyen31251025296-cmd) | Phát triển / Review |

## 2. Mô tả chức năng

- **Quản lý KOL/KOC:** Thêm, hiển thị, cập nhật, xóa, tìm kiếm và phân loại Nano/Micro/Macro/Mega.
- **Quản lý hợp đồng:** Quản lý hợp đồng và các chiến dịch liên kết với KOL/KOC.
- **Tìm kiếm và sắp xếp:** Tự cài đặt thuật toán Linear Search và Insertion Sort.
- **Phân tích hiệu quả:** Tính ROI, CPA, Engagement Rate; xếp hạng KOL/KOC và cảnh báo hợp đồng có ROI âm.
- **Gợi ý KOL/KOC:** Đề xuất người ảnh hưởng theo ngân sách và tiêu chí chiến dịch.
- **Lưu trữ dữ liệu:** Đọc/ghi dữ liệu bằng hai file TXT, bảo toàn dữ liệu sau khi đóng ứng dụng.
- **Giao diện:** Tkinter hỗ trợ tiếng Việt, kiểm tra dữ liệu và xử lý ngoại lệ.
- **Trợ lý ảo NLP:** Nhận diện giọng nói tiếng Việt, xử lý tối thiểu ba loại lệnh nghiệp vụ và phản hồi bằng giọng nói tiếng Việt.

## 3. Cấu trúc dự án

```text
kol-koc-influencer-management/
├── main.py
├── data/
│   ├── kol.txt
│   └── hopdong.txt
├── tests/
│   ├── test_main.py
│   └── test_cases.md
├── .github/
│   ├── CODEOWNERS
│   └── pull_request_template.md
├── requirements.txt
├── .gitignore
└── README.md
```

Toàn bộ lớp OOP, thuật toán, xử lý nghiệp vụ và giao diện ứng dụng được triển khai trong `main.py`.

## 4. Cài đặt và sử dụng

**Yêu cầu:** Python 3, Tkinter và các thư viện trong `requirements.txt`.

```bash
git clone https://github.com/phancongtandat/kol-koc-influencer-management.git
cd kol-koc-influencer-management

python3 -m venv .venv
source .venv/bin/activate

python -m pip install -r requirements.txt
python main.py
```

**Chạy kiểm thử:**

```bash
python -m unittest discover -s tests -v
```

Chức năng trợ lý giọng nói có thể yêu cầu quyền truy cập microphone và kết nối Internet.

## 5. Phân chia công việc

| Mã | Nội dung | Người thực hiện | Người review |
|---|---|---|---|
| T00 | Khung OOP, cấu trúc file và `main()` | Đạt | Diệp |
| T01 | Khởi tạo dữ liệu TXT và dữ liệu mẫu | Diệp | Đạt |
| T02 | Lớp `KOL` và phân hạng | Đạt | Diệp |
| T03 | Lớp `HopDong` | Diệp | Đạt |
| T04 | Đọc/ghi `kol.txt` | Đạt | Diệp |
| T05 | Đọc/ghi `hopdong.txt` | Diệp | Đạt |
| T06 | CRUD KOL/KOC | Đạt | Diệp |
| T07 | CRUD hợp đồng | Diệp | Đạt |
| T08 | Thuật toán Insertion Sort | Đạt | Diệp |
| T09 | Thuật toán Linear Search | Diệp | Đạt |
| T10 | ROI, CPA, Engagement và thống kê | Diệp | Đạt |
| T11 | Xếp hạng và gợi ý KOL/KOC | Đạt | Diệp |
| T12 | Cảnh báo hợp đồng có ROI âm | Diệp | Đạt |
| T13 | Giao diện quản lý KOL/KOC | Đạt | Diệp |
| T14 | Giao diện quản lý hợp đồng | Diệp | Đạt |
| T15 | Giao diện phân tích và gợi ý | Đạt | Diệp |
| T16 | Tích hợp hệ thống | Diệp | Đạt |
| T17 | Xử lý tối thiểu 3 loại lệnh NLP | Đạt | Diệp |
| T18 | Speech-to-Text, Text-to-Speech và tích hợp giọng nói tiếng Việt | Diệp | Đạt |
| T19 | Thiết kế các trường hợp kiểm thử | Đạt | Diệp |
| T20 | Chạy kiểm thử và ghi nhận kết quả | Diệp | Đạt |

## 6. Kiểm thử và lưu ý

- Kiểm thử CRUD, thuật toán, tính toán nghiệp vụ, lưu trữ TXT, giao diện và trợ lý ảo.
- Xử lý dữ liệu không hợp lệ, trùng mã, thiếu file và phép chia cho 0.
- Dữ liệu TXT sử dụng UTF-8 và ký tự `|` để phân cách các trường.
- Trợ lý ảo hỗ trợ nhận diện tiếng Việt (`vi-VN`) và tổng hợp giọng nói tiếng Việt (`vi`).
- Trợ lý ảo xử lý 5 nhóm lệnh: tìm KOL/KOC, cảnh báo hợp đồng có ROI âm, gợi ý KOL/KOC theo ngân sách (có lọc nền tảng, lĩnh vực), thống kê tổng quan và xếp hạng KOL theo ROI.
- Ví dụ câu lệnh: `tìm KOL Linh Beauty`, `gợi ý TikTok 5 triệu`, `hợp đồng nào đang lỗ`, `thống kê`, `xếp hạng KOL`.
- Danh sách trường hợp kiểm thử: `tests/test_cases.md`.

**Trạng thái:** Đang phát triển.
