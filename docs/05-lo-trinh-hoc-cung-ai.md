# 05. Phương Pháp Học Cùng AI (5 Chặng) & Playbook Triển Khai Toàn Công Ty

> Tài liệu này trình bày **cách tổ chức học tập tối ưu cho người mới** (phần 1) và **kế hoạch triển khai thực tế dành cho AI Automation Engineer / Quản lý** (phần 2).

---

## Phần 1: Tại sao học cùng chính AI nhanh gấp 5 lần học qua Slide?

| Tiêu chí | Cách đào tạo cũ (Slide + Nghe giảng) | Phương pháp AI-Guided Onboarding (Repo này) |
|---|---|---|
| **Trải nghiệm người học** | Nghe thụ động 2 tiếng, buồn ngủ, ví dụ không khớp phòng ban mình. | Tương tác 1-1 với AI; AI tự điều chỉnh ví dụ theo đúng phòng ban & vai trò của từng người. |
| **Cấu hình công cụ** | Người mới tự đọc hướng dẫn 15 bước để cài đặt → dễ bỏ cuộc giữa chừng. | **Nói chuyện để cấu hình:** AI hỏi 6 câu đời thường rồi tự tạo Instruction, Memory, Workspace. |
| **Thực hành** | Sợ bấm nhầm hỏng file công ty nên không dám thử. | Có sẵn **Sandbox giả lập an toàn** (`workspace/sandbox-practice/`) để thử thoải mái. |
| **Kết quả sau buổi học** | Hiểu mơ hồ, hôm sau quay lại làm thủ công như cũ. | Rời buổi học với **AI App đã cấu hình xong + 1 Skill áp dụng ngay vào việc thật ngày mai**. |

---

## Phần 2: Kiến trúc lộ trình học 5 Chặng (Learn-by-Doing Quest System)

Tổng thời lượng: **30–45 phút** (có thể chia làm 2–3 lần học, tiến độ tự lưu trong `.onboarding-state.json`).

```mermaid
flowchart LR
    Q1["Chặng 1 (7p)<br/>Bức tranh chung &<br/>3 Khái niệm lõi"] --> Q2["Chặng 2 (10p)<br/>Phỏng vấn & Tự động<br/>cấu hình ADE"]
    Q2 --> Q3["Chặng 3 (15p)<br/>Thực hành thật trên<br/>Sandbox an toàn"]
    Q3 --> Q4["Chặng 4 (10p)<br/>Biến 1 việc lặp lại<br/>thành Skill cá nhân"]
    Q4 --> Q5["Chặng 5 (3p)<br/>Kiểm tra hệ thống &<br/>Cam kết thói quen"]
```

### Chi tiết từng chặng
- **Chặng 1 — Mở tư duy (7 phút):** AI dùng ẩn dụ "Nhân viên mới" để giải thích khác biệt giữa *Thủ công → Chatbot → AI Agent* và Tam giác vàng *Instruction – Memory – Workspace/Skill*. Kèm 1 câu hỏi nhanh 30 giây.
- **Chặng 2 — Tự cấu hình qua hội thoại (10 phút):** AI chạy Skill `ade-auto-configurator`, phỏng vấn 6 câu hỏi ngắn rồi tự động tạo toàn bộ file `memory/`, `workspace/`, quy tắc bảo mật và adapter cho ADE đang dùng (Antigravity / Claude / ChatGPT / Cursor / Windsurf).
- **Chặng 3 — Thực hành Sandbox không rủi ro (15 phút):** Người dùng chọn 2 trong 3 nhiệm vụ mẫu trong `workspace/sandbox-practice/`:
  - *Quest 3A:* Biến ghi chú họp lộn xộn → Biên bản chuẩn + Bảng phân công.
  - *Quest 3B:* Phân tích file CSV doanh số tháng 11 → Báo cáo điều hành + Cảnh báo bất thường.
  - *Quest 3C:* Xử lý email khiếu nại khách hàng → Trả lời chuyên nghiệp đúng giọng văn.
