import React from "react";
import { spring, useCurrentFrame, useVideoConfig } from "remotion";
import {
  Bot,
  Clock,
  Lock,
  MessageCircle,
  ShieldAlert,
  ShieldCheck,
  Sparkles,
  Target,
} from "lucide-react";
import { Backdrop, SectionPill } from "../components/Layout";
import { COLORS } from "../theme";

const GOAL_STATS = [
  { icon: Clock, value: "40p", label: "Học & Cài Xong", color: COLORS.cyan, delay: 18 },
  { icon: Sparkles, value: "+5h", label: "Tiết Kiệm / Tuần", color: COLORS.emerald, delay: 44 },
  { icon: Target, value: "100%", label: "Dùng Ngay Ngày Mai", color: COLORS.indigo, delay: 70 },
];

const TRAFFIC_LIGHTS = [
  {
    color: COLORS.rose,
    title: "ĐÈN ĐỎ",
    metric: "CHẶN RÒ RỈ",
    sub: "Không lưu mật khẩu & dữ liệu mật",
    icon: ShieldAlert,
    delay: 96,
  },
  {
    color: COLORS.amber,
    title: "ĐÈN VÀNG",
    metric: "ẨN DANH & DUYỆT",
    sub: "Con người kiểm soát trước khi gửi",
    icon: Lock,
    delay: 128,
  },
  {
    color: COLORS.emerald,
    title: "ĐÈN XANH",
    metric: "CHUẨN HÓA ĐỘI NGŨ",
    sub: "Nhân rộng quy trình toàn công ty",
    icon: ShieldCheck,
    delay: 160,
  },
];

