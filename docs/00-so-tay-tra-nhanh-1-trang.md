# Sổ Tay Tra Nhanh 1 Trang: Làm Việc Hiệu Quả Với AI Agent

> **Ghim file này lại để mở xem trong 10 giây bất cứ khi nào bạn cần nhắc bài!**

---

## 1. Chọn đúng AI App trong 5 giây
| Bạn cần làm gì? | Chọn công cụ nào? |
|---|---|
| Hỏi nhanh, brainstorm, dịch thuật, soạn đoạn văn ngắn trên điện thoại/web | **ChatGPT** hoặc **Claude Web** |
| Đọc tài liệu rất dài, phân tích sâu, viết báo cáo/email tự nhiên theo Project | **Claude (Projects)** |
| Xử lý trực tiếp **nhiều file trong máy**, chạy bảng CSV/Excel/PDF, dùng **Skill tái sử dụng**, kết nối **MCP** và xuất sản phẩm hoàn chỉnh vào `workspace/outputs/` | **Antigravity / Claude Code / Cursor (ADE)** |

---

## 2. 9 Khái niệm cốt lõi (Ẩn dụ: "Trợ lý mới vào team")
1. **Model (LLM):** Chỉ số IQ / bộ não (*model nhanh* cho việc gọn; *model suy luận sâu* cho việc khó).
2. **Prompt:** Lời giao việc cho từng đầu việc cụ thể.
3. **Context Window:** **Mặt bàn làm việc** có diện tích giới hạn → *Mỗi việc lớn mở 1 New Chat để mặt bàn không bị bừa!*
4. **Instruction (Rules):** Nội quy dán trên tường (`AGENTS.md`, `CLAUDE.md`, *Custom Instructions*) — áp dụng mọi lúc.
5. **Memory:** Sổ tay ghi nhớ về bạn, công ty, sở thích & bài học (`memory/*.md`).
6. **Workspace:** Tủ hồ sơ dự án (`inbox/` đầu vào → `projects/` đang làm → `outputs/` thành phẩm → `templates/` mẫu chuẩn).
7. **Tools & MCP:** **Ổ cắm USB-C chuẩn chung** giúp AI cắm trực tiếp vào phần mềm (Excel, Gmail, Notion, Slack, Jira...).
8. **Skill:** Quy trình SOP từng bước (`SKILL.md`) đóng gói sẵn cho 1 đầu việc lặp lại.
9. **Human-in-the-Loop:** Bạn luôn là người kiểm duyệt & ký duyệt cuối cùng.

---

## 3. Công thức giao việc 4 bước (M–N–R–Đ) & Vòng lặp vàng
- **M — Mục tiêu:** Làm để làm gì, cho ai đọc?
- **N — Ngữ cảnh:** Đọc file nào trong `workspace/inbox/` hay `templates/`?
- **R — Ràng buộc:** Không tự bịa số liệu, thiếu thì ghi `[CẦN XÁC MINH]`, giữ đúng chính sách...
- **Đ — Định dạng:** Tóm tắt 3 dòng + Bảng + Lưu tại `workspace/outputs/<ten-file>.md`.

**Vòng lặp chuẩn:** **Plan** *(duyệt kế hoạch 3–5 dòng)* → **Execute** *(AI làm)* → **Verify** *(bạn kiểm số/tên/ngày)* → **Remember** *(dạy AI lưu bài học vào `memory/`)*.

---

## 4. Khi AI làm sai / quên / "chém gió" (Hallucination)
| Dấu hiệu | Cách xử lý ngay trong 1 câu |
|---|---|
| AI tự bịa số liệu / chi tiết | *"Chỉ dựa vào file nguồn X, trích dẫn rõ dòng nào; chỗ nào thiếu ghi `[CẦN XÁC MINH]`."* |
| AI bắt đầu quên ý cũ, trả lời lạc đề | **Mở New Chat mới** + đưa lại đúng file cần làm (dọn sạch *Context Window*). |
| Văn phong chưa giống công ty | Gửi kèm 1 mẫu cũ bạn ưng ý vào `workspace/templates/` (*Few-shot*). |
| AI hiểu sai đề bài | *"Dừng lại, tóm tắt lại bạn đang hiểu yêu cầu của tôi thế nào rồi hỏi tôi 3 câu làm rõ."* |

---

## 5. Quy tắc Bảo mật Đèn Giao Thông
- **ĐÈN ĐỎ (CẤM):** Mật khẩu, OTP, API Key, Token, CCCD, thẻ ngân hàng, bảng lương tên thật, hợp đồng NDA mật chưa duyệt.
- **ĐÈN VÀNG (ẨN DANH & XÁC NHẬN):** Tên/SĐT khách hàng đổi thành `KH-001`; luôn xác nhận trước khi xóa file, gửi email thật hay cài công cụ mới.
- **ĐÈN XANH (THOẢI MÁI):** Dữ liệu mẫu, tài liệu phổ thông, dữ liệu đã ẩn danh, ý tưởng kế hoạch.

---

## 6. 7 Câu lệnh cửa miệng dùng hàng ngày
1. *"Trước khi làm, hãy hỏi tôi 3 câu làm rõ rồi trình bày kế hoạch ngắn để tôi duyệt."*
2. *"Đọc file trong `workspace/inbox/`, làm theo mẫu trong `workspace/templates/`, xuất ra `workspace/outputs/`."*
3. *"Tự kiểm tra lại kết quả vừa viết: có số liệu nào chưa có trong file gốc không?"*
4. *"Ghi nhớ quy tắc này vào `memory/preferences.md` để lần sau tự áp dụng nhé."*
5. *"Dùng skill `<ten-skill>` xử lý dữ liệu tuần này."*
6. *"Dạy tôi bài học nhanh 5 phút về `<MCP / Context Window / tránh AI bịa số liệu>`."*
7. *"Chạy `python3 scripts/onboard.py --doctor` kiểm tra giúp tôi hệ thống có ổn không."*
