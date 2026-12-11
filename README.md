# HỆ THỐNG QUẢN LÝ KOL/KOC VÀ CHIẾN DỊCH INFLUENCER MARKETING

**Học phần:** Cấu trúc và Cơ sở dữ liệu (Python) – UEH  
**Nhóm:** Phan Công Tấn Đạt (A, GitHub: `phancongtandat`) và Tiểu Diệp (B, tài khoản GitHub sẽ bổ sung)  
**Hạn hoàn thành nội bộ:** **16/12/2026** – tất cả đầu việc phải xong **trước ngày 17/12/2026**.  
**Tình trạng:** Đã khởi tạo repository và đẩy commit đầu tiên lên nhánh `main`. Các task còn lại chưa được xác nhận hoàn thành; tên nhánh là kế hoạch, chưa mặc nhiên tồn tại.

## 1. Giới thiệu đề tài

Nhóm phát triển ứng dụng quản lý KOL/KOC và hợp đồng Influencer Marketing bằng **Python**, lập trình hướng đối tượng (**OOP**), giao diện **Tkinter** và lưu trữ **JSON**. Ứng dụng hỗ trợ quản lý thông tin KOL/KOC; hợp đồng và chiến dịch; tìm kiếm, sắp xếp bằng thuật toán tự cài đặt; đánh giá mức độ tương tác, chi phí trên mỗi đơn hàng và lợi nhuận đầu tư; cảnh báo hợp đồng kém hiệu quả; gợi ý KOL/KOC theo ngân sách.

### 1.1. Chức năng bắt buộc

- Quản lý thông tin KOL/KOC và hợp đồng: thêm, hiển thị, sửa, xóa; liên kết dữ liệu bằng `ma_kol` (một KOL có thể có nhiều hợp đồng).
- **Tự cài đặt tìm kiếm tuyến tính (Linear Search)** đối với hợp đồng.
- **Tự cài đặt sắp xếp chèn (Insertion Sort)** đối với danh sách KOL/KOC, không thay thế thuật toán được chấm bằng `sorted()` hoặc `.sort()`.
- Tính các chỉ số: **tỷ lệ tương tác** = lượt tương tác / số người theo dõi; **CPA** = chi phí / số đơn hàng; **ROI** = (doanh thu − chi phí) / chi phí. Cần xử lý mẫu số bằng 0 an toàn.
- Xếp hạng, cảnh báo ROI âm và gợi ý KOL/KOC theo ngân sách, nền tảng và lĩnh vực.
- Đọc/ghi JSON, kiểm tra dữ liệu đầu vào, thông báo lỗi dễ hiểu và giao diện Tkinter.

### 1.2. Chức năng mở rộng (không bắt buộc)

Trợ lý ảo nhận lệnh tiếng Việt theo từ khóa, chuyển giọng nói thành văn bản và đọc kết quả bằng giọng nói. Chỉ ưu tiên sau khi các chức năng bắt buộc đã hoạt động ổn định.

## 2. Thành viên và nguyên tắc làm việc

| Vai trò | Thành viên | Phụ trách chính | Trách nhiệm đánh giá chéo |
|---|---|---|---|
| A | **Tấn Đạt** (`phancongtandat`) | Mô hình KOL/KOC; JSON; quản lý KOL; sắp xếp chèn; xếp hạng, gợi ý; giao diện KOL; xử lý câu lệnh văn bản | Kiểm tra Pull Request do Tiểu Diệp thực hiện |
| B | **Tiểu Diệp** (sẽ bổ sung GitHub) | Mô hình hợp đồng; JSON; quản lý hợp đồng; tìm kiếm tuyến tính; chỉ số KPI; cảnh báo lỗ; giao diện hợp đồng; giọng nói | Kiểm tra Pull Request do Tấn Đạt thực hiện |

**Quy tắc:** Mỗi task có người thực hiện chính và người kiểm tra. Không viết trực tiếp lên `main` sau khi khởi tạo. Một task chỉ được đánh dấu **Hoàn thành** khi đã thực hiện, kiểm thử, được xem xét và tích hợp phù hợp. Riêng T01 được khởi tạo trực tiếp trên `main` vì repository ban đầu rỗng.

