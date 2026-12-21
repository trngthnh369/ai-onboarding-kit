---
name: ten-skill-dang-kebab-case
description: Mô tả rõ 1-2 câu Skill này làm gì và KHI NÀO AI nên kích hoạt nó.
---

# Skill: <Tên Quy Trình Của Bạn>

## 1. Mục tiêu
Mô tả ngắn gọn kết quả cuối cùng mà Skill này giúp tạo ra và ai là người đọc/nhận kết quả.

## 2. Đầu vào cần thiết (Inputs)
Liệt kê những gì người dùng cần cung cấp (file trong `workspace/inbox/`, bảng số liệu, ghi chú, ngữ cảnh...).
- Nếu thiếu mục nào, AI phải hỏi lại tối đa 2-3 câu ngắn trước khi bắt đầu.

## 3. Quy trình thực hiện từng bước (SOP)
1. **Bước 1 — Đọc & Kiểm tra đầu vào:** Xác định đủ dữ liệu, phát hiện dòng lỗi/thiếu.
2. **Bước 2 — Xử lý & Phân tích:** Áp dụng đúng quy tắc nghiệp vụ của bạn (ghi rõ tiêu chí/công thức).
3. **Bước 3 — Soạn thảo đầu ra:** Trình bày đúng cấu trúc mẫu bên dưới.
4. **Bước 4 — Lưu kết quả:** Lưu vào `workspace/outputs/<ten-file>.md` (hoặc hiển thị trực tiếp nếu dùng bản Web).

## 4. Định dạng đầu ra chuẩn (Output Template)
```markdown
## Tóm tắt nhanh (3 dòng)
- ...

## Nội dung chi tiết
...

## Hành động đề xuất / Mục cần xác minh
- [ ] ...
```

## 5. Checklist tự kiểm tra trước khi trả kết quả
- [ ] Không tự bịa số liệu hay thông tin ngoài tài liệu gốc.
- [ ] Đúng định dạng ngày `DD/MM/YYYY`, đơn vị rõ ràng.
- [ ] Không chứa thông tin Đèn Đỏ (mật khẩu, khóa bí mật, dữ liệu mật chưa ẩn danh).
- [ ] Đã đánh dấu rõ các điểm `[CẦN XÁC MINH]` nếu dữ liệu gốc mơ hồ.
