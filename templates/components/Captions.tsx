import React from "react";
import { spring, useCurrentFrame, useVideoConfig } from "remotion";
import { COLORS, FONTS, LAYOUT } from "../theme";
import type { CaptionChunk } from "../types";

interface CaptionsProps {
  captions: CaptionChunk[];
  fps: number;
}

const KEYWORD_COLORS: Record<string, string> = {
  ARTEMIS: COLORS.amberBright,
  GITHUB: COLORS.emerald,
  MCP: COLORS.cyan,
  "+99%": COLORS.emerald,
  "99%": COLORS.emerald,
  LINK: COLORS.amberBright,
  "'LINK'": COLORS.amberBright,
  ANDROID: COLORS.emerald,
  GOOGLE: COLORS.amberBright,
  CLAUDE: COLORS.amberBright,
  CODEX: COLORS.cyan,
  CURSOR: COLORS.violetBright,
  "OPEN-SOURCE": COLORS.emerald,
  GRATUITA: COLORS.emerald,
  GRATUITO: COLORS.emerald,
  VELOZ: COLORS.amberBright,
  COMPLETO: COLORS.violetBright,
  BENCHMARK: COLORS.cyan,
  IA: COLORS.emerald,
};

function cleanToken(word: string): string {
  return word.replace(/^[("'«».,!?:;]+|[)"'«».,!?:;]+$/g, "").toUpperCase();
}

export const Captions: React.FC<CaptionsProps> = ({ captions, fps }) => {
  const frame = useCurrentFrame();
  const { fps: videoFps } = useVideoConfig();
  const activeFps = fps || videoFps;
  const nowSec = frame / activeFps;

  const active = captions.find(
    (c) => nowSec >= c.startSec && nowSec < c.endSec + 0.06
  );

  if (!active) return null;

  const startFrame = Math.floor(active.startSec * activeFps);
  const localFrame = Math.max(0, frame - startFrame);
  const pop = spring({
    frame: localFrame,
    fps: activeFps,
    config: { damping: 14, stiffness: 260, mass: 0.7 },
  });

  const translateY = (1 - pop) * 18;
  const scale = 0.92 + pop * 0.08;
  const opacity = Math.min(1, localFrame / 3 + 0.25);

  const words = active.text.toUpperCase().split(/\s+/).filter(Boolean);

  return (
    <div
      style={{
        position: "absolute",
        bottom: LAYOUT.captionBottom,
        left: 0,
        right: 0,
        display: "flex",
        justifyContent: "center",
        padding: "0 48px",
        pointerEvents: "none",
        zIndex: 80,
      }}
    >
      <div
        style={{
          maxWidth: 940,
          padding: "16px 32px",
          borderRadius: 22,
          backgroundColor: "rgba(6, 10, 18, 0.84)",
          border: "1.5px solid rgba(248, 250, 252, 0.14)",
          boxShadow: "0 18px 46px rgba(0, 0, 0, 0.55)",
          backdropFilter: "blur(12px)",
          textAlign: "center",
          transform: `translateY(${translateY}px) scale(${scale})`,
          opacity,
        }}
      >
        <p
          style={{
            margin: 0,
            fontFamily: FONTS.heading,
            fontSize: 44,
            lineHeight: 1.18,
            letterSpacing: "0.015em",
            textTransform: "uppercase",
            color: COLORS.white,
            textShadow: "0 3px 14px rgba(0, 0, 0, 0.7)",
          }}
        >
          {words.map((word, idx) => {
            const cleaned = cleanToken(word);
            const matchColor =
              KEYWORD_COLORS[word] ??
              KEYWORD_COLORS[cleaned] ??
              (cleaned === "OPEN-SOURCE" ? COLORS.emerald : undefined);
            return (
              <span
                key={`${idx}-${word}`}
                style={{
                  color: matchColor ?? COLORS.white,
                  display: "inline-block",
                  marginRight: idx < words.length - 1 ? 11 : 0,
                  textShadow: matchColor
                    ? `0 0 22px ${matchColor}55, 0 3px 12px rgba(0,0,0,0.8)`
                    : "0 3px 12px rgba(0,0,0,0.75)",
                }}
              >
                {word}
              </span>
            );
          })}
        </p>
      </div>
    </div>
  );
};