- **Chặng 4 — Kích hoạt việc thật (10 phút):** AI chạy Skill `task-to-agent-converter`: người dùng kể 1 đầu việc lặp lại hàng tuần của chính mình → AI đóng gói thành **Skill cá nhân đầu tiên** lưu ngay trong Workspace.
- **Chặng 5 — Kiểm tra & Tốt nghiệp (3 phút):** AI chạy `python3 scripts/onboard.py --doctor` xác nhận mọi thành phần đều xanh (PASS), đồng thời đưa 3 thói quen vàng để duy trì sau buổi học.

---

## Phần 3: Playbook triển khai toàn công ty (Dành cho AI Automation Engineer)

### Giai đoạn 0: Chuẩn bị bộ Kit riêng cho công ty (Nửa ngày)
1. **Clone/Fork** repo `ai-onboarding-kit` lên Git nội bộ công ty.
2. Điền sẵn bối cảnh chung vào [`templates/memory/company-context.md`](../templates/memory/company-context.md): tên công ty, sản phẩm/dịch vụ chính, danh sách phòng ban, thuật ngữ nội bộ, các phần mềm công ty đang dùng.
3. Rà soát [`templates/instructions/security-and-privacy.md`](../templates/instructions/security-and-privacy.md) với bộ phận IT/Pháp chế để khớp chính sách bảo mật dữ liệu nội bộ.
4. *(Tùy chọn)* Thêm 1–2 file dữ liệu mẫu đặc thù ngành của công ty vào `workspace/sandbox-practice/`.
5. Chạy `python3 scripts/onboard.py --init --ade all` để kiểm tra gói xuất sẵn cho ChatGPT/Claude Web tại `dist/`.

### Giai đoạn 1: Nhóm tiên phong — Pilot Group (Tuần 1, 5–10 người)
- Chọn mỗi phòng ban **1–2 nhân sự cởi mở (AI Champions)** (không nhất thiết giỏi IT).
- Tổ chức **1 buổi Workshop thực chiến 60 phút (KHÔNG DÙNG SLIDE dài)**:
  - **5 phút đầu:** Giới thiệu mục tiêu buổi học & quy tắc bảo mật Đèn Giao Thông.
  - **45 phút giữa:** Mọi người mở AI App của mình (Antigravity / Claude / ChatGPT), dán đúng 1 câu lệnh khởi động và tự nói chuyện với AI đi qua 5 chặng. AI Automation Engineer đi quanh hỗ trợ khi ai bị vướng cài đặt.
  - **10 phút cuối:** 2–3 người chia sẻ Skill đầu tiên vừa tạo được cho cả phòng xem ("Hiệu ứng wow" giúp lan tỏa tự nhiên).

### Giai đoạn 2: Nhân rộng theo phòng ban (Tuần 2–4)
- Các AI Champions hỗ trợ đồng nghiệp trong chính phòng ban mình (vì họ hiểu quy trình nghiệp vụ của phòng đó nhất).
- Tạo một thư mục chung `shared-skills/` (hoặc kho Skill nội bộ) để gom các Skill tốt từ các phòng ban: *Skill tóm tắt họp, Skill lọc báo giá, Skill viết JD, Skill báo cáo tuần*.

### Giai đoạn 3: Đo lường hiệu quả & Duy trì thói quen (Hàng tháng)
Đừng đo bằng *"số người đã tham gia buổi học"*, hãy đo bằng **3 chỉ số thực tế**:
1. **Tỷ lệ hoàn thành cấu hình (`--doctor` PASS):** Bao nhiêu % nhân sự đã có Memory + Instruction + Workspace cá nhân.
2. **Số Skill / Quy trình thật đang được dùng hàng tuần:** Mỗi phòng ban có ít nhất 2–3 quy trình lặp lại đã được đóng gói.
3. **Số giờ thủ công tiết kiệm được / tuần** (tự đánh giá bởi nhân sự sau 2 tuần sử dụng).
4. **Buổi "Show & Tell 20 phút" mỗi 2 tuần:** Nhân sự chia sẻ 1 tình huống AI giúp tiết kiệm thời gian nhất — không mang tính kiểm tra, chỉ mang tính truyền cảm hứng.
