import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { AlertTriangle, Clock, FileSpreadsheet, FileText, Mail } from "lucide-react";
import { Backdrop, SectionPill } from "../components/Layout";
import { COLORS, PromoVideoProps } from "../theme";

const PAIN_TASKS = [
  { icon: FileSpreadsheet, label: "Gom báo cáo Excel", hours: 4.5, pct: 90, delay: 30 },
  { icon: FileText, label: "Viết biên bản họp", hours: 2.5, pct: 55, delay: 56 },
  { icon: Mail, label: "Trả lời Email lặp lại", hours: 3.5, pct: 74, delay: 82 },
];

export const Scene1Hook: React.FC<PromoVideoProps> = ({
  companyName,
  teamName,
}) => {
  const frame = useCurrentFrame() * 1.5;
  const { fps } = useVideoConfig();

  const headerIn = spring({ frame, fps, config: { damping: 16 } });
  const gaugeProgress = interpolate(frame, [12, 105], [0, 0.78], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const hoursCount = Math.round(
    interpolate(frame, [12, 105], [0, 10], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    })
  );

  const radius = 176;
  const circumference = 2 * Math.PI * radius;
  const dashOffset = circumference * (1 - gaugeProgress);

  return (
    <Backdrop accentColor={COLORS.rose} secondaryAccent={COLORS.amber}>
      {/* Top Bar */}
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", opacity: headerIn }}>
        <SectionPill label="Vấn đề thực tế" color={COLORS.rose} />
        <div style={{ fontSize: 22, color: COLORS.textSecondary, fontWeight: 600 }}>
          {companyName} • {teamName}
        </div>
      </div>

      {/* Headline */}
      <h1
        style={{
          margin: "20px 0 0 0",
          fontSize: 60,
          fontWeight: 800,
          letterSpacing: "-0.025em",
          opacity: headerIn,
        }}
      >
        Đội ngũ của bạn đang <span style={{ color: COLORS.rose }}>mất bao nhiêu giờ</span> làm thủ công?
      </h1>

      {/* Split Visual: Left Giant Red Time-Drain Donut | Right 3 Red Drain Bars */}
      <div
        style={{
          flex: 1,
          display: "flex",
          alignItems: "center",
          gap: 56,
          marginTop: 18,
        }}
      >
        {/* LEFT: Red Weekly Time-Drain Radial Chart */}
        <div
          style={{
            width: 520,
            height: 520,
            borderRadius: 32,
            backgroundColor: "rgba(244, 63, 94, 0.08)",
            border: "2px solid rgba(244, 63, 94, 0.38)",
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
            position: "relative",
            flexShrink: 0,
          }}
        >
          <svg width={420} height={420} style={{ transform: "rotate(-90deg)" }}>
            <circle
              cx={210}
              cy={210}
              r={radius}
              fill="rgba(15, 23, 42, 0.85)"
              stroke="rgba(244, 63, 94, 0.16)"
              strokeWidth={22}
            />
            <circle
              cx={210}
              cy={210}
              r={radius}
              fill="none"
              stroke={COLORS.rose}
              strokeWidth={22}
              strokeLinecap="round"
              strokeDasharray={circumference}
              strokeDashoffset={dashOffset}
            />
          </svg>
          <div
            style={{
              position: "absolute",
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              textAlign: "center",
            }}
          >
            <Clock size={36} color={COLORS.rose} />
            <div
              style={{
                fontSize: 96,
                fontWeight: 800,
                lineHeight: 1,
                color: "#FDA4AF",
                marginTop: 8,
              }}
            >
              {hoursCount}+h
            </div>
            <div
              style={{
                fontSize: 19,
                fontWeight: 800,
                color: COLORS.rose,
                letterSpacing: "0.06em",
                marginTop: 10,
              }}
            >
              MỖI TUẦN / NGƯỜI
            </div>
          </div>
        </div>

        {/* RIGHT: 3 Manual Repetitive Pain Cards */}
        <div style={{ flex: 1, display: "flex", flexDirection: "column", gap: 28 }}>
          {PAIN_TASKS.map((t) => {
            const pop = spring({
              frame: frame - t.delay,
              fps,
              config: { damping: 14, stiffness: 100 },
            });
            const Icon = t.icon;
            return (
              <div
                key={t.label}
                style={{
                  opacity: pop,
                  transform: `translateX(${(1 - pop) * 38}px)`,
                  padding: "28px 32px",
                  borderRadius: 24,
                  backgroundColor: COLORS.card,
                  border: "1px solid rgba(244, 63, 94, 0.32)",
                  display: "flex",
                  flexDirection: "column",
                  gap: 16,
                }}
              >
                <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
                  <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
                    <div
                      style={{
                        width: 56,
                        height: 56,
                        borderRadius: 16,
                        backgroundColor: "rgba(244, 63, 94, 0.16)",
                        display: "flex",
                        alignItems: "center",
                        justifyContent: "center",
                      }}
                    >
                      <Icon size={30} color={COLORS.rose} />
                    </div>
                    <span style={{ fontSize: 32, fontWeight: 800 }}>{t.label}</span>
                  </div>
                  <div style={{ display: "flex", alignItems: "center", gap: 10, color: "#FDA4AF", fontSize: 32, fontWeight: 800 }}>
                    <AlertTriangle size={24} color={COLORS.amber} />
                    {t.hours}h/tuần
                  </div>
                </div>
                <div
                  style={{
                    height: 18,
                    borderRadius: 99,
                    backgroundColor: "rgba(15, 23, 42, 0.95)",
                    overflow: "hidden",
                  }}
                >
                  <div
                    style={{
                      height: "100%",
                      width: `${t.pct * pop}%`,
                      borderRadius: 99,
                      background: `linear-gradient(90deg, ${COLORS.amber}, ${COLORS.rose})`,
                    }}
                  />
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </Backdrop>
  );
};
