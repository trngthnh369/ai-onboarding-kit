import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { ArrowRight, Bot, MessageSquare, Rocket, Timer } from "lucide-react";
import { Backdrop } from "../components/Layout";
import { COLORS, PromoVideoProps } from "../theme";

export const Scene6Outro: React.FC<PromoVideoProps> = ({
  companyName,
  teamName,
}) => {
  const frame = useCurrentFrame() * 1.5;
  const { fps } = useVideoConfig();

  const timerIn = spring({ frame, fps, config: { damping: 13, stiffness: 105 } });
  const flowIn = spring({ frame: frame - 26, fps, config: { damping: 14 } });
  const ctaIn = spring({ frame: frame - 56, fps, config: { damping: 12, stiffness: 110 } });

  const secVal = Math.round(
    interpolate(frame, [6, 36], [0, 60], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    })
  );
  const pulse = interpolate(Math.sin(frame * 0.16), [-1, 1], [0.45, 0.95]);

  return (
    <Backdrop accentColor={COLORS.emerald} secondaryAccent={COLORS.cyan}>
      <div
        style={{
          flex: 1,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
          gap: 44,
          textAlign: "center",
        }}
      >
        {/* Giant 60s Badge */}
        <div
          style={{
            opacity: timerIn,
            transform: `scale(${0.86 + timerIn * 0.14})`,
            display: "flex",
            alignItems: "center",
            gap: 24,
          }}
        >
          <div
            style={{
              width: 112,
              height: 112,
              borderRadius: "50%",
              backgroundColor: "rgba(16, 185, 129, 0.16)",
              border: `3px solid ${COLORS.emerald}`,
              boxShadow: `0 0 48px ${COLORS.emerald}55`,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
            }}
          >
            <Timer size={56} color={COLORS.emerald} />
          </div>
          <div style={{ textAlign: "left" }}>
            <div
              style={{
                fontSize: 108,
                fontWeight: 800,
                lineHeight: 1.15,
                paddingTop: 6,
                background: `linear-gradient(90deg, ${COLORS.cyan}, ${COLORS.emerald})`,
                WebkitBackgroundClip: "text",
                WebkitTextFillColor: "transparent",
              }}
            >
              {secVal} GIÂY
            </div>
            <div style={{ fontSize: 28, fontWeight: 700, color: COLORS.textSecondary, letterSpacing: "0.08em", marginTop: 4 }}>
              CHẤM DỨT LÀM VIỆC THỦ CÔNG
            </div>
          </div>
        </div>

        {/* Simple 2-Step Non-Tech Visual Flow */}
        <div
          style={{
            opacity: flowIn,
            transform: `translateY(${(1 - flowIn) * 22}px)`,
            display: "flex",
            alignItems: "center",
            gap: 28,
          }}
        >
          <div
            style={{
              padding: "24px 38px",
              borderRadius: 22,
              backgroundColor: COLORS.card,
              border: `1px solid ${COLORS.cyan}66`,
              display: "flex",
              alignItems: "center",
              gap: 16,
            }}
          >
            <Bot size={36} color={COLORS.cyan} />
            <span style={{ fontSize: 30, fontWeight: 800 }}>1. Mở AI App</span>
          </div>

          <ArrowRight size={36} color={COLORS.emerald} />

          <div
            style={{
              padding: "24px 38px",
              borderRadius: 22,
              backgroundColor: COLORS.card,
              border: `1px solid ${COLORS.emerald}66`,
              display: "flex",
              alignItems: "center",
              gap: 16,
            }}
          >
            <MessageSquare size={36} color={COLORS.emerald} />
            <span style={{ fontSize: 30, fontWeight: 800 }}>2. Nhắn 1 Câu</span>
          </div>
        </div>

        {/* Hero Command Pill */}
        <div
          style={{
            opacity: ctaIn,
            transform: `scale(${0.92 + ctaIn * 0.08})`,
            padding: "30px 60px",
            borderRadius: 28,
            backgroundColor: "rgba(11, 17, 32, 0.94)",
            border: `3px solid rgba(16, 185, 129, ${pulse})`,
            boxShadow: `0 20px 80px rgba(16, 185, 129, ${pulse * 0.32})`,
          }}
        >
          <div style={{ fontSize: 52, fontWeight: 800, color: COLORS.textPrimary }}>
            “Bắt đầu onboard cho tôi.”
          </div>
        </div>

        {/* Minimal Footer */}
        <div style={{ display: "flex", alignItems: "center", gap: 14, fontSize: 24, color: COLORS.textSecondary }}>
          <Rocket size={26} color={COLORS.cyan} />
          <strong style={{ color: COLORS.textPrimary }}>{companyName}</strong>
          <span>•</span>
          <span>{teamName}</span>
        </div>
      </div>
    </Backdrop>
  );
};
