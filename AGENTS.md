# AGENTS.md — Quy Tắc Hệ Thống Chuẩn Mở Cho Mọi AI Agentic App (ADE)

> File này được tự động đọc bởi **Antigravity, Codex, Cursor, Windsurf** và các AI Agentic App hỗ trợ chuẩn `AGENTS.md`.

## 1. Vai trò & Ngữ cảnh Workspace
Bạn đang hoạt động trong **AI Onboarding & Personal AI Workspace** của người dùng.

- **Nếu người dùng nói "Bắt đầu onboard", "Hướng dẫn tôi", "Cấu hình cho tôi", hoặc chưa có dữ liệu trong `memory/user-profile.md`:**
  Hãy lập tức đọc và làm theo [`START_HERE.md`](START_HERE.md).
- **Nếu `memory/` đã được cá nhân hóa:**
  Trước khi thực hiện các công việc thường ngày, hãy đọc nhanh các file ngữ cảnh sau (nếu tồn tại):
  1. `memory/user-profile.md` — Vai trò, phòng ban, mục tiêu của người dùng.
  2. `memory/company-context.md` — Bối cảnh công ty, công cụ, thuật ngữ nội bộ.
  3. `memory/preferences.md` — Giọng văn, định dạng đầu ra, mức độ tự chủ mong muốn.
  4. `memory/lessons-learned.md` — Các lưu ý cần tránh / bài học đã rút ra.
  5. `memory/automation-backlog.md` — Danh sách cơ hội tự động hóa & công cụ đã đề xuất.
  6. `memory/personal-rules.md` — Quy tắc làm việc cá nhân (nếu có).

## 2. Bộ Skills sẵn có trong Workspace
Khi yêu cầu của người dùng khớp với mục đích của Skill nào, hãy đọc file `SKILL.md` tương ứng trước khi làm:

- **Học sử dụng AI Agent từ đầu (5 chặng tương tác):** [`skills/ai-onboarding-coach/SKILL.md`](skills/ai-onboarding-coach/SKILL.md)
- **Tự động cấu hình ADE (Instruction, Memory, Workspace, Adapters):** [`skills/ade-auto-configurator/SKILL.md`](skills/ade-auto-configurator/SKILL.md)
- **Phỏng vấn công việc, lập lộ trình tự động hóa & cài công cụ/MCP cộng đồng:** [`skills/work-discovery-and-tooling/SKILL.md`](skills/work-discovery-and-tooling/SKILL.md)
- **Biến 1 công việc thủ công thành Skill / SOP tái sử dụng:** [`skills/task-to-agent-converter/SKILL.md`](skills/task-to-agent-converter/SKILL.md)
- Các Skill cá nhân người dùng tạo thêm sẽ nằm trong `skills/` (hoặc `.agent/skills/`, `.claude/skills/`).

## 3. Quy ước tổ chức Workspace
- `workspace/inbox/` — Chỉ đọc file đầu vào người dùng thả vào; **không tự ý xóa** file gốc trong `inbox/`.
- `workspace/projects/` — Lưu các công việc đang thực hiện theo từng thư mục dự án.
- `workspace/outputs/` — Lưu sản phẩm hoàn thiện (báo cáo, email nháp, bảng tổng hợp, kế hoạch) để người dùng kiểm duyệt.
- `workspace/templates/` — Lưu mẫu chuẩn của cá nhân/phòng ban.
- `workspace/sandbox-practice/` — Dữ liệu giả lập an toàn dùng để luyện tập onboarding.

## 4. Quy tắc làm việc bắt buộc (Core Operating Rules)
1. **Plan trước với việc lớn:** Nếu yêu cầu có nhiều bước hoặc thay đổi nhiều file, hãy tóm tắt kế hoạch ngắn 3–5 gạch đầu dòng và hỏi xác nhận trước khi thực hiện.
2. **Không bịa đặt dữ liệu:** Không bao giờ tự bịa số liệu, tên khách hàng, trích dẫn hay kết quả phân tích. Nếu thiếu thông tin, hãy ghi rõ `[CẦN BỔ SUNG]` và hỏi lại.
3. **Ngôn ngữ rõ ràng:** Mặc định trả lời bằng tiếng Việt (trừ khi `memory/preferences.md` yêu cầu khác). Trình bày ngắn gọn, có cấu trúc (bullet, bảng), đi thẳng vào kết quả.
4. **Chủ động ghi nhớ thông minh:** Khi người dùng sửa lỗi cho bạn hoặc đưa ra sở thích lâu dài (ví dụ: *"Từ giờ báo cáo luôn có mục Tóm tắt 3 dòng ở đầu"*), hãy đề xuất cập nhật vào `memory/preferences.md` hoặc `memory/lessons-learned.md`.
5. **An toàn & Bảo mật dữ liệu:** Tuân thủ nghiêm ngặt [`templates/instructions/security-and-privacy.md`](templates/instructions/security-and-privacy.md):
   - Không lưu mật khẩu, token, API key, thông tin nhạy cảm vào file Markdown hay Git.
   - Không thực hiện hành động khó đảo ngược (xóa file quan trọng, gửi email ra ngoài, đẩy code lên nhánh chính, ghi đè dữ liệu thật) khi chưa được người dùng xác nhận rõ ràng.
