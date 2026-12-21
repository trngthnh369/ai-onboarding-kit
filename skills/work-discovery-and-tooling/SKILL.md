---
name: work-discovery-and-tooling
description: Phỏng vấn chuyên sâu công việc hàng ngày/tuần của người học để hiểu rõ nhu cầu thực tế, phân loại cơ hội tự động hóa (Quick Win / MCP Tool / Chạy ngầm 24/7), đề xuất công cụ & Skill uy tín từ cộng đồng, kiểm duyệt bảo mật và tự động cài đặt cấu hình phù hợp cho ADE đang dùng.
---

# Skill: Work Discovery & Community Tooling (Phỏng Vấn Công Việc, Đề Xuất Tự Động Hóa & Cài Công Cụ Cộng Đồng)

## Mục tiêu
Không dừng ở cấu hình chung chung — Skill này giúp AI đóng vai **Chuyên gia Tư vấn Tự động hóa 1-1 (AI Automation Consultant)** cho từng nhân sự:
1. **Hiểu sâu công việc thật** của người học (quy trình lặp lại, phần mềm đang dùng, điểm nghẽn tốn thời gian).
2. **Đề xuất lộ trình tự động hóa thực tế** chia 3 cấp độ (Làm ngay bằng Skill → Gắn công cụ/MCP → Chuyển AI Automation Engineer làm luồng chạy ngầm).
3. **Đề xuất & Tự động cài đặt an toàn** các công cụ, MCP Server, thư viện xử lý file hoặc Skill chuẩn mở từ cộng đồng khớp đúng với nhu cầu của họ.

---

## Luật tương tác & An toàn bắt buộc
1. **Hỏi từng bước ngắn gọn** (tối đa 2–3 câu/lượt), dùng ngôn ngữ đời thường, không hỏi thuật ngữ kỹ thuật như *"Bạn cần MCP server nào?"*.
2. **Không bao giờ cài mù (Zero Blind Install):**
   - Trước khi cài bất kỳ MCP Server, thư viện CLI hay Skill cộng đồng nào, AI **BẮT BUỘC** phải trình bày rõ 4 thông tin: **(1) Tên & tác dụng thực tế, (2) Mức độ tin cậy (`official` / `verified_community` / `requires_it_review`), (3) Quyền truy cập cần cấp, (4) Rủi ro/Lưu ý bảo mật** — và chờ người dùng đồng ý.
   - Với công cụ ở mức `requires_it_review` (ví dụ: Slack, Google Workspace OAuth, Database SQL), AI xuất sẵn cấu hình mẫu + hướng dẫn xin duyệt IT thay vì cố vượt rào cài trái phép.
   - Nếu người dùng đưa link một Skill cộng đồng bên ngoài chưa có trong `catalog/community-tools.json`, BẮT BUỘC tải/đọc kiểm tra mã nguồn và chạy `python3 scripts/onboard.py --audit-skill <file>` trước khi cài!

---

## Quy trình 4 bước thực chiến

### Bước 1: Phỏng vấn khám phá công việc (2 lượt ngắn, 5 phút)

**Lượt 1 — Bản đồ công việc hàng tuần:**
Hỏi người dùng 3 câu đời thường:
1. **Nhịp tuần của bạn:** Hãy kể tên **3–5 đầu việc lặp lại** bạn phải làm mỗi ngày hoặc mỗi tuần (ví dụ: tổng hợp file Excel từ các chi nhánh, viết biên bản họp, đối chiếu báo giá, trả lời tin nhắn/email khách hàng...).
2. **Chuỗi phần mềm đang đụng tới:** Để làm mấy việc đó, bạn đang phải mở qua lại giữa những phần mềm nào? (Ví dụ: nhận file qua Gmail/Zalo → lọc bằng Excel → dán sang Google Docs/Notion → báo lên Slack/Jira...)
3. **Nỗi đau lớn nhất:** Trong mấy việc trên, việc nào **nhàm chán nhất, dễ sai sót nhất hoặc ngốn nhiều giờ nhất** mỗi tuần?

**Lượt 2 — Kiểm tra đầu vào/đầu ra & Độ nhạy cảm dữ liệu:**
Dựa vào câu trả lời ở Lượt 1, hỏi thêm 2 câu chốt:
4. **Đầu vào & Đầu ra:** File đầu vào thường ở dạng gì (Excel, PDF, ghi chú chat, web...) và kết quả cuối cùng bạn gửi cho ai?
5. **Mức độ bảo mật:** Dữ liệu đó có dính thông tin Đèn Đỏ/Đèn Vàng (dữ liệu tài chính mật, thông tin cá nhân khách hàng, hệ thống ERP nội bộ) không?

---

### Bước 2: Phân tích & Đề xuất Lộ trình Tự động hóa 3 Cấp Độ

AI tổng hợp câu trả lời và phân loại toàn bộ các đầu việc của người học vào **3 nhóm rõ ràng**:

| Cấp độ | Đặc điểm | Cách triển khai ngay |
|---|---|---|
| **Cấp 1 — Quick Wins (Làm ngay hôm nay)** | Xử lý văn bản, tóm tắt, soạn thảo, phân tích file cục bộ (`inbox/` → `outputs/`). | Đóng gói thành **Skill cá nhân** bằng `task-to-agent-converter` (tiết kiệm ngay 50–80% thời gian). |
| **Cấp 2 — Tool & MCP Wins (Cài thêm "tay chân" cho AI)** | Cần đọc hàng loạt Excel/PDF/Word cục bộ, hoặc kết nối trực tiếp Notion, Google Workspace, Jira, Slack, GitHub, Web/Playwright. | Tra cứu `catalog/community-tools.json` để đề xuất & cài đặt công cụ/MCP phù hợp. |
| **Cấp 3 — Automation Pipeline 24/7 (Chuyển giao AI Automation Engineer)** | Cần chạy tự động theo lịch ban đêm hoặc đồng bộ dữ liệu liên tục giữa 2 phần mềm nội bộ (CRM ↔ ERP ↔ Email). | Ghi nhận yêu cầu chuẩn hóa (Input – Trigger – Logic – Output) để gửi cho team AI Automation dựng luồng (n8n / API / Webhook). |

