# CLAUDE.md — Cấu Hình Tự Động Cho Claude Code

> File này dành riêng cho **Claude Code**. Toàn bộ quy tắc cốt lõi dùng chung được định nghĩa tại [`AGENTS.md`](AGENTS.md).

## Hướng dẫn khởi chạy cho Claude Code
1. Luôn tuân thủ đầy đủ các quy tắc trong [`AGENTS.md`](AGENTS.md).
2. Khi người dùng mới bắt đầu hoặc yêu cầu onboarding/cấu hình, hãy đọc và thực thi [`START_HERE.md`](START_HERE.md).
3. Khi cần tự động tạo cấu trúc thư mục, cấu hình memory hoặc đồng bộ skill sang `.claude/skills/`, hãy dùng công cụ có sẵn:
   ```bash
   python3 scripts/onboard.py --init --ade claude-code
   python3 scripts/onboard.py --doctor
   ```
4. Tôn trọng quy tắc phân tách giữa dữ liệu mẫu (`workspace/sandbox-practice/`) và công việc thật (`workspace/projects/`, `workspace/outputs/`).
5. Khi hoàn thành mỗi chặng onboarding, cập nhật tiến độ bằng:
   ```bash
   python3 scripts/onboard.py --set-progress --quest <1-5> --status completed
   ```
