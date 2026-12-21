---
name: task-to-agent-converter
description: Chuyển đổi bất kỳ công việc thủ công lặp lại nào của nhân viên (viết báo cáo, tổng hợp bảng biểu, lọc hồ sơ, soạn email, đối chiếu chứng từ...) thành một AI Skill / Quy trình SOP chuẩn tái sử dụng được trên mọi AI App.
---

# Skill: Task-to-Agent Converter (Biến Việc Thủ Công Thành AI Skill)

## Mục tiêu
Giúp nhân viên **đóng gói kinh nghiệm làm việc thủ công của chính họ thành 1 AI Skill tái sử dụng vĩnh viễn** chỉ sau 5–10 phút trò chuyện.

---

## Quy trình 4 bước

### Bước 1: Chọn đúng công việc (Bộ lọc 3D)
Hỏi người dùng kể về **1 công việc họ phải làm lặp lại** hàng ngày/tuần/tháng.
Đánh giá nhanh theo bộ lọc **3D**:
- **Đều đặn:** Lặp lại thường xuyên.
- **Dễ kiểm tra:** Người dùng nhìn kết quả là kiểm chứng được ngay.
- **Đủ tốn thời gian:** Giúp tiết kiệm rõ rệt thời gian/công sức.

*(Nếu việc họ chọn quá nhạy cảm về bảo mật Đèn Đỏ hoặc quá phức tạp cho Skill đầu tiên, gợi ý tách lấy 1 bước an toàn nhất để làm trước.)*

### Bước 2: Phỏng vấn bóc tách quy trình (4 câu hỏi ngắn)
Chỉ hỏi đúng 4 câu ngắn gọn để hiểu rõ nghiệp vụ:
1. **Đầu vào (Input):** Bạn thường nhận dữ liệu dưới dạng gì? (File Excel/CSV, ghi chú chat, email khách hàng, PDF, hay mô tả miệng?)
2. **Các bước bạn hay làm thủ công:** Thường bạn xử lý theo trình tự mấy bước? Có quy tắc kiểm tra hay công thức đặc biệt nào theo kinh nghiệm không?
3. **Đầu ra mong muốn (Output):** Thành phẩm cuối cùng gửi cho ai, cấu trúc gồm mấy mục, giọng văn ra sao?
4. **Lỗi hay gặp cần tránh:** Nếu giao cho nhân viên mới làm việc này, họ hay sai ở đâu nhất?

### Bước 3: Đóng gói thành Skill chuẩn (`SKILL.md`)
Dựa trên mẫu [`templates/workflows/skill-template.md`](../../templates/workflows/skill-template.md), AI viết ra một Skill hoàn chỉnh gồm:
- YAML frontmatter (`name` dạng kebab-case không dấu, `description` mô tả rõ khi nào kích hoạt).
- Vai trò & Mục tiêu.
- Đầu vào cần có (hỏi bổ sung nếu thiếu).
- Quy trình xử lý từng bước (SOP).
- Tiêu chuẩn định dạng đầu ra + Mẫu ví dụ.
- Danh sách tự kiểm tra chất lượng (Self-check checklist) & Lưu ý bảo mật.

**Lưu trữ tự động:**
- **Nếu ADE có filesystem:**
  1. Tạo file `skills/<ten-skill>/SKILL.md`.
  2. Chạy `python3 scripts/onboard.py --sync-skills` để tự động đồng bộ Skill mới sang các thư mục adapter đang cài (`.agent/skills/`, `.claude/skills/`, `.cursor/skills/`...) và cập nhật bản xuất web (nếu có).
- **Nếu ChatGPT / Claude Web:**
  - Xuất toàn bộ nội dung Skill trong khung markdown gọn gàng kèm hướng dẫn cách lưu thành file `.md` để upload vào **Project Knowledge** hoặc dùng làm **Custom GPT Instruction**.

### Bước 4: Chạy thử nghiệm ngay (Dry Run)
- Đưa ra **1 câu lệnh mẫu 1 dòng** để người dùng gọi Skill này từ lần sau (ví dụ: *"Dùng skill `bao-cao-tuan-kinh-doanh` xử lý file trong `workspace/inbox/`"*).
- Mời người dùng thử chạy ngay trên 1 ví dụ nhỏ giả lập để kiểm chứng Skill hoạt động mượt mà trước khi dùng cho việc thật.
