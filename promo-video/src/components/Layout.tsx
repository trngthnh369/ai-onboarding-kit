import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame } from "remotion";
import { COLORS, FONTS } from "../theme";

export const Backdrop: React.FC<{
  accentColor?: string;
  secondaryAccent?: string;
  children: React.ReactNode;
}> = ({
  accentColor = COLORS.cyan,
  secondaryAccent = COLORS.indigo,
  children,
}) => {
  const frame = useCurrentFrame();
  const driftX = interpolate(frame, [0, 300], [-30, 30], {
    extrapolateRight: "clamp",
  });
  const driftY = interpolate(frame, [0, 300], [20, -20], {
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill
      style={{
        backgroundColor: COLORS.bg,
        fontFamily: FONTS.sans,
        color: COLORS.textPrimary,
        overflow: "hidden",
      }}
    >
      {/* Subtle architectural grid */}
      <div
        style={{
          position: "absolute",
          inset: 0,
          backgroundImage:
            "linear-gradient(rgba(148,163,184,0.05) 1px, transparent 1px), linear-gradient(90deg, rgba(148,163,184,0.05) 1px, transparent 1px)",
          backgroundSize: "64px 64px",
        }}
      />

      {/* Ambient top-left glow */}
      <div
        style={{
          position: "absolute",
          top: -220 + driftY,
          left: -140 + driftX,
          width: 780,
          height: 780,
          borderRadius: "50%",
          background: `radial-gradient(circle, ${accentColor}26 0%, transparent 68%)`,
        }}
      />

      {/* Ambient bottom-right glow */}
      <div
        style={{
          position: "absolute",
          bottom: -260 - driftY,
          right: -120 - driftX,
          width: 820,
          height: 820,
          borderRadius: "50%",
          background: `radial-gradient(circle, ${secondaryAccent}24 0%, transparent 68%)`,
        }}
      />

      {/* Content safe area */}
      <AbsoluteFill
        style={{
          padding: "64px 88px",
          display: "flex",
          flexDirection: "column",
        }}
      >
        {children}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const SectionPill: React.FC<{
  label: string;
  color?: string;
}> = ({ label, color = COLORS.cyan }) => (
  <div
    style={{
      display: "inline-flex",
      alignItems: "center",
      gap: 10,
      padding: "10px 20px",
      borderRadius: 999,
      backgroundColor: `${color}18`,
      border: `1px solid ${color}4D`,
      color,
      fontSize: 20,
      fontWeight: 700,
      letterSpacing: "0.06em",
      textTransform: "uppercase",
      width: "fit-content",
    }}
  >
    <span
      style={{
        width: 10,
        height: 10,
        borderRadius: "50%",
        backgroundColor: color,
        boxShadow: `0 0 12px ${color}`,
      }}
    />
    {label}
  </div>
);
