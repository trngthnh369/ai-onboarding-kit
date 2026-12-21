# 04. Công Dụng & Tình Huống Thực Tế Theo Từng Phòng Ban

> **Mục đích:** Giúp nhân sự thấy ngay **"AI Agent giúp được gì cho chính công việc hàng ngày của tôi?"** bằng cách so sánh trực diện giữa *Cách làm thủ công cũ* và *Làm cùng AI Agent*.

---

## 1. Bốn nhóm việc AI Agent làm xuất sắc nhất

Bất kể bạn ở phòng ban nào, hãy tìm các đầu việc thuộc 4 nhóm sau để giao cho AI trước tiên:

1. **Tổng hợp & Biến đổi định dạng:** Ghi chú họp lộn xộn → Biên bản chuẩn + bảng phân công việc; 10 trang PDF → Tóm tắt 1 trang cho sếp.
2. **Phân tích dữ liệu & Phát hiện bất thường:** Đọc file CSV/Excel doanh số, chi phí, tồn kho → Tìm top tăng/giảm, phát hiện dòng trùng lặp/lỗi định dạng.
3. **Soạn thảo theo đúng mẫu & giọng văn:** Email phản hồi khách hàng, đề xuất dự án, mô tả công việc (JD), bài truyền thông nội bộ dựa trên `workspace/templates/`.
4. **Chuẩn hóa & Tự động hóa việc lặp lại:** Đóng gói quy trình tuần/tháng thành 1 **Skill** để lần sau chỉ cần thả file vào `inbox/` và gọi lệnh.

---

## 2. Kịch bản áp dụng theo từng phòng ban

### Hành chính – Văn phòng – Trợ lý (Admin / EA)
- **Cách cũ:** Nghe lại ghi âm/đọc ghi chú rời rạc suốt 45 phút để gõ biên bản họp, tự nhắc deadline từng người qua tin nhắn.
- **Cùng AI Agent:** Thả ghi chú thô vào `workspace/inbox/` → AI tự trích xuất *Quyết định đã chốt*, *Bảng Action Items (Ai – Làm gì – Hạn chót)*, và soạn sẵn email/tin nhắn nhắc việc gửi nhóm.
- **Tiết kiệm:** ~70% thời gian hậu kỳ cuộc họp.

### Kinh doanh & Chăm sóc khách hàng (Sales / CSKH)
- **Cách cũ:** Tự đọc lại lịch sử trao đổi dài dằng dặc trước khi gặp khách, tự gõ email báo giá & xử lý khiếu nại từ đầu.
- **Cùng AI Agent:**
  - Tóm tắt hồ sơ khách hàng + điểm đau chính trong 30 giây trước cuộc gọi.
  - Phân tích bảng doanh số theo khu vực/nhân sự, chỉ ra nhóm sản phẩm đang sụt giảm.
  - Soạn email phản hồi khiếu nại đúng chính sách công ty và giữ giọng văn bình tĩnh, chuyên nghiệp.

### Nhân sự & Đào tạo (HR / L&D)
- **Cách cũ:** Viết JD mới bằng cách copy sửa tay từng dòng; đọc hàng chục CV thủ công để lọc tiêu chí cơ bản; soạn lộ trình onboard nhân sự mới lặp đi lặp lại.
- **Cùng AI Agent:**
  - Chuyển yêu cầu ngắn từ trưởng bộ phận thành JD chuẩn + bộ câu hỏi phỏng vấn đánh giá năng lực.
  - Tổng hợp bảng so sánh ứng viên theo tiêu chí khách quan *(đã ẩn danh PII)*.
  - Tạo tài liệu hướng dẫn & bài kiểm tra nhanh cho nhân viên mới.

### Marketing & Nội dung (Marketing / Content)
- **Cách cũ:** Lên kế hoạch nội dung từ trang giấy trắng, tự viết lại 1 thông điệp cho 5 kênh khác nhau (Facebook, LinkedIn, Email, Website, Slide).
- **Cùng AI Agent:**
  - Lưu sẵn *Brand Voice & Khách hàng mục tiêu* trong `memory/company-context.md`.
  - Từ 1 tài liệu sản phẩm gốc, AI tự chuyển thể thành bộ nội dung đa kênh đồng nhất thông điệp.
  - Phân tích phản hồi khách hàng từ file khảo sát để gom nhóm chủ đề được quan tâm nhất.

### Tài chính – Kế toán – Mua hàng (Finance / Procurement)
- **Cách cũ:** Đối chiếu thủ công bảng báo giá từ 3–5 nhà cung cấp khác nhau định dạng; tự rà lỗi sai cột/dòng trong bảng chi phí.
- **Cùng AI Agent:**
  - Chuẩn hóa và lập bảng so sánh báo giá từ nhiều nhà cung cấp (đơn giá, điều kiện thanh toán, thời gian giao hàng, rủi ro thiếu hạng mục).
  - Rà soát dữ liệu bảng chi phí để phát hiện mục tăng bất thường so với tháng trước.
  - *(Lưu ý: Con người luôn kiểm tra lại 100% phép tính và số tiền trước khi phê duyệt thanh toán.)*

### Vận hành – Quản lý dự án (Ops / PM)
- **Cách cũ:** Gom tiến độ từ nhiều người qua chat/email rồi tự tổng hợp báo cáo tuần, dễ sót rủi ro chậm tiến độ.
- **Cùng AI Agent:**
  - Đọc nhật ký tiến độ các nhóm → Tự lập báo cáo trạng thái (Xanh/Vàng/Đỏ), liệt kê điểm nghẽn (blockers) và đề xuất ưu tiên tuần tới.
  - Biến quy trình vận hành truyền miệng thành tài liệu SOP từng bước rõ ràng.

### Kỹ thuật & Tự động hóa (IT / Engineering / Data)
- **Cách cũ:** Tra cứu tài liệu rải rác, viết script thủ công từ đầu, tự gõ tài liệu hướng dẫn và test case.
- **Cùng AI Agent:**
  - Dùng ADE (Antigravity, Claude Code, Cursor) để thiết kế kiến trúc, viết code/script tự động hóa, tạo unit test, review lỗi và viết tài liệu kỹ thuật đồng bộ.

---

## 3. Cách chọn "Việc đầu tiên" để áp dụng AI thành công

Đừng chọn việc quá phức tạp và nhiều rủi ro ngay ngày đầu. Hãy chọn theo tiêu chí **3D**:
- **Đều đặn:** Lặp lại ít nhất 1 lần/tuần.
- **Dễ kiểm tra:** Bạn nhìn vào kết quả AI làm ra là biết ngay đúng hay sai trong 2 phút.
- **Đủ tốn thời gian:** Hiện tại đang ngốn của bạn từ 30 phút đến vài giờ mỗi tuần.

---

<!-- Gợi ý cho AI Coach khi dạy tài liệu này:
- KHÔNG liệt kê tất cả các phòng ban!
- Chỉ lấy đúng 2–3 ví dụ khớp với phòng ban người dùng vừa khai báo để họ thấy "Ồ, đúng việc mình đang làm luôn!".
-->
