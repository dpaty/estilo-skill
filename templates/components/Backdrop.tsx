import React from "react";
import { AbsoluteFill } from "remotion";
import { ACCENT_HEX, COLORS, SCENE_ACCENTS } from "../theme";
import type { SceneId } from "../types";

interface BackdropProps {
  globalFrame: number;
  totalFrames: number;
  activeSceneId: SceneId;
  topLabel?: string;
}

export const Backdrop: React.FC<BackdropProps> = ({
  globalFrame,
  totalFrames,
  activeSceneId,
  topLabel = "TECH • AI",
}) => {
  const accent = SCENE_ACCENTS[activeSceneId] ?? SCENE_ACCENTS.s01;
  const primary = ACCENT_HEX[accent.primary];
  const secondary = ACCENT_HEX[accent.secondary];

  const progress = Math.min(1, Math.max(0, globalFrame / Math.max(1, totalFrames - 1)));

  // Smooth drifting ambient glow positions
  const driftA = Math.sin(globalFrame * 0.018) * 65;
  const driftB = Math.cos(globalFrame * 0.015) * 55;
  const driftC = Math.sin(globalFrame * 0.012 + 1.4) * 70;
  const gridShiftY = (globalFrame * 0.45) % 56;

  return (
    <AbsoluteFill
      style={{
        background: `linear-gradient(168deg, ${COLORS.bgDeep} 0%, ${COLORS.bgMid} 52%, #060910 100%)`,
        overflow: "hidden",
      }}
    >
      {/* Drifting radial ambient glows */}
      <div
        style={{
          position: "absolute",
          left: 120 + driftA,
          top: 120 + driftB,
          width: 760,
          height: 760,
          borderRadius: "50%",
          background: `radial-gradient(circle, ${primary.glow} 0%, transparent 68%)`,
          filter: "blur(55px)",
          opacity: 0.9,
        }}
      />
      <div
        style={{
          position: "absolute",
          right: -120 - driftC,
          bottom: 240 + driftB * 0.6,
          width: 720,
          height: 720,
          borderRadius: "50%",
          background: `radial-gradient(circle, ${secondary.glow} 0%, transparent 70%)`,
          filter: "blur(60px)",
          opacity: 0.78,
        }}
      />

      {/* Animated subtle technical dot grid */}
      <div
        style={{
          position: "absolute",
          inset: -60,
          backgroundImage:
            "radial-gradient(rgba(148, 163, 184, 0.16) 1.5px, transparent 1.5px)",
          backgroundSize: "56px 56px",
          transform: `translateY(${gridShiftY}px)`,
          maskImage:
            "radial-gradient(ellipse 88% 72% at 50% 48%, rgba(0,0,0,0.85) 20%, rgba(0,0,0,0.08) 100%)",
          WebkitMaskImage:
            "radial-gradient(ellipse 88% 72% at 50% 48%, rgba(0,0,0,0.85) 20%, rgba(0,0,0,0.08) 100%)",
        }}
      />

      {/* Faint architectural scanline hairlines */}
      <svg
        width="1080"
        height="1920"
        viewBox="0 0 1080 1920"
        style={{ position: "absolute", inset: 0, opacity: 0.24 }}
      >
        <line x1="56" y1="150" x2="1024" y2="150" stroke="rgba(148,163,184,0.22)" strokeWidth="1" />
        <line x1="56" y1="1780" x2="1024" y2="1780" stroke="rgba(148,163,184,0.18)" strokeWidth="1" />
        {/* Subtle original corner spark accents (zero watermark text) */}
        <path d="M56 150 L56 174 M56 150 L80 150" stroke={primary.main} strokeWidth="2.5" strokeLinecap="round" opacity="0.7" />
        <path d="M1024 150 L1024 174 M1024 150 L1000 150" stroke={primary.main} strokeWidth="2.5" strokeLinecap="round" opacity="0.7" />
        <path d="M56 1780 L56 1756 M56 1780 L80 1780" stroke={secondary.main} strokeWidth="2.5" strokeLinecap="round" opacity="0.65" />
        <path d="M1024 1780 L1024 1756 M1024 1780 L1000 1780" stroke={secondary.main} strokeWidth="2.5" strokeLinecap="round" opacity="0.65" />
        <g transform="translate(1012, 118) scale(0.9)">
          <path
            d="M0 -10 L2.6 -2.6 L10 0 L2.6 2.6 L0 10 L-2.6 2.6 L-10 0 L-2.6 -2.6 Z"
            fill={primary.main}
            opacity="0.75"
          />
        </g>
      </svg>

      {/* Thin subtle top progress bar across full video */}
      <div
        style={{
          position: "absolute",
          top: 56,
          left: 56,
          right: 56,
          height: 5,
          borderRadius: 999,
          background: "rgba(148, 163, 184, 0.16)",
          overflow: "hidden",
        }}
      >
        <div
          style={{
            height: "100%",
            width: `${progress * 100}%`,
            borderRadius: 999,
            background: `linear-gradient(90deg, ${COLORS.emerald} 0%, ${COLORS.cyan} 52%, ${COLORS.amberBright} 100%)`,
            boxShadow: `0 0 14px ${primary.glow}`,
          }}
        />
      </div>

      {/* Subtle top-left live chip */}
      <div
        style={{
          position: "absolute",
          top: 84,
          left: 56,
          display: "flex",
          alignItems: "center",
          gap: 10,
          opacity: 0.72,
        }}
      >
        <div
          style={{
            width: 8,
            height: 8,
            borderRadius: "50%",
            backgroundColor: primary.main,
            boxShadow: `0 0 10px ${primary.main}`,
          }}
        />
        <span
          style={{
            fontFamily: '"JetBrains Mono", monospace',
            fontSize: 17,
            fontWeight: 700,
            letterSpacing: "0.14em",
            color: COLORS.slate,
            textTransform: "uppercase",
          }}
        >
          {topLabel}
        </span>
      </div>

      {/* Subtle dark edge vignette */}
      <div
        style={{
          position: "absolute",
          inset: 0,
          background:
            "radial-gradient(ellipse 92% 88% at 50% 48%, transparent 56%, rgba(3, 6, 12, 0.65) 100%)",
          pointerEvents: "none",
        }}
      />
    </AbsoluteFill>
  );
};
