# T19 - Thiết kế trường hợp kiểm thử

Các test case dưới đây là **kế hoạch kiểm thử**, không phải kết quả chạy thực tế. Kết quả và trạng thái Pass/Fail sẽ được ghi ở T20 sau khi tích hợp.

| Mã | Nhóm | Dữ liệu/Thao tác | Kết quả mong đợi | Trạng thái |
|---|---|---|---|---|
| TC01 | OOP | Tạo KOL hợp lệ có 5.000 followers | Tạo được đối tượng, phân hạng Nano | Chưa chạy |
| TC02 | OOP | Tạo KOL 10.000 / 100.000 / 1.000.000 followers | Phân hạng Micro / Macro / Mega đúng ngưỡng | Chưa chạy |
| TC03 | Kiểm tra dữ liệu | Tạo KOL có giá booking âm, mã trống hoặc nền tảng sai | Báo lỗi rõ ràng, không tạo bản ghi | Chưa chạy |
| TC04 | CRUD KOL | Thêm mã K01 rồi thêm lại K01 | Lần thêm thứ hai bị từ chối do trùng mã | Chưa chạy |
| TC05 | CRUD KOL | Thêm, sửa, xóa KOL đang không có hợp đồng | Danh sách và tệp TXT cập nhật đúng | Chưa chạy |
| TC06 | Ràng buộc | Xóa KOL đang được hợp đồng tham chiếu | Từ chối xóa hoặc xử lý theo quy tắc liên kết | Chưa chạy |
| TC07 | File | Khởi động lại sau khi thêm hoặc sửa KOL | Dữ liệu đã lưu được tải lại chính xác | Chưa chạy |
| TC08 | File | Đọc tệp có dòng sai định dạng hoặc mã trùng | Có thông báo lỗi, không âm thầm ghi đè dữ liệu hợp lệ | Chưa chạy |
| TC09 | Tìm kiếm | Linear Search tìm mã tồn tại và không tồn tại | Trả về chỉ số đúng hoặc -1 | Chưa chạy |
| TC10 | Sắp xếp | Insertion Sort với giá trùng, rỗng và tăng/giảm | Đúng thứ tự; không dùng sort()/sorted() cho phần thuật toán | Chưa chạy |
| TC11 | Hợp đồng | Tạo hợp đồng liên kết mã KOL không tồn tại | Không cho lưu hợp đồng | Chưa chạy |
| TC12 | ROI | Chi phí 1.000.000, doanh thu 1.500.000 | ROI = 50% | Chưa chạy |
| TC13 | CPA | Chi phí 1.000.000, 20 đơn hàng / 0 đơn hàng | CPA = 50.000; xử lý chia cho 0 an toàn | Chưa chạy |
| TC14 | Engagement | 100 tương tác, 5.000 followers / 0 followers | Engagement = 2%; xử lý chia cho 0 an toàn | Chưa chạy |
| TC15 | Cảnh báo | Hợp đồng có doanh thu nhỏ hơn chi phí | Xuất hiện trong danh sách hợp đồng ROI âm | Chưa chạy |
| TC16 | Gợi ý | Ngân sách 3.000.000 và bộ lọc nền tảng/lĩnh vực | Chỉ đề xuất KOL có giá booking trong ngân sách và đúng bộ lọc | Chưa chạy |
| TC17 | GUI | Thao tác thêm, sửa, xóa, tìm kiếm từ Tkinter | Giao diện hiển thị dữ liệu mới và thông báo phù hợp | Chưa chạy |
| TC18 | NLP | Nhập 'tìm KOL ...', 'hợp đồng lỗ', 'gợi ý 3 triệu' | Xử lý đúng ba nhóm lệnh trên dữ liệu đang quản lý | Chưa chạy |
| TC19 | Giọng nói | Mic có quyền, nhận diện vi-VN và phát TTS vi | Nội dung nhận diện và phản hồi bằng tiếng Việt | Chưa chạy |
| TC20 | Ngoại lệ | Thiếu Internet, microphone, hoặc lỗi gTTS | Hiển thị lỗi; ứng dụng không bị thoát đột ngột | Chưa chạy |

**Lưu ý:** T19 chỉ thiết kế test case. Người phụ trách T20 thực hiện chạy, ghi kết quả thực tế và cập nhật trạng thái.