## 3. Bảng phân công công việc (Task Assignment Table)

**Cách đọc:** `PR` là liên kết Pull Request; dấu `—` nghĩa là chưa có. `Sơ đồ` xác định task có cần sơ đồ khối/lưu đồ và mã giả hay không. Các deadline là ngày hoàn thành **trong năm 2026**.

| Mã | Công việc | Hàm / tập tin | Thực hiện | Kiểm tra | Hạn chót | Nhánh Git (dự kiến) | Sơ đồ | PR | Trạng thái |
|---|---|---|---|---|---|---|---|---|---|
| T01 | Khởi tạo kho mã, cấu trúc thư mục và mẫu PR | `.gitignore`, `.github/pull_request_template.md`, `README.md`, các thư mục | Tấn Đạt | Tiểu Diệp | 11/12 | `setup/T01-repo` | Không cần | [Commit khởi tạo](https://github.com/phancongtandat/kol-koc-influencer-management/commit/b256ddf) | Đã khởi tạo; chờ đánh giá chéo |
| T02 | Xây dựng lớp KOL/KOC và phân hạng | `KOL.__init__`, `to_dict`, `from_dict`, `phan_hang` trong `kol.py` | Tấn Đạt | Tiểu Diệp | 11/12 | `feature/T02-kol-model` | Có | — | Chưa bắt đầu |
| T03 | Xây dựng lớp hợp đồng | `HopDong.__init__`, `to_dict`, `from_dict` trong `hopdong.py` | Tiểu Diệp | Tấn Đạt | 11/12 | `feature/T03-contract-model` | Có | — | Chưa bắt đầu |
| T04 | Lưu dữ liệu KOL/KOC bằng JSON, tối thiểu 10 mẫu | `QuanLyKOL.doc_du_lieu`, `ghi_du_lieu`, `data/kol.json` | Tấn Đạt | Tiểu Diệp | 12/12 | `feature/T04-kol-storage` | Có | — | Chưa bắt đầu |
| T05 | Lưu dữ liệu hợp đồng JSON, tối thiểu 12 mẫu; kiểm tra mã KOL | `QuanLyHopDong.doc_du_lieu`, `ghi_du_lieu`, `data/hopdong.json` | Tiểu Diệp | Tấn Đạt | 12/12 | `feature/T05-contract-storage` | Có | — | Chưa bắt đầu |
| T06 | Thêm, sửa, xóa, xem KOL/KOC và kiểm tra đầu vào | `QuanLyKOL.them`, `sua`, `xoa`, `lay_ds`, `lay_kol`, `ton_tai` | Tấn Đạt | Tiểu Diệp | 12/12 | `feature/T06-kol-crud` | Có | — | Chưa bắt đầu |
| T07 | Thêm, xem, xóa hợp đồng và kiểm tra đầu vào | `QuanLyHopDong.them`, `xoa`, `lay_ds`, `dem_hop_dong` | Tiểu Diệp | Tấn Đạt | 12/12 | `feature/T07-contract-crud` | Có | — | Chưa bắt đầu |
| T08 | Tự viết sắp xếp chèn theo người theo dõi, giá và ROI | `QuanLyKOL.sap_xep` | Tấn Đạt | Tiểu Diệp | 13/12 | `feature/T08-insertion-sort` | Có | — | Chưa bắt đầu |
| T09 | Tự viết tìm kiếm tuyến tính hợp đồng theo nhiều điều kiện | `QuanLyHopDong.tim_kiem` | Tiểu Diệp | Tấn Đạt | 13/12 | `feature/T09-linear-search` | Có | — | Chưa bắt đầu |
| T10 | Tính tỷ lệ tương tác, CPA, ROI và ROI tổng hợp | `HopDong.roi`, `cpa`, `engagement`, `QuanLyHopDong.roi_trung_binh` | Tiểu Diệp | Tấn Đạt | 13/12 | `feature/T10-kpi-calculation` | Có | — | Chưa bắt đầu |
| T11 | Xếp hạng và gợi ý KOL/KOC theo ngân sách | `QuanLyKOL.xep_hang`, `goi_y`, `KOL.phan_hang` | Tấn Đạt | Tiểu Diệp | 13/12 | `feature/T11-kol-ranking` | Có | — | Chưa bắt đầu |
| T12 | Cảnh báo hợp đồng có ROI âm | `QuanLyHopDong.canh_bao_lo` | Tiểu Diệp | Tấn Đạt | 13/12 | `feature/T12-loss-alert` | Có | — | Chưa bắt đầu |
| T13 | Giao diện quản lý KOL/KOC: thêm, sửa, xóa, sắp xếp | `gui_kol.py` – thẻ 1 | Tấn Đạt | Tiểu Diệp | 14/12 | `feature/T13-kol-gui` | Không bắt buộc | — | Chưa bắt đầu |
| T14 | Giao diện hợp đồng: tìm kiếm, chỉ số, cảnh báo | `gui_hopdong.py` – thẻ 2 | Tiểu Diệp | Tấn Đạt | 14/12 | `feature/T14-contract-gui` | Không bắt buộc | — | Chưa bắt đầu |
| T15 | Giao diện xếp hạng và gợi ý theo ngân sách | `gui_kol.py` – thẻ 3 | Tấn Đạt | Tiểu Diệp | 14/12 | `feature/T15-ranking-gui` | Không bắt buộc | — | Chưa bắt đầu |
| T16 | Tích hợp các module, kiểm tra 7 nhóm chức năng | `main.py`, kết nối các module | Tiểu Diệp | Tấn Đạt | 14/12 | `feature/T16-integration` | Có | — | Chưa bắt đầu |
| T17 | Mở rộng: xử lý ít nhất 3 loại lệnh tiếng Việt | `tro_ly.py` | Tấn Đạt | Tiểu Diệp | 15/12 | `feature/T17-nlp` | Có | — | Tùy chọn |
| T18 | Mở rộng: nhận dạng, tổng hợp giọng nói và thẻ trợ lý | `voice.py`, `gui_troly.py` | Tiểu Diệp | Tấn Đạt | 15/12 | `feature/T18-voice-assistant` | Có | — | Tùy chọn |
| T19 | Viết kịch bản kiểm thử, đầu vào đặc biệt, kết quả mong đợi | `tests/test_cases.md`, kết quả dự kiến | Tấn Đạt | Tiểu Diệp | 15/12 | `test/T19-test-design` | Không cần | — | Chưa bắt đầu |
| T20 | Chạy kiểm thử, ghi kết quả thực tế và Đạt/Không đạt | `tests/test_cases.md`, minh chứng kiểm thử | Tiểu Diệp | Tấn Đạt | 15/12 | `test/T20-test-results` | Không cần | — | Chưa bắt đầu |
| T21 | Viết báo cáo, kiến trúc, hướng dẫn sử dụng và cập nhật README | `docs/report.*`, `docs/architecture.md`, `README.md` | Tấn Đạt | Tiểu Diệp | 16/12 | `docs/T21-report` | Không cần | — | Chưa bắt đầu |
| T22 | Hoàn thiện slide, trình diễn, gói ZIP và rà soát cuối | `docs/slides.*`, `docs/demo.md`, gói nộp | Tiểu Diệp | Tấn Đạt | 16/12 | `docs/T22-final` | Không cần | — | Chưa bắt đầu |

**Lưu ý:** T01 đã có commit khởi tạo trên `main`; không tạo PR giả hoặc ghi trạng thái đã được review. Cần xây dựng sớm bộ khung `main.py` khi thống nhất giao diện giữa các lớp, không đợi tới T16 mới bắt đầu.

## 4. Các mốc tiến độ

| Ngày | Việc cần đạt |
|---|---|
| **11/12/2026** | Hoàn thành kho mã, thống nhất cấu trúc lớp và hai mô hình KOL/hợp đồng |
| **12/12/2026** | Hoàn thành đọc/ghi JSON, dữ liệu mẫu, quản lý thông tin và kiểm tra đầu vào |
| **13/12/2026** | Hoàn thành thuật toán tìm kiếm, sắp xếp, chỉ số hiệu quả, xếp hạng và gợi ý |
| **14/12/2026** | Hoàn thiện các chức năng bắt buộc, giao diện Tkinter và tích hợp |
| **15/12/2026** | Kiểm thử và lưu minh chứng; thực hiện trợ lý ảo nếu phần chính ổn định |
| **16/12/2026** | **Hoàn tất báo cáo, slide, trình diễn, README, repository và gói ZIP** |

## 5. Tiêu chí nghiệm thu và kiểm thử

- Có ít nhất **10 KOL/KOC** và **12 hợp đồng** sử dụng dữ liệu giả lập; mọi hợp đồng phải tham chiếu đến một `ma_kol` hợp lệ.
- Có minh chứng cho **7 nhóm chức năng**: thêm, hiển thị, sửa, xóa, tìm kiếm, sắp xếp và xử lý nghiệp vụ.
- Kiểm tra: mã trùng, mã không tồn tại, dữ liệu âm/sai kiểu, tệp JSON không tồn tại hoặc hỏng, hợp đồng tham chiếu KOL không tồn tại, và việc xóa KOL đang có hợp đồng.
- Kiểm tra trường hợp chia cho 0 (người theo dõi bằng 0; số đơn hàng bằng 0; chi phí bằng 0), KOL chưa có hợp đồng, hợp đồng ROI âm và ngân sách không đủ.
- Không tự ghi đè tệp JSON bị hỏng bằng dữ liệu mẫu; cần báo lỗi rõ ràng để tránh mất dữ liệu.
- Chạy thử bằng `python main.py` trên máy khác; lưu kết quả **Mong đợi / Thực tế / Đạt hoặc Không đạt**.
- Mọi sản phẩm phải hoàn thành **trong ngày 16/12/2026**. Hạn nộp chính thức theo yêu cầu giảng viên cần được nhóm xác nhận riêng.

## 6. Cấu trúc thư mục dự kiến

```text
kol-koc-influencer-management/
├── README.md
├── .gitignore
├── .github/pull_request_template.md
├── main.py                  # dự kiến: chương trình chính
├── kol.py                   # dự kiến: Tấn Đạt
├── hopdong.py               # dự kiến: Tiểu Diệp
├── gui_kol.py               # dự kiến: Tấn Đạt
├── gui_hopdong.py           # dự kiến: Tiểu Diệp
├── tro_ly.py                # tùy chọn: Tấn Đạt
├── voice.py                 # tùy chọn: Tiểu Diệp
├── gui_troly.py             # tùy chọn: Tiểu Diệp
├── requirements.txt         # chỉ liệt kê thư viện thực sự sử dụng
├── data/
├── docs/
└── tests/
```

Đây là **cấu trúc dự kiến**, không có nghĩa các tệp chương trình Python đã được tạo hay viết xong.

## 7. Quy trình làm việc trên GitHub

1. Cập nhật nhánh `main` mới nhất bằng `git pull`, sau đó tạo nhánh cho task đang làm theo bảng phân công.
2. Chỉ sửa phạm vi công việc được giao; với thuật toán, chuẩn bị lưu đồ và mã giả khi cần.
3. Tự chạy chương trình với dữ liệu hợp lệ và trường hợp biên; cập nhật dòng task tương ứng.
4. Mở **Pull Request (yêu cầu hợp nhất mã)** có tiêu đề `Txx: mô tả ngắn bằng tiếng Việt` và nhờ thành viên còn lại kiểm tra.
5. Người kiểm tra đối chiếu logic, yêu cầu học phần, tính dễ đọc của mã và bằng chứng kiểm thử; yêu cầu sửa lỗi trước khi hợp nhất.
6. Khi đã được chấp thuận, hợp nhất vào `main`, cập nhật liên kết PR và trạng thái trong bảng phân công.

**Liêm chính học thuật:** Các thành viên cần tự hiểu, giải thích và chịu trách nhiệm đối với mã nguồn; việc sử dụng công cụ AI hoặc tài liệu bên ngoài phải tuân thủ quy định của giảng viên. Các tài liệu khởi tạo không phải là mã nguồn hoàn chỉnh của bài tập.
