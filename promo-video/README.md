# Promo Video — AI Onboarding Kit (Remotion + Vietsub TTS 1,5x)

Video giới thiệu phong cách **Visual-First** (hạn chế chữ, tập trung vào biểu đồ động, con số lớn, icon & sơ đồ mạng) kết hợp **giọng thuyết minh tiếng Việt có bước chuẩn hóa phiên âm Vietsub cho từ tiếng Anh** ở tốc độ nhanh **1,5x** — độ phân giải **Full HD 1920×1080 @ 30fps (~48,2 giây)**.

## 1. Cài đặt & Xem trước (Remotion Studio)

```bash
cd promo-video
npm install
npm run studio
```

## 2. Chỉnh lời thoại, từ điển phiên âm Vietsub & tạo lại giọng đọc

Chỉnh kịch bản, bảng phiên âm `VI_TTS_PHONETIC_MAP` (để giọng tiếng Việt phát âm chuẩn từ tiếng Anh như `AI -> ây ai`, `Claude -> cờ lót`, `MCP -> em xi pi`...) hoặc đổi giọng Nam/Nữ (`vi-VN-NamMinhNeural` / `vi-VN-HoaiMyNeural`) trong `scripts/generate_audio.py`, sau đó chạy:

```bash
pip install edge-tts
python3 scripts/generate_audio.py
```

Script tự động xuất 6 file thoại + `bgm.wav` + `public/audio/tts-script-preview.json` (để kiểm tra bản phiên âm) và đồng bộ chính xác số khung hình vào `src/audioManifest.ts`.

## 3. Tùy biến tên công ty / URL repo & Xuất video MP4

```bash
npx remotion render src/index.ts AIOnboardingIntro out/ai-onboarding-intro.mp4 \
  --props='{"companyName":"AI Onboarding — Công ty ABC","teamName":"Team AI Automation","repoUrl":"git clone https://git.congty.vn/ai/ai-onboarding-kit"}'
```

## Cấu trúc 6 cảnh theo mạch Vấn đề → Giải pháp → Mục tiêu (~46 giây, 1,5x)
1. **Scene 1 — Nỗi đau thực tế:** Biểu đồ vòng tròn đỏ **`10+h/tuần`** mất cho việc lặp lại (Excel, biên bản họp, email).
2. **Scene 2 — Nguyên nhân thất bại:** Đường cong quên kiến thức học slide (`100% → 15%` sau 7 ngày) & vòng lặp copy-paste Chatbot.
3. **Scene 3 — Giải pháp:** Nói chuyện với AI kèm cặp 1-1 → Vừa học làm thật vừa tự cài trợ lý riêng (0 dòng code).
4. **Scene 4 — Giá trị cụ thể:** Biểu đồ so sánh Trước/Sau (`120p→20p`, `45p→5p`, `60p→10p`) — giảm **`-70%`** thời gian làm tay.
5. **Scene 5 — Mục tiêu & Bảo mật:** Sau **`40p`** tiết kiệm **`+5h/tuần`** trên Antigravity / Claude / ChatGPT + Đèn Giao Thông bảo mật công ty.
6. **Scene 6 — Bắt đầu 60 giây:** 2 bước thân thiện cho người không chuyên IT (`1. Mở AI App → 2. Nhắn "Bắt đầu onboard cho tôi."`).
