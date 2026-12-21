# 01. Bức Tranh Chung: Từ Làm Việc Thủ Công Đến AI Agentic App (ADE)

> **Mục tiêu bài này:** Trong 5 phút, giúp người mới chưa từng dùng AI Agent hiểu rõ **AI Agentic App là gì**, khác gì với cách làm thủ công và Chatbot truyền thống, và vị trí của các công cụ như **Antigravity, Claude, ChatGPT** trong công việc hàng ngày.

---

## 1. Ba cấp độ làm việc hiện nay

Hãy hình dung cùng một công việc quen thuộc: **"Cuối tuần tổng hợp dữ liệu bán hàng từ 3 file Excel, tìm ra 5 vấn đề nổi bật và viết email báo cáo gửi sếp."**

| Cấp độ | Cách làm | Vai trò của con người | Tốc độ & Rủi ro |
|---|---|---|---|
| **Cấp 1: Thủ công truyền thống** | Mở Excel, lọc tay, copy-paste công thức, vẽ biểu đồ, mở Word/Gmail tự gõ báo cáo dựa trên kinh nghiệm. | Làm **100% chân tay** từ đầu đến cuối. | Chậm, dễ sai sót khi lặp lại, khó chuẩn hóa khi đổi người. |
| **Cấp 2: AI Chatbot (Hỏi – Đáp)** | Copy từng đoạn dữ liệu dán vào khung chat ChatGPT/Claude, hỏi *"Viết giúp tôi email báo cáo"*, rồi lại copy kết quả dán ngược về file. | Làm **"người trung chuyển copy-paste"**. Chatbot chỉ đưa ra chữ, không chạm vào file hay công cụ của bạn. | Nhanh hơn ở khâu viết chữ, nhưng vẫn rời rạc, mỗi lần mở chat mới lại phải giải thích lại từ đầu. |
| **Cấp 3: AI Agentic App / ADE** | Mở Workspace có sẵn file + quy tắc của bạn, giao mục tiêu: *"Đọc 3 file trong `inbox/`, phân tích theo mẫu báo cáo tuần trong `templates/`, xuất báo cáo hoàn chỉnh ra `outputs/` và soạn sẵn email nháp để tôi duyệt."* | Làm **Quản lý / Người ra quyết định & Kiểm duyệt**. AI tự lên kế hoạch, đọc file, chạy phân tích, kiểm tra lại và trả sản phẩm hoàn chỉnh. | Nhanh gấp 3–10 lần, nhất quán theo chuẩn công ty, càng dùng AI càng hiểu bạn hơn. |

---

## 2. AI Agentic App / ADE là gì?

**ADE (*Agentic Development / Desktop Environment*)** — hay **AI Agentic App** — không chỉ là một khung chat. Hãy hiểu nó theo công thức đơn giản:

> **AI Agentic App = Bộ não AI (Model) + Không gian làm việc (Workspace) + Trí nhớ (Memory) + Luật chơi (Instructions) + Tay chân (Tools / Skills)**

- Nếu **Chatbot** giống như **gọi điện hỏi ý kiến một chuyên gia** (họ chỉ trả lời bằng lời nói, bạn vẫn phải tự làm),
- Thì **AI Agentic App** giống như **một nhân viên trợ lý ngồi cùng bàn làm việc với bạn**: họ nhìn thấy tài liệu trong thư mục dự án, nhớ phong cách báo cáo sếp thích, biết mở công cụ để xử lý dữ liệu và nộp lại sản phẩm hoàn chỉnh chờ bạn duyệt.

---

## 3. So sánh nhanh các AI App phổ biến trong công ty

Không cần cố dùng tất cả cùng lúc. Hãy nhìn bức tranh tổng thể để biết khi nào dùng công cụ nào:

| AI App | Bản chất chính | Điểm mạnh nhất | Phù hợp cho ai? |
|---|---|---|---|
| **Antigravity** | AI Agentic Environment (ADE) đa tác vụ mạnh về Agent, Skills, Workspace, chạy công cụ tự động | Tự đọc/ghi file, chạy script, dùng Skills đóng gói quy trình lặp lại, tạo báo cáo/dashboard/ứng dụng trực tiếp | Nhân sự muốn tự động hóa quy trình thật, xử lý file phức tạp, làm việc trên Workspace lâu dài |
| **Claude (Web / Desktop / Claude Code)** | Trợ lý phân tích sâu + ADE (Claude Code) + Projects (Web/Desktop) | Văn phong tự nhiên, đọc tài liệu dài cực tốt, lập luận chặt chẽ; Claude Code mạnh thao tác file & terminal | Mọi phòng ban (Claude Web/Projects); Kỹ thuật, Ops, Data (Claude Code) |
| **ChatGPT (Web / Desktop)** | Trợ lý đa năng phổ biến nhất (Custom Instructions, Projects, Canvas, Custom GPTs) | Dễ làm quen nhất, hệ sinh thái rộng, tra cứu nhanh, hỗ trợ giọng nói & hình ảnh tiện lợi | Người mới bắt đầu từ số 0, tác vụ văn phòng nhanh, brainstorm, soạn thảo |
| **Cursor / Windsurf** | IDE tích hợp AI Agent chuyên sâu chỉnh sửa file & mã nguồn | Chỉnh sửa nhiều file song song, trực quan theo từng dòng thay đổi | Kỹ thuật, Automation, Data, hoặc nhân sự quen giao diện quản lý file |

> **Tin vui:** Tư duy cốt lõi (Instruction – Memory – Workspace – Skill – Cách giao việc) **dùng chung cho TẤT CẢ các app trên**. Bạn chỉ cần học 1 lần, cấu hình bằng repo này là áp dụng được cho mọi AI App!

---

## 4. Vai trò mới của bạn khi làm việc với AI

Nỗi lo lớn nhất của người mới là: *"Liệu AI có thay thế kinh nghiệm làm việc nhiều năm của mình không?"*

**Câu trả lời là KHÔNG — mà AI sẽ khuếch đại kinh nghiệm của bạn:**
- **AI giỏi:** Đọc nhanh hàng trăm trang, tổng hợp số liệu, viết bản nháp đầu tiên trong 30 giây, làm những việc lặp đi lặp lại không biết mệt.
- **Bạn giỏi:** Hiểu bối cảnh thật của công ty, hiểu tâm lý khách hàng & sếp, biết điều gì đúng/sai trong thực tế, chịu trách nhiệm và ra quyết định cuối cùng.

Kinh nghiệm làm việc thủ công trước đây của bạn chính là **nguyên liệu quý nhất** để dạy lại cho AI (qua `Memory` và `Skills`).

---

<!-- Gợi ý cho AI Coach khi dạy tài liệu này:
- Tóm tắt bằng ẩn dụ "Gọi điện hỏi chuyên gia (Chatbot)" vs "Trợ lý ngồi cùng bàn (AI Agent)".
- Hỏi người dùng: "Trong công việc hàng tuần, bạn đang tốn nhiều thời gian nhất vào kiểu việc lặp lại nào?" để gắn ngay lý thuyết vào công việc thật của họ.
-->
