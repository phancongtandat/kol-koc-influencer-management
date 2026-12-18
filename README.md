# NHÓM 1 - HỆ THỐNG QUẢN LÝ KOL/KOC VÀ CHIẾN DỊCH INFLUENCER MARKETING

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
- **Gợi ý KOL/KOC:** Đề xuất người ảnh hưởng theo ngân sách, nền tảng và lĩnh vực.
- **Lưu trữ dữ liệu:** Đọc/ghi dữ liệu bằng hai file TXT, bảo toàn dữ liệu sau khi đóng ứng dụng; tự tạo dữ liệu mẫu (12 KOL/KOC, 12 hợp đồng) khi chưa có file.
- **Giao diện:** Tkinter hỗ trợ tiếng Việt, kiểm tra dữ liệu và xử lý ngoại lệ.
- **Trợ lý ảo NLP:** Nhận diện giọng nói tiếng Việt, xử lý 5 nhóm lệnh nghiệp vụ và phản hồi bằng giọng nói tiếng Việt.

## 3. Cấu trúc dự án

```text
kol-koc-influencer-management/
├── N1_code.py
├── data/
│   ├── kol.txt
│   └── hopdong.txt
├── tests/
│   ├── N1_test_dat.py
│   ├── N1_test_diep.py
│   └── N1_test_cases.md
├── .github/
│   ├── CODEOWNERS
│   └── pull_request_template.md
├── requirements.txt
├── .gitignore
└── README.md
```

Toàn bộ lớp OOP, thuật toán, xử lý nghiệp vụ và giao diện ứng dụng được triển khai trong `N1_code.py`.

## 4. Cài đặt và sử dụng

### 4.1. Thư viện cần có

| Thư viện | Dùng cho | Cách cài |
|---|---|---|
| `tkinter` | Giao diện | Đi kèm Python, **không cài bằng pip** (xem mục 4.3) |
| `SpeechRecognition` | Nhận diện giọng nói (vi-VN) | `pip` |
| `PyAudio` | Đọc âm thanh từ micro | `pip`, cần `portaudio` trên macOS/Linux |
| `gTTS` | Đọc câu trả lời bằng tiếng Việt (cần Internet) | `pip` |
| `pyttsx3` | Đọc câu trả lời khi không có Internet (dự phòng) | `pip` |

Không có các thư viện giọng nói thì ứng dụng **vẫn chạy bình thường**: chỉ nút "Nói (micro)" và "Đọc kết quả" báo lỗi kèm hướng dẫn cài.

### 4.2. Tải mã nguồn

```bash
git clone https://github.com/phancongtandat/kol-koc-influencer-management.git
cd kol-koc-influencer-management
```

### 4.3. Kiểm tra và cài Tkinter

Kiểm tra máy đã có Tkinter chưa:

```bash
python3 -c "import tkinter; print('Tkinter OK, phiên bản', tkinter.TkVersion)"
```

Nếu báo `ModuleNotFoundError: No module named 'tkinter'` hoặc `No module named '_tkinter'`, cài theo hệ điều hành:

**macOS (Python cài bằng Homebrew)** – cài gói `python-tk` đúng phiên bản Python đang dùng:

```bash
python3 --version
brew install python-tk@$(python3 -c 'import sys; print(str(sys.version_info[0]) + "." + str(sys.version_info[1]))')
```

**macOS (Python tải từ python.org)** – đã có sẵn Tkinter, không cần cài thêm.

**Windows** – Tkinter có sẵn trong bộ cài từ python.org. Nếu thiếu, chạy lại bộ cài Python, chọn **Modify** và tích **tcl/tk and IDLE**.

**Ubuntu/Debian:**

```bash
sudo apt install python3-tk
```

### 4.4. Cài thư viện hệ thống cho micro (PyAudio)

**macOS:**

```bash
brew install portaudio
```

**Ubuntu/Debian:**

```bash
sudo apt install portaudio19-dev python3-dev python3-venv
```

**Windows:** không cần bước này, `pip` tự tải bản PyAudio dựng sẵn.

### 4.5. Cài thư viện giọng nói

**Cách 1 – Dùng môi trường ảo (khuyến nghị, bắt buộc với Python cài bằng Homebrew trên macOS).**

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Windows (PowerShell):

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Sau khi kích hoạt, đầu dòng terminal hiện `(.venv)`; từ đó dùng lệnh `python` thay cho `python3`. Thư mục `.venv` đã có trong `.gitignore` nên không bị đưa lên GitHub. Thoát môi trường ảo bằng lệnh `deactivate`.

