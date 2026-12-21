import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { ArrowRight, Bot, Brain, GraduationCap, MessageSquare, Sparkles, User } from "lucide-react";
import { Backdrop, SectionPill } from "../components/Layout";
import { COLORS } from "../theme";

export const Scene3MagicDemo: React.FC = () => {
  const frame = useCurrentFrame() * 1.5;
  const { fps } = useVideoConfig();

  const headerIn = spring({ frame, fps, config: { damping: 16 } });
  const step1 = spring({ frame: frame - 16, fps, config: { damping: 14 } });
  const hubIn = spring({ frame: frame - 52, fps, config: { damping: 13, stiffness: 105 } });
  const out1 = spring({ frame: frame - 92, fps, config: { damping: 14 } });
  const out2 = spring({ frame: frame - 124, fps, config: { damping: 14 } });

  const prompt = "Bắt đầu onboard cho tôi.";
  const typed = Math.floor(
    interpolate(frame, [20, 56], [0, prompt.length], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    })
  );

  return (
    <Backdrop accentColor={COLORS.cyan} secondaryAccent={COLORS.emerald}>
      <div style={{ opacity: headerIn }}>
        <SectionPill label="Giải pháp đột phá" color={COLORS.cyan} />
        <h2 style={{ margin: "18px 0 0 0", fontSize: 56, fontWeight: 800, letterSpacing: "-0.02em" }}>
          Nói Chuyện Với Chính AI Để{" "}
          <span style={{ color: COLORS.cyan }}>Học & Tự Cấu Hình</span>
        </h2>
      </div>

      {/* Visual 3-Stage Flow: Employee Speaks -> AI Coach Hub -> 2 Clear Outcomes */}
      <div
        style={{
          flex: 1,
          display: "flex",
          alignItems: "center",
          justifyContent: "space-between",
          gap: 32,
          marginTop: 18,
        }}
      >
        {/* Stage 1: Employee + 1 Command */}
        <div
          style={{
            width: 440,
            height: 460,
            opacity: step1,
            transform: `translateX(${(1 - step1) * -36}px)`,
            padding: "36px 30px",
            borderRadius: 28,
            backgroundColor: COLORS.card,
            border: `2px solid ${COLORS.cyan}55`,
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
            gap: 24,
            textAlign: "center",
          }}
        >
          <div
            style={{
              width: 96,
              height: 96,
              borderRadius: "50%",
              backgroundColor: "rgba(56, 189, 248, 0.18)",
              border: `2px solid ${COLORS.cyan}`,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
            }}
          >
            <User size={48} color={COLORS.cyan} />
          </div>
          <div style={{ fontSize: 30, fontWeight: 800 }}>Nhân viên mới</div>
          <div
            style={{
              padding: "16px 20px",
              borderRadius: 18,
              backgroundColor: "#060911",
              border: `1px solid ${COLORS.cyan}`,
              fontSize: 21,
              fontWeight: 700,
              color: COLORS.cyan,
              display: "flex",
              alignItems: "center",
              gap: 10,
              whiteSpace: "nowrap",
            }}
          >
            <MessageSquare size={20} />
            “{prompt.slice(0, typed)}”
          </div>
          <div style={{ fontSize: 20, color: COLORS.textSecondary, fontWeight: 600 }}>
            Không cần biết IT • 0 dòng code
          </div>
        </div>

        <ArrowRight size={40} color={COLORS.cyan} style={{ opacity: hubIn, flexShrink: 0 }} />

        {/* Stage 2: Center AI Coach & Auto-Setup Hub */}
        <div
          style={{
            width: 390,
            height: 460,
            opacity: hubIn,
            transform: `scale(${0.86 + hubIn * 0.14})`,
            padding: "36px 28px",
            borderRadius: 32,
            background: "linear-gradient(145deg, rgba(15,23,42,0.95), rgba(56,189,248,0.16))",
            border: `3px solid ${COLORS.cyan}`,
            boxShadow: `0 24px 80px ${COLORS.cyan}33`,
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
            gap: 24,
            textAlign: "center",
          }}
        >
          <div
            style={{
              width: 112,
              height: 112,
              borderRadius: "50%",
              backgroundColor: "rgba(16, 185, 129, 0.2)",
              border: `3px solid ${COLORS.emerald}`,
              boxShadow: `0 0 40px ${COLORS.emerald}55`,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
            }}
          >
            <Bot size={56} color={COLORS.emerald} />
          </div>
          <div style={{ fontSize: 34, fontWeight: 800, lineHeight: 1.2 }}>
            Trợ Lý AI
            <br />
            <span style={{ color: COLORS.emerald }}>Kèm Cặp 1-1</span>
          </div>
          {/* Live Voice Waveform */}
          <div style={{ display: "flex", alignItems: "center", gap: 8, height: 48 }}>
            {Array.from({ length: 10 }).map((_, i) => (
              <div
                key={i}
                style={{
                  width: 8,
                  height: 12 + Math.abs(Math.sin(frame * 0.2 + i * 0.7)) * 34,
                  borderRadius: 99,
                  background: `linear-gradient(180deg, ${COLORS.cyan}, ${COLORS.emerald})`,
                }}
              />
            ))}
          </div>
        </div>

        <ArrowRight size={40} color={COLORS.emerald} style={{ opacity: out1, flexShrink: 0 }} />

        {/* Stage 3: 2 Clear Tangible Outcomes */}
        <div style={{ flex: 1, display: "flex", flexDirection: "column", gap: 28 }}>
          <div
            style={{
              opacity: out1,
              transform: `translateX(${(1 - out1) * 36}px)`,
              padding: "32px 32px",
              borderRadius: 26,
              backgroundColor: "rgba(56, 189, 248, 0.1)",
              border: `2px solid ${COLORS.cyan}66`,
              display: "flex",
              alignItems: "center",
              gap: 22,
            }}
          >
            <div
              style={{
                width: 76,
                height: 76,
                borderRadius: 20,
                backgroundColor: "rgba(56, 189, 248, 0.2)",
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                flexShrink: 0,
              }}
            >
              <GraduationCap size={40} color={COLORS.cyan} />
            </div>
            <div>
              <div style={{ fontSize: 30, fontWeight: 800, color: COLORS.cyan }}>
                1. Vừa Học Vừa Làm
              </div>
              <div style={{ fontSize: 22, color: COLORS.textPrimary, marginTop: 6 }}>
                Thực hành trên dữ liệu mẫu an toàn • Đúng phòng ban
              </div>
            </div>
          </div>

          <div
            style={{
              opacity: out2,
              transform: `translateX(${(1 - out2) * 36}px)`,
              padding: "32px 32px",
              borderRadius: 26,
              backgroundColor: "rgba(16, 185, 129, 0.1)",
              border: `2px solid ${COLORS.emerald}66`,
              display: "flex",
              alignItems: "center",
              gap: 22,
            }}
          >
            <div
              style={{
                width: 76,
                height: 76,
                borderRadius: 20,
                backgroundColor: "rgba(16, 185, 129, 0.2)",
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                flexShrink: 0,
              }}
            >
              <Brain size={40} color={COLORS.emerald} />
            </div>
            <div>
              <div style={{ fontSize: 30, fontWeight: 800, color: COLORS.emerald }}>
                2. Tự Cài Trợ Lý Riêng
              </div>
              <div style={{ fontSize: 22, color: COLORS.textPrimary, marginTop: 6 }}>
                Nhớ phong cách • Nhớ công việc • Sẵn quy trình lặp lại
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Bottom clean badge */}
      <div style={{ display: "flex", justifyContent: "center" }}>
        <div
          style={{
            display: "inline-flex",
            alignItems: "center",
            gap: 12,
            padding: "12px 26px",
            borderRadius: 999,
            backgroundColor: COLORS.card,
            border: `1px solid ${COLORS.cardBorder}`,
            fontSize: 22,
            fontWeight: 700,
            color: COLORS.textSecondary,
          }}
        >
          <Sparkles size={22} color={COLORS.emerald} />
          Không còn cảnh "học xong không biết bắt đầu từ đâu"
        </div>
      </div>
    </Backdrop>
  );
};
