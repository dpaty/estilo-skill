import React from "react";
import { COLORS, FONTS } from "../theme";

interface TerminalWindowProps {
  title?: string;
  badge?: string;
  badgeColor?: string;
  borderColor?: string;
  glowColor?: string;
  width?: number | string;
  height?: number | string;
  style?: React.CSSProperties;
  children?: React.ReactNode;
}

export const TerminalWindow: React.FC<TerminalWindowProps> = ({
  title = "artemis-cli — bash",
  badge,
  badgeColor = COLORS.emerald,
  borderColor = "rgba(148, 163, 184, 0.24)",
  glowColor = "rgba(56, 189, 248, 0.14)",
  width = "100%",
  height,
  style,
  children,
}) => {
  return (
    <div
      style={{
        width,
        height,
        borderRadius: 22,
        background: "linear-gradient(180deg, rgba(13, 21, 36, 0.96) 0%, rgba(8, 13, 23, 0.98) 100%)",
        border: `1.5px solid ${borderColor}`,
        boxShadow: `0 22px 60px rgba(0, 0, 0, 0.55), 0 0 36px ${glowColor}`,
        overflow: "hidden",
        display: "flex",
        flexDirection: "column",
        ...style,
      }}
    >
      {/* Header bar */}
      <div
        style={{
          height: 46,
          padding: "0 18px",
          background: "rgba(255, 255, 255, 0.035)",
          borderBottom: "1px solid rgba(148, 163, 184, 0.14)",
          display: "flex",
          alignItems: "center",
          justifyContent: "space-between",
          flexShrink: 0,
        }}
      >
        <div style={{ display: "flex", alignItems: "center", gap: 9 }}>
          <span style={{ width: 12, height: 12, borderRadius: "50%", background: "#FF5F56" }} />
          <span style={{ width: 12, height: 12, borderRadius: "50%", background: "#FFBD2E" }} />
          <span style={{ width: 12, height: 12, borderRadius: "50%", background: "#27C93F" }} />
          <span
            style={{
              marginLeft: 12,
              fontFamily: FONTS.mono,
              fontSize: 17,
              color: COLORS.slate,
              letterSpacing: "0.02em",
            }}
          >
            {title}
          </span>
        </div>

        {badge ? (
          <div
            style={{
              padding: "4px 12px",
              borderRadius: 999,
              backgroundColor: "rgba(255,255,255,0.05)",
              border: `1px solid ${badgeColor}66`,
              fontFamily: FONTS.mono,
              fontSize: 14,
              fontWeight: 700,
              color: badgeColor,
              letterSpacing: "0.06em",
            }}
          >
            {badge}
          </div>
        ) : null}
      </div>

      {/* Body */}
      <div
        style={{
          padding: "20px 24px",
          fontFamily: FONTS.mono,
          color: COLORS.white,
          flex: 1,
          overflow: "hidden",
        }}
      >
        {children}
      </div>
    </div>
  );
};