> Nếu tạo môi trường ảo **trước** khi cài Tkinter (mục 4.3), hãy xóa và tạo lại để môi trường ảo nhận Tkinter:
>
> ```bash
> deactivate
> rm -rf .venv
> python3 -m venv .venv
> source .venv/bin/activate
> python -m pip install -r requirements.txt
> ```

**Cách 2 – Cài trực tiếp (Windows hoặc Python không bị khóa):**

```bash
python3 -m pip install -r requirements.txt
```

Nếu gặp lỗi `error: externally-managed-environment` (thường gặp với Python cài bằng Homebrew), **không** dùng cờ `--break-system-packages`; hãy dùng **Cách 1**.

### 4.6. Chạy ứng dụng

```bash
python N1_code.py
```

Những lần sau (macOS / Linux):

```bash
cd kol-koc-influencer-management
source .venv/bin/activate
python N1_code.py
```

Lần chạy đầu, nếu `data/kol.txt` và `data/hopdong.txt` chưa có hoặc rỗng, ứng dụng tự tạo dữ liệu mẫu.

### 4.7. Quyền micro và Internet

- **macOS:** lần đầu bấm "Nói (micro)", hệ thống hỏi quyền micro cho Terminal (hoặc VS Code). Nếu đã lỡ từ chối: **System Settings → Privacy & Security → Microphone**, bật cho ứng dụng đang chạy Python, rồi mở lại terminal.
- **Windows:** **Settings → Privacy & security → Microphone**, bật "Let desktop apps access your microphone".
- Nhận dạng giọng nói (Google) và gTTS cần Internet. Khi mất mạng, ứng dụng báo lỗi và dùng `pyttsx3` để đọc (nếu máy có giọng đọc tiếng Việt).

### 4.8. Lỗi thường gặp

| Thông báo lỗi | Nguyên nhân | Cách sửa |
|---|---|---|
| `No module named 'tkinter'` / `'_tkinter'` | Python thiếu Tkinter | Mục 4.3 |
| `error: externally-managed-environment` | Python Homebrew chặn cài thư viện vào hệ thống | Dùng môi trường ảo (mục 4.5, Cách 1) |
| `portaudio.h: No such file or directory` khi cài PyAudio | Thiếu thư viện portaudio | Mục 4.4 rồi cài lại `requirements.txt` |
| "Chưa cài thư viện. Chạy: pip install SpeechRecognition PyAudio" | Chưa cài thư viện giọng nói hoặc chưa kích hoạt `.venv` | `source .venv/bin/activate` rồi chạy lại |
| "Không mở được micro" | Chưa cấp quyền micro hoặc thiếu PyAudio | Mục 4.7, mục 4.4 |
| "Lỗi kết nối dịch vụ nhận dạng giọng nói" | Mất Internet | Kiểm tra mạng |
| "Không phát được giọng nói" | Mất Internet và máy không có giọng đọc cho `pyttsx3` | Kiểm tra mạng hoặc `python -m pip install gTTS` |

### 4.9. Chạy kiểm thử

```bash
python -m unittest discover -s tests -p "N1_test*.py" -v
```

Kiểm thử tự động không cần giao diện, micro hay Internet. Danh sách trường hợp kiểm thử và kết quả: `tests/N1_test_cases.md`.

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
| T20 | Chạy kiểm thử và ghi nhận kết quả | Đạt | Diệp |

## 6. Kiểm thử và lưu ý

- Kiểm thử CRUD, thuật toán, tính toán nghiệp vụ, lưu trữ TXT, giao diện và trợ lý ảo.
- Xử lý dữ liệu không hợp lệ, trùng mã, thiếu file và phép chia cho 0.
- Dữ liệu TXT sử dụng UTF-8 và ký tự `|` để phân cách các trường.
- Trợ lý ảo hỗ trợ nhận diện tiếng Việt (`vi-VN`) và tổng hợp giọng nói tiếng Việt (`vi`).
- Trợ lý ảo xử lý 5 nhóm lệnh: tìm KOL/KOC, cảnh báo hợp đồng có ROI âm, gợi ý KOL/KOC theo ngân sách (có lọc nền tảng, lĩnh vực), thống kê tổng quan và xếp hạng KOL theo ROI.
- Ví dụ câu lệnh: `tìm KOL Linh Beauty`, `gợi ý TikTok 5 triệu`, `hợp đồng nào đang lỗ`, `thống kê`, `xếp hạng KOL`.

**Trạng thái:** Đã hoàn thành các chức năng chính; đang hoàn thiện kiểm thử thủ công (giao diện, micro, loa).