export const Scene5CrossADE: React.FC = () => {
  const frame = useCurrentFrame() * 1.5;
  const { fps } = useVideoConfig();

  const headerIn = spring({ frame, fps, config: { damping: 16 } });
  const appsIn = spring({ frame: frame - 90, fps, config: { damping: 15 } });

  return (
    <Backdrop accentColor={COLORS.cyan} secondaryAccent={COLORS.emerald}>
      <div style={{ opacity: headerIn }}>
        <SectionPill label="Mục tiêu đạt được" color={COLORS.cyan} />
        <h2 style={{ margin: "18px 0 0 0", fontSize: 56, fontWeight: 800, letterSpacing: "-0.02em" }}>
          Ai Cũng Có <span style={{ color: COLORS.emerald }}>Trợ Lý AI An Toàn</span> Sau 40 Phút
        </h2>
      </div>

      {/* Main Split: Left Employee & App Goals | Right Enterprise Safety Traffic Light */}
      <div style={{ flex: 1, display: "flex", alignItems: "center", gap: 44, marginTop: 18 }}>
        {/* LEFT: 3 Measurable Goal KPIs + Supported AI Apps */}
        <div style={{ flex: 1.05, display: "flex", flexDirection: "column", gap: 26 }}>
          <div style={{ display: "flex", flexDirection: "column", gap: 22 }}>
            {GOAL_STATS.map((g) => {
              const pop = spring({ frame: frame - g.delay, fps, config: { damping: 14, stiffness: 105 } });
              const Icon = g.icon;
              return (
                <div
                  key={g.label}
                  style={{
                    opacity: pop,
                    transform: `translateX(${(1 - pop) * -32}px)`,
                    padding: "26px 32px",
                    borderRadius: 24,
                    backgroundColor: COLORS.card,
                    border: `2px solid ${g.color}55`,
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "space-between",
                  }}
                >
                  <div style={{ display: "flex", alignItems: "center", gap: 20 }}>
                    <div
                      style={{
                        width: 68,
                        height: 68,
                        borderRadius: 18,
                        backgroundColor: `${g.color}20`,
                        display: "flex",
                        alignItems: "center",
                        justifyContent: "center",
                      }}
                    >
                      <Icon size={34} color={g.color} />
                    </div>
                    <div style={{ fontSize: 30, fontWeight: 800 }}>{g.label}</div>
                  </div>
                  <div style={{ fontSize: 54, fontWeight: 800, color: g.color }}>{g.value}</div>
                </div>
              );
            })}
          </div>

          {/* Works across your AI Apps */}
          <div
            style={{
              opacity: appsIn,
              transform: `translateY(${(1 - appsIn) * 20}px)`,
              padding: "22px 28px",
              borderRadius: 22,
              backgroundColor: "rgba(56, 189, 248, 0.1)",
              border: "1px solid rgba(56, 189, 248, 0.36)",
              display: "flex",
              alignItems: "center",
              justifyContent: "space-between",
            }}
          >
            <span style={{ fontSize: 22, fontWeight: 700, color: COLORS.textSecondary }}>
              Dùng trên mọi App:
            </span>
            <div style={{ display: "flex", gap: 14 }}>
              {[
                { name: "Antigravity", icon: Bot, color: COLORS.cyan },
                { name: "Claude", icon: Sparkles, color: COLORS.amber },
                { name: "ChatGPT", icon: MessageCircle, color: COLORS.emerald },
              ].map((app) => {
                const Icon = app.icon;
                return (
                  <div
                    key={app.name}
                    style={{
                      display: "flex",
                      alignItems: "center",
                      gap: 8,
                      padding: "10px 16px",
                      borderRadius: 12,
                      backgroundColor: "#0B1120",
                      border: `1px solid ${app.color}66`,
                      fontSize: 20,
                      fontWeight: 800,
                      color: COLORS.textPrimary,
                    }}
                  >
                    <Icon size={20} color={app.color} />
                    {app.name}
                  </div>
                );
              })}
            </div>
          </div>
        </div>

        {/* RIGHT: Enterprise Safety Traffic Light */}
        <div
          style={{
            flex: 0.95,
            height: 610,
            padding: "34px 34px",
            borderRadius: 28,
            backgroundColor: COLORS.card,
            border: `1px solid ${COLORS.cardBorder}`,
            display: "flex",
            flexDirection: "column",
            justifyContent: "space-between",
          }}
        >
          <div style={{ fontSize: 24, fontWeight: 800, color: COLORS.textSecondary, letterSpacing: "0.06em" }}>
            AN TOÀN DỮ LIỆU CÔNG TY
          </div>

          <div style={{ display: "flex", flexDirection: "column", gap: 22, flex: 1, justifyContent: "center" }}>
            {TRAFFIC_LIGHTS.map((item) => {
              const pop = spring({ frame: frame - item.delay, fps, config: { damping: 14 } });
              const Icon = item.icon;
              return (
                <div
                  key={item.title}
                  style={{
                    opacity: pop,
                    transform: `translateX(${(1 - pop) * 32}px)`,
                    padding: "22px 24px",
                    borderRadius: 20,
                    backgroundColor: `${item.color}14`,
                    border: `2px solid ${item.color}66`,
                    display: "flex",
                    alignItems: "center",
                    gap: 20,
                  }}
                >
                  <div
                    style={{
                      width: 68,
                      height: 68,
                      borderRadius: "50%",
                      backgroundColor: item.color,
                      boxShadow: `0 0 32px ${item.color}`,
                      display: "flex",
                      alignItems: "center",
                      justifyContent: "center",
                      flexShrink: 0,
                    }}
                  >
                    <Icon size={34} color="#070B14" strokeWidth={2.5} />
                  </div>
                  <div>
                    <div style={{ fontSize: 17, fontWeight: 800, color: item.color, letterSpacing: "0.08em" }}>
                      {item.title}
                    </div>
                    <div style={{ fontSize: 30, fontWeight: 800, color: COLORS.textPrimary, lineHeight: 1.15 }}>
                      {item.metric}
                    </div>
                    <div style={{ fontSize: 19, color: COLORS.textSecondary, marginTop: 4 }}>
                      {item.sub}
                    </div>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      </div>
    </Backdrop>
  );
};
