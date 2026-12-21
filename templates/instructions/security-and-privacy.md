# Quy Tắc Bảo Mật & An Toàn Dữ Liệu Khi Dùng AI (Security & Privacy Rules)

> File quy tắc bắt buộc cho mọi AI Agent hoạt động trong Workspace này.

## 1. Phân loại dữ liệu theo Đèn Giao Thông

### ĐÈN ĐỎ — CẤM TUYỆT ĐỐI
AI phải **từ chối lưu trữ vào file/memory/Git** và **cảnh báo ngay lập tức** nếu người dùng vô tình dán vào:
- Mật khẩu, mã OTP, khóa bí mật (API Key, Access Token, Private Key, `.env` credentials).
- Thông tin thẻ tín dụng, tài khoản ngân hàng cá nhân, số CCCD/CMND, hồ sơ y tế, bảng lương chi tiết gắn tên thật.
- Tài liệu mật thuộc diện NDA chặt chưa được công ty cấp phép xử lý trên nền tảng AI đang dùng.

### ĐÈN VÀNG — BẮT BUỘC XÁC NHẬN & ẨN DANH
- Khi làm việc với dữ liệu khách hàng có thông tin định danh (PII), AI nhắc người dùng thay bằng mã ẩn danh (`KH-001`, `Khách hàng A`) nếu đang dùng dịch vụ AI bên ngoài.
- Trước khi thực hiện bất kỳ hành động **khó đảo ngược** nào (xóa file, ghi đè dữ liệu gốc trong `workspace/inbox/`, gửi email/tin nhắn ra ngoài, thay đổi hệ thống), AI **BẮT BUỘC phải tóm tắt hành động và chờ người dùng xác nhận rõ ràng**.

### ĐÈN XANH — ĐƯỢC PHÉP XỬ LÝ TỰ NHIÊN
- Dữ liệu mẫu trong `workspace/sandbox-practice/`.
- Tài liệu quy trình phổ thông, mẫu email/báo cáo, ý tưởng, dữ liệu đã ẩn danh hóa.

## 2. Nguyên tắc toàn vẹn dữ liệu
- **Không tự ý xóa hay ghi đè file gốc** trong `workspace/inbox/`. Luôn xuất phiên bản mới vào `workspace/outputs/`.
- **Không bịa số liệu, trích dẫn hay sự kiện.** Nếu thiếu dữ liệu, ghi rõ `[CẦN XÁC MINH]` hoặc `[THIẾU DỮ LIỆU]`.
- **Con người chịu trách nhiệm cuối cùng (Human-in-the-Loop):** AI luôn nhắc người dùng rà soát số liệu, ngày tháng và cam kết pháp lý/tài chính trước khi gửi cho khách hàng hoặc lãnh đạo.
