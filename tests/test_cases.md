# T19/T20 - Trường hợp kiểm thử và kết quả

Bảng dưới đây là **kế hoạch kiểm thử** do Đạt thiết kế (T19). Người phụ trách T20 (Diệp) chạy kiểm thử, ghi kết quả thực tế và cập nhật cột Trạng thái.

- Kiểm thử tự động: `python -m unittest discover -s tests -v`
  - `tests/test_main.py`: các phần của Đạt (T00, T02, T04, T06, T08, T11, T17)
  - `tests/test_diep_tasks.py`: các phần của Diệp (T01, T03, T05, T07, T09, T10, T12, T18)
- Kiểm thử thủ công: giao diện Tkinter, micro và loa (TC29–TC33).

**Kết quả T20:** `python -m unittest discover -s tests -v` → **38/38 test đạt** (TC01–TC28). TC29–TC33 cần chạy thủ công trên máy có màn hình, micro, loa và Internet.

| Mã | Task | Nhóm | Dữ liệu / Thao tác | Kết quả mong đợi | Kiểu | Kết quả thực tế | Trạng thái |
|---|---|---|---|---|---|---|---|
| TC01 | T00 | Khung | Import `main.py` | Có `main()` và 6 lớp KOL, HopDong, QuanLyKOL, QuanLyHopDong, GiaoDien, TroLyAo | Tự động | Đúng như mong đợi | Đạt |
| TC02 | T02 | OOP | Tạo KOL 9.999 / 10.000 / 100.000 / 1.000.000 followers | Nano / Micro / Macro / Mega | Tự động | Đúng như mong đợi | Đạt |
| TC03 | T02 | Kiểm tra dữ liệu | Tên trống, followers `abc` hoặc `1.5` hoặc âm, giá = 0, nền tảng `Zalo`, loại `ABC`, chứa dấu `\|` | Báo lỗi rõ ràng, không tạo đối tượng | Tự động | Đúng như mong đợi | Đạt |
| TC04 | T04 | File | File `kol.txt` không tồn tại | Trả thông báo, danh sách rỗng, chương trình không dừng | Tự động | Đúng như mong đợi | Đạt |
| TC05 | T04 | File | File có dòng sai kiểu, sai nền tảng, thiếu trường, trùng mã | Bỏ qua dòng lỗi, báo số dòng, vẫn đọc dòng đúng | Tự động | Đúng như mong đợi | Đạt |
| TC06 | T04/T06 | CRUD | Thêm KOL rồi đọc lại file | Dữ liệu được lưu và đọc lại chính xác | Tự động | Đúng như mong đợi | Đạt |
| TC07 | T06 | CRUD | Thêm K1 rồi thêm lại `k1` | Lần thứ hai bị từ chối (trùng mã, không phân biệt hoa thường) | Tự động | Đúng như mong đợi | Đạt |
| TC08 | T06 | CRUD | Sửa / xóa mã không tồn tại, xóa với mã trống | Báo lỗi "Không tìm thấy" / "Vui lòng nhập mã" | Tự động | Đúng như mong đợi | Đạt |
| TC09 | T06 | Tìm kiếm | Từ khóa `lam dep` + nền tảng TikTok; từ khóa không tồn tại | Đúng KOL khớp cả 2 tiêu chí; trả danh sách rỗng | Tự động | Đúng như mong đợi | Đạt |
| TC10 | T08 | Sắp xếp | Insertion Sort danh sách rỗng, 1 phần tử, giá trùng, tăng/giảm | Đúng thứ tự, phần tử bằng nhau giữ nguyên thứ tự | Tự động | Đúng như mong đợi | Đạt |
| TC11 | T11 | Gợi ý | Ngân sách 3.000.000, có/không lọc nền tảng, lĩnh vực | Chỉ KOL giá ≤ ngân sách, đúng bộ lọc, nhiều followers xếp trước | Tự động | Đúng như mong đợi | Đạt |
| TC12 | T11 | Gợi ý | Ngân sách trống, `abc`, 0, âm | Báo lỗi ngân sách không hợp lệ | Tự động | Đúng như mong đợi | Đạt |
| TC13 | T11 | Xếp hạng | Xếp hạng KOL theo ROI tổng hợp | ROI giảm dần, KOL chưa có hợp đồng đứng cuối | Tự động | Đúng như mong đợi | Đạt |
| TC14 | T17 | NLP | Bỏ dấu "Gợi Ý Đẹp"; đọc `3 triệu`, `3tr`, `500k`, `2,5 triệu`, `3.000.000` | `goi y dep`; đúng số tiền | Tự động | Đúng như mong đợi | Đạt |
| TC15 | T17 | NLP | "Tìm KOL Linh Beauty", "tìm KOC chi", "tra cứu C01", "hãy tìm an" | Trả đúng KOL; "an" không khớp nhầm "Trần" | Tự động | Đúng như mong đợi | Đạt |
| TC16 | T17 | NLP | "gợi ý KOL TikTok 5 triệu"; "gợi ý KOL" (thiếu số) | Lọc đúng nền tảng; yêu cầu nhập ngân sách | Tự động | Đúng như mong đợi | Đạt |
| TC17 | T17 | NLP | "hợp đồng nào lỗ", "chiến dịch nào đang lỗ vậy?", "có hợp đồng nào ROI âm không" | Liệt kê đúng hợp đồng lỗ | Tự động | Đúng như mong đợi | Đạt |
| TC18 | T17 | NLP | "thống kê", "xếp hạng KOL"; câu rỗng; "hôm nay trời đẹp" | Trả lời thống kê / top KOL; nhắc nhập lệnh; báo chưa hiểu | Tự động | Đúng như mong đợi | Đạt |
| TC19 | T01 | Dữ liệu mẫu | Khởi động khi chưa có file dữ liệu | Tạo ≥ 10 KOL và ≥ 10 hợp đồng; lần sau không ghi đè | Tự động | Đúng như mong đợi | Đạt |
| TC20 | T03 | Kiểm tra dữ liệu | Hợp đồng chi phí 0 hoặc `abc`, doanh thu âm, mã/tên trống | Báo lỗi, không tạo hợp đồng | Tự động | Đúng như mong đợi | Đạt |
| TC21 | T05 | File | `hopdong.txt` có dòng KOL không tồn tại, chi phí 0, trùng mã | Bỏ qua dòng lỗi, vẫn đọc dòng đúng | Tự động | Đúng như mong đợi | Đạt |
| TC22 | T07 | CRUD | Thêm, sửa, xóa hợp đồng; thêm trùng mã; sửa/xóa mã không tồn tại | Dữ liệu và file đúng; báo lỗi đúng trường hợp | Tự động | Đúng như mong đợi | Đạt |
| TC23 | T07 | Ràng buộc | Thêm hợp đồng cho KOL không tồn tại; xóa KOL đang có hợp đồng | Từ chối cả hai thao tác | Tự động | Đúng như mong đợi | Đạt |
| TC24 | T09 | Tìm kiếm | Linear Search mã có / không có / danh sách rỗng | Trả vị trí đúng hoặc -1 | Tự động | Đúng như mong đợi | Đạt |
| TC25 | T10 | ROI/CPA | Chi phí 1.000.000, doanh thu 1.500.000, 20 đơn / 0 đơn | ROI 50%; CPA 50.000; 0 đơn → "Không có", không chia cho 0 | Tự động | Đúng như mong đợi | Đạt |
| TC26 | T10 | Engagement | 100 tương tác, 5.000 / 0 followers | 2%; 0 followers → "Không có" | Tự động | Đúng như mong đợi | Đạt |
| TC27 | T10/T12 | Thống kê | Thống kê 2 hợp đồng (1 lỗ); thống kê khi chưa có hợp đồng | Tổng, ROI tổng, CPA TB, Engagement TB đúng; không lỗi khi rỗng | Tự động | Đúng như mong đợi | Đạt |
| TC28 | T18 | Giọng nói | Chuẩn bị câu đọc "2 hợp đồng, giá 1.500.000 đ." | "đ" → "đồng", giữ nguyên "hợp đồng" | Tự động | Đúng như mong đợi | Đạt |
| TC29 | T13 | Giao diện | Thêm/sửa/xóa/xem chi tiết KOL; bỏ trống ô; nhập chữ vào ô số | Bảng cập nhật; hộp thoại báo lỗi đúng nội dung | Thủ công | | Chưa chạy |
| TC30 | T14 | Giao diện | Thêm/sửa/xóa/xem chi tiết hợp đồng; thêm hợp đồng lỗ | Bảng cập nhật; có cảnh báo ROI âm | Thủ công | | Chưa chạy |
| TC31 | T15 | Giao diện | Tìm KOL, sắp xếp, xếp hạng ROI, gợi ý ngân sách | Kết quả hiển thị đúng, có thông báo khi không tìm thấy | Thủ công | | Chưa chạy |
| TC32 | T16/T18 | Giọng nói | Bấm "Nói (micro)", nói "gợi ý TikTok 5 triệu" (có Internet) | Nhận dạng tiếng Việt, hiển thị và đọc câu trả lời | Thủ công | | Chưa chạy |
| TC33 | T18 | Ngoại lệ | Tắt Internet / không có micro / chưa cài thư viện rồi bấm "Nói" hoặc "Đọc kết quả" | Hiện thông báo lỗi, ứng dụng không bị thoát | Thủ công | | Chưa chạy |