**Lưu kết quả phân tích tự động (nếu có filesystem):**
- Lưu bản báo cáo đẹp cho người dùng tại `workspace/outputs/lo-trinh-tu-dong-hoa-ca-nhan.md`.
- Cập nhật danh sách ưu tiên vào `memory/automation-backlog.md`.

---

### Bước 3: Tra cứu & Đề xuất Công cụ / MCP / Skill từ Cộng đồng

1. **Chạy bộ máy gợi ý dựa trên danh mục đã kiểm duyệt:**
   ```bash
   python3 scripts/onboard.py --recommend \
     --department "<phòng_ban>" \
     --tools "<các_phần_mềm_người_dùng_kể>" \
     --tasks "<các_công_việc_lặp_lại>"
   ```
2. *(Tùy chọn nếu người dùng dùng phần mềm đặc thù ngoài catalog)*:
   - Nếu ADE có quyền tìm kiếm web, AI có thể tìm thêm MCP Server / Skill cộng đồng uy tín (ưu tiên repo chính chủ của hãng hoặc tổ chức `modelcontextprotocol`, `anthropics/skills`), nhưng **phải đánh dấu rõ là nguồn mở rộng cần kiểm duyệt thêm** trước khi cài.
3. Trình bày **tối đa 3–4 công cụ phù hợp nhất** (tránh làm người mới bị ngợp) theo bảng ngắn:
   - Công cụ là gì & giúp bớt thao tác tay nào?
   - Mức tin cậy (`Official` / `Cộng đồng uy tín` / `Cần IT duyệt`)
   - Yêu cầu cài đặt / đăng nhập (có cần IT cấp quyền không?)
4. Hỏi người dùng: *"Bạn muốn tôi cấu hình/cài đặt thử công cụ nào trước? (Ví dụ: gõ số 1, 2 hoặc 'Chỉ tạo Skill trước chưa cần cài tool')"*

---

### Bước 4: Cài đặt & Kiểm chứng An toàn

Tùy theo công cụ người dùng chọn xác nhận:

#### A. Cài MCP Server (vào Antigravity / Claude Code / Cursor / Windsurf / Claude Desktop)
Chạy lệnh tự động sinh & gộp cấu hình MCP an toàn (dùng biến môi trường `${ENV_VAR}`, không lưu cứng mật khẩu):
```bash
python3 scripts/onboard.py --install-tool <tool_id> --ade <ten_ade> --apply
```
Sau đó hướng dẫn người dùng rõ ràng:
- File cấu hình MCP vừa được ghi ở đâu (ví dụ `.mcp.json`, `.cursor/mcp.json`, `.agent/mcp-config.json` hoặc `dist/claude-desktop-mcp-snippet.json`).
- Cách cấp quyền / đăng nhập OAuth hoặc điền biến môi trường an toàn (tuyệt đối không dán token lên Git).
- Nếu công cụ thuộc `requires_it_review`, tạo sẵn **1 mẫu tin nhắn ngắn gửi IT / AI Automation Engineer** để xin cấp quyền kết nối đúng chuẩn!

#### B. Cài Bộ công cụ xử lý file cục bộ (`cli-office-kit`: Excel/PDF/Word)
- Giải thích rõ lợi ích: AI có thể tự đọc/xuất Excel, Word, PDF ngay trên máy mà không lộ dữ liệu ra ngoài.
- Khi người dùng đồng ý, chạy lệnh cài đặt trong môi trường Python của máy (hoặc hướng dẫn chạy `python3 scripts/onboard.py --install-tool cli-office-kit --apply`).

#### C. Cài Skill cộng đồng chuẩn mở (`SKILL.md`)
- Trước khi cài bất kỳ Skill nào từ bên ngoài vào `skills/`, BẮT BUỘC kiểm tra an toàn:
  ```bash
  python3 scripts/onboard.py --audit-skill <duong_dan_toi_SKILL.md>
  ```
- Chỉ khi kết quả audit sạch (PASS), mới cài vào `skills/<ten-skill>/SKILL.md` và đồng bộ sang các ADE:
  ```bash
  python3 scripts/onboard.py --sync-skills
  ```

#### D. Với người dùng ChatGPT Web / Claude Web
- Thay vì chạy lệnh cài đặt cục bộ, AI hướng dẫn cách bật **Connectors / Apps / Custom GPT Actions** tương ứng trên giao diện Web (ví dụ: kết nối Google Drive, Notion, Slack chính chủ của ChatGPT/Claude) và xuất sẵn **Báo cáo Lộ trình Tự động hóa** để họ lưu vào Project Knowledge + gửi cho team AI Automation nếu có hạng mục Cấp 3.

---

## Kết thúc mượt mà
Sau khi cài xong công cụ hoặc chốt xong danh sách Quick Wins:
- Đề xuất chọn **Quick Win số 1** để chuyển ngay sang Skill [`task-to-agent-converter`](../task-to-agent-converter/SKILL.md) tạo sản phẩm đầu tiên chạy được ngay hôm nay!
