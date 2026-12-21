# 02. 9 Khái Niệm Cốt Lõi Cho Người Mới (Không Cần Biết Lập Trình)

> **Cách đọc dễ nhất:** Hãy tưởng tượng bạn vừa tuyển một **Nhân viên trợ lý mới toanh, cực kỳ thông minh nhưng ngày đầu tiên chưa biết gì về công ty bạn**. Tất cả 9 khái niệm dưới đây đều tương ứng với cách bạn đào tạo và giao việc cho nhân viên mới đó!

---

## Bảng tra nhanh 9 khái niệm bằng ẩn dụ đời thường

| # | Khái niệm | Ẩn dụ "Nhân viên mới" | Ý nghĩa thực tế trong AI App (Antigravity, Claude, ChatGPT...) |
|---|---|---|---|
| 1 | **Model (LLM)** | **Chỉ số IQ & nền tảng kiến thức** của nhân viên | Bộ não AI xử lý ngôn ngữ và suy luận (ví dụ: Gemini, Claude, GPT). Model mạnh hơn thì suy luận sâu và ít sai hơn. |
| 2 | **Prompt** | **Lời giao việc** bạn nói trong từng đầu việc | Câu lệnh/yêu cầu bạn gõ vào khung chat để AI biết ngay lúc này cần làm gì. |
| 3 | **Context Window** *(Cửa sổ ngữ cảnh)* | **Mặt bàn làm việc** có diện tích giới hạn | Lượng thông tin AI đang "nhìn thấy cùng lúc" trong cuộc trò chuyện hiện tại (lịch sử chat + file đã mở). Bàn quá bừa (chat quá dài nhiều chủ đề) thì AI dễ quên hoặc rối → **Mỗi việc lớn nên mở 1 cuộc hội thoại mới**. |
| 4 | **Instruction / Rules** *(Quy tắc hệ thống)* | **Nội quy công ty & Bản mô tả công việc (JD)** dán trên tường | Quy tắc AI **luôn tự động tuân theo** ở mọi phiên làm việc (ví dụ: luôn trả lời tiếng Việt, luôn tóm tắt 3 dòng trước, không bịa số liệu). Ví dụ: `AGENTS.md`, `CLAUDE.md`, *Custom Instructions*. |
| 5 | **Memory** *(Trí nhớ lâu dài)* | **Cuốn sổ tay ghi chép** về sếp, team và công ty | Thông tin được lưu bền vững qua nhiều ngày: bạn tên gì, phòng ban nào, phong cách viết thế nào, những lỗi AI từng mắc để không lặp lại (`memory/*.md`). |
| 6 | **Workspace** *(Không gian làm việc)* | **Tủ hồ sơ & thư mục dự án** của riêng bạn | Nơi chứa file đầu vào (`inbox/`), mẫu chuẩn (`templates/`), dự án đang làm (`projects/`) và kết quả đầu ra (`outputs/`). AI Agent có thể trực tiếp đọc và tạo file tại đây. |
| 7 | **Tools & MCP** *(Công cụ kết nối)* | **Điện thoại, máy tính, quyền truy cập phần mềm** (Drive, Docs, Sheets, Slack, Git...) | "Tay chân" giúp AI không chỉ nói suông mà **làm được thật**: đọc file Excel, tìm kiếm web, chạy script, kết nối Google Workspace / CRM qua chuẩn mở **MCP** (*Model Context Protocol*). |
| 8 | **Skills / Workflows** *(Kỹ năng / Quy trình chuẩn)* | **Quy trình SOP từng bước** cho 1 đầu việc lặp lại | Một "gói hướng dẫn" đóng gói sẵn (file `SKILL.md`) dạy AI cách làm chuẩn xác 1 công việc lặp lại (ví dụ: *Tóm tắt biên bản họp*, *Kiểm tra hợp đồng*, *Lập báo cáo doanh số*). |
| 9 | **Human-in-the-Loop** *(Con người kiểm duyệt)* | **Sếp ký duyệt trước khi gửi ra ngoài** | Nguyên tắc vàng: AI làm bản nháp/xử lý 80–90%, **con người luôn kiểm tra và phê duyệt** trước khi gửi khách hàng, xóa dữ liệu hay ra quyết định quan trọng. |

---

## Hiểu sâu 3 thứ quan trọng nhất cần cấu hình ngay ngày đầu

Nếu bạn chỉ nhớ **3 thứ** sau bài này, hãy nhớ bộ ba **"Tam giác Vàng Cấu Hình ADE"**:

```text
          [ 1. INSTRUCTIONS / RULES ]
       "AI phải hành xử & trình bày ra sao?"
                 /            \
                /              \
   [ 2. MEMORY ] ————————————— [ 3. WORKSPACE & SKILLS ]
"AI cần biết gì về bạn     "Tài liệu ở đâu & quy trình
  và công ty bạn?"          lặp lại làm theo bước nào?"
```

1. **Có Instructions tốt:** Bạn không phải lặp lại câu *"Trả lời ngắn gọn bằng tiếng Việt, chia bảng dễ đọc"* trong 100 đoạn chat nữa.
2. **Có Memory tốt:** AI biết ngay bạn làm phòng nào, thuật ngữ nội bộ công ty là gì, sếp bạn thích phong cách báo cáo ra sao.
3. **Có Workspace & Skills chuẩn:** Bạn chỉ cần thả file vào `workspace/inbox/` và nói tên việc, AI tự biết lấy mẫu chuẩn ở đâu, xử lý thế nào và lưu kết quả vào `workspace/outputs/`.

---

## Phân biệt nhanh: Instruction vs. Memory vs. Skill

Người mới hay nhầm 3 khái niệm này — hãy nhớ bằng 1 bảng duy nhất:

| Thành phần | Trả lời câu hỏi gì? | Khi nào được dùng? | Ví dụ |
|---|---|---|---|
| **Instruction (Rules)** | *"Cách làm việc & nguyên tắc chung là gì?"* | **Mọi lúc** | "Không bịa số liệu. Với việc lớn, lên kế hoạch trước khi làm." |
| **Memory** | *"Tôi là ai? Công ty tôi làm gì? Tôi thích gì?"* | **Mọi lúc** (cập nhật dần theo thời gian) | "Tôi là Lan, Trưởng nhóm CSKH. Khách hàng chính là doanh nghiệp B2B." |
| **Skill** | *"Quy trình từng bước cho đầu việc X là gì?"* | **Chỉ khi bạn gọi đến việc X** | "Skill xử lý báo cáo tuần: đọc CSV → tính tăng trưởng → cảnh báo giảm >10% → xuất bảng." |

---

<!-- Gợi ý cho AI Coach khi dạy tài liệu này:
- KHÔNG đọc thuộc cả 9 mục một lượt!
- Hãy chọn ẩn dụ "Nhân viên mới" và chỉ giải thích nhóm 3 khái niệm cốt lõi (Instruction, Memory, Workspace/Skill) trước, sau đó hỏi 1 câu kiểm tra vui ngắn (ví dụ: "Nếu bạn muốn AI luôn nhớ mình làm ở phòng Kinh doanh B2B thì lưu vào Instruction, Memory hay Skill?") để người dùng nhớ ngay lập tức.
-->
