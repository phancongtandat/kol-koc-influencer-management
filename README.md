# HỆ THỐNG QUẢN LÝ KOL/KOC VÀ CHIẾN DỊCH INFLUENCER MARKETING

**Học phần:** Cấu trúc và Cơ sở dữ liệu – Python  
**Ngôn ngữ:** Python 3  
**Giao diện:** Tkinter  
**Lập trình:** Object-Oriented Programming (OOP)  
**Lưu trữ:** TXT  
**Repository:** [kol-koc-influencer-management](https://github.com/phancongtandat/kol-koc-influencer-management)

## 1. Giới thiệu dự án

Dự án xây dựng một ứng dụng Python hỗ trợ doanh nghiệp quản lý thông tin KOL/KOC, hợp đồng Influencer Marketing và hiệu quả của các chiến dịch.

Trong thực tế, mỗi KOL/KOC có số lượng người theo dõi, lĩnh vực hoạt động, nền tảng và giá booking khác nhau. Một KOL/KOC cũng có thể tham gia nhiều chiến dịch với chi phí và kết quả kinh doanh khác nhau. Do đó, việc quản lý dữ liệu tập trung giúp doanh nghiệp theo dõi hợp đồng, đánh giá hiệu quả và lựa chọn người ảnh hưởng phù hợp với ngân sách.

Ứng dụng được phát triển bằng Python, sử dụng lập trình hướng đối tượng, giao diện Tkinter, lưu trữ dữ liệu bằng tệp TXT và tích hợp trợ lý ảo có khả năng nhận dạng, xử lý và phản hồi câu lệnh bằng giọng nói.

### Mục tiêu

- Quản lý thông tin KOL/KOC và hợp đồng.
- Thực hiện đầy đủ bảy nhóm chức năng theo đề bài.
- Áp dụng lập trình hướng đối tượng với các lớp và phương thức có trách nhiệm rõ ràng.
- Tự cài đặt thuật toán tìm kiếm và sắp xếp.
- Đọc, ghi và khôi phục dữ liệu bằng tệp TXT.
- Xây dựng giao diện Tkinter hoàn chỉnh.
- Kiểm tra dữ liệu và xử lý ngoại lệ.
- Tích hợp trợ lý ảo thực hiện các chức năng nghiệp vụ bằng giọng nói.

## 2. Thành viên

| Thành viên | GitHub | Vai trò |
|---|---|---|
| Phan Công Tấn Đạt | `phancongtandat` | Developer / Reviewer |
| Tiểu Diệp | `diepnguyen31251025296-cmd` | Developer / Reviewer |

## 3. Cấu trúc repository

```text
kol-koc-influencer-management/
│
├── main.py
│
├── data/
│   ├── kol.txt
│   └── hopdong.txt
│
├── tests/
│   ├── test_main.py
│   └── test_cases.md
│
├── .github/
│   ├── CODEOWNERS
│   └── pull_request_template.md
│
├── README.md
├── requirements.txt
└── .gitignore
```

### Quy định về mã nguồn

Toàn bộ mã nguồn ứng dụng nằm trong **một file `main.py`**, bao gồm các lớp OOP, phương thức xử lý nghiệp vụ, giao diện Tkinter, chức năng trợ lý ảo và hàm thực thi chính.

File `tests/test_main.py` chỉ phục vụ kiểm thử tự động, không chứa chức năng ứng dụng độc lập.

## 4. Kiến trúc lập trình hướng đối tượng

| Thành phần | Trách nhiệm |
|---|---|
| `class KOL` | Lưu thông tin KOL/KOC, kiểm tra dữ liệu và phân hạng |
| `class HopDong` | Lưu thông tin hợp đồng, tính ROI, CPA và Engagement |
| `class QuanLyKOL` | Quản lý danh sách KOL, CRUD, sắp xếp, xếp hạng, gợi ý |
| `class QuanLyHopDong` | Quản lý hợp đồng, tìm kiếm, thống kê, cảnh báo |
| `class GiaoDien` | Hiển thị và điều khiển giao diện Tkinter |
| `class TroLyAo` | Nhận dạng giọng nói, xử lý lệnh và phản hồi bằng giọng nói |
| `def main()` | Khởi tạo các thành phần và chạy ứng dụng |

Các lớp sử dụng phương thức `__init__()`, các phương thức xử lý và các thuộc tính cần thiết theo từng nghiệp vụ.

Không xây dựng chương trình thành các bài tập rời rạc. Các chức năng phải được liên kết với nhau và làm việc trên cùng dữ liệu của hệ thống.

## 5. Yêu cầu chức năng bắt buộc

### 5.1. Quản lý KOL/KOC

Mỗi KOL/KOC có các thuộc tính:

- `ma_kol`: mã định danh duy nhất.
- `ten`: tên KOL/KOC.
- `loai`: KOL hoặc KOC.
- `nen_tang`: nền tảng hoạt động.
- `linh_vuc`: lĩnh vực nội dung.
- `so_nguoi_theo_doi`: số lượng followers.
- `gia_booking`: chi phí booking.

Các chức năng:

1. Thêm KOL/KOC mới.
2. Hiển thị danh sách và thông tin chi tiết.
3. Cập nhật thông tin.
4. Xóa KOL/KOC theo mã.
5. Tìm kiếm theo thông tin phù hợp.
6. Sắp xếp theo followers hoặc giá booking.
7. Phân hạng và đề xuất KOL/KOC.

Phân hạng:

| Hạng | Số followers |
|---|---|
| Nano | Dưới 10.000 |
| Micro | 10.000 đến dưới 100.000 |
| Macro | 100.000 đến dưới 1.000.000 |
| Mega | Từ 1.000.000 trở lên |

### 5.2. Quản lý hợp đồng

Mỗi hợp đồng có các thuộc tính:

- `ma_hd`: mã hợp đồng duy nhất.
- `ma_kol`: mã KOL/KOC liên kết.
- `ten_chien_dich`: tên chiến dịch.
- `chi_phi`: chi phí chiến dịch.
- `doanh_thu`: doanh thu.
- `so_don_hang`: số lượng đơn hàng.
- `luot_tuong_tac`: số lượt tương tác.

Các chức năng:

- Thêm hợp đồng.
- Hiển thị danh sách và chi tiết hợp đồng.
- Cập nhật thông tin hợp đồng.
- Xóa hợp đồng theo mã.
- Tìm kiếm hợp đồng.
- Thống kê hiệu quả hợp đồng.
- Cảnh báo các hợp đồng không hiệu quả.

Mỗi hợp đồng phải liên kết với một KOL/KOC tồn tại. Một KOL/KOC được phép có nhiều hợp đồng.

### 5.3. Thuật toán tìm kiếm

Sử dụng **Linear Search** tự cài đặt để tìm kiếm hợp đồng hoặc KOL/KOC theo mã định danh hoặc tiêu chí được xác định.

Thuật toán phải duyệt từng phần tử và so sánh dữ liệu, không sử dụng các hàm tìm kiếm có sẵn để thay thế phần thuật toán được đánh giá.

### 5.4. Thuật toán sắp xếp

Sử dụng **Insertion Sort** tự cài đặt để sắp xếp danh sách KOL/KOC theo giá booking hoặc số lượng followers.

Yêu cầu:

- Kết quả sắp xếp chính xác.
- Xử lý được danh sách rỗng hoặc một phần tử.
- Hoạt động với các giá trị bằng nhau.
- Không sử dụng `sort()` hoặc `sorted()` thay cho thuật toán tự cài đặt.

### 5.5. Xử lý nghiệp vụ

**Engagement Rate (%)**

Engagement = (Lượt tương tác / Số followers) × 100

**Cost Per Acquisition (CPA)**

CPA = Chi phí / Số đơn hàng

**Return on Investment (ROI %)**

ROI = ((Doanh thu − Chi phí) / Chi phí) × 100

Ngoài ra, chương trình cần:

- Tính ROI tổng hợp của từng KOL/KOC dựa trên các hợp đồng.
- Xếp hạng KOL/KOC theo tiêu chí hiệu quả phù hợp.
- Cảnh báo hợp đồng có ROI âm.
- Gợi ý KOL/KOC theo ngân sách, nền tảng và lĩnh vực.

Các phép tính có mẫu số bằng 0 phải được xử lý an toàn, không làm chương trình dừng.

## 6. Lưu trữ dữ liệu TXT

Ứng dụng sử dụng hai file:

- `data/kol.txt`
- `data/hopdong.txt`

Mỗi dòng biểu diễn một bản ghi. Các trường được phân cách bằng dấu `|`.

Ví dụ `kol.txt`:

```text
KOL01|An Nguyen|KOC|TikTok|Lam dep|5000|500000
KOL02|Binh Tran|KOL|Instagram|Am thuc|50000|3000000
```

Thứ tự các trường:

`ma_kol | ten | loai | nen_tang | linh_vuc | so_nguoi_theo_doi | gia_booking`

Ví dụ `hopdong.txt`:

```text
HD01|KOL01|Chien dich A|1000000|1500000|20|100
HD02|KOL02|Chien dich B|3000000|5000000|50|1500
```

Thứ tự các trường:

`ma_hd | ma_kol | ten_chien_dich | chi_phi | doanh_thu | so_don_hang | luot_tuong_tac`

### Yêu cầu bắt buộc

- Có tối thiểu 10 bản ghi dữ liệu mẫu. Nhóm đặt mục tiêu 10 KOL/KOC và 12 hợp đồng.
- Đọc dữ liệu từ file khi khởi động.
- Ghi dữ liệu sau các thao tác thêm, sửa và xóa.
- Khôi phục được dữ liệu khi mở lại chương trình.
- Không làm mất dữ liệu hợp lệ khi xảy ra lỗi đọc hoặc ghi.
- Xử lý file không tồn tại, không đọc được hoặc sai định dạng.
- Sử dụng mã hóa UTF-8.
- Không cho phép ký tự phân cách `|` xuất hiện trong giá trị của một trường.

## 7. Giao diện Tkinter

Ứng dụng có giao diện hỗ trợ đầy đủ các chức năng, không yêu cầu người dùng sử dụng Terminal để thao tác nghiệp vụ.

Các khu vực chính:

| Khu vực | Chức năng |
|---|---|
| Quản lý KOL/KOC | Thêm, xem, sửa, xóa, tìm kiếm, sắp xếp |
| Quản lý hợp đồng | Thêm, xem, sửa, xóa, tìm kiếm |
| Phân tích hiệu quả | Tính ROI, CPA, Engagement, thống kê, cảnh báo |
| Gợi ý KOL/KOC | Lọc và xếp hạng theo ngân sách |
| Trợ lý ảo | Điều khiển và truy vấn dữ liệu bằng giọng nói |

Giao diện cần có ô nhập liệu, bảng hiển thị, nút thực hiện chức năng và thông báo phản hồi.

Các thao tác phải được xử lý thông qua sự kiện Tkinter. Kết quả cần được cập nhật trên giao diện.

## 8. Trợ lý ảo NLP — Chức năng bắt buộc của nhóm

Trợ lý ảo được xác định là chức năng chính thức của dự án.

### 8.1. Speech-to-Text

- Nhận câu lệnh từ microphone.
- Chuyển giọng nói thành văn bản.
- Xử lý tình huống không nhận được âm thanh hoặc không nhận dạng được giọng nói.

### 8.2. Xử lý ngôn ngữ tự nhiên

Trợ lý hỗ trợ tối thiểu ba loại yêu cầu liên quan trực tiếp đến nghiệp vụ:

1. Tìm kiếm thông tin KOL/KOC theo tên hoặc mã.
2. Liệt kê các hợp đồng có ROI âm.
3. Gợi ý KOL/KOC phù hợp với ngân sách.

Có thể sử dụng phương pháp từ khóa và tập luật (rule-based), không bắt buộc dùng mô hình AI phức tạp.

Kết quả trả lời phải được lấy từ dữ liệu thực tế mà chương trình đang quản lý.

### 8.3. Text-to-Speech

- Chuyển kết quả xử lý thành giọng nói.
- Phản hồi nội dung phù hợp với yêu cầu của người dùng.

### 8.4. Tích hợp và xử lý ngoại lệ

- Có nút kích hoạt trợ lý trên giao diện Tkinter.
- Trợ lý sử dụng các chức năng nghiệp vụ đã có trong chương trình.
- Xử lý câu lệnh không hợp lệ hoặc không được hỗ trợ.
- Hiển thị thông báo khi microphone hoặc dịch vụ nhận dạng gặp lỗi.
- Không làm toàn bộ chương trình dừng khi chức năng giọng nói gặp sự cố.

Thư viện dự kiến: `SpeechRecognition`, `gTTS` hoặc `pyttsx3`, cùng các phụ thuộc cần thiết.

## 9. Kiểm tra dữ liệu và xử lý ngoại lệ

Chương trình phải kiểm tra:

- Thông tin bắt buộc bị bỏ trống.
- Giá trị số âm hoặc sai kiểu dữ liệu.
- Mã KOL/KOC hoặc hợp đồng bị trùng.
- Tìm kiếm, sửa hoặc xóa đối tượng không tồn tại.
- Hợp đồng liên kết với KOL/KOC không tồn tại.
- Xóa KOL/KOC đang có hợp đồng liên quan.
- File dữ liệu không tồn tại hoặc bị lỗi.
- Các phép chia có mẫu số bằng 0.
- Ngân sách không hợp lệ.
- Các lỗi microphone, nhận dạng và phản hồi bằng giọng nói.

Mọi lỗi cần có thông báo rõ ràng để người dùng có thể sửa dữ liệu hoặc tiếp tục sử dụng chương trình.

## 10. Phân chia task

| Task | Nội dung | Developer | Reviewer |
|---|---|---|---|
| T00 | Khung OOP, cấu trúc file và `main()` | Đạt | Diệp |
| T02 | Lớp `KOL` và phân hạng | Đạt | Diệp |
| T03 | Lớp `HopDong` | Diệp | Đạt |
| T04 | Đọc/ghi `kol.txt` | Đạt | Diệp |
| T05 | Đọc/ghi `hopdong.txt` | Diệp | Đạt |
| T06 | CRUD KOL/KOC | Đạt | Diệp |
| T07 | CRUD hợp đồng | Diệp | Đạt |
| T08 | Insertion Sort | Đạt | Diệp |
| T09 | Linear Search | Diệp | Đạt |
| T10 | ROI, CPA, Engagement và thống kê | Diệp | Đạt |
| T11 | Xếp hạng và gợi ý KOL/KOC | Đạt | Diệp |
| T12 | Cảnh báo hợp đồng có ROI âm | Diệp | Đạt |
| T13 | Giao diện quản lý KOL/KOC | Đạt | Diệp |
| T14 | Giao diện hợp đồng | Diệp | Đạt |
| T15 | Giao diện phân tích và gợi ý | Đạt | Diệp |
| T16 | Tích hợp và kiểm tra chương trình | Diệp | Đạt |
| T17 | Xử lý câu lệnh NLP tối thiểu 3 loại | Đạt | Diệp |
| T18 | Speech-to-Text, Text-to-Speech và tích hợp giọng nói | Diệp | Đạt |
| T19 | Thiết kế các trường hợp kiểm thử | Đạt | Diệp |
| T20 | Chạy kiểm thử và ghi nhận kết quả | Diệp | Đạt |

**T17 và T18 là task bắt buộc của nhóm.**

Bảng phân công thể hiện người phụ trách chính và người review, không giới hạn quyền đóng góp của thành viên còn lại.

## 11. Quy trình GitHub

Mỗi task được phát triển trên một branch riêng.

Ví dụ:

```text
main
├── setup/T00-oop-skeleton
├── feature/T02-kol-model
├── feature/T03-contract-model
├── feature/T04-kol-storage
├── feature/T05-contract-storage
├── feature/T08-insertion-sort
├── feature/T09-linear-search
├── feature/T17-nlp
└── feature/T18-voice-assistant
```

### Quy trình

1. Cập nhật code từ `main` mới nhất.
2. Tạo branch cho task.
3. Triển khai đúng lớp và phương thức được phân công trong `main.py`.
4. Chạy và kiểm thử chức năng.
5. Commit và push branch.
6. Mở Pull Request.
7. Yêu cầu thành viên còn lại review.
8. Sửa lỗi theo feedback.
9. Nhận approval hợp lệ.
10. Squash Merge vào `main`.

Không merge task chưa hoàn thành hoặc chưa được kiểm thử.

## 12. Kiểm thử và nghiệm thu

Mỗi chức năng phải có bằng chứng kiểm thử.

File `tests/test_cases.md` ghi nhận:

- Mã test case.
- Chức năng được kiểm tra.
- Dữ liệu đầu vào.
- Kết quả mong đợi.
- Kết quả thực tế.
- Trạng thái Pass/Fail.

### Các nhóm kiểm thử

**Kiểm thử OOP:** Khởi tạo đối tượng, kiểm tra thuộc tính và phương thức.

**Kiểm thử CRUD:** Thêm, hiển thị, sửa, xóa, dữ liệu trùng và dữ liệu không tồn tại.

**Kiểm thử thuật toán:** Linear Search với kết quả có/không có; Insertion Sort với dữ liệu ngẫu nhiên, rỗng và giá trị trùng nhau.

**Kiểm thử lưu trữ:** Đọc, ghi, đóng và khởi động lại chương trình; kiểm tra dữ liệu không bị mất.

**Kiểm thử nghiệp vụ:** ROI, CPA, Engagement, trường hợp chia cho 0, cảnh báo lỗ và gợi ý theo ngân sách.

**Kiểm thử GUI:** Các nút, ô nhập liệu, bảng dữ liệu và phản hồi sau thao tác.

**Kiểm thử trợ lý ảo:** Ít nhất ba loại lệnh, phản hồi bằng giọng nói, truy xuất dữ liệu thực tế, lệnh không hợp lệ và lỗi nhận dạng.

Một task chỉ được xác nhận hoàn thành khi kết quả thực tế phù hợp với kết quả mong đợi và đã qua review.

## 13. Hướng dẫn chạy chương trình

### Yêu cầu

- Python 3.
- Tkinter.
- Các thư viện giọng nói được khai báo trong `requirements.txt`.

### Tải repository

```bash
git clone https://github.com/phancongtandat/kol-koc-influencer-management.git
cd kol-koc-influencer-management
```

### Cài đặt thư viện bổ sung

```bash
python3 -m pip install -r requirements.txt
```

### Chạy chương trình

```bash
python3 main.py
```

### Kiểm thử tự động

```bash
python3 -m unittest discover -s tests
```

Các lệnh trên chỉ được xem là đã kiểm chứng sau khi nhóm triển khai đủ các thành phần và chạy thử thành công.

## 14. Tiêu chí hoàn thành dự án

Dự án chỉ được đánh dấu hoàn thành phần kỹ thuật khi:

- Có ứng dụng Python thống nhất, chạy được từ `main.py`.
- Có tối thiểu hai lớp OOP với đầy đủ thuộc tính và phương thức phù hợp.
- Bảy nhóm chức năng hoạt động chính xác.
- Tự cài đặt thuật toán tìm kiếm và sắp xếp.
- Dữ liệu TXT được lưu và khôi phục thành công.
- Có ít nhất 10 bản ghi dữ liệu mẫu hợp lệ.
- Giao diện Tkinter thực hiện được các chức năng.
- Có xử lý đầu vào không hợp lệ và ngoại lệ.
- Trợ lý ảo hỗ trợ Speech-to-Text, tối thiểu ba loại lệnh nghiệp vụ và Text-to-Speech.
- Các chức năng đều được kiểm thử và ghi nhận kết quả.
- Mọi PR đều được người còn lại review và approve trước khi merge.
- Chương trình chạy ổn định và có thể giải thích được các thuật toán, lớp và phương thức đã xây dựng.

**Trạng thái dự án:** Đang thiết lập lại kiến trúc. Các task trong README là kế hoạch, chưa được mặc định là hoàn thành.
