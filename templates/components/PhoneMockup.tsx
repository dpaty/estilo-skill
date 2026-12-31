import React from "react";
import { COLORS, FONTS } from "../theme";

interface TapRipple {
  /** Normalized 0..1 inside the phone screen */
  x: number;
  /** Normalized 0..1 inside the phone screen */
  y: number;
  /** 0..1 animation progress; hidden outside (0, 1) */
  progress: number;
  color?: string;
}

interface PhoneMockupProps {
  width?: number;
  height?: number;
  glowColor?: string;
  timeText?: string;
  screenBg?: string;
  tap?: TapRipple | null;
  style?: React.CSSProperties;
  children?: React.ReactNode;
}

export const PhoneMockup: React.FC<PhoneMockupProps> = ({
  width = 410,
  height = 800,
  glowColor = "rgba(61, 220, 132, 0.28)",
  timeText = "12:30",
  screenBg = "linear-gradient(180deg, #0B1220 0%, #070C15 100%)",
  tap = null,
  style,
  children,
}) => {
  const outerRadius = Math.round(width * 0.13);
  const bezel = Math.max(10, Math.round(width * 0.03));
  const innerRadius = Math.max(20, outerRadius - bezel + 2);

  return (
    <div
      style={{
        position: "relative",
        width,
        height,
        borderRadius: outerRadius,
        padding: bezel,
        background: "linear-gradient(145deg, #273244 0%, #0F172A 46%, #1E293B 100%)",
        boxShadow: `0 30px 80px rgba(0, 0, 0, 0.65), 0 0 0 1.5px rgba(248, 250, 252, 0.16), 0 0 56px ${glowColor}`,
        ...style,
      }}
    >
      {/* Side hardware buttons */}
      <div
        style={{
          position: "absolute",
          right: -4,
          top: Math.round(height * 0.24),
          width: 4,
          height: Math.round(height * 0.095),
          borderRadius: "0 4px 4px 0",
          background: "#334155",
        }}
      />
      <div
        style={{
          position: "absolute",
          right: -4,
          top: Math.round(height * 0.37),
          width: 4,
          height: Math.round(height * 0.065),
          borderRadius: "0 4px 4px 0",
          background: "#334155",
        }}
      />

      {/* Inner display */}
      <div
        style={{
          position: "relative",
          width: "100%",
          height: "100%",
          borderRadius: innerRadius,
          background: screenBg,
          overflow: "hidden",
          boxShadow: "inset 0 0 0 1px rgba(255,255,255,0.06)",
        }}
      >
        {/* Status bar */}
        <div
          style={{
            position: "relative",
            zIndex: 20,
            height: 44,
            padding: "0 22px",
            display: "flex",
            alignItems: "center",
            justifyContent: "space-between",
          }}
        >
          <span
            style={{
              fontFamily: FONTS.ui,
              fontSize: 16,
              fontWeight: 600,
              color: COLORS.white,
              letterSpacing: "0.02em",
            }}
          >
            {timeText}
          </span>

          {/* Punch-hole camera */}
          <div
            style={{
              width: 15,
              height: 15,
              borderRadius: "50%",
              background: "#020408",
              border: "2px solid #1E293B",
              boxShadow: "inset 0 0 3px rgba(56,189,248,0.45)",
            }}
          />

          {/* Signal / wifi / battery */}
          <div style={{ display: "flex", alignItems: "center", gap: 6 }}>
            <svg width="16" height="12" viewBox="0 0 16 12" fill={COLORS.white}>
              <rect x="0" y="7" width="3" height="5" rx="0.8" />
              <rect x="4.3" y="5" width="3" height="7" rx="0.8" />
              <rect x="8.6" y="2.5" width="3" height="9.5" rx="0.8" />
              <rect x="12.9" y="0" width="3" height="12" rx="0.8" opacity="0.45" />
            </svg>
            <svg width="22" height="12" viewBox="0 0 22 12" fill="none">
              <rect x="0.7" y="0.9" width="18" height="10.2" rx="2.5" stroke={COLORS.white} strokeWidth="1.4" />
              <rect x="2.8" y="3" width="12.5" height="6" rx="1.2" fill={COLORS.emerald} />
              <rect x="19.8" y="3.8" width="2" height="4.4" rx="1" fill={COLORS.white} />
            </svg>
          </div>
        </div>

        {/* Main Screen Content */}
        <div
          style={{
            position: "absolute",
            top: 44,
            left: 0,
            right: 0,
            bottom: 24,
            overflow: "hidden",
          }}
        >
          {children}
        </div>

        {/* Animated Touch Ripple */}
        {tap && tap.progress > 0 && tap.progress < 1 ? (
          <div
            style={{
              position: "absolute",
              left: `${tap.x * 100}%`,
              top: `${tap.y * 100}%`,
              transform: "translate(-50%, -50%)",
              pointerEvents: "none",
              zIndex: 40,
            }}
          >
            <div
              style={{
                position: "absolute",
                left: "50%",
                top: "50%",
                width: 36 + tap.progress * 88,
                height: 36 + tap.progress * 88,
                borderRadius: "50%",
                border: `3px solid ${tap.color ?? COLORS.emerald}`,
                transform: "translate(-50%, -50%)",
                opacity: 1 - tap.progress,
                boxShadow: `0 0 20px ${tap.color ?? COLORS.emerald}`,
              }}
            />
            <div
              style={{
                width: 24,
                height: 24,
                borderRadius: "50%",
                backgroundColor: tap.color ?? COLORS.emerald,
                border: "3px solid #FFFFFF",
                opacity: Math.sin(tap.progress * Math.PI),
                boxShadow: `0 0 22px ${tap.color ?? COLORS.emerald}`,
              }}
            />
          </div>
        ) : null}

        {/* Subtle diagonal glass reflection */}
        <div
          style={{
            position: "absolute",
            inset: 0,
            background:
              "linear-gradient(125deg, rgba(255,255,255,0.08) 0%, rgba(255,255,255,0.015) 32%, transparent 52%)",
            pointerEvents: "none",
            zIndex: 30,
          }}
        />

        {/* Android gesture bar */}
        <div
          style={{
            position: "absolute",
            bottom: 9,
            left: "50%",
            transform: "translateX(-50%)",
            width: Math.round(width * 0.3),
            height: 5,
            borderRadius: 999,
            backgroundColor: "rgba(248, 250, 252, 0.38)",
            zIndex: 25,
          }}
        />
      </div>
    </div>
  );
};
