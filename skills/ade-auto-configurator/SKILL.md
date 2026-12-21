---
name: ade-auto-configurator
description: Tự động phỏng vấn người dùng qua hội thoại ngắn và cài đặt/cấu hình toàn diện cho mọi AI Agentic App / ADE (Antigravity, Claude Code, Cursor, Windsurf, ChatGPT, Claude Web), bao gồm Instructions, Memory, Workspace, Quy tắc bảo mật và Adapter tương ứng.
---

# Skill: ADE Auto-Configurator (Tự Động Cấu Hình AI App Qua Hội Thoại)

## Mục tiêu
Giúp người mới **không phải tự mày mò cài đặt hay chỉnh sửa file kỹ thuật**. Chỉ cần trả lời vài câu hỏi tự nhiên, AI sẽ tự động cấu hình trọn gói môi trường làm việc chuẩn cho đúng AI App mà họ đang sử dụng.

---

## Quy trình 4 bước

### Bước 1: Nhận diện môi trường đang chạy
Tự kiểm tra (hoặc hỏi nhanh nếu không chắc) người dùng đang dùng công cụ nào (có thể chọn nhiều hơn 1):
- `antigravity` — Antigravity ADE
- `claude-code` — Claude Code CLI / IDE
- `cursor` — Cursor IDE
- `windsurf` — Windsurf IDE
- `chatgpt` — ChatGPT (Web/Desktop, Custom Instructions / Projects)
- `claude-web` — Claude (Web/Desktop Projects)
- `all` — Xuất cấu hình tương thích cho tất cả

### Bước 2: Phỏng vấn cá nhân hóa (Chia 2 lượt ngắn, mỗi lượt tối đa 3 câu hỏi)

**Lượt phỏng vấn 1 — Hồ sơ & Công việc:**
1. **Tên & Vai trò:** Bạn tên gì, chức danh/phòng ban là gì?
2. **Bối cảnh công việc:** Công ty/team của bạn đang làm lĩnh vực gì và phần mềm/công cụ chính bạn hay dùng hàng ngày là gì (Excel, Gmail, Google Docs, CRM, Notion, Jira...)?
3. **3 đầu việc lặp lại tốn thời gian nhất** bạn muốn AI hỗ trợ trước?

**Lượt phỏng vấn 2 — Phong cách & Mức độ tự chủ:**
4. **Phong cách trả lời & ngôn ngữ:** Bạn thích AI trả lời kiểu nào? (Ví dụ: *Ngắn gọn đi thẳng vào ý chính*, *Chi tiết có giải thích*, *Thân thiện*, hay *Trang trọng để gửi khách hàng/sếp*?)
5. **Mức độ tự chủ của AI (Autonomy):** Bạn muốn AI làm theo chế độ nào?
   - *Chế độ Cẩn trọng (Khuyên dùng cho người mới):* Luôn trình bày kế hoạch và hỏi xác nhận trước khi tạo/sửa file hay chạy lệnh.
   - *Chế độ Cộng tác cân bằng:* Tự làm các bước đọc/phân tích/tạo nháp, chỉ hỏi xác nhận với hành động quan trọng hoặc ghi đè file.
   - *Chế độ Tự động cao:* Chủ động thực thi trọn gói, báo cáo lại kết quả để tôi duyệt cuối.
6. **Điều cấm kỵ / Lưu ý riêng:** Có quy tắc nào AI tuyệt đối cần nhớ không? (Ví dụ: không dùng từ lóng, không tự sửa số liệu tài chính, luôn dùng định dạng ngày `DD/MM/YYYY`, đơn vị tiền `VNĐ`...)

> **Lưu ý:** Nếu người dùng đã trả lời một số thông tin ở Chặng 1, KHÔNG hỏi lại — chỉ xác nhận ngắn và hỏi các câu còn thiếu.

---

### Bước 3: Tự động cài đặt & Ghi cấu hình

#### Trường hợp A: ADE có quyền terminal & filesystem (Antigravity, Claude Code, Cursor, Windsurf...)
1. Khởi tạo khung Workspace, Memory và Adapter:
   ```bash
   python3 scripts/onboard.py --init --ade <ten_ade_hoac_all>
   ```
2. Điền tự động hồ sơ người dùng bằng CLI (hoặc chỉnh trực tiếp các file trong `memory/` cho giàu ngữ cảnh hơn):
   ```bash
   python3 scripts/onboard.py --configure \
     --name "<Tên>" \
     --role "<Chức danh>" \
     --department "<Phòng ban>" \
     --company "<Tên/Lĩnh vực công ty>" \
     --tools "<Các phần mềm đang dùng>" \
     --pain-points "<3 công việc lặp lại>" \
     --style "<Phong cách trả lời>" \
     --autonomy "<Cẩn trọng | Cân bằng | Tự động cao>" \
     --extra-rules "<Lưu ý riêng>"
   ```
3. Kiểm tra lại và bổ sung chi tiết tinh chỉnh vào các file vừa tạo nếu cần:
   - `memory/user-profile.md`
   - `memory/company-context.md`
   - `memory/preferences.md`
   - `memory/personal-rules.md`
   - `memory/lessons-learned.md`
4. Nếu người dùng cũng muốn dùng thêm trên ChatGPT hoặc Claude Web, chạy thêm:
   ```bash
   python3 scripts/onboard.py --export-web
   ```
   để xuất sẵn bộ file upload tại `dist/chatgpt-bundle/` và `dist/claude-project-bundle/`.
5. Chạy kiểm tra sức khỏe cấu hình:
   ```bash
   python3 scripts/onboard.py --doctor
   ```

#### Trường hợp B: AI Web không có quyền ghi file cục bộ (ChatGPT Web, Claude Web)
Thay vì chạy script, AI tạo ngay **3 khối sẵn sàng copy-paste** kèm hướng dẫn từng bước bấm nút:
1. **Khối 1 — Custom Instructions / Project Instructions** (đã cá nhân hóa từ câu trả lời, gọn gàng dưới 1.500 ký tự để dán vừa ô *Custom Instructions* của ChatGPT hoặc *Project Instructions* của Claude).
2. **Khối 2 — File `user-memory-profile.md`** (để người dùng lưu hoặc dán vào *Project Knowledge* / *ChatGPT Memory*).
3. **Khối 3 — Hướng dẫn tạo thư mục máy tính cá nhân** (`AI-Workspace/inbox`, `projects`, `outputs`, `templates`) để quản lý file gọn gàng khi upload lên chat.

---

### Bước 4: Nghiệm thu cùng người dùng
Hiển thị bảng tóm tắt ngắn các thành phần đã cấu hình xong:
- **Instruction / Rules:** Đã cài ở đâu (`AGENTS.md`, `CLAUDE.md`, `.agent/rules/`, Custom Instructions...)
- **Memory:** Các file hồ sơ & sở thích đã lưu gì
- **Workspace:** Cấu trúc 4 thư mục (`inbox`, `projects`, `outputs`, `templates`) + `sandbox-practice`
- **Kết quả kiểm tra (`--doctor`):** Tất cả PASS hay có mục nào cần bổ sung.

Hỏi người dùng xác nhận: *"Bạn xem thông tin tôi vừa cấu hình đã đúng ý chưa? Nếu cần chỉnh gì chỉ cần nói tự nhiên để tôi sửa ngay nhé!"*
