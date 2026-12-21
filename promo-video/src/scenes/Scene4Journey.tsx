import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import {
  FileSpreadsheet,
  FileText,
  Mail,
  TrendingDown,
  Users,
  Briefcase,
  BarChart3,
  Headphones,
} from "lucide-react";
import { Backdrop, SectionPill } from "../components/Layout";
import { COLORS } from "../theme";

const COMPARE_TASKS = [
  {
    icon: FileSpreadsheet,
    label: "Tổng hợp báo cáo Excel",
    before: 120,
    after: 20,
    max: 120,
    color: COLORS.cyan,
    delay: 18,
  },
  {
    icon: FileText,
    label: "Ghi chú → Biên bản họp",
    before: 45,
    after: 5,
    max: 120,
    color: COLORS.indigo,
    delay: 52,
  },
  {
    icon: Mail,
    label: "Soạn Email / JD / Phản hồi",
    before: 60,
    after: 10,
    max: 120,
    color: COLORS.emerald,
    delay: 86,
  },
];

const DEPTS = [
  { icon: BarChart3, label: "Sales" },
  { icon: Users, label: "HR" },
  { icon: Headphones, label: "CSKH" },
  { icon: Briefcase, label: "Vận hành" },
];

export const Scene4Journey: React.FC = () => {
  const frame = useCurrentFrame() * 1.5;
  const { fps } = useVideoConfig();

  const headerIn = spring({ frame, fps, config: { damping: 16 } });
  const kpiIn = spring({ frame: frame - 102, fps, config: { damping: 13, stiffness: 105 } });
  const savedPct = Math.round(
    interpolate(frame, [104, 152], [0, 70], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    })
  );

  return (
    <Backdrop accentColor={COLORS.emerald} secondaryAccent={COLORS.cyan}>
      <div style={{ opacity: headerIn }}>
        <SectionPill label="Giúp bạn làm gì cụ thể?" color={COLORS.emerald} />
        <h2 style={{ margin: "18px 0 0 0", fontSize: 56, fontWeight: 800, letterSpacing: "-0.02em" }}>
          Từ Việc Thủ Công → <span style={{ color: COLORS.emerald }}>Thành Phẩm Trong Vài Phút</span>
        </h2>
      </div>

      {/* Main Split: Left Before/After Paired Bar Chart | Right Giant -70% KPI + 4 Dept Badges */}
      <div style={{ flex: 1, display: "flex", alignItems: "center", gap: 44, marginTop: 20 }}>
        {/* LEFT: Before vs After Paired Bar Chart */}
        <div
          style={{
            flex: 1.3,
            padding: "38px 40px",
            borderRadius: 28,
            backgroundColor: COLORS.card,
            border: `1px solid ${COLORS.cardBorder}`,
            display: "flex",
            flexDirection: "column",
            gap: 32,
          }}
        >
          {/* Legend */}
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
            <div style={{ fontSize: 24, fontWeight: 800, color: COLORS.textSecondary }}>
              SO SÁNH THỜI GIAN LÀM VIỆC (PHÚT)
            </div>
            <div style={{ display: "flex", gap: 22, fontSize: 20, fontWeight: 700 }}>
              <span style={{ display: "flex", alignItems: "center", gap: 8, color: "#94A3B8" }}>
                <span style={{ width: 14, height: 14, borderRadius: 4, backgroundColor: "#475569" }} />
                Thủ công
              </span>
              <span style={{ display: "flex", alignItems: "center", gap: 8, color: COLORS.emerald }}>
                <span style={{ width: 14, height: 14, borderRadius: 4, backgroundColor: COLORS.emerald }} />
                Cùng AI
              </span>
            </div>
          </div>

          {COMPARE_TASKS.map((t) => {
            const grow = spring({
              frame: frame - t.delay,
              fps,
              config: { damping: 15, stiffness: 90 },
            });
            const Icon = t.icon;
            return (
              <div key={t.label} style={{ display: "flex", flexDirection: "column", gap: 12 }}>
                <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
                  <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
                    <div
                      style={{
                        width: 48,
                        height: 48,
                        borderRadius: 14,
                        backgroundColor: `${t.color}20`,
                        display: "flex",
                        alignItems: "center",
                        justifyContent: "center",
                      }}
                    >
                      <Icon size={26} color={t.color} />
                    </div>
                    <span style={{ fontSize: 28, fontWeight: 800 }}>{t.label}</span>
                  </div>
                  <div style={{ fontSize: 26, fontWeight: 800 }}>
                    <span style={{ color: "#94A3B8", textDecoration: "line-through", marginRight: 12 }}>
                      {t.before}p
                    </span>
                    <span style={{ color: COLORS.emerald }}>→ {t.after}p</span>
                  </div>
                </div>

                {/* Before bar */}
                <div style={{ height: 16, borderRadius: 99, backgroundColor: "rgba(15,23,42,0.9)", overflow: "hidden" }}>
                  <div
                    style={{
                      height: "100%",
                      width: `${(t.before / t.max) * 100 * grow}%`,
                      borderRadius: 99,
                      backgroundColor: "#475569",
                    }}
                  />
                </div>
                {/* After bar */}
                <div style={{ height: 22, borderRadius: 99, backgroundColor: "rgba(15,23,42,0.9)", overflow: "hidden" }}>
                  <div
                    style={{
                      height: "100%",
                      width: `${Math.max(5, (t.after / t.max) * 100 * grow)}%`,
                      borderRadius: 99,
                      background: `linear-gradient(90deg, ${COLORS.cyan}, ${COLORS.emerald})`,
                      boxShadow: `0 0 18px ${COLORS.emerald}88`,
                    }}
                  />
                </div>
              </div>
            );
          })}
        </div>

        {/* RIGHT: Giant -70% Hero Card + 4 Dept Badges */}
        <div style={{ flex: 0.78, display: "flex", flexDirection: "column", gap: 24 }}>
          <div
            style={{
              opacity: kpiIn,
              transform: `scale(${0.9 + kpiIn * 0.1})`,
              padding: "40px 30px",
              borderRadius: 28,
              background: "linear-gradient(145deg, rgba(16,185,129,0.18), rgba(56,189,248,0.1))",
              border: `2px solid ${COLORS.emerald}`,
              boxShadow: "0 24px 70px rgba(16,185,129,0.22)",
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              textAlign: "center",
            }}
          >
            <TrendingDown size={48} color={COLORS.emerald} />
            <div
              style={{
                fontSize: 124,
                fontWeight: 800,
                lineHeight: 1.05,
                marginTop: 6,
                background: `linear-gradient(90deg, ${COLORS.cyan}, ${COLORS.emerald})`,
                WebkitBackgroundClip: "text",
                WebkitTextFillColor: "transparent",
              }}
            >
              -{savedPct}%
            </div>
            <div style={{ fontSize: 28, fontWeight: 800, color: "#D1FAE5", letterSpacing: "0.06em", marginTop: 8 }}>
              THỜI GIAN LÀM TAY
            </div>
          </div>

          <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 16 }}>
            {DEPTS.map((d, idx) => {
              const pop = spring({ frame: frame - (118 + idx * 12), fps, config: { damping: 14 } });
              const Icon = d.icon;
              return (
                <div
                  key={d.label}
                  style={{
                    opacity: pop,
                    transform: `translateY(${(1 - pop) * 18}px)`,
                    padding: "20px 22px",
                    borderRadius: 18,
                    backgroundColor: COLORS.card,
                    border: `1px solid ${COLORS.cardBorder}`,
                    display: "flex",
                    alignItems: "center",
                    gap: 14,
                  }}
                >
                  <Icon size={26} color={COLORS.cyan} />
                  <span style={{ fontSize: 24, fontWeight: 800 }}>{d.label}</span>
                </div>
              );
            })}
          </div>
        </div>
      </div>
    </Backdrop>
  );
};
