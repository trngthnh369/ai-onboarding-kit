# Adapters — Ma Trận Tương Thích Đa Nền Tảng (Cross-ADE Compatibility)

Repo `ai-onboarding-kit` được thiết kế theo nguyên tắc **"Cấu hình 1 lần — Chạy trên mọi AI App"**. Mọi tri thức, bộ nhớ (`memory/`) và kỹ năng (`skills/`) đều là file Markdown chuẩn mở, sau đó bộ script `scripts/onboard.py` tự động ánh xạ sang đúng định dạng của từng công cụ:

| AI App / ADE | Nhóm | File Instructions tự đọc | Nơi chứa Skills / Knowledge | Cách kích hoạt nhanh nhất |
|---|---|---|---|---|
| **Antigravity** | File-aware ADE | `AGENTS.md` + `.agent/rules/` | `.agent/skills/<skill>/SKILL.md` | Clone repo → nhắn `"Bắt đầu onboard cho tôi"` (xem [`antigravity/setup-guide.md`](antigravity/setup-guide.md)) |
| **Claude Code** | File-aware ADE | `CLAUDE.md` + `.claude/rules/` | `.claude/skills/<skill>/SKILL.md` | Clone repo → chạy `claude` → nhắn `"Bắt đầu onboard cho tôi"` |
| **Cursor** | File-aware ADE | `.cursorrules` + `.cursor/rules/*.mdc` | `.cursor/skills/` + `skills/` | Mở thư mục repo trong Cursor → nhắn `"Bắt đầu onboard cho tôi"` |
| **Windsurf** | File-aware ADE | `.windsurfrules` + `.windsurf/rules/` | `skills/` + `docs/` | Mở thư mục repo trong Windsurf → nhắn `"Bắt đầu onboard cho tôi"` |
| **ChatGPT (Web/Desktop)** | Chat / Projects | Custom Instructions / Project Instructions | Project Files (`dist/chatgpt-bundle/`) | Dán [`chatgpt/bootstrap-prompt.md`](chatgpt/bootstrap-prompt.md) vào đoạn chat mới |
| **Claude (Web/Desktop)** | Chat / Projects | Project Instructions / User Preferences | Project Knowledge (`dist/claude-project-bundle/`) | Dán [`claude/bootstrap-prompt.md`](claude/bootstrap-prompt.md) vào đoạn chat mới |

---

## Lệnh tự động đồng bộ Adapter cho từng ADE

Chạy 1 lệnh duy nhất để cài đặt / đồng bộ đúng định dạng cho công cụ bạn đang dùng:

```bash
# Cho riêng Antigravity
python3 scripts/onboard.py --init --ade antigravity

# Cho riêng Claude Code
python3 scripts/onboard.py --init --ade claude-code

# Cho Cursor hoặc Windsurf
python3 scripts/onboard.py --init --ade cursor
python3 scripts/onboard.py --init --ade windsurf

# Xuất gói upload sẵn cho ChatGPT & Claude Web (tạo thư mục dist/)
python3 scripts/onboard.py --init --ade chatgpt
python3 scripts/onboard.py --init --ade claude-web

# Hoặc cài đặt đồng bộ cho TẤT CẢ các nền tảng cùng lúc
python3 scripts/onboard.py --init --ade all
```
