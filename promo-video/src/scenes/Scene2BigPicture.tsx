import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { Copy, FileStack, MessageSquare, RefreshCw, TrendingDown, XCircle } from "lucide-react";
import { Backdrop, SectionPill } from "../components/Layout";
import { COLORS } from "../theme";

export const Scene2BigPicture: React.FC = () => {
  const frame = useCurrentFrame() * 1.5;
  const { fps } = useVideoConfig();

  const headerIn = spring({ frame, fps, config: { damping: 16 } });
  const leftIn = spring({ frame: frame - 14, fps, config: { damping: 14 } });
  const rightIn = spring({ frame: frame - 54, fps, config: { damping: 14 } });

  const curveProgress = interpolate(frame, [26, 98], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const retentionVal = Math.round(
    interpolate(frame, [26, 98], [100, 15], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    })
  );
  const spinDeg = (frame * 2.4) % 360;

  // SVG Forgetting Curve Path (520x220): Day 1 (100%) -> Day 7 (15%)
  const pathLength = 620;

  return (
    <Backdrop accentColor={COLORS.amber} secondaryAccent={COLORS.rose}>
      <div style={{ opacity: headerIn }}>
        <SectionPill label="Vì sao áp dụng AI hay thất bại?" color={COLORS.amber} />
        <h2 style={{ margin: "18px 0 0 0", fontSize: 56, fontWeight: 800, letterSpacing: "-0.02em" }}>
          Hai cái bẫy khiến nhân sự <span style={{ color: COLORS.rose }}>bỏ cuộc sớm</span>
        </h2>
      </div>

      {/* Two Visual Failure Cards */}
      <div style={{ flex: 1, display: "flex", alignItems: "center", gap: 40, marginTop: 20 }}>
        {/* LEFT: Slide Training -> Animated Forgetting Curve Chart */}
        <div
          style={{
            flex: 1,
            height: 560,
            opacity: leftIn,
            transform: `translateY(${(1 - leftIn) * 32}px)`,
            padding: "36px 38px",
            borderRadius: 28,
            backgroundColor: COLORS.card,
            border: "2px solid rgba(244, 63, 94, 0.42)",
            display: "flex",
            flexDirection: "column",
            justifyContent: "space-between",
          }}
        >
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
            <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
              <div
                style={{
                  width: 60,
                  height: 60,
                  borderRadius: 16,
                  backgroundColor: "rgba(244, 63, 94, 0.16)",
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                }}
              >
                <FileStack size={32} color={COLORS.rose} />
              </div>
              <div>
                <div style={{ fontSize: 34, fontWeight: 800 }}>Học qua Slide</div>
                <div style={{ fontSize: 20, color: COLORS.textSecondary }}>Dài dòng • Không gắn việc thật</div>
              </div>
            </div>
            <XCircle size={40} color={COLORS.rose} />
          </div>

          {/* Animated SVG Retention Decay Chart */}
          <div
            style={{
              padding: "22px 24px",
              borderRadius: 20,
              backgroundColor: "#060911",
              border: `1px solid ${COLORS.cardBorder}`,
            }}
          >
            <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 12 }}>
              <span style={{ fontSize: 18, fontWeight: 700, color: COLORS.textSecondary }}>
                TỶ LỆ ÁP DỤNG SAU BUỔI HỌC
              </span>
              <span style={{ display: "flex", alignItems: "center", gap: 8, fontSize: 24, fontWeight: 800, color: COLORS.rose }}>
                <TrendingDown size={24} /> Còn {retentionVal}%
              </span>
            </div>
            <svg width="100%" height={220} viewBox="0 0 560 220">
              {/* Grid lines */}
              {[35, 110, 185].map((y) => (
                <line key={y} x1={20} y1={y} x2={540} y2={y} stroke="rgba(148,163,184,0.14)" strokeDasharray="6 6" />
              ))}
              {/* Decay curve */}
              <path
                d="M 30 35 C 140 40, 210 150, 530 185"
                fill="none"
                stroke={COLORS.rose}
                strokeWidth={7}
                strokeLinecap="round"
                strokeDasharray={pathLength}
                strokeDashoffset={pathLength * (1 - curveProgress)}
              />
              {/* Start & End Dots */}
              <circle cx={30} cy={35} r={9} fill={COLORS.textPrimary} />
              <text x={30} y={24} fill={COLORS.textSecondary} fontSize={18} fontWeight={700}>Ngày 1 (100%)</text>
              {curveProgress > 0.9 && (
                <>
                  <circle cx={530} cy={185} r={11} fill={COLORS.rose} />
                  <text x={400} y={166} fill="#FDA4AF" fontSize={22} fontWeight={800}>Ngày 7: 15%</text>
                </>
              )}
            </svg>
          </div>
        </div>

        {/* RIGHT: Chatbot Copy-Paste Loop */}
        <div
          style={{
            flex: 1,
            height: 560,
            opacity: rightIn,
            transform: `translateY(${(1 - rightIn) * 32}px)`,
            padding: "36px 38px",
            borderRadius: 28,
            backgroundColor: COLORS.card,
            border: "2px solid rgba(245, 158, 11, 0.42)",
            display: "flex",
            flexDirection: "column",
            justifyContent: "space-between",
          }}
        >
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
            <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
              <div
                style={{
                  width: 60,
                  height: 60,
                  borderRadius: 16,
                  backgroundColor: "rgba(245, 158, 11, 0.16)",
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                }}
              >
                <MessageSquare size={32} color={COLORS.amber} />
              </div>
              <div>
                <div style={{ fontSize: 34, fontWeight: 800 }}>Chatbot Rời Rạc</div>
                <div style={{ fontSize: 20, color: COLORS.textSecondary }}>Không nhớ việc • Tốn công trung chuyển</div>
              </div>
            </div>
            <XCircle size={40} color={COLORS.amber} />
          </div>

          {/* Animated Endless Copy-Paste-Forget Loop Visual */}
          <div
            style={{
              flex: 1,
              marginTop: 26,
              borderRadius: 20,
              backgroundColor: "#060911",
              border: `1px solid ${COLORS.cardBorder}`,
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              justifyContent: "center",
              gap: 28,
            }}
          >
            <div style={{ display: "flex", alignItems: "center", gap: 24 }}>
              <div style={{ padding: "18px 26px", borderRadius: 16, backgroundColor: "rgba(245,158,11,0.14)", border: "1px solid rgba(245,158,11,0.4)", display: "flex", alignItems: "center", gap: 12, fontSize: 26, fontWeight: 800, color: "#FDE68A" }}>
                <Copy size={26} color={COLORS.amber} /> Copy – Dán
              </div>
              <div
                style={{
                  width: 72,
                  height: 72,
                  borderRadius: "50%",
                  backgroundColor: "rgba(245,158,11,0.14)",
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  transform: `rotate(${spinDeg}deg)`,
                }}
              >
                <RefreshCw size={36} color={COLORS.amber} />
              </div>
              <div style={{ padding: "18px 26px", borderRadius: 16, backgroundColor: "rgba(244,63,94,0.14)", border: "1px solid rgba(244,63,94,0.4)", fontSize: 26, fontWeight: 800, color: "#FDA4AF" }}>
                Mở chat mới = Quên
              </div>
            </div>

            <div style={{ fontSize: 26, fontWeight: 700, color: COLORS.amber }}>
              Lặp đi lặp lại: Giải thích lại từ đầu mỗi ngày
            </div>
          </div>
        </div>
      </div>
    </Backdrop>
  );
};
