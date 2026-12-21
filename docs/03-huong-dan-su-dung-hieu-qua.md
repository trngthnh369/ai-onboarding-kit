# 03. Hướng Dẫn Sử Dụng Hiệu Quả & Quy Tắc An Toàn Dữ Liệu

> **Bí quyết của người dùng AI giỏi:** Không nằm ở việc thuộc "100 câu prompt bí mật", mà nằm ở **cách giao việc rõ ràng như một người quản lý giỏi** và **thói quen kiểm duyệt khoa học**.

---

## 1. Khung giao việc 4 bước cho AI Agent (Công thức M-N-R-Đ)

Mỗi khi giao một đầu việc mới cho AI, thay vì gõ 1 câu mơ hồ như *"Làm giúp tôi báo cáo bán hàng"*, hãy cung cấp đủ 4 yếu tố sau:

| Yếu tố | Ý nghĩa | Ví dụ rõ ràng |
|---|---|---|
| **M — Mục tiêu** *(Goal)* | Bạn muốn đạt được kết quả gì, cho ai đọc? | *"Lập báo cáo tổng kết doanh số tháng 11 gửi Giám đốc Kinh doanh."* |
| **N — Ngữ cảnh** *(Context)* | Đọc tài liệu/file nào? Có thông tin nền gì? | *"Dùng dữ liệu tại `workspace/sandbox-practice/doanh-so-thang-11.csv`."* |
| **R — Ràng buộc** *(Constraints)* | Điều gì KHÔNG được làm hoặc cần chú ý? | *"Không tự suy đoán nguyên nhân nếu file không ghi; mục nào thiếu dữ liệu thì đánh dấu `[Cần xác minh]`."* |
| **Đ — Định dạng đầu ra** *(Deliverable)* | Muốn nhận kết quả dưới dạng gì, lưu ở đâu? | *"Gồm 3 phần: Tóm tắt 3 dòng, Bảng so sánh theo khu vực, và 3 hành động đề xuất. Lưu ra `workspace/outputs/bao-cao-t11.md`."* |

> **Mẹo siêu nhanh cho người bận:** Nếu bạn chưa biết viết sao cho đủ ý, cứ nói thẳng với AI:
> *"Tôi muốn làm việc X. Trước khi làm, hãy hỏi tôi 3–4 câu hỏi ngắn để làm rõ yêu cầu rồi lên kế hoạch cho tôi duyệt."*

---

## 2. Vòng lặp làm việc chuẩn: Plan → Execute → Verify → Remember

Đừng kỳ vọng AI làm hoàn hảo 100% chỉ sau 1 câu lệnh với việc lớn. Hãy chạy theo vòng lặp 4 bước:

1. **Plan (Lên kế hoạch trước):** Với tác vụ nhiều bước, yêu cầu AI phác thảo kế hoạch 3–5 bước trước. Sửa hướng ngay ở bước này sẽ tiết kiệm 80% thời gian.
2. **Execute (Thực thi từng bước):** Duyệt kế hoạch để AI đọc file, phân tích, tạo bản nháp hoặc chạy công cụ.
3. **Verify (Kiểm duyệt & Chỉnh sửa):**
   - Kiểm tra lại các **con số, tên riêng, ngày tháng, điều khoản quan trọng**.
   - Nếu chưa ưng ý, góp ý cụ thể: *"Giọng văn hơi cứng, hãy viết tự nhiên hơn và rút gọn mục 2 xuống còn 3 gạch đầu dòng."*
4. **Remember (Dạy AI nhớ cho lần sau):** Nếu bạn phải sửa một lỗi lặp lại (ví dụ: AI hay dùng từ ngữ quá trang trọng), hãy nhắn thêm:
   *"Ghi nhớ quy tắc này vào `memory/preferences.md` để lần sau tự áp dụng nhé."*

---

## 3. Khi AI làm sai hoặc "bịa" (Hallucination) — Xử lý thế nào?

AI đôi khi rất tự tin ngay cả khi đoán sai (gọi là **ảo giác / hallucination**). Đây là 4 cách xử lý nhanh:

| Tình huống | Nguyên nhân thường gặp | Cách xử lý ngay |
|---|---|---|
| AI bịa số liệu hoặc chi tiết không có thật | Thiếu file nguồn hoặc yêu cầu quá rộng | Đưa file nguồn cụ thể và yêu cầu *"Chỉ dựa trên dữ liệu trong file này, trích dẫn rõ dòng/mục nào."* |
| AI trả lời chung chung, không giống văn phong công ty | Chưa cấu hình `memory/` hoặc chưa có ví dụ mẫu | Đưa 1–2 mẫu bài viết/email cũ bạn ưng ý vào `workspace/templates/` làm chuẩn. |
| AI bắt đầu quên ý cũ, trả lời lạc đề | Cuộc chat quá dài, dính nhiều chủ đề khác nhau | Mở **cuộc trò chuyện mới (New Chat)** cho đầu việc mới để làm sạch *Context Window*. |
| AI làm lệch hướng nhiều lần liên tiếp | Yêu cầu ban đầu mơ hồ | Dừng lại, yêu cầu AI *"Tóm tắt lại bạn đang hiểu yêu cầu của tôi thế nào"* rồi chỉnh đúng điểm hiểu nhầm. |

---

## 4. Quy tắc An Toàn & Bảo Mật Dữ Liệu Công Ty (Bắt buộc)

Sử dụng AI thông minh đi đôi với **bảo mật tuyệt đối**. Áp dụng quy tắc **Đèn Giao Thông (Đỏ – Vàng – Xanh)**:

### ĐÈN ĐỎ — TUYỆT ĐỐI KHÔNG đưa lên AI công cộng / không lưu vào file text
- Mật khẩu, mã OTP, khóa bí mật (API Key, Private Key, Token).
- Số thẻ ngân hàng, số CCCD/CMND, bảng lương chi tiết gắn tên thật nhân viên.
- Hợp đồng mật (NDA chặt), bí mật thương mại chưa công bố nếu tài khoản AI chưa được công ty phê duyệt mức doanh nghiệp.

### ĐÈN VÀNG — Ẩn danh hóa trước khi dùng (Masking)
- Dữ liệu khách hàng (tên thật, số điện thoại, email cá nhân) → đổi thành `Khách hàng A`, `KH-001` trước khi phân tích trên công cụ bên ngoài.
- Các hành động gửi email thật, sửa file dữ liệu gốc, xóa dữ liệu → **luôn bật chế độ hỏi xác nhận trước khi chạy**.

### ĐÈN XANH — Thoải mái dùng để tăng tốc công việc
- Tài liệu mẫu, quy trình nội bộ phổ thông, báo cáo đã ẩn danh, ý tưởng kế hoạch, email giao tiếp thông thường, dữ liệu sandbox luyện tập.

---

<!-- Gợi ý cho AI Coach khi dạy tài liệu này:
- Nhấn mạnh công thức 4 bước M-N-R-Đ và quy tắc Đèn Giao Thông (Đỏ - Vàng - Xanh).
- Đặc biệt truyền đạt thói quen "Mở New Chat cho việc mới" và "Yêu cầu AI hỏi lại trước khi làm".
-->
