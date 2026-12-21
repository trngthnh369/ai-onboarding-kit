# 06. Thư Viện 6 Bài Học Nhanh Tương Tác (5 Phút / Bài — Micro-Lessons)

> **Dành cho người dùng sau khi hoàn thành Onboarding (hoặc bất cứ lúc nào muốn hiểu sâu hơn về 1 chủ đề cụ thể).**
> Thay vì đọc tài liệu dài, bạn chỉ cần nói với AI: *"Dạy tôi bài L2 về Context Window"* hoặc *"Học nhanh 5 phút"*. AI sẽ dạy từng bài trong **3–5 phút** gồm: **Ẩn dụ dễ hiểu → 3 nguyên tắc vàng → Ví dụ đúng phòng ban bạn → 1 tình huống phản xạ 30 giây**.

---

## L1. Chọn đúng AI App & Model — Việc nào dùng công cụ nào?
- **Ẩn dụ:** Đừng dùng xe tải để đi mua ổ bánh mì, và đừng dùng xe máy để chở 10 tấn hàng.
- **3 nguyên tắc chọn công cụ:**
  1. **ChatGPT / Claude Web:** Nhanh gọn cho hỏi đáp, brainstorm, dịch thuật, viết đoạn văn ngắn không cần đụng nhiều file trên máy.
  2. **Claude Projects:** Xuất sắc khi đọc tài liệu dài (hợp đồng, báo cáo 50 trang) và viết văn phong tự nhiên, lập luận chặt.
  3. **Antigravity / Claude Code / Cursor (ADE):** Dùng khi cần **đọc/ghi nhiều file thật**, xử lý CSV/Excel/PDF hàng loạt, chạy **Skill lặp lại**, và kết nối **MCP**.
- **Chọn Model (Bộ não) bên trong app:**
  - *Model nhanh / nhẹ (Flash / Mini / Haiku):* Tóm tắt ngắn, sửa chính tả, dịch nhanh, định dạng bảng đơn giản.
  - *Model suy luận sâu (Pro / Opus / Sonnet / Thinking):* Phân tích dữ liệu nhiều chiều, lập kế hoạch chiến lược, tạo Skill mới, rà lỗi logic phức tạp.
- **Tình huống phản xạ (AI hỏi người học):** *"Nếu sáng thứ Hai bạn cần gom 5 file CSV bán hàng từ 5 chi nhánh, kiểm tra lỗi thiếu dữ liệu rồi xuất báo cáo Markdown lưu vào thư mục máy — bạn chọn ChatGPT Web hay ADE (Antigravity/Claude Code), và vì sao?"*

---

## L2. Làm chủ Context Window — Vì sao AI đang khôn bỗng "quên" và "ngáo"?
- **Ẩn dụ:** **Context Window = Mặt bàn làm việc có diện tích giới hạn.** Mọi tin nhắn cũ + file bạn mở đều xếp trên mặt bàn này. Khi mặt bàn chất đầy 5 đầu việc khác nhau từ sáng đến chiều, giấy tờ đè lên nhau khiến trợ lý bắt đầu nhầm số liệu việc A sang việc B hoặc quên yêu cầu đầu buổi.
- **3 nguyên tắc giữ "mặt bàn" luôn sạch:**
  1. **1 Việc lớn = 1 Cuộc trò chuyện mới (New Chat):** Đừng dùng 1 khung chat duy nhất cho cả tuần.
  2. **Đưa đúng nguyên liệu, đừng đổ cả kho:** Chỉ chỉ định đúng 1–3 file cần đọc thay vì bắt AI đọc toàn bộ ổ đĩa.
  3. **Nén lại khi bàn đầy:** Nếu cuộc chat quá dài mà vẫn cần làm tiếp, hãy nói: *"Tóm tắt toàn bộ những gì đã chốt vào 1 file `workspace/projects/<ten>-summary.md`"* rồi mở New Chat đọc đúng file tóm tắt đó!
- **Tình huống phản xạ:** *"Bạn đang dùng chung 1 đoạn chat vừa nhờ AI viết email CSKH buổi sáng, vừa bàn kế hoạch tiệc công ty buổi trưa, giờ chiều muốn phân tích báo cáo doanh số — bạn nên gõ tiếp hay làm gì?"*

---

## L3. Nhận diện Ảo giác AI (Hallucination) & 4 Chiêu xử lý khi AI làm sai
- **Ẩn dụ:** AI giống một học sinh cực kỳ hoạt ngôn — khi không chắc câu trả lời, thay vì nói *"em không biết"*, nó có xu hướng **đoán câu nghe hợp lý nhất một cách cực kỳ tự tin**. Đó gọi là **Ảo giác (Hallucination)**.
- **3 vùng AI hay bịa nhất cần soi kỹ:**
  1. Con số tính toán nhẩm (khi không chạy code/Python) hoặc ô dữ liệu bị trống.
  2. Trích dẫn điều khoản luật, chính sách nội bộ, ngày tháng lịch sử, tên người/email không có trong file nguồn.
  3. Khẳng định *"đã hoàn thành"* trong khi mới chỉ viết nháp chưa lưu file.
- **4 chiêu xử lý ngay:**
  1. **Ép bám nguồn:** *"Chỉ dùng thông tin có trong file X, ghi rõ nguồn ở dòng nào; thiếu thì ghi `[CẦN XÁC MINH]`."*
  2. **Bắt AI tự phản biện (Self-Critique):** *"Hãy đóng vai người kiểm duyệt khó tính, tự soi lại 3 điểm yếu hoặc rủi ro sai sót trong bản vừa viết."*
  3. **Kiểm tra hiểu nhầm:** *"Tóm tắt lại bạn đang hiểu yêu cầu của tôi thế nào trước khi sửa tiếp."*
  4. **Ghi vào sổ tay lỗi:** Khi sửa xong 1 lỗi lặp lại, dặn AI lưu vào `memory/lessons-learned.md`.
