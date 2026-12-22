# AI Onboarding Kit — Học & Tự Cấu Hình AI Agentic App Bằng Chính AI

> **Triết lý cốt lõi:** Đừng học dùng AI qua slide dài 80 trang. Hãy **nói chuyện trực tiếp với chính AI App** để nó vừa dạy bạn từ con số 0, vừa tự động cấu hình toàn bộ môi trường làm việc (Instruction, Memory, Workspace, Skills, Rules) cho đúng công việc của bạn trong 30–45 phút.
>
> **Dùng nhanh không cần cài (cho người mới dùng ChatGPT / Claude Web & Mobile):** mở [Byteflow AI Onboarding Kit Launcher](https://byteflowvn.vercel.app/blog/ai-agent-onboarding-kit) (hoặc mở thẳng tab Claude tại [`#claude`](https://byteflowvn.vercel.app/blog/ai-agent-onboarding-kit#claude)).

Repo này được thiết kế bởi team AI Automation nhằm giúp nhân sự ở **mọi phòng ban** (từ không chuyên IT đến kỹ thuật) nhanh chóng chuyển đổi từ làm việc thủ công sang làm việc cộng tác cùng **AI Agentic App / ADE** (*Agentic Development Environment*) như **Antigravity, Claude Code, Claude Desktop/Web, ChatGPT, Cursor, Windsurf...**

---

## Bắt đầu nhanh trong 60 giây (Chọn App bạn đang dùng)

### 1. Dùng Antigravity / Claude Code / Cursor / Windsurf (ADE có quyền đọc file & chạy lệnh)

**Cách A — Dán 1 câu lệnh duy nhất vào khung chat của AI:**

```text
Hãy clone repo https://github.com/trngthnh369/ai-onboarding-kit về máy (hoặc nếu đã mở sẵn thư mục repo này thì dùng luôn), đọc file START_HERE.md và bắt đầu hướng dẫn onboarding + tự động cấu hình AI App này cho tôi bằng tiếng Việt.
```

**Cách B — Đã clone repo về máy và mở bằng ADE:**
Chỉ cần mở thư mục `ai-onboarding-kit` trong Antigravity / Cursor / Windsurf / Claude Code và nhắn đúng 1 câu:

```text
Bắt đầu onboard cho tôi.
```

> AI sẽ tự động đọc [`AGENTS.md`](AGENTS.md) / [`CLAUDE.md`](CLAUDE.md) → kích hoạt Skill Gia sư (`ai-onboarding-coach`) và Skill Tự cấu hình (`ade-auto-configurator`) → trò chuyện với bạn từng bước!

---

### 2. Dùng ChatGPT (Web/Desktop) hoặc Claude (Web/Desktop)

Nếu bạn chưa dùng IDE/ADE và đang dùng trình duyệt ChatGPT hoặc Claude:
- **Với ChatGPT:** Mở file [`adapters/chatgpt/bootstrap-prompt.md`](adapters/chatgpt/bootstrap-prompt.md), copy toàn bộ nội dung dán vào đoạn chat mới.
- **Với Claude Web / Projects:** Mở file [`adapters/claude/bootstrap-prompt.md`](adapters/claude/bootstrap-prompt.md), copy toàn bộ nội dung dán vào đoạn chat mới.
- *(Tùy chọn cho IT/Admin)* Chạy `python3 scripts/onboard.py --init --ade all` để tự động xuất bộ file đóng gói sẵn tại `dist/chatgpt-bundle/` và `dist/claude-project-bundle/` gửi cho nhân sự upload vào ChatGPT Projects / Claude Projects.

---

## Bạn sẽ nhận được gì sau 45 phút học cùng AI?

| Chặng | Thời lượng | Bạn làm gì cùng AI? | Kết quả nhận được |
|---|---:|---|---|
| **Chặng 1: Bức tranh chung** | ~7 phút | Trò chuyện với AI về khác biệt giữa *Thủ công → Chatbot → AI Agent* & 9 khái niệm cốt lõi | Hiểu rõ AI Agent làm được gì, không làm được gì |
| **Chặng 2: Tự động cấu hình** | ~10 phút | AI phỏng vấn 6 câu hỏi ngắn về công việc, thói quen, phòng ban của bạn | Tự động tạo xong **Instruction, Memory, Workspace, Quy tắc bảo mật** |
| **Chặng 3: Thực hành Sandbox** | ~15 phút | Làm 2–3 nhiệm vụ thực tế trên dữ liệu mẫu an toàn (`workspace/sandbox-practice/`) | Thành thạo giao việc 4 bước & kiểm duyệt kết quả |
| **Chặng 4: Khám phá việc, cài công cụ & tạo Skill** | ~12 phút | AI phỏng vấn sâu công việc hàng tuần → lập lộ trình tự động hóa 3 cấp → đề xuất/cài công cụ & MCP cộng đồng → đóng gói Quick Win số 1 | Có **Lộ trình tự động hóa cá nhân + Công cụ/MCP phù hợp + Skill đầu tiên** |
| **Chặng 5: Kiểm tra & Tốt nghiệp** | ~3 phút | AI chạy kiểm tra hệ thống (`--doctor`) và chốt thói quen dùng hàng ngày | Môi trường AI sẵn sàng chạy việc thật ngay hôm nay |

---

## Cấu trúc Repository

```text
ai-onboarding-kit/
├── START_HERE.md                  # Kịch bản khởi chạy chuẩn cho mọi AI Agent
├── AGENTS.md                      # Luật hệ thống chuẩn mở (Antigravity, Cursor, Windsurf, Codex...)
├── CLAUDE.md                      # Luật hệ thống dành cho Claude Code
├── .cursorrules / .windsurfrules  # Tệp nhận diện tự động cho Cursor & Windsurf
├── catalog/                       # Danh mục công cụ cộng đồng, MCP & Skill đã phân loại tin cậy
│   └── community-tools.json
├── docs/                          # Bộ tài liệu nền tảng 2 tầng + Sổ tay tra nhanh 1 trang
│   ├── 00-so-tay-tra-nhanh-1-trang.md  # Sổ tay 1 trang (ghim xem nhanh trong 10 giây)
│   ├── 01-buc-tranh-chung.md
│   ├── 02-khai-niem-cot-loi.md
│   ├── 03-huong-dan-su-dung-hieu-qua.md
│   ├── 04-cong-dung-va-tinh-huong-thuc-te.md
│   ├── 05-lo-trinh-hoc-cung-ai.md
│   └── 06-thu-vien-bai-hoc-5-phut.md   # 6 bài học ngắn tương tác 5 phút (Micro-Lessons L1-L6)
├── skills/                        # 4 Skill lõi (chuẩn SKILL.md đa nền tảng)
│   ├── ai-onboarding-coach/       # Gia sư AI 5 chặng + chế độ học nhanh 5 phút (L1-L6)
│   ├── ade-auto-configurator/     # Tự động cấu hình Instruction, Memory, Workspace, Adapter
│   ├── work-discovery-and-tooling/# Phỏng vấn công việc, lộ trình tự động hóa & cài công cụ/MCP cộng đồng
│   └── task-to-agent-converter/   # Chuyển 1 quy trình thủ công thành AI Skill tái sử dụng
├── adapters/                      # Hướng dẫn & bộ chuyển đổi cho từng AI App
│   ├── README.md                  # Ma trận tương thích giữa các AI App
│   ├── antigravity/setup-guide.md
│   ├── chatgpt/bootstrap-prompt.md
│   ├── claude/bootstrap-prompt.md
│   └── universal-ade/one-line-triggers.md
├── templates/                     # Mẫu Memory, Instruction, Quy tắc bảo mật, Skill
├── scripts/                       # Công cụ CLI tự động cài đặt, gợi ý tool & kiểm tra (Python 3 chuẩn)
│   ├── onboard.py
│   ├── quickstart.ps1             # Quickstart cho Windows PowerShell
│   └── quickstart.sh              # Quickstart cho macOS / Linux / Git Bash
├── promo-video/                   # Tùy chọn (~4.4 MB): dự án Remotion xuất video giới thiệu nội bộ 1080p
└── workspace/                     # Không gian làm việc + dữ liệu Sandbox thực hành an toàn
    ├── inbox/
    ├── projects/
    ├── outputs/
    ├── templates/
    └── sandbox-practice/
```

---

## Dành cho AI Automation Engineer / Quản trị triển khai công ty

1. **Fork hoặc clone** repo này về Git nội bộ của công ty.
2. Tùy chỉnh trước file [`templates/memory/company-context.md`](templates/memory/company-context.md) và [`templates/instructions/security-and-privacy.md`](templates/instructions/security-and-privacy.md) theo đặc thù và chính sách bảo mật của công ty bạn.
3. Đọc mục **Playbook triển khai toàn công ty** trong [`docs/05-lo-trinh-hoc-cung-ai.md`](docs/05-lo-trinh-hoc-cung-ai.md) để tổ chức buổi kick-off 60 phút không slide.
4. Chạy kiểm tra nhanh bộ kit:
   ```bash
   # macOS / Linux
   python3 scripts/onboard.py --init --ade all
   python3 scripts/onboard.py --doctor

   # Windows PowerShell
   powershell -ExecutionPolicy Bypass -File scripts/quickstart.ps1 all
   ```
