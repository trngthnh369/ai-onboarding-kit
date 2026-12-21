# Hướng Dẫn Tích Hợp & Tự Cấu Hình Trên Antigravity

Antigravity là một **AI Agentic Development Environment (ADE)** hỗ trợ đầy đủ:
- Tự đọc quy tắc từ `AGENTS.md` và `.agent/rules/`.
- Tự chạy Skills từ `.agent/skills/<skill>/SKILL.md` (hoặc lưu Skill toàn cục qua công cụ quản lý Skill).
- Tự thao tác file trong `memory/` và `workspace/`, đồng thời chạy script `scripts/onboard.py` để cài đặt & kiểm tra sức khỏe tự động.

---

## Cách 1: Cho Antigravity tự làm từ A đến Z (Khuyên dùng cho người mới)

Mở một cuộc hội thoại mới trong **Antigravity** và dán đúng 1 câu lệnh sau:

```text
Hãy clone repo <URL_REPO_CUA_CONG_TY> vào thư mục làm việc của tôi (hoặc mở nếu đã có sẵn), đọc file START_HERE.md và bắt đầu hướng dẫn onboarding + tự động cấu hình Antigravity (Instruction, Memory, Workspace, Skills) cho tôi bằng tiếng Việt.
```

## Cách 2: Đã mở sẵn thư mục repo trong Antigravity

Chỉ cần nhắn:
```text
Bắt đầu onboard cho tôi.
```

Antigravity sẽ tự động:
1. Đọc `AGENTS.md` và `START_HERE.md`.
2. Dẫn bạn qua 5 chặng học tương tác ngắn gọn.
3. Chạy `python3 scripts/onboard.py --init --ade antigravity` để tạo:
   - `.agent/rules/ai-onboarding-rules.md` (quy tắc hệ thống + bảo mật)
   - `.agent/skills/ai-onboarding-coach/SKILL.md`
   - `.agent/skills/ade-auto-configurator/SKILL.md`
   - `.agent/skills/task-to-agent-converter/SKILL.md`
   - `memory/` (hồ sơ cá nhân, bối cảnh công ty, sở thích, bài học)
   - `workspace/` (`inbox`, `projects`, `outputs`, `templates`, `sandbox-practice`)
4. Chạy `python3 scripts/onboard.py --doctor` xác nhận 100% sẵn sàng.

## Mẹo dùng Antigravity hiệu quả sau Onboarding
- **Lưu Skill dùng chung cho mọi cuộc hội thoại:** Sau khi tạo Skill cá nhân ở Chặng 4 (ví dụ `skills/bao-cao-tuan/SKILL.md`), bạn có thể bảo Antigravity: *"Hãy lưu Skill `skills/bao-cao-tuan/` vào kho Skill cá nhân của tôi để dùng ở mọi phiên làm việc."*
- **Dùng Artifact cho báo cáo dài:** Khi cần tổng hợp báo cáo hoặc bảng kế hoạch gửi sếp, hãy yêu cầu Antigravity tạo thành tài liệu/dashboard trực quan để dễ xem và chia sẻ.