- **Tình huống phản xạ:** *"AI vừa trả cho bạn bản tóm tắt hợp đồng rất mượt nhưng có 1 điều khoản phạt 8% mà bạn nghi không có trong bản gốc — bạn sẽ nhắn 1 câu gì để kiểm chứng ngay?"*

---

## L4. Hiểu rõ Tools, MCP (Ẩn dụ Ổ cắm USB-C) & An toàn phân quyền
- **Ẩn dụ:** Trước đây mỗi thiết bị dùng 1 dây sạc khác nhau, rất rối. **MCP (*Model Context Protocol*) giống như chuẩn ổ cắm USB-C duy nhất**: chỉ cần cắm MCP Server vào Antigravity/Claude/Cursor là AI có thể giao tiếp chuẩn hóa với **Google Drive, Gmail, Notion, Slack, Jira, GitHub, Database...** mà bạn không cần copy-paste tay nữa.
- **3 nguyên tắc an toàn khi dùng Tools & MCP trong công ty:**
  1. **Nguyên tắc quyền tối thiểu (Least Privilege):** Chỉ cấp quyền vào đúng thư mục `./workspace`, đúng trang Notion dự án, hoặc chế độ **chỉ đọc / tạo bản nháp (Draft)** thay vì quyền xóa hay tự gửi email.
  2. **Không bao giờ dán Token vào file Git / Chat:** Luôn dùng OAuth chính chủ hoặc biến môi trường (`${NOTION_TOKEN}`).
  3. **Kiểm tra nguồn gốc:** Ưu tiên `official` (chính chủ hãng), kiểm tra bằng `onboard.py --audit-skill` với Skill cộng đồng, và xin duyệt IT với nhóm `requires_it_review`.
- **Tình huống phản xạ:** *"Một đồng nghiệp gửi bạn file `SKILL.md` tải trên mạng bảo cài vào để đọc Gmail tự động, nhưng bên trong có dòng chạy `curl ... | bash` — bạn có cài ngay không và bước đầu tiên cần làm là gì?"*

---

## L5. Giao việc nâng cao cho người không chuyên IT (3 Kỹ thuật tăng chất lượng gấp 3)
Không cần học "prompt engineering" phức tạp — chỉ cần dùng 3 mẹo cực kỳ tự nhiên sau:
1. **Đưa mẫu thật (*Few-shot*):** Thay vì mô tả *"viết chuyên nghiệp, ấm áp"*, hãy thả 1–2 email hoặc báo cáo cũ bạn từng viết hay nhất vào `workspace/templates/` và nói *"Hãy học đúng cấu trúc và giọng văn của file mẫu này."*
2. **Để AI phỏng vấn ngược bạn (*Flip the Prompt*):** Khi đầu bài còn mơ hồ, đừng cố tự viết prompt dài 1 trang. Hãy nói: *"Tôi muốn đạt mục tiêu X. Hãy hỏi tôi lần lượt 4 câu hỏi ngắn để làm rõ trước khi làm."*
3. **Chia nhỏ việc khó (*Chain-of-Tasks*):** Với tài liệu lớn (ví dụ đề xuất dự án 10 trang), tách làm 3 bước: *Bước 1: Chốt dàn ý → Bước 2: Viết từng mục → Bước 3: Rà soát tính nhất quán & rút gọn*.
- **Tình huống phản xạ:** *"Bạn cần viết 1 đề xuất xin ngân sách cho sếp nhưng chưa biết phải cung cấp thông tin gì cho AI — hãy thử gõ 1 câu theo kỹ thuật 'Để AI hỏi ngược lại'!"*

---

## L6. Từ Người dùng AI → Người xây Quy trình (Chọn đúng mức độ tự động hóa)
Mọi đầu việc lặp lại trong công ty đều nên đặt lên thang **3 nấc**:
1. **Nấc 1 — Prompt rời rạc:** Dùng cho việc **làm 1 lần duy nhất** (ví dụ: viết lời chúc sự kiện năm nay).
2. **Nấc 2 — AI Skill cá nhân (`SKILL.md`):** Dùng cho việc **lặp lại hàng tuần/tháng nhưng vẫn cần bạn xem và bấm chạy** (ví dụ: báo cáo tuần, biên bản họp, so sánh báo giá). Bạn hoàn toàn tự tạo được cùng AI bằng `task-to-agent-converter`!
3. **Nấc 3 — Tự động hóa chạy ngầm 24/7 (Pipeline / n8n / API):** Dùng cho việc **cần chạy tự động theo lịch (8h sáng mỗi ngày) hoặc đồng bộ 2 hệ thống nội bộ** (CRM ↔ ERP ↔ Slack). Việc này bạn chỉ cần dùng `work-discovery-and-tooling` chuẩn hóa 4 thông tin (*Trigger – Input – Logic – Output*) rồi chuyển cho **AI Automation Engineer** dựng luồng!
- **Tình huống phản xạ:** *"Việc 'mỗi sáng 7h tự kéo đơn hàng mới từ hệ thống ERP bắn cảnh báo lên nhóm Zalo/Slack vận hành' nên làm ở Nấc 1, Nấc 2 hay Nấc 3?"*
